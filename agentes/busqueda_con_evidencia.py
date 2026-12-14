#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Programa: busqueda_con_evidencia
Ubicación: Agentes S3/
Descripción: A partir de un tema dado, busca las 2 mejores páginas web científicas
             donde se responda al tema con evidencia científica contrastada.
             Output: La lista del link de las 2 páginas web.
"""

import os
import sys
import re
import json
import urllib.request
import urllib.parse
import argparse
from pathlib import Path

# Cargar variables de entorno si existen (.env)
try:
    from dotenv import load_dotenv
    env_path = Path(__file__).parent / ".env"
    if env_path.exists():
        load_dotenv(env_path)
    else:
        load_dotenv()
except ImportError:
    pass

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*"
}

DICCIONARIO_TERMINOS_CIENTIFICOS = {
    "sueño": "sleep",
    "dormir": "sleep",
    "falta de sueño": "sleep deprivation",
    "privacion de sueño": "sleep deprivation",
    "privación de sueño": "sleep deprivation",
    "insomnio": "insomnia",
    "jovenes": "youth adolescents young adults",
    "jóvenes": "youth adolescents young adults",
    "adolescentes": "adolescents",
    "niños": "children",
    "azucar": "sugar intake",
    "azúcar": "sugar intake",
    "edulcorantes": "artificial sweeteners",
    "edulcorante": "artificial sweetener",
    "pantallas": "screen time digital media",
    "redes sociales": "social media mental health",
    "sedentarismo": "sedentary lifestyle physical inactivity",
    "actividad fisica": "physical activity exercise",
    "actividad física": "physical activity exercise",
    "obesidad": "obesity weight gain",
    "sobrepeso": "overweight",
    "diabetes": "type 2 diabetes",
    "salud mental": "mental health depression anxiety",
    "ansiedad": "anxiety disorders",
    "depresion": "depression",
    "depresión": "depression",
    "inteligencia artificial": "artificial intelligence",
    "aprendizaje": "learning education",
    "educacion": "higher education learning outcomes",
    "educación": "higher education learning outcomes",
    "cambio climatico": "climate change impacts",
    "cambio climático": "climate change impacts",
    "agricultura": "agricultural yields food security",
    "vacunas": "vaccines efficacy safety",
    "nutricion": "nutrition dietary habits",
    "nutrición": "nutrition dietary habits"
}


def traducir_a_ingles(texto: str) -> str:
    """
    Traduce o enriquece términos en español al inglés para maximizar
    la precisión en repositorios científicos internacionales (PubMed, OpenAlex, Crossref).
    """
    texto_norm = texto.lower().strip()
    
    # 1. Búsqueda directa en diccionario científico clave
    for k, v in DICCIONARIO_TERMINOS_CIENTIFICOS.items():
        if k in texto_norm:
            texto_norm = texto_norm.replace(k, v)

    # 2. Si aún conserva muchas palabras en español, consultar traductor público rápido
    palabras_esp = ["el", "la", "los", "las", "de", "del", "en", "para", "por", "sobre", "impacto", "efecto", "efectos"]
    tiene_espanol = any(p in texto_norm.split() for p in palabras_esp)
    
    if tiene_espanol:
        try:
            url_trans = f"https://api.mymemory.translated.net/get?q={urllib.parse.quote(texto[:200])}&langpair=es|en"
            req = urllib.request.Request(url_trans, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=3) as resp:
                data = json.loads(resp.read().decode("utf-8", errors="replace"))
                traduccion = data.get("responseData", {}).get("translatedText")
                if traduccion and not traduccion.startswith("MYMEMORY WARNING"):
                    return traduccion.strip()
        except Exception:
            pass

    return texto_norm


def buscar_pubmed(query: str, max_resultados: int = 5) -> list:
    """
    Busca artículos científicos indexados en PubMed / NCBI (Medline).
    Devuelve lista de diccionarios con URL canónica, título y base de datos.
    """
    resultados = []
    try:
        q_clean = re.sub(r'[^a-zA-Z0-9\s]', ' ', query).strip()
        q_enc = urllib.parse.quote(q_clean)
        url_search = (
            f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?"
            f"db=pubmed&term={q_enc}&retmode=json&retmax={max_resultados}&sort=relevance"
        )
        req = urllib.request.Request(url_search, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="replace"))
            ids = data.get("esearchresult", {}).get("idlist", [])

        if ids:
            ids_str = ",".join(ids)
            url_sum = (
                f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?"
                f"db=pubmed&id={ids_str}&retmode=json"
            )
            req_sum = urllib.request.Request(url_sum, headers=HEADERS)
            with urllib.request.urlopen(req_sum, timeout=5) as resp_sum:
                data_sum = json.loads(resp_sum.read().decode("utf-8", errors="replace"))
                result_map = data_sum.get("result", {})
                for pmid in ids:
                    if pmid in result_map:
                        item = result_map[pmid]
                        titulo = item.get("title", "")
                        source = item.get("source", "")
                        pubtype = item.get("pubtype", [])
                        
                        # Puntaje de evidencia científica: mayor si es revisión sistemática o meta-análisis
                        score = 80
                        if any("Systematic Review" in pt or "Meta-Analysis" in pt for pt in pubtype):
                            score += 25
                        elif any("Review" in pt for pt in pubtype):
                            score += 15

                        resultados.append({
                            "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
                            "titulo": titulo,
                            "fuente": f"PubMed / NCBI ({source})",
                            "score": score
                        })
    except Exception:
        pass

    return resultados


def buscar_openalex(query: str, max_resultados: int = 5) -> list:
    """
    Busca publicaciones en OpenAlex (catálogo global de 250M+ de artículos científicos).
    Devuelve artículos con DOI y enlace a la revista científica.
    """
    resultados = []
    try:
        q_enc = urllib.parse.quote(query)
        url_alex = (
            f"https://api.openalex.org/works?search={q_enc}"
            f"&per-page={max_resultados}&sort=relevance_score:desc"
        )
        req = urllib.request.Request(url_alex, headers={"User-Agent": "Mozilla/5.0 (mailto:contacto@ejemplo.edu)"})
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="replace"))
            items = data.get("results", [])

            for it in items:
                doi = it.get("doi")
                primary_loc = it.get("primary_location") or {}
                landing_url = primary_loc.get("landing_page_url") or doi
                titulo = it.get("title", "")
                journal = primary_loc.get("source", {}).get("display_name") if primary_loc.get("source") else "Scientific Journal"
                cited_by = it.get("cited_by_count", 0)

                if landing_url:
                    score = 75 + min(cited_by // 10, 20)
                    resultados.append({
                        "url": landing_url,
                        "titulo": titulo,
                        "fuente": f"{journal} (OpenAlex)",
                        "score": score
                    })
    except Exception:
        pass

    return resultados


def buscar_europepmc(query: str, max_resultados: int = 5) -> list:
    """
    Busca artículos científicos en Europe PMC (EMBL-EBI).
    """
    resultados = []
    try:
        q_enc = urllib.parse.quote(query)
        url_epmc = (
            f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
            f"query={q_enc}&format=json&pageSize={max_resultados}&sort=relevance"
        )
        req = urllib.request.Request(url_epmc, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="replace"))
            items = data.get("resultList", {}).get("result", [])

            for it in items:
                doi = it.get("doi")
                pmid = it.get("pmid")
                titulo = it.get("title", "")
                journal = it.get("journalTitle", "Biomedical Literature")
                
                url = None
                if doi:
                    url = f"https://doi.org/{doi}"
                elif pmid:
                    url = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"

                if url:
                    resultados.append({
                        "url": url,
                        "titulo": titulo,
                        "fuente": f"{journal} (Europe PMC)",
                        "score": 78
                    })
    except Exception:
        pass

    return resultados


def buscar_con_gemini(tema: str, api_key: str) -> list:
    """
    Utiliza Gemini para obtener y contrastar las 2 páginas científicas con mayor evidencia.
    """
    try:
        from google import genai
        cliente = genai.Client(api_key=api_key)
        prompt = f"""
Actúa como un especialista en bibliometría y recuperación de evidencia científica indexada.
Para el siguiente tema: "{tema}"

Encuentra y proporciona EXACTAMENTE las 2 mejores páginas web científicas indexadas (revistas científicas con revisión por pares, PubMed, The Lancet, Nature, Science, JAMA, SciELO, OMS/WHO) que contengan estudios empíricos o revisiones sistemáticas con evidencia directa.

Entrega ÚNICAMENTE un objeto JSON válido con la siguiente estructura:
[
  {{"url": "https://...", "titulo": "Título del estudio", "fuente": "Nombre de la revista"}},
  {{"url": "https://...", "titulo": "Título del estudio", "fuente": "Nombre de la revista"}}
]
No añadas texto antes ni después del bloque JSON.
"""
        resp = cliente.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        txt = resp.text.strip()
        m = re.search(r'\[.*\]', txt, re.DOTALL)
        if m:
            data = json.loads(m.group(0))
            if isinstance(data, list) and len(data) >= 2:
                for item in data[:2]:
                    item["score"] = 95
                return data[:2]
    except Exception:
        pass
    return []


def buscar_mejores_paginas_cientificas(tema: str, max_links: int = 2) -> list:
    """
    Función principal: localiza y rankea las mejores páginas web científicas
    con evidencia empírica contrastada para el tema provisto.
    Retorna la lista de URLs (links).
    """
    if not tema or not tema.strip():
        return []

    tema_limpio = tema.strip()
    candidatos = []

    # 1. Si hay clave Gemini, intentar consulta especializada con LLM
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key:
        candidatos_llm = buscar_con_gemini(tema_limpio, api_key)
        if candidatos_llm and len(candidatos_llm) >= 2:
            return [c["url"] for c in candidatos_llm[:max_links]]

    # 2. Búsqueda determinista en bases de datos científicas internacionales
    query_en = traducir_a_ingles(tema_limpio)

    # Consultar PubMed (NCBI)
    res_pubmed = buscar_pubmed(query_en, max_resultados=4)
    candidatos.extend(res_pubmed)

    # Consultar OpenAlex (Catálogo global multidisciplinario)
    res_openalex = buscar_openalex(query_en, max_resultados=4)
    candidatos.extend(res_openalex)

    # Consultar Europe PMC
    if len(candidatos) < max_links:
        res_epmc = buscar_europepmc(query_en, max_resultados=4)
        candidatos.extend(res_epmc)

    # 3. Desduplicar por URL canónica preservando orden de score
    urls_vistas = set()
    candidatos_unicos = []
    
    # Ordenar por score de evidencia descendente
    candidatos.sort(key=lambda x: x.get("score", 0), reverse=True)

    for item in candidatos:
        url = item.get("url", "").strip()
        # Normalizar URL para evitar duplicados triviales
        url_norm = re.sub(r'/$', '', url.lower())
        if url and url_norm not in urls_vistas:
            urls_vistas.add(url_norm)
            candidatos_unicos.append(item)

    # 4. Extraer los mejores links
    mejores_links = [item["url"] for item in candidatos_unicos[:max_links]]

    # Fallback de respaldo garantizado si falló la conexión externa
    if len(mejores_links) < max_links:
        q_safe = urllib.parse.quote_plus(tema_limpio)
        fallbacks = [
            f"https://pubmed.ncbi.nlm.nih.gov/?term={q_safe}",
            f"https://search.scielo.org/?q={q_safe}"
        ]
        for fb in fallbacks:
            if fb not in mejores_links and len(mejores_links) < max_links:
                mejores_links.append(fb)

    return mejores_links[:max_links]


# Alias convenientes para importación modular
buscar_evidencia = buscar_mejores_paginas_cientificas
buscar = buscar_mejores_paginas_cientificas


def main():
    parser = argparse.ArgumentParser(
        description="BUSQUEDA_CON_EVIDENCIA — Busca las 2 mejores páginas web científicas con evidencia para un tema dado."
    )
    parser.add_argument(
        "tema",
        nargs="?",
        help="Tema o pregunta científica a investigar (ejemplo: 'falta de sueño en jóvenes')."
    )
    parser.add_argument(
        "-t", "--tema-input",
        dest="tema_flag",
        help="Argumento alternativo para pasar el tema."
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Devolver la salida en formato JSON."
    )
    parser.add_argument(
        "--raw",
        action="store_true",
        help="Devolver únicamente los enlaces sin numeración."
    )

    args = parser.parse_args()

    tema = args.tema_flag or args.tema
    if not tema:
        tema = input("Ingrese el tema a investigar: ").strip()

    if not tema:
        print("Error: No se proporcionó ningún tema.", file=sys.stderr)
        sys.exit(1)

    tema = tema.strip("'\"")

    links = buscar_mejores_paginas_cientificas(tema, max_links=2)

    # Output: La lista del link de las 2 páginas web
    if args.json:
        print(json.dumps(links, indent=2, ensure_ascii=False))
    elif args.raw:
        for link in links:
            print(link)
    else:
        for idx, link in enumerate(links, 1):
            print(f"{idx}. {link}")


if __name__ == "__main__":
    main()
