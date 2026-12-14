#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Programa: creador_titulos
Descripción: A partir de un texto (artículo, ensayo, párrafo o documento), genera
             ÚNICAMENTE UN SOLO TÍTULO INTELIGENTE, de alto impacto y digno de portada
             de periódico prestigioso (tipo The New York Times, El País, Financial Times).
             SIN PREGUNTAS (cero interrogaciones ni fórmulas de pregunta), formulado
             como una afirmación o tensión conceptual que detone debate y reflexión inmediata.
"""

import os
import sys
import re
import argparse
from pathlib import Path
from collections import Counter

# Cargar variables de entorno locales si existen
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
    "además", "ademas", "mismo", "misma", "asimismo", "aquello", "aquella", "quien", "cual",
    "unos", "unas", "ellos", "ellas", "haber", "había", "habia", "tenía", "tenia", "sino"
}


def leer_entrada(origen: str) -> str:
    """Lee el texto desde un archivo, string directo o entrada estándar (stdin)."""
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
                    try:
                        import fitz
                        doc = fitz.open(ruta)
                        return "\n".join(page.get_text() for page in doc).strip()
                    except ImportError:
                        import pypdf
                        lector = pypdf.PdfReader(ruta)
                        return "\n".join(p.extract_text() or "" for p in lector.pages).strip()
        except (OSError, ValueError):
            pass

    return origen.strip()


def limpiar_titulo(titulo: str) -> str:
    """Elimina etiquetas, signos de interrogación y comillas para garantizar un titular limpio."""
    t = titulo.strip()
    t = re.sub(r'^#+\s*', '', t)
    t = re.sub(r'^(?:\[.*?\]|[0-9]+\.\s*(?:\[.*?\])?)\s*[:\-]?\s*', '', t)
    t = re.sub(r'^["“«\']|["”»\']$', '', t)
    t = t.rstrip('.')
    
    # REGLA ESTRICTA: Eliminar signos de pregunta si aparecieron
    t = t.replace('¿', '').replace('?', '')
    
    # Eliminar inicios interrogativos accidentales (e.g. "Qué hacer con...", "Cómo abordar...")
    t = re.sub(r'^(?:qué|que|cómo|como|por qué|por que|cuál|cual|cuándo|cuando)\s+', '', t, flags=re.IGNORECASE)
    
    # Normalizar contracciones del español
    t = re.sub(r'\bde el\b', 'del', t, flags=re.IGNORECASE)
    t = re.sub(r'\ba el\b', 'al', t, flags=re.IGNORECASE)
    t = re.sub(r'\s+', ' ', t).strip()
    
    # Asegurar mayúscula inicial
    if t:
        t = t[0].upper() + t[1:]
    return t


def generar_con_gemini(texto: str, api_key: str, modelo: str = "gemini-2.5-flash") -> str:
    """Genera un titular de portada reflexivo y debatible sin signos de pregunta usando Gemini."""
    from google import genai
    cliente = genai.Client(api_key=api_key)

    prompt = f"""
Actúa como el editor jefe de portada de un periódico de referencia internacional (estilo The New York Times, Financial Times o El País).
Lee el siguiente artículo o texto y concibe:

EXACTAMENTE UN SOLO TITULAR INTELIGENTE DE ALTO IMPACTO PERIODÍSTICO QUE GENERE DEBATE, DISCUSIÓN Y PROFUNDA REFLEXIÓN.

REGLAS DE ORO OBLIGATORIAS:
1. PROHIBICIÓN TOTAL DE PREGUNTAS: Está TERMINANTEMENTE PROHIBIDO formular preguntas dentro del título. No uses signos de interrogación (¿ ?) ni fórmulas interrogativas ("Qué...", "Cómo...", "Por qué...", "Quién...").
2. ESTRUCTURA AFIRMATIVA Y PARADÓJICA: Los grandes periódicos no preguntan en portada; AFIRMAN o plantean una tensión crítica, un costo oculto, una encrucijada estratégica o una tesis contundente que obligue al debate intelectual (ejemplo: "La encrucijada del gas natural: la fragilidad de la cadena alimentaria ante la crisis energética").
3. TONO DE PRESTIGIO: Fuerte densidad analítica, vocabulario riguroso y ritmo verbal impecable.
4. EXTENSIÓN: Entre 8 y 15 palabras.
5. FORMATO DE SALIDA ESTRICTO: Devuelve ÚNICAMENTE la línea con el título. Sin comillas, sin etiquetas, sin subtítulos, sin texto meta y sin punto final.

Texto del artículo:
\"\"\"
{texto[:25000]}
\"\"\"
"""
    modelos = [modelo, "gemini-2.5-flash", "gemini-1.5-flash", "gemini-1.5-pro"]
    for mod in modelos:
        try:
            resp = cliente.models.generate_content(model=mod, contents=prompt)
            if resp.text:
                salida = resp.text.strip()
                lineas = [l for l in salida.splitlines() if l.strip()]
                return limpiar_titulo(lineas[0])
        except Exception:
            continue
    raise RuntimeError("No fue posible generar el titular con Gemini.")


def articular_frase_nominal(termino: str) -> str:
    """Agrega artículo determinado según género y número si el término no lo posee."""
    t = termino.strip().lower()
    if any(t.startswith(art + " ") for art in ["el", "la", "los", "las", "un", "una"]):
        return t
    primera = t.split()[0]
    if primera.endswith(('a', 'ión', 'ad', 'ud', 'ez')):
        return f"la {t}"
    elif primera.endswith(('o', 'or', 'aje', 'án')):
        return f"el {t}"
    return f"el {t}"


def generar_modo_offline(texto: str) -> str:
    """
    Motor determinista offline:
    Formula un titular afirmativo de portada que plantea una encrucijada
    o contradicción estratégica para debate, SIN preguntas.
    """
    resaltados = re.findall(r'\*\*([^\*]+)\*\*', texto)
    conceptos = [r.strip() for r in resaltados if len(r.strip()) > 2]

    if len(conceptos) < 2:
        palabras = re.findall(r'\b[a-záéíóúñ]{4,}\b', texto.lower())
        filtradas = [p for p in palabras if p not in STOPWORDS_ES]
        conteo = Counter(filtradas).most_common(8)
        conceptos.extend([p.title() for p, _ in conteo if p.title() not in conceptos])

    c1 = articular_frase_nominal(conceptos[0]) if len(conceptos) > 0 else "el insumo estratégico"
    c2 = articular_frase_nominal(conceptos[1]) if len(conceptos) > 1 else "la sostenibilidad global"

    # Plantilla afirmativa de portada periodística para debate (Cero preguntas)
    titular_debate = f"La encrucijada de {c1}: la tensión crítica frente a {c2} en el siglo XXI"
    return limpiar_titulo(titular_debate)


def procesar_titular(texto_origen: str, forzar_offline: bool = False, ruta_salida: str = None) -> str:
    """Coordina la generación del único título reflexivo y afirmativo."""
    api_key = os.environ.get("GEMINI_API_KEY")

    if not forzar_offline and api_key:
        try:
            resultado = generar_con_gemini(texto_origen, api_key)
        except Exception:
            resultado = generar_modo_offline(texto_origen)
    else:
        resultado = generar_modo_offline(texto_origen)

    if ruta_salida:
        Path(ruta_salida).resolve().write_text(resultado, encoding="utf-8")

    return resultado


def main():
    parser = argparse.ArgumentParser(
        description="creador_titulos — Genera un titular periodístico de portada que detone debate y reflexión (sin preguntas)."
    )
    parser.add_argument("origen", nargs="?", help="Archivo o texto fuente.")
    parser.add_argument("-o", "--output", help="Ruta donde guardar el titular.")
    parser.add_argument("--offline", action="store_true", help="Forzar offline.")
    parser.add_argument("--api-key", help="Clave Gemini.")

    args = parser.parse_args()
    if args.api_key:
        os.environ["GEMINI_API_KEY"] = args.api_key

    texto = leer_entrada(args.origen)
    if not texto:
        sys.exit(1)

    try:
        titular = procesar_titular(texto, forzar_offline=args.offline, ruta_salida=args.output)
        # Salida limpia: Únicamente el titular afirmativo
        print(titular)
    except Exception as err:
        print(f"Error: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
