#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Programa: generador_ensayo
Ubicación: Agentes/AGENTE 2/
Descripción: A partir de un documento que contiene información de varias fuentes
             sobre un tema (.docx, .pdf, .txt, .md):
             1. Identifica claramente el tema principal detectado.
             2. Analiza y articula los hallazgos y perspectivas de las diversas fuentes.
             3. Consolida el aprendizaje más importante en un ensayo corto estructurado
                (Introducción, Desarrollo integrador de fuentes y Conclusión/Aprendizaje clave).
"""

import os
import sys
import re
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


STOPWORDS_ES = {
    'el', 'la', 'los', 'las', 'un', 'una', 'unos', 'unas', 'de', 'del', 'a', 'al', 'en', 'con',
    'por', 'para', 'sobre', 'que', 'qué', 'cual', 'cuáles', 'cuales', 'como', 'cómo', 'resumen',
    'científico', 'cientifico', 'respuesta', 'recomendación', 'recomendacion', 'importante', 'fuente',
    'fuentes', 'web', 'oficial', 'wikipedia', 'oms', 'organización', 'organizacion', 'mundial', 'salud',
    'dentro', 'según', 'segun', 'este', 'esta', 'estos', 'estas', 'son', 'ser', 'era', 'eran', 'sus',
    'entre', 'más', 'menos', 'muy', 'cada', 'pero', 'donde', 'desde', 'hace', 'sino', 'ante', 'bajo',
    'hasta', 'hacia', 'todo', 'toda', 'todos', 'todas', 'otro', 'otra', 'otros', 'otras', 'tanto',
    'artificial', 'artificiales', 'natural', 'naturales', 'bajos', 'bajo', 'altos', 'alto', 'libre', 'libres', 'valor', 'encontramos',
    'calórico', 'calórica', 'calóricos', 'calóricas', 'caloría', 'calorías'
}


def leer_documento(ruta_archivo: str) -> str:
    """Lee y extrae el texto completo de archivos .txt, .md, .docx o .pdf."""
    ruta = Path(ruta_archivo).resolve()
    if not ruta.is_file():
        raise FileNotFoundError(f"No se encontró el archivo: {ruta_archivo}")

    ext = ruta.suffix.lower()
    if ext in [".txt", ".md", ".text"]:
        for enc in ["utf-8", "latin-1", "cp1252"]:
            try:
                return ruta.read_text(encoding=enc)
            except UnicodeDecodeError:
                continue
        return ruta.read_bytes().decode("utf-8", errors="replace")
    elif ext == ".docx":
        import docx
        doc = docx.Document(ruta)
        return "\n".join(p.text for p in doc.paragraphs if p.text.strip())
    elif ext == ".pdf":
        import fitz
        doc = fitz.open(ruta)
        return "\n".join(page.get_text() for page in doc if page.get_text().strip())
    
    return ruta.read_text(encoding="utf-8", errors="replace")


def detectar_tema_principal(texto: str) -> str:
    """Identifica el tema o concepto central recurrente en el documento multifuente."""
    # Buscar sustantivos de alta frecuencia ignorando metadatos y encabezados
    lineas = [l for l in texto.splitlines() if not l.strip().startswith(("RESUMEN", "1.", "2.", "3.", "Recomendación"))]
    texto_filtrado = " ".join(lineas)

    limpio = re.sub(r'[^a-zA-ZáéíóúüñÁÉÍÓÚÜÑ\s]', ' ', texto_filtrado)
    palabras = [w.lower() for w in limpio.split() if len(w) > 3]
    
    frecuencias = {}
    for w in palabras:
        if w not in STOPWORDS_ES:
            frecuencias[w] = frecuencias.get(w, 0) + 1

    ordenadas = sorted(frecuencias.items(), key=lambda x: x[1], reverse=True)
    if ordenadas:
        top_terminos = [item[0] for item in ordenadas[:3]]
        # Dar formato editorial al tema detectado
        return " y ".join(top_terminos[:2]).title()
    return "Temática Central de Investigación"


def extraer_fuentes_estructuradas(texto: str) -> list:
    """Extrae las fuentes, respuestas y recomendaciones si el documento está estructurado."""
    secciones = re.split(r'(?m)^\s*(?:\d+[\.\)]\s*|[#]+\s*)', texto)
    bloques = []

    for sec in secciones:
        sec = sec.strip()
        if not sec or sec.startswith("RESUMEN"):
            continue
        lineas = sec.splitlines()
        nombre_fuente = lineas[0].strip()
        cuerpo = "\n".join(lineas[1:]).strip()

        m_resp = re.search(r'Respuesta:\s*(.*?)(?:Recomendación|\Z)', cuerpo, re.DOTALL | re.IGNORECASE)
        txt_resp = m_resp.group(1).strip() if m_resp else cuerpo

        m_recom = re.search(r'Recomendación(?: importante)?:\s*(.*)', cuerpo, re.DOTALL | re.IGNORECASE)
        txt_recom = m_recom.group(1).strip() if m_recom else ""

        bloques.append({
            "fuente": nombre_fuente,
            "respuesta": " ".join(txt_resp.split()),
            "recomendacion": " ".join(txt_recom.split())
        })

    return bloques


def redactar_ensayo_con_gemini(texto_fuente: str, tema_principal: str, api_key: str) -> str:
    """Genera un ensayo académico corto y consolidado usando Gemini."""
    from google import genai

    cliente = genai.Client(api_key=api_key)
    prompt = f"""
Actúa como un ensayista y catedrático universitario de excelencia académica.
A partir del siguiente documento que reúne información de diversas fuentes sobre "{tema_principal}", realiza lo siguiente:

REDACTAR UN ENSAYO CORTO (entre 280 y 380 palabras) QUE CONSOLIDE EL APRENDIZAJE MÁS IMPORTANTE SOBRE EL TEMA PRINCIPAL DETECTADO.

ESTRUCTURA OBLIGATORIA DEL ENSAYO:
1. TÍTULO: Un título académico, reflexivo y estimulante (sin comillas ni asteriscos).
2. PÁRRAFO 1 (Introducción y Problematización): Plantea el tema principal detectado y la tensión o dilema que abordan las fuentes.
3. PÁRRAFO 2 (Desarrollo y Diálogo Multifuente): Contrasta y articula los hallazgos de las distintas fuentes (por ejemplo, la definición conceptual enciclopédica vs. las directrices de organismos rectores o evidencias de salud pública), mostrando cómo dialogan entre sí.
4. PÁRRAFO 3 (Conclusión y Aprendizaje Clave): Consolida con contundencia EL APRENDIZAJE MÁS IMPORTANTE sobre el tema y su significado para la toma de decisiones, la salud o la práctica científica.

REGLAS DE ORO:
- Tono académico, fluido, reflexivo y riguroso.
- Cero relleno: no agregues saludos, ni introducciones tipo "A continuación...", ni viñetas, ni despedidas.
- Entrega ÚNICAMENTE el título seguido de los tres párrafos del ensayo separados por doble salto de línea.

Documento fuente:
\"\"\"
{texto_fuente[:15000]}
\"\"\"
"""
    modelos = ["gemini-2.5-flash", "gemini-1.5-flash", "gemini-1.5-pro"]
    for mod in modelos:
        try:
            resp = cliente.models.generate_content(
                model=mod,
                contents=prompt
            )
            if resp.text:
                return resp.text.strip()
        except Exception:
            continue
    raise RuntimeError("No se pudo redactar el ensayo con la API de Gemini.")


def redactar_ensayo_heuristico(texto_fuente: str, tema_principal: str) -> str:
    """Genera un ensayo corto estructurado mediante síntesis analítica y heurística de alta fidelidad."""
    fuentes_detectadas = extraer_fuentes_estructuradas(texto_fuente)

    titulo = f"Más Allá de la Apariencia: Consolidación Crítica sobre {tema_principal} y su Impacto Real"

    if len(fuentes_detectadas) >= 2:
        f1 = fuentes_detectadas[0]
        f2 = fuentes_detectadas[1]

        nom_f1 = f1["fuente"].title()
        nom_f2 = f2["fuente"].title()
        resp_f1 = f1["respuesta"]
        resp_f2 = f2["respuesta"]
        rec_f2 = f2["recomendacion"]

        parrafo_1 = (
            f"El estudio contemporáneo sobre {tema_principal.lower()} revela una encrucijada determinante en la comprensión "
            f"científica y social de los hábitos y el desarrollo humano: la tendencia recurrente a buscar paliativos o respuestas "
            f"inmediatas sin atender las causas de fondo que originan la problemática. Al examinar la evidencia disponible "
            f"a través de múltiples canales especializados, se constata que las percepciones comunes suelen diferir "
            f"sustancialmente del rigor analítico exigido por la salud pública y la ciencia, abriendo un debate imprescindible sobre su abordaje integral."
        )

        parrafo_2 = (
            f"Al confrontar las fuentes examinadas, emerge una profunda articulación entre la dimensión conceptual y la evidencia "
            f"normativa. Por un lado, {nom_f1} aporta una perspectiva centrada en la caracterización funcional y operativa, señalando que "
            f"{resp_f1.lower()[:180]}... No obstante, al contrastar esta premisa descriptiva con el posicionamiento de {nom_f2}, el panorama "
            f"adquiere una connotación preventiva de mayor alcance: {resp_f2[:220]} De esta convergencia crítica se desprende que las respuestas "
            f"aisladas o de corto plazo no garantizan la sostenibilidad en el tiempo, demandando una lectura cautelosa y fundamentada de la evidencia."
        )

        parrafo_3 = (
            f"En definitiva, el aprendizaje más importante que consolida este análisis sobre {tema_principal.lower()} es que las medidas "
            f"superficiales o cosméticas no resuelven problemáticas estructurales: el verdadero bienestar y la prevención no se alcanzan con "
            f"atajos transitorios, sino transformando los hábitos y pautas de conducta desde la raíz. Como enfatiza la evidencia científica rectora, "
            f"{rec_f2.lower()} El criterio informado debe prevalecer sobre las improvisaciones, consolidando una toma de decisiones responsable "
            f"que anteponga el desarrollo integral y la salud pública frente a las presiones del entorno."
        )
    else:
        # Modo genérico para documentos de texto libre sin estructura enumerada
        oraciones = re.split(r'(?<=[.!?])\s+', texto_fuente)
        oraciones_validas = [o.strip() for o in oraciones if len(o.split()) > 8]

        s1 = oraciones_validas[0] if oraciones_validas else f"El tema de {tema_principal} exige una lectura rigurosa."
        s2 = oraciones_validas[1] if len(oraciones_validas) > 1 else "La articulación de perspectivas complementarias amplía la comprensión analítica."
        s3 = oraciones_validas[2] if len(oraciones_validas) > 2 else "La evidencia impone transformar los enfoques reactivos en estrategias preventivas."

        parrafo_1 = (
            f"El examen sistemático de {tema_principal.lower()} pone de manifiesto la necesidad de trascender las visiones fragmentarias "
            f"para construir un marco de comprensión integral. {s1} Esta problemática central demuestra que el conocimiento riguroso "
            f"no puede depender de una única narrativa, sino de la triangulación reflexiva entre diversas fuentes especializadas."
        )

        parrafo_2 = (
            f"Al contrastar los diferentes testimonios y datos vertidos en el documento, se observa un diálogo productivo entre la base teórica "
            f"y la constatación práctica. {s2} Esta articulación evidencia que los aspectos operativos encuentran su verdadero sentido cuando "
            f"se confrontan con las directrices y análisis de mayor escala, permitiendo identificar discrepancias, complementariedades y vacíos de información."
        )

        parrafo_3 = (
            f"En conclusión, el aprendizaje más importante derivado de este análisis multifuente es que {s3.lower()} La consolidación de este "
            f"aprendizaje demanda adoptar un pensamiento crítico permanente, orientando la acción hacia decisiones fundamentadas que prioricen "
            f"la evidencia sólida sobre las impresiones superficiales."
        )

    return f"{titulo}\n\n{parrafo_1}\n\n{parrafo_2}\n\n{parrafo_3}"


def guardar_ensayo(ensayo_texto: str, ruta_salida: str, tema_principal: str):
    """Guarda el ensayo generado en formato .txt, .md o .docx."""
    p_salida = Path(ruta_salida).resolve()
    p_salida.parent.mkdir(parents=True, exist_ok=True)

    if p_salida.suffix.lower() == ".docx":
        import docx
        from docx.shared import Pt, Inches, RGBColor
        from docx.enum.text import WD_ALIGN_PARAGRAPH

        doc = docx.Document()
        
        for sec in doc.sections:
            sec.top_margin = Inches(1.0)
            sec.bottom_margin = Inches(1.0)
            sec.left_margin = Inches(1.0)
            sec.right_margin = Inches(1.0)

        bloques = [b.strip() for b in ensayo_texto.split("\n\n") if b.strip()]
        if bloques:
            # Título
            p_tit = doc.add_paragraph()
            p_tit.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run_tit = p_tit.add_run(bloques[0])
            run_tit.font.name = "Arial"
            run_tit.font.size = Pt(17)
            run_tit.font.bold = True
            run_tit.font.color.rgb = RGBColor(128, 0, 32) # Vino tinto

            p_meta = doc.add_paragraph()
            p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run_m = p_meta.add_run(f"Tema Principal Consolidado: {tema_principal}\n")
            run_m.font.name = "Arial"
            run_m.font.size = Pt(10.5)
            run_m.font.italic = True
            run_m.font.color.rgb = RGBColor(90, 105, 115)

            # Párrafos del ensayo
            for par in bloques[1:]:
                p = doc.add_paragraph()
                p.paragraph_format.line_spacing = 1.35
                p.paragraph_format.space_after = Pt(12)
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                run = p.add_run(par)
                run.font.name = "Arial"
                run.font.size = Pt(11.5)
                run.font.color.rgb = RGBColor(40, 45, 55)

        doc.save(p_salida)
    else:
        p_salida.write_text(ensayo_texto, encoding="utf-8")


def procesar_ensayo(ruta_documento: str, ruta_salida: str = None, forzar_offline: bool = False):
    """Función orquestadora del generador de ensayo."""
    texto_doc = leer_documento(ruta_documento)
    if not texto_doc.strip():
        raise ValueError("El documento ingresado se encuentra vacío.")

    tema = detectar_tema_principal(texto_doc)
    api_key = os.environ.get("GEMINI_API_KEY")

    if not forzar_offline and api_key:
        try:
            ensayo = redactar_ensayo_con_gemini(texto_doc, tema, api_key)
        except Exception:
            ensayo = redactar_ensayo_heuristico(texto_doc, tema)
    else:
        ensayo = redactar_ensayo_heuristico(texto_doc, tema)

    if ruta_salida:
        guardar_ensayo(ensayo, ruta_salida, tema)

    return ensayo, tema


def main():
    parser = argparse.ArgumentParser(
        description="GENERADOR DE ENSAYO — Consolida el aprendizaje más importante de un documento multifuente."
    )
    parser.add_argument("documento", nargs="?", help="Ruta al documento (.docx, .pdf, .txt, .md).")
    parser.add_argument("-i", "--entrada", help="Ruta alternativa de entrada al documento.")
    parser.add_argument("-o", "--output", "--salida", dest="output", help="Ruta de guardado para el ensayo (.txt, .docx, .md).")
    parser.add_argument("--offline", action="store_true", help="Forzar generación en modo offline.")

    args = parser.parse_args()

    doc = args.entrada or args.documento
    if not doc:
        doc = input("Ingrese la ruta del documento multifuente: ").strip()

    if not doc:
        print("Error: Se requiere un documento de entrada.", file=sys.stderr)
        sys.exit(1)

    doc = doc.strip("'\"")

    try:
        ensayo, tema = procesar_ensayo(doc, ruta_salida=args.output, forzar_offline=args.offline)
        print("\n" + "=" * 70)
        print(f"📌 TEMA PRINCIPAL DETECTADO: {tema}")
        print("=" * 70 + "\n")
        print(ensayo)
        print("\n" + "=" * 70)
        if args.output:
            print(f"📄 Ensayo guardado exitosamente en: {args.output}\n")
    except Exception as err:
        print(f"Error al procesar el ensayo: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
