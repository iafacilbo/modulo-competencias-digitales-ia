#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Programa Maestro: orquestador
Ubicación: Agentes/AGENTE 2/
Descripción: Orquestador integral que ejecuta en cascada el pipeline completo de AGENTE 2
             para CUALQUIER TEMA o consigna de investigación:

             1. Identificación Temática (herramienta_tema.py)
             2. Investigación Multifuente Científica (herramienta_wikipedia.py + herramienta_oms.py)
                -> Genera: 1_investigacion_multifuente.txt / .docx
             3. Generación de Ensayo Académico Corto (generador_ensayo.py)
                -> Genera: 2_ensayo_academico.txt / .docx
             4. Creación de Fábula Humorística Estilo Esopo con Moraleja para Niños (generador_fabula.py)
                -> Genera: 3_fabula_infantil.txt / .docx
             5. Compilación del Reporte Integral Unificado (REPORTE_COMPLETO.md)
"""

import os
import sys
import re
import argparse
from pathlib import Path

# Configurar ruta base del AGENTE 2
DIRECTORIO_AGENTE = Path(__file__).resolve().parent
sys.path.insert(0, str(DIRECTORIO_AGENTE))

# Cargar variables de entorno locales si existen (.env)
try:
    from dotenv import load_dotenv
    env_local = DIRECTORIO_AGENTE / ".env"
    if env_local.exists():
        load_dotenv(env_local)
    else:
        load_dotenv()
except ImportError:
    pass

# Importar los módulos del ciclo
from herramienta_tema import identificar_tema
from agente_investigador import ejecutar_investigacion
from generador_ensayo import procesar_ensayo
from generador_fabula import procesar_fabula


def limpiar_slug(texto: str) -> str:
    """Genera un identificador limpio para nombres de carpetas."""
    limpio = re.sub(r'[^a-zA-Z0-9áéíóúüñÁÉÍÓÚÜÑ\s_-]', '', texto)
    palabras = limpio.strip().split()
    slug = "_".join(palabras[:5]).lower()
    return slug if slug else "tema_investigacion"


def imprimir_banner():
    print("\n" + "=" * 75)
    print("      🌟 AGENTE 2 — ORQUESTADOR DE INVESTIGACIÓN, ENSAYO Y FÁBULA 🌟")
    print("      (Wikipedia + OMS ➔ Ensayo Académico ➔ Fábula Esopo para Niños)")
    print("=" * 75)


def ejecutar_orquestador(
    consigna_o_tema: str,
    carpeta_destino: str = None,
    forzar_offline: bool = False
):
    """
    Ejecuta el ciclo agéntico completo a partir de cualquier tema o consigna.
    """
    imprimir_banner()

    print(f"\n📥 TEMA / CONSIGNA INGRESADA:\n   «{consigna_o_tema}»\n")

    # -------------------------------------------------------------
    # PASO 1: Identificación Temática
    # -------------------------------------------------------------
    print("🔍 [1/4] Identificando el tema central y la pregunta científica...")
    info_tema = identificar_tema(consigna_o_tema)
    tema = info_tema.get("tema", consigna_o_tema)
    pregunta = info_tema.get("pregunta", consigna_o_tema)
    print(f"    ✔ Tema detectado: {tema}")
    print(f"    ✔ Pregunta de indagación: {pregunta}")

    # Configurar carpeta de salida
    slug = limpiar_slug(tema)
    if carpeta_destino:
        dir_salida = Path(carpeta_destino).resolve()
    else:
        dir_salida = DIRECTORIO_AGENTE / f"salida_{slug}"
    dir_salida.mkdir(parents=True, exist_ok=True)
    print(f"    📁 Carpeta de resultados: {dir_salida}")

    # -------------------------------------------------------------
    # PASO 2: Investigación Multifuente (Wikipedia + OMS)
    # -------------------------------------------------------------
    print("\n🌐 [2/4] Consultando fuentes oficiales y enciclopédicas (Wikipedia + OMS)...")
    ruta_inv_txt = dir_salida / "1_investigacion_multifuente.txt"
    ruta_inv_docx = dir_salida / "1_investigacion_multifuente.docx"

    texto_investigacion = ejecutar_investigacion(
        consigna=consigna_o_tema,
        guardar_en=str(ruta_inv_txt)
    )
    print(f"    ✔ Resumen científico generado y guardado en: {ruta_inv_txt.name}")

    # Guardar versión Word de la investigación si python-docx está disponible
    try:
        import docx
        from docx.shared import Pt, Inches, RGBColor
        doc_inv = docx.Document()
        p_t = doc_inv.add_paragraph()
        r_t = p_t.add_run(f"INVESTIGACIÓN CIENTÍFICA: {tema.upper()}")
        r_t.font.name = "Arial"
        r_t.font.size = Pt(16)
        r_t.font.bold = True
        r_t.font.color.rgb = RGBColor(128, 0, 32)

        for linea in texto_investigacion.splitlines():
            if linea.strip():
                p = doc_inv.add_paragraph()
                r = p.add_run(linea)
                if linea.startswith(("1.", "2.", "RESUMEN")):
                    r.font.bold = True
                    r.font.size = Pt(12)
                else:
                    r.font.size = Pt(11)
        doc_inv.save(ruta_inv_docx)
        print(f"    ✔ Versión Word guardada en: {ruta_inv_docx.name}")
    except Exception:
        pass

    # -------------------------------------------------------------
    # PASO 3: Ensayo Académico Consolidado
    # -------------------------------------------------------------
    print("\n📝 [3/4] Generando ensayo académico corto (consolidando el aprendizaje clave)...")
    ruta_ensayo_txt = dir_salida / "2_ensayo_academico.txt"
    ruta_ensayo_docx = dir_salida / "2_ensayo_academico.docx"

    ensayo_texto, tema_ensayo = procesar_ensayo(
        ruta_documento=str(ruta_inv_txt),
        ruta_salida=str(ruta_ensayo_txt),
        forzar_offline=forzar_offline
    )
    # Generar docx del ensayo
    try:
        from generador_ensayo import guardar_ensayo
        guardar_ensayo(ensayo_texto, str(ruta_ensayo_docx), tema_ensayo)
        print(f"    ✔ Ensayo guardado en: {ruta_ensayo_txt.name} y {ruta_ensayo_docx.name}")
    except Exception:
        pass

    # -------------------------------------------------------------
    # PASO 4: Fábula Infantil Estilo Esopo con Moraleja
    # -------------------------------------------------------------
    print("\n🦊 [4/4] Creando fábula corta, divertida estilo Esopo con moraleja para niños...")
    ruta_fabula_txt = dir_salida / "3_fabula_infantil.txt"
    ruta_fabula_docx = dir_salida / "3_fabula_infantil.docx"

    fabula_texto, recomendacion_clave = procesar_fabula(
        ruta_ensayo=str(ruta_ensayo_txt),
        ruta_salida=str(ruta_fabula_txt),
        forzar_offline=forzar_offline
    )
    # Generar docx de la fábula
    try:
        from generador_fabula import guardar_fabula
        guardar_fabula(fabula_texto, str(ruta_fabula_docx), recomendacion_clave)
        print(f"    ✔ Fábula guardada en: {ruta_fabula_txt.name} y {ruta_fabula_docx.name}")
    except Exception:
        pass

    # -------------------------------------------------------------
    # PASO 5: Compilar Reporte Integral Unificado (Markdown)
    # -------------------------------------------------------------
    ruta_reporte_md = dir_salida / "REPORTE_COMPLETO.md"
    contenido_md = (
        f"# REPORTE INTEGRAL: {tema.upper()}\n\n"
        f"**Pregunta de indagación:** {pregunta}\n\n"
        f"---\n\n"
        f"## 1. Investigación Científica Multifuente\n\n"
        f"```text\n{texto_investigacion}\n```\n\n"
        f"---\n\n"
        f"## 2. Ensayo Académico de Consolidación\n\n"
        f"{ensayo_texto}\n\n"
        f"---\n\n"
        f"## 3. Fábula Infantil Educativa (Estilo Esopo)\n\n"
        f"> **Recomendación que inspira la historia:**\n"
        f"> *«{recomendacion_clave}»*\n\n"
        f"{fabula_texto}\n\n"
        f"---\n"
        f"*Generado automáticamente por el Agente 2 — Ciclo Completo.*"
    )
    ruta_reporte_md.write_text(contenido_md, encoding="utf-8")
    print(f"    ✔ Reporte integral compilado en: {ruta_reporte_md.name}")

    # Resumen Final en Pantalla
    print("\n" + "=" * 75)
    print("🎉 ¡PROCESO COMPLETADO EXITOSAMENTE PARA EL TEMA!")
    print(f"📁 Directorio de entregables: {dir_salida}")
    print("=" * 75)
    print(f"  📄 1. {ruta_inv_txt.name} (.txt y .docx)  -> Resumen de Wikipedia y OMS")
    print(f"  📄 2. {ruta_ensayo_txt.name} (.txt y .docx)     -> Ensayo académico de 3 párrafos")
    print(f"  📄 3. {ruta_fabula_txt.name} (.txt y .docx)     -> Fábula para niños con moraleja")
    print(f"  📑 4. {ruta_reporte_md.name}                 -> Compilación integral en Markdown")
    print("=" * 75 + "\n")

    return {
        "directorio_salida": str(dir_salida),
        "tema": tema,
        "investigacion": texto_investigacion,
        "ensayo": ensayo_texto,
        "fabula": fabula_texto,
        "recomendacion": recomendacion_clave
    }


def main():
    parser = argparse.ArgumentParser(
        description="AGENTE 2 — Orquestador maestro de investigación multifuente, ensayo académico y fábula con moraleja."
    )
    parser.add_argument(
        "tema",
        nargs="?",
        help="Tema o consigna a investigar (ejemplo: 'El consumo excesivo de azúcar')."
    )
    parser.add_argument(
        "-f", "--file",
        help="Archivo (.txt, .md, .docx, .pdf) con la consigna o tema."
    )
    parser.add_argument(
        "-o", "--output-dir",
        help="Carpeta donde guardar todos los resultados generados."
    )
    parser.add_argument(
        "--offline",
        action="store_true",
        help="Forzar ejecución en modo offline (sin APIs externas)."
    )

    args = parser.parse_args()

    consigna = None
    if args.file and Path(args.file).is_file():
        consigna = Path(args.file).read_text(encoding="utf-8").strip()
    elif args.tema:
        consigna = args.tema.strip()

    if not consigna:
        print("\n=== AGENTE 2: INVESTIGACIÓN, ENSAYO Y FÁBULA ===")
        consigna = input("Ingrese el tema o consigna de investigación: ").strip()

    if not consigna:
        print("Error: No se proporcionó ningún tema.", file=sys.stderr)
        sys.exit(1)

    consigna = consigna.strip("'\"")

    try:
        ejecutar_orquestador(
            consigna_o_tema=consigna,
            carpeta_destino=args.output_dir,
            forzar_offline=args.offline
        )
    except Exception as err:
        print(f"\n❌ Error durante la orquestación: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
