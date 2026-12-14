#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Programa Maestro: orquestador
Descripción: Sincroniza y ejecuta en cascada los 5 programas del ciclo editorial
             y pedagógico a partir de un único documento de entrada (.pdf, .docx, .txt, .md):
             1. lector_ensayo      -> Extrae los 3 conceptos clave y conexiones.
             2. redactor_conexiones -> Redacta el párrafo académico y didáctico.
             3. Extractor_Notas    -> Genera el copete reflexivo de debate (<= 40 palabras).
             4. creador_titulos    -> Formula el titular reflexivo de portada.
             5. CREADOR_SLIDE      -> Construye la diapositiva PPTX y su vista previa PNG.
"""

import os
import sys
import re
import argparse
import subprocess
from pathlib import Path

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


def imprimir_encabezado():
    print("\n" + "=" * 70)
    print("      🚀 ORQUESTADOR MAESTRO — PROCESAMIENTO EDITORIAL COMPLETO")
    print("=" * 70)


def ejecutar_paso(comando, descripcion):
    """Ejecuta un script del pipeline mostrando progreso y capturando salida."""
    print(f"\n▶ {descripcion}...")
    resultado = subprocess.run(
        comando,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    if resultado.returncode != 0:
        print(f"❌ Error en el paso: {descripcion}")
        print(resultado.stderr, file=sys.stderr)
        raise RuntimeError(f"Fallo en: {' '.join(comando)}")
    return resultado.stdout.strip()


def extraer_pregunta_reflexion(copete: str) -> str:
    """Extrae la pregunta del copete si existe, o genera una pregunta de reflexión."""
    m = re.search(r'¿([^?]+)\?', copete)
    if m:
        p = m.group(1).strip(); return f"¿{p[0].upper() + p[1:] if p else p}?"
    return "¿Cómo podemos resguardar el criterio y el juicio crítico humano ante el avance de los sistemas automatizados?"


def orquestar_proceso(
    ruta_documento: str,
    carpeta_salida: str = None,
    forzar_offline: bool = False
):
    """Ejecuta el pipeline completo de los 5 programas."""
    imprimir_encabezado()

    doc_path = Path(ruta_documento).resolve()
    if not doc_path.is_file():
        print(f"❌ Error: No se encontró el archivo: {ruta_documento}")
        sys.exit(1)

    directorio_base = Path(__file__).resolve().parent

    # Crear carpeta de resultados para este documento
    nombre_base = doc_path.stem
    if carpeta_salida:
        dir_out = Path(carpeta_salida).resolve()
    else:
        dir_out = directorio_base / f"salida_{nombre_base}"
    dir_out.mkdir(parents=True, exist_ok=True)

    print(f"📄 Documento de entrada: {doc_path.name}")
    print(f"📁 Carpeta de resultados: {dir_out}")

    python_bin = sys.executable

    # Rutas a los programas individuales
    script_lector = directorio_base / "lector_ensayo.py"
    script_redactor = directorio_base / "redactor_conexiones.py"
    script_extractor = directorio_base / "Extractor_Notas.py"
    script_titulos = directorio_base / "creador_titulos.py"
    script_slide = directorio_base / "creador_slide.py"

    # Archivos intermedios y finales
    f_conexiones = dir_out / "1_conexiones.txt"
    f_parrafo = dir_out / "2_parrafo_didactico.txt"
    f_copete = dir_out / "3_copete_debate.txt"
    f_titulo = dir_out / "4_titulo_reflexivo.txt"
    f_slide_pptx = dir_out / "5_diapositiva_reflexion.pptx"

    modo_arg = ["--offline"] if forzar_offline else []

    # PASO 1: Lector de ensayo
    cmd_1 = [python_bin, str(script_lector), str(doc_path), "-o", str(f_conexiones)] + modo_arg
    ejecutar_paso(cmd_1, "PASO 1/5: Detectando los 3 conceptos clave y sus conexiones mutuas")

    # PASO 2: Redactor de conexiones
    cmd_2 = [python_bin, str(script_redactor), str(f_conexiones), "-o", str(f_parrafo)] + modo_arg
    ejecutar_paso(cmd_2, "PASO 2/5: Redactando párrafo consolidado y didáctico centrado en conexiones")

    # PASO 3: Extractor de notas (copete reflexivo <= 40 palabras)
    cmd_3 = [python_bin, str(script_extractor), str(f_parrafo), "-o", str(f_copete), "--verificar"] + modo_arg
    salida_copete = ejecutar_paso(cmd_3, "PASO 3/5: Extrayendo copete periodístico-científico de debate (máx 40 palabras)")

    # PASO 4: Creador de títulos
    cmd_4 = [python_bin, str(script_titulos), str(f_parrafo), "-o", str(f_titulo)] + modo_arg
    salida_titulo = ejecutar_paso(cmd_4, "PASO 4/5: Formulando título reflexivo de impacto editorial")

    # PASO 5: Creador de diapositiva
    # Leer valores consolidados
    titulo_texto = f_titulo.read_text(encoding="utf-8").strip()
    frase_texto = f_copete.read_text(encoding="utf-8").strip()
    pregunta_texto = extraer_pregunta_reflexion(frase_texto)

    cmd_5 = [
        python_bin, str(script_slide),
        "-t", titulo_texto,
        "-f", frase_texto,
        "-p", f"Pregunta de reflexión: {pregunta_texto}",
        "-s", str(f_parrafo),
        "-o", str(f_slide_pptx)
    ]
    ejecutar_paso(cmd_5, "PASO 5/5: Construyendo presentación PPTX de 2 diapositivas (Portada + Síntesis con términos subrayados)")

    # Resumen final en consola
    print("\n" + "=" * 70)
    print("                 ✨ PROCESO COMPLETADO EXITOSAMENTE")
    print("=" * 70)
    print(f"\n📌 Título de Portada:\n   {titulo_texto}")
    print(f"\n📌 Frase/Copete Didáctico ({len(frase_texto.split())} palabras):\n   \"{frase_texto}\"")
    print(f"\n📌 Pregunta de Debate:\n   {pregunta_texto}")
    print("\n📂 Entregables generados en:")
    print(f"   • Conexiones:    {f_conexiones.name}")
    print(f"   • Párrafo:       {f_parrafo.name}")
    print(f"   • Copete:        {f_copete.name}")
    print(f"   • Titular:       {f_titulo.name}")
    print(f"   • Presentación:  {f_slide_pptx.name} (PowerPoint con 2 diapositivas juntas)")
    print(f"   • Vista Previa:  {f_slide_pptx.with_suffix('.png').name} (Imagen panorámica unificada)")
    print("=" * 70 + "\n")


def main():
    parser = argparse.ArgumentParser(
        description="orquestador — Ejecuta el ciclo integral de los 5 programas sobre un documento."
    )
    parser.add_argument(
        "documento",
        nargs="?",
        help="Ruta al documento (.pdf, .docx, .txt, .md)."
    )
    parser.add_argument(
        "-o", "--output-dir",
        help="Carpeta destino donde guardar todos los entregables (opcional)."
    )
    parser.add_argument(
        "--offline",
        action="store_true",
        help="Forzar ejecución offline de todo el pipeline sin llamadas a APIs."
    )

    args = parser.parse_args()

    doc = args.documento
    if not doc:
        imprimir_encabezado()
        doc = input("\nIngrese la ruta del documento a procesar (.pdf, .docx, .txt, .md): ").strip()

    if not doc:
        print("❌ Error: Debe especificar un documento.")
        sys.exit(1)

    doc = doc.strip("'\"")

    try:
        orquestar_proceso(doc, carpeta_salida=args.output_dir, forzar_offline=args.offline)
    except Exception as err:
        print(f"\n❌ Error fatal en la orquestación: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
