#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Programa: agente_investigador
Ubicación: Agentes/AGENTE 2/
Descripción: A partir de una consigna de investigación:
             1. Identifica claramente el tema de investigación mediante la HERRAMIENTA 1.
             2. Utiliza 3 herramientas claramente diferenciadas:
                - Herramienta 1: Identificador de Tema y Pregunta de Investigación (herramienta_tema.py).
                - Herramienta 2: Investigador UNICAMENTE en Wikipedia (herramienta_wikipedia.py).
                - Herramienta 3: Investigador UNICAMENTE en la Web Oficial de la OMS (herramienta_oms.py).
             3. Genera como OUTPUT un RESUMEN CIENTÍFICO dando de forma enumerada:
                - La respuesta de cada fuente a la pregunta en UN SOLO PÁRRAFO cada una.
                - Una RECOMENDACIÓN IMPORTANTE de cada fuente.
             ESTRICTO: Sin relleno ni texto adicional.
"""

import os
import sys
import argparse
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

# Importar las 3 herramientas claramente diferenciadas
directorio_agente2 = Path(__file__).resolve().parent
sys.path.insert(0, str(directorio_agente2))

from herramienta_tema import identificar_tema
from herramienta_wikipedia import investigar_wikipedia
from herramienta_oms import investigar_oms


def ejecutar_investigacion(consigna: str, guardar_en: str = None, silencioso: bool = True) -> str:
    """
    Ejecuta el flujo agéntico completo:
    Paso 1: Identifica el tema central y la pregunta científica (Herramienta 1).
    Paso 2: Investiga estrictamente en Wikipedia (Herramienta 2).
    Paso 3: Investiga estrictamente en la Web Oficial de la OMS (Herramienta 3).
    Paso 4: Construye y formatea el resumen científico sin relleno.
    """
    # 1. HERRAMIENTA 1: Identificar tema y términos
    datos_tema = identificar_tema(consigna)
    tema = datos_tema.get("tema", consigna)
    pregunta = datos_tema.get("pregunta", consigna)
    terminos = datos_tema.get("terminos_busqueda", [tema])

    # 2. HERRAMIENTA 2: Investigar UNICAMENTE en Wikipedia
    res_wiki = investigar_wikipedia(tema, pregunta, terminos)

    # 3. HERRAMIENTA 3: Investigar UNICAMENTE en la Web Oficial de la OMS
    res_oms = investigar_oms(tema, pregunta, terminos)

    # 4. Formatear OUTPUT estricto: RESUMEN CIENTÍFICO ENUMERADO SIN RELLENO
    # Garantizar exactamente un solo párrafo por respuesta
    p_wiki = " ".join(res_wiki.get("respuesta", "").splitlines()).strip()
    r_wiki = " ".join(res_wiki.get("recomendacion", "").splitlines()).strip()

    p_oms = " ".join(res_oms.get("respuesta", "").splitlines()).strip()
    r_oms = " ".join(res_oms.get("recomendacion", "").splitlines()).strip()

    lineas_output = [
        "RESUMEN CIENTÍFICO",
        "",
        "1. WIKIPEDIA",
        f"Respuesta: {p_wiki}",
        f"Recomendación importante: {r_wiki}",
        "",
        "2. WEB OFICIAL DE LA ORGANIZACIÓN MUNDIAL DE LA SALUD (OMS)",
        f"Respuesta: {p_oms}",
        f"Recomendación importante: {r_oms}"
    ]

    salida_final = "\n".join(lineas_output)

    if guardar_en:
        p_salida = Path(guardar_en).resolve()
        p_salida.parent.mkdir(parents=True, exist_ok=True)
        p_salida.write_text(salida_final, encoding="utf-8")

    return salida_final


def main():
    parser = argparse.ArgumentParser(
        description="AGENTE 2 — Programa de Investigación Científica con 3 Herramientas Diferenciadas (Wikipedia y OMS)."
    )
    parser.add_argument(
        "consigna",
        nargs="?",
        help="Consigna o pregunta de investigación."
    )
    parser.add_argument(
        "-o", "--output",
        help="Archivo opcional donde guardar el resumen científico (.txt)."
    )
    parser.add_argument(
        "-f", "--file",
        help="Archivo de texto que contiene la consigna."
    )

    args = parser.parse_args()

    consigna = None
    if args.file and Path(args.file).is_file():
        consigna = Path(args.file).read_text(encoding="utf-8").strip()
    elif args.consigna:
        consigna = args.consigna.strip()

    if not consigna:
        consigna = input("Ingrese la consigna de investigación: ").strip()

    if not consigna:
        print("Error: No se proporcionó ninguna consigna.", file=sys.stderr)
        sys.exit(1)

    resultado = ejecutar_investigacion(consigna, guardar_en=args.output)
    print(resultado)


if __name__ == "__main__":
    main()
