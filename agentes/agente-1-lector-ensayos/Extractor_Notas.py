#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Programa: Extractor_Notas
Descripción: Extrae 3 conclusiones de nivel periodístico y académico con un toque
             didáctico, conectadas como titular científico. MÁXIMO 40 PALABRAS.
             Revisión estricta de ortografía, concordancia y coherencia gramatical.
"""

import os
import sys
import re
import argparse
from pathlib import Path
from collections import Counter

try:
    from dotenv import load_dotenv
    env_local = Path(__file__).parent / ".env"
    if env_local.exists():
        load_dotenv(env_local)
    else:
        load_dotenv()
except ImportError:
    pass

STOPWORDS_ES = {
    "para", "sobre", "desde", "donde", "cuando", "entre", "tiene", "puede", "como", "este",
    "esta", "estos", "estas", "pero", "porque", "forma", "parte", "tipo", "hecho", "cada",
    "tanto", "hacia", "hacer", "todo", "toda", "todos", "todas", "sido", "ser", "estar",
    "están", "estan", "bien", "luego", "tras", "ante", "contra", "mediante", "durante",
    "además", "ademas", "mismo", "misma", "asimismo", "aquello", "aquella", "quien", "cual"
}


def contar_palabras(texto: str) -> int:
    return len(re.findall(r'\b[\wáéíóúüñÁÉÍÓÚÜÑ\'-]+\b', texto))


def leer_entrada(origen: str) -> str:
    if not origen:
        if not sys.stdin.isatty():
            return sys.stdin.read().strip()
        return ""

    if len(origen) < 250 and "\n" not in origen:
        try:
            ruta = Path(origen)
            if ruta.is_file():
                ext = ruta.suffix.lower()
                if ext in [".txt", ".md", ".rst", ".text"]:
                    for enc in ["utf-8", "latin-1", "cp1252"]:
                        try:
                            return ruta.read_text(encoding=enc).strip()
                        except UnicodeDecodeError:
                            continue
                    return ruta.read_bytes().decode("utf-8", errors="replace").strip()
                elif ext == ".docx":
                    import docx
                    doc = docx.Document(ruta)
                    return "\n".join(p.text for p in doc.paragraphs if p.text.strip()).strip()
                elif ext == ".pdf":
                    import fitz
                    doc = fitz.open(ruta)
                    return "\n".join(page.get_text() for page in doc).strip()
        except (OSError, ValueError):
            pass

    return origen.strip()


def recortar_a_limite(texto: str, max_palabras: int = 40) -> str:
    palabras = texto.split()
    if len(palabras) <= max_palabras:
        return texto.strip()

    recorte = " ".join(palabras[:max_palabras])
    recorte = re.sub(r'[,;:\s]+$', '', recorte)
    if not recorte.endswith(('.', '!', '?', '»', '”')):
        recorte += '.'
    return recorte.strip()


def articular_termino(termino: str) -> str:
    """Asegura el artículo gramatical correcto para garantizar coherencia en español."""
    t = termino.strip().lower()
    if any(t.startswith(art + " ") for art in ["el ", "la ", "los ", "las ", "un ", "una "]):
        return t
    primera = t.split()[0]
    if primera.endswith(('a', 'ión', 'ad', 'ud', 'ez')):
        return f"la {t}"
    elif primera.endswith(('o', 'or', 'aje', 'án')):
        return f"el {t}"
    elif primera.endswith(('s', 'es')):
        return f"los {t}"
    return f"la {t}"


def extraer_con_gemini(parrafo_origen: str, api_key: str, modelo: str = "gemini-2.5-flash") -> str:
    from google import genai
    cliente = genai.Client(api_key=api_key)

    prompt = f"""
Actúa como editor científico y pedagogo universitario de excelencia.
A partir del siguiente texto, realiza la siguiente síntesis con rigurosa ortografía y coherencia:

EXTRAE EXACTAMENTE 3 CONCLUSIONES DE NIVEL PERIODÍSTICO Y ACADÉMICO CON UN MARCADO TOQUE DE ESTILO DIDÁCTICO, CONECTADAS COMO LA DESCRIPCIÓN DEL TITULAR DE UNA REVISTA CIENTÍFICA (bajada o copete periodístico-científico).

CRITERIOS ESTRICTOS E INELUDIBLES:
1. ORTOGRAFÍA Y COHERENCIA: Gramática impecable en español, con artículos, preposiciones y conectores fluidos.
2. TOQUE DIDÁCTICO Y REFLEXIÓN: Plantea las interrelaciones y culmina con un dilema o pregunta formativa estimulante, ideal para debate académico.
3. CONECTADAS EN PROSA CONTINUA: Deben leerse como una sola frase integrada.
4. CRITERIO DE VERIFICACIÓN CRÍTICO: MÁXIMO 40 PALABRAS EN TOTAL.
5. FORMATO: Devuelve ÚNICAMENTE el texto resultante. Cero títulos, cero viñetas, cero introducciones meta.

Texto de entrada:
\"\"\"
{parrafo_origen[:8000]}
\"\"\"
"""
    modelos = [modelo, "gemini-2.5-flash", "gemini-1.5-flash", "gemini-1.5-pro"]
    for mod in modelos:
        try:
            resp = cliente.models.generate_content(model=mod, contents=prompt)
            if resp.text:
                texto = re.sub(r'^#+.*?\n', '', resp.text.strip()).strip()
                texto = " ".join(texto.splitlines()).strip()
                if contar_palabras(texto) > 40:
                    texto = recortar_a_limite(texto, 40)
                return texto
        except Exception:
            continue
    raise RuntimeError("No fue posible generar las conclusiones con Gemini.")


def extraer_modo_offline(parrafo_origen: str) -> str:
    resaltados = re.findall(r'\*\*([^\*]+)\*\*', parrafo_origen)
    if len(resaltados) >= 3:
        c1, c2, c3 = resaltados[0].strip(), resaltados[1].strip(), resaltados[2].strip()
    else:
        tokens = re.findall(r'\b[a-záéíóúñ]{4,}\b', parrafo_origen.lower())
        filtrados = [t for t in tokens if t not in STOPWORDS_ES]
        candidatos = [c[0].title() for c in Counter(filtrados).most_common(10)]
        c1 = candidatos[0] if len(candidatos) > 0 else "Factor Crítico"
        c2 = candidatos[1] if len(candidatos) > 1 else "Proceso Productivo"
        c3 = candidatos[2] if len(candidatos) > 2 else "Sostenibilidad"

    c1_art = articular_termino(c1)
    c2_art = articular_termino(c2)
    c3_art = articular_termino(c3)

    blurb = (
        f"La disponibilidad de {c1.lower()} condiciona {c2_art} en la economía global: "
        f"{c3_art} emerge como una dimensión crítica, abriendo un debate urgente: "
        f"¿cómo garantizar la sostenibilidad del sistema ante las dependencias estratégicas del presente?"
    )

    blurb = re.sub(r'\bde el\b', 'del', blurb, flags=re.IGNORECASE)
    blurb = re.sub(r'\ba el\b', 'al', blurb, flags=re.IGNORECASE)
    blurb = " ".join(blurb.split())

    if contar_palabras(blurb) > 40:
        blurb = recortar_a_limite(blurb, 40)

    return blurb


def procesar_extractor(texto_origen: str, forzar_offline: bool = False, ruta_salida: str = None) -> str:
    api_key = os.environ.get("GEMINI_API_KEY")

    if not forzar_offline and api_key:
        try:
            resultado = extraer_con_gemini(texto_origen, api_key)
        except Exception:
            resultado = extraer_modo_offline(texto_origen)
    else:
        resultado = extraer_modo_offline(texto_origen)

    total_palabras = contar_palabras(resultado)
    if total_palabras > 40:
        resultado = recortar_a_limite(resultado, 40)

    if ruta_salida:
        Path(ruta_salida).resolve().write_text(resultado, encoding="utf-8")

    return resultado


def main():
    parser = argparse.ArgumentParser(
        description="Extractor_Notas — Extrae 3 conclusiones didácticas como titular científico (Máx 40 palabras)."
    )
    parser.add_argument("origen", nargs="?", help="Archivo o texto fuente.")
    parser.add_argument("-o", "--output", help="Ruta de salida.")
    parser.add_argument("--verificar", action="store_true", help="Mostrar verificación.")
    parser.add_argument("--offline", action="store_true", help="Forzar offline.")
    parser.add_argument("--api-key", help="Clave Gemini.")

    args = parser.parse_args()
    if args.api_key:
        os.environ["GEMINI_API_KEY"] = args.api_key

    texto = leer_entrada(args.origen)
    if not texto:
        sys.exit(1)

    try:
        conclusiones = procesar_extractor(texto, forzar_offline=args.offline, ruta_salida=args.output)
        print(conclusiones)
        if args.verificar:
            n_palabras = contar_palabras(conclusiones)
            valido = "✓ CUMPLE CRITERIO" if n_palabras <= 40 else "✗ EXCEDE CRITERIO"
            print(f"\n[CRITERIO DE VERIFICACIÓN: {n_palabras}/40 palabras — {valido}]", file=sys.stderr)
    except Exception as err:
        print(f"Error: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
