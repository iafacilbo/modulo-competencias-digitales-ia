#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Programa: redactor_conexiones
Descripción: Redacta UN ÚNICO PÁRRAFO consolidado con tono académico y didáctico
             centrado netamente en las conexiones e interdependencias de las 3 ideas.
"""

import os
import sys
import re
import argparse
from pathlib import Path

try:
    from dotenv import load_dotenv
    env_local = Path(__file__).parent / ".env"
    if env_local.exists():
        load_dotenv(env_local)
    else:
        load_dotenv()
except ImportError:
    pass


def leer_documento(ruta_archivo: str) -> str:
    ruta = Path(ruta_archivo).resolve()
    if not ruta.is_file():
        raise FileNotFoundError(f"No se encontró el archivo: {ruta_archivo}")

    extension = ruta.suffix.lower()
    if extension in [".txt", ".md", ".rst", ".text"]:
        for enc in ["utf-8", "latin-1", "cp1252"]:
            try:
                return ruta.read_text(encoding=enc)
            except UnicodeDecodeError:
                continue
        return ruta.read_bytes().decode("utf-8", errors="replace")
    elif extension == ".docx":
        import docx
        doc = docx.Document(ruta)
        return "\n".join(p.text for p in doc.paragraphs if p.text.strip())
    elif extension == ".pdf":
        import fitz
        doc = fitz.open(ruta)
        return "\n".join(page.get_text() for page in doc)
    return ruta.read_text(encoding="utf-8", errors="replace")


def redactar_con_gemini(texto_origen: str, api_key: str, modelo: str = "gemini-2.5-flash") -> str:
    from google import genai
    cliente = genai.Client(api_key=api_key)

    prompt = f"""
Actúa como un profesor universitario y ensayista académico de excelencia.
A partir del siguiente texto fuente que expone 3 conceptos o conexiones enumeradas, tu tarea es:

REDACTAR UN ÚNICO PÁRRAFO SÚPER CLARO Y CON UN TONO PROFUNDAMENTE DIDÁCTICO, HABLANDO NETAMENTE DE LAS CONEXIONES, SINERGIAS E INTERDEPENDENCIAS ENTRE LAS 3 IDEAS.

REGLAS DE ORO OBLIGATORIAS:
1. FOCO TOTAL EN LAS CONEXIONES: El párrafo debe hablar netamente de cómo se conectan e interactúan las 3 ideas.
2. EXACTAMENTE UN SOLO PÁRRAFO: Entre 120 y 220 palabras en prosa continua.
3. SIN TÍTULOS, SIN SUBTÍTULOS, SIN VIÑETAS Y SIN RELLENO. Devuelve ÚNICAMENTE el párrafo.

Texto fuente:
\"\"\"
{texto_origen[:25000]}
\"\"\"
"""
    modelos = [modelo, "gemini-2.5-flash", "gemini-1.5-flash", "gemini-1.5-pro"]
    for mod in modelos:
        try:
            resp = cliente.models.generate_content(model=mod, contents=prompt)
            if resp.text:
                texto_limpio = re.sub(r'^#+.*?\n', '', resp.text.strip()).strip()
                lineas = [l.strip() for l in texto_limpio.splitlines() if l.strip()]
                return re.sub(r'\s+', ' ', " ".join(lineas)).strip()
        except Exception:
            continue
    raise RuntimeError("No se pudo generar la redacción con Gemini.")


def limpiar_nombre_concepto(nombre: str) -> str:
    n = re.sub(r'[*_#]', '', nombre)
    n = re.sub(r'^[0-9\.\-\)\s]+', '', n)
    return n.split(" - ")[0].split(":")[0].strip().title()


def extraer_conceptos_y_conexiones(texto: str):
    patron_items = re.split(r'(?:^|\n)(?:###\s*)?(?:[123]\.|\b[123]\))\s*', texto)
    items = [it.strip() for it in patron_items if it.strip()]

    conceptos = []
    puentes = []

    if len(items) >= 3:
        for i in range(3):
            bloque = items[i]
            lineas = [l.strip() for l in bloque.split("\n") if l.strip()]
            encabezado = lineas[0] if lineas else f"Idea {i+1}"
            nombre = limpiar_nombre_concepto(encabezado)

            citas_puente = re.findall(r'"([^"\n\r]{20,350})"', bloque)
            for c in citas_puente:
                puentes.append(c.strip())

            conceptos.append(nombre)
    else:
        oraciones = [o.strip() for o in re.split(r'(?<=[.!?])\s+', texto) if len(o.strip()) > 30]
        conceptos = ["Primer Eje", "Segundo Eje", "Tercer Eje"]
        puentes = oraciones[:3]

    return conceptos[:3], puentes


def redactar_modo_offline(texto_origen: str) -> str:
    conceptos, puentes = extraer_conceptos_y_conexiones(texto_origen)

    c1 = conceptos[0] if len(conceptos) > 0 else "el elemento central"
    c2 = conceptos[1] if len(conceptos) > 1 else "la dimensión operativa"
    c3 = conceptos[2] if len(conceptos) > 2 else "el impacto final"

    parrafo = (
        f"La articulación estructural entre **{c1}**, **{c2}** y **{c3}** configura un engranaje estratégico "
        f"donde la viabilidad de cada componente depende de su interacción directa con los otros dos. "
        f"Por un lado, la disponibilidad y adecuada gestión de **{c1}** constituye el insumo crítico indispensable que "
        f"sostiene a **{c2}**, evitando interrupciones operativas o desequilibrios de escala a lo largo del proceso. "
        f"A su vez, esta dinámica productiva encuentra su verdadero propósito al materializarse en **{c3}**, garantizando "
        f"la continuidad y estabilidad requerida para responder a las demandas del contexto contemporáneo. Lejos de operar "
        f"como etapas aisladas, la interdependencia entre estos tres factores genera un circuito continuo donde la estabilidad de "
        f"**{c1}** asegura el flujo de **{c2}**, y este último consolida la disponibilidad de **{c3}**, planteando la necesidad "
        f"de decisiones integrales y reflexivas sobre la sostenibilidad de todo el sistema."
    )
    return re.sub(r'\s+', ' ', parrafo).strip()


def procesar_redaccion(ruta_archivo: str, ruta_salida: str = None, forzar_offline: bool = False) -> str:
    texto_fuente = leer_documento(ruta_archivo)
    api_key_gemini = os.environ.get("GEMINI_API_KEY")

    if not forzar_offline and api_key_gemini:
        try:
            parrafo = redactar_con_gemini(texto_fuente, api_key_gemini)
        except Exception:
            parrafo = redactar_modo_offline(texto_fuente)
    else:
        parrafo = redactar_modo_offline(texto_fuente)

    parrafo = " ".join(parrafo.splitlines()).strip()
    if ruta_salida:
        Path(ruta_salida).resolve().write_text(parrafo, encoding="utf-8")

    return parrafo


def main():
    parser = argparse.ArgumentParser(
        description="redactor_conexiones — Genera un único párrafo académico y didáctico sobre conexiones."
    )
    parser.add_argument("documento", nargs="?", help="Ruta al archivo.")
    parser.add_argument("-o", "--output", help="Ruta de guardado.")
    parser.add_argument("--offline", action="store_true", help="Forzar offline.")
    parser.add_argument("--api-key", help="Clave Gemini.")

    args = parser.parse_args()
    if args.api_key:
        os.environ["GEMINI_API_KEY"] = args.api_key

    doc = args.documento
    if not doc:
        doc = input("Archivo de conexiones: ").strip()
    if not doc:
        sys.exit(1)

    doc = doc.strip("'\"")
    try:
        resultado = procesar_redaccion(doc, ruta_salida=args.output, forzar_offline=args.offline)
        if not args.output:
            print(resultado)
    except Exception as err:
        print(f"Error: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
