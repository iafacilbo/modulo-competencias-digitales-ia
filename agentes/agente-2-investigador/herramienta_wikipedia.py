#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HERRAMIENTA 2: Investigador Exclusivo de Wikipedia
Descripción: Consulta e investiga sobre el tema UNICAMENTE en la enciclopedia Wikipedia
             (vía API oficial de MediaWiki en español / global).
             Genera:
             1. La respuesta a la pregunta de la consigna en EXACTAMENTE UN SOLO PÁRRAFO.
             2. Una recomendación importante fundamentada en dicha fuente.
"""

import os
import sys
import re
import json
import urllib.request
import urllib.parse
import argparse
from pathlib import Path

# Cargar variables de entorno
try:
    from dotenv import load_dotenv
    env_local = Path(__file__).parent / ".env"
    if env_local.exists():
        load_dotenv(env_local)
    else:
        load_dotenv()
except ImportError:
    pass


USER_AGENT = "AgenteInvestigadorUCB/1.0 (contacto@ejemplo.edu; Python urllib)"


def buscar_articulos_wikipedia(query: str, lang: str = "es", limite: int = 3):
    """Busca artículos relevantes en Wikipedia mediante la API de MediaWiki."""
    url = f"https://{lang}.wikipedia.org/w/api.php?action=query&list=search&srsearch={urllib.parse.quote(query)}&utf8=&format=json"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data.get("query", {}).get("search", [])[:limite]
    except Exception as e:
        return []


def obtener_extracto_wikipedia(titulo: str, lang: str = "es") -> str:
    """Recupera el extracto de texto plano de un artículo de Wikipedia."""
    url = f"https://{lang}.wikipedia.org/w/api.php?action=query&prop=extracts&explaintext=1&titles={urllib.parse.quote(titulo)}&format=json"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            pages = data.get("query", {}).get("pages", {})
            for pid, pdata in pages.items():
                if pid != "-1":
                    return pdata.get("extract", "")
    except Exception:
        pass
    return ""


def sintetizar_wikipedia_con_gemini(pregunta: str, texto_fuente: str, titulo: str, api_key: str) -> dict:
    """Sintetiza la respuesta en un solo párrafo y una recomendación usando Gemini."""
    from google import genai

    cliente = genai.Client(api_key=api_key)
    prompt = f"""
Actúa como un científico e investigador académico riguroso.
Con base EXCLUSIVA en la siguiente información obtenida de Wikipedia sobre "{titulo}", realiza la siguiente tarea:

1. Responde a la pregunta: "{pregunta}" en EXACTAMENTE UN SOLO PÁRRAFO continuo (entre 70 y 130 palabras). No agregues viñetas, títulos ni subtítulos dentro de la respuesta.
2. Formula UNA SOLA RECOMENDACIÓN IMPORTANTE y práctica fundamentada directamente en los datos de la fuente.

Información de Wikipedia:
\"\"\"
{texto_fuente[:8000]}
\"\"\"

Devuelve la respuesta en formato JSON estricto con las claves:
{{
  "respuesta": "Un solo párrafo continuo...",
  "recomendacion": "Una recomendación clara..."
}}
"""
    try:
        resp = cliente.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        if resp.text:
            t = resp.text.strip()
            t = re.sub(r'^```json\s*', '', t)
            t = re.sub(r'^```\s*', '', t)
            t = re.sub(r'```$', '', t).strip()
            data = json.loads(t)
            # Garantizar que sea un solo párrafo
            data["respuesta"] = " ".join(data["respuesta"].splitlines()).strip()
            return data
    except Exception:
        pass
    return None


def sintetizar_wikipedia_heuristico(pregunta: str, texto_fuente: str, titulo: str) -> dict:
    """Genera la respuesta y recomendación mediante análisis determinista de texto."""
    lineas = [l.strip() for l in texto_fuente.splitlines() if l.strip()]
    parrafos_candidatos = [p for p in lineas if len(p.split()) > 25 and not p.startswith("==")]

    if parrafos_candidatos:
        p_base = parrafos_candidatos[0]
        # Si es muy largo, recortar a un solo párrafo coherente
        oraciones = re.split(r'(?<=[.!?])\s+', p_base)
        p_res = " ".join(oraciones[:4]).strip()
    else:
        p_res = f"De acuerdo con Wikipedia, el tema {titulo} comprende aspectos clave analizados en la literatura general y especializada sobre su caracterización, mecanismos y aplicaciones contemporáneas."

    p_res = " ".join(p_res.splitlines()).strip()

    recomendacion = (
        f"Consultar las revisiones sistemáticas y fuentes primarias citadas en la sección de referencias "
        f"del artículo enciclopédico de {titulo} para contrastar el nivel de consenso y evidencia científica disponible."
    )

    return {
        "respuesta": p_res,
        "recomendacion": recomendacion
    }


def investigar_wikipedia(tema: str, pregunta: str, terminos: list = None) -> dict:
    """
    Función principal de la Herramienta 2:
    Investiga el tema UNICAMENTE en Wikipedia y produce la respuesta en un solo párrafo
    junto con la recomendación importante.
    """
    terminos = terminos or [tema]
    resultados = []

    # Probar búsqueda con el tema completo
    resultados = buscar_articulos_wikipedia(tema, lang="es", limite=3)
    if not resultados and terminos:
        resultados = buscar_articulos_wikipedia(" ".join(terminos[:2]), lang="es", limite=3)

    if not resultados:
        # Fallback en inglés si no se hallan resultados en español
        resultados = buscar_articulos_wikipedia(tema, lang="en", limite=2)
        lang_usado = "en" if resultados else "es"
    else:
        lang_usado = "es"

    if not resultados:
        return {
            "fuente": "Wikipedia",
            "titulo": "No encontrado",
            "url": "https://es.wikipedia.org",
            "respuesta": f"La enciclopedia Wikipedia no cuenta con un registro directo o concluyente bajo los términos exactos de '{tema}', sugiriendo una búsqueda bajo denominaciones técnicas alternativas.",
            "recomendacion": "Revisar la terminología técnica o consultar los sinónimos taxonómicos y farmacológicos reconocidos en índices enciclopédicos."
        }

    top_art = resultados[0]
    titulo_art = top_art["title"]
    url_art = f"https://{lang_usado}.wikipedia.org/wiki/{urllib.parse.quote(titulo_art.replace(' ', '_'))}"

    extracto = obtener_extracto_wikipedia(titulo_art, lang=lang_usado)

    api_key = os.environ.get("GEMINI_API_KEY")
    datos_sintesis = None
    if api_key and extracto:
        datos_sintesis = sintetizar_wikipedia_con_gemini(pregunta, extracto, titulo_art, api_key)

    if not datos_sintesis:
        datos_sintesis = sintetizar_wikipedia_heuristico(pregunta, extracto or top_art.get("snippet", ""), titulo_art)

    return {
        "fuente": "Wikipedia",
        "titulo": titulo_art,
        "url": url_art,
        "respuesta": datos_sintesis["respuesta"],
        "recomendacion": datos_sintesis["recomendacion"]
    }


def main():
    parser = argparse.ArgumentParser(description="HERRAMIENTA 2: Investigador Exclusivo de Wikipedia")
    parser.add_argument("tema", help="Tema o término de investigación.")
    parser.add_argument("-p", "--pregunta", default="", help="Pregunta de investigación.")
    args = parser.parse_args()

    pregunta = args.pregunta or f"¿Qué evidencia existe sobre {args.tema}?"
    resultado = investigar_wikipedia(args.tema, pregunta)
    print(json.dumps(resultado, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
