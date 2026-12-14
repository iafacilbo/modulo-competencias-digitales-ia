#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HERRAMIENTA 1: Identificador de Tema de Investigación
Descripción: A partir de una consigna dada por el usuario, identifica con claridad
             el tema central de investigación, la pregunta científica a responder
             y formula los términos de búsqueda optimizados para las fuentes.
"""

import os
import sys
import re
import json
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
    'por', 'para', 'sobre', 'que', 'qué', 'cual', 'cuáles', 'cuales', 'como', 'cómo', 'investigar',
    'averiguar', 'buscar', 'analizar', 'conocer', 'determinar', 'explicar', 'indagar', 'informar',
    'efectos', 'impacto', 'consecuencias', 'uso', 'salud', 'humana', 'según', 'segun', 'y', 'o',
    'debe', 'deben', 'tener', 'precauciones', 'recomendaciones', 'es', 'son', 'era', 'eran', 'sea',
    'sean', 'estar', 'están', 'estudio', 'revisión', 'respecto', 'acerca', 'favor', 'diga', 'decir',
    'podría', 'podrian', 'pueden', 'puede', 'actual', 'actuales', 'directrices', 'evidencia', 'sus',
    'su', 'mis', 'tus', 'posibles', 'posible', 'riesgos', 'beneficios', 'consumo', 'nivel', 'niveles'
}


def identificar_tema_heuristico(consigna: str) -> dict:
    """Extrae el tema y pregunta mediante procesamiento analítico del texto."""
    texto = consigna.strip()

    # 1. Detectar o formular pregunta científica precisa
    m_preg = re.search(r'¿([^?]+)\?', texto)
    if m_preg:
        pregunta = f"¿{m_preg.group(1).strip()}?"
    else:
        # Extraer el núcleo semántico eliminando frases introductorias
        nucleo = re.sub(
            r'^(?:investigar|averiguar|analizar|conocer|determinar|explicar|indagar)\s+(?:sobre\s+|acerca\s+de\s+|cuáles\s+son\s+|el\s+|la\s+|los\s+|las\s+)?',
            '',
            texto,
            flags=re.IGNORECASE
        ).strip()
        nucleo = nucleo[0].lower() + nucleo[1:] if nucleo else nucleo
        pregunta = f"¿Cuáles son las evidencias y directrices sobre {nucleo}?"

    # 2. Extraer sustantivos y términos clave
    limpio = re.sub(r'[¿\?\"\'\.\,\;\:\!\¡\(\)]', ' ', texto)
    palabras = [w for w in limpio.split() if len(w) > 2]
    
    claves = [w for w in palabras if w.lower() not in STOPWORDS_ES]

    # Formular tema central coherente
    if claves:
        tema = " ".join(claves[:3]).title()
    else:
        tema = texto[:40].title()

    terminos_busqueda = claves[:5] if claves else [texto]

    return {
        "tema": tema,
        "pregunta": pregunta,
        "terminos_busqueda": terminos_busqueda,
        "metodo": "analitico_heuristico"
    }


def identificar_tema_con_gemini(consigna: str, api_key: str) -> dict:
    """Utiliza Gemini para identificar con precisión semántica el tema y la pregunta."""
    from google import genai

    cliente = genai.Client(api_key=api_key)
    prompt = f"""
Actúa como un metodólogo científico. Analiza la siguiente consigna y extrae en formato JSON estricto:
1. "tema": El tema central de investigación conciso (máximo 4 palabras).
2. "pregunta": La pregunta científica fundamental a resolver (debe iniciar con ¿ y terminar con ?).
3. "terminos_busqueda": Lista de 3 a 5 palabras clave precisas para buscar en enciclopedias y bases médicas (sin stopwords).

Consigna:
\"\"\"{consigna}\"\"\"

Responde ÚNICAMENTE con el objeto JSON válido.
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
            data["metodo"] = "semantico_gemini"
            return data
    except Exception:
        pass

    return identificar_tema_heuristico(consigna)


def identificar_tema(consigna: str) -> dict:
    """Punto de entrada principal de la Herramienta 1."""
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key:
        try:
            return identificar_tema_con_gemini(consigna, api_key)
        except Exception:
            return identificar_tema_heuristico(consigna)
    return identificar_tema_heuristico(consigna)


def main():
    parser = argparse.ArgumentParser(description="HERRAMIENTA 1: Identificador de Tema de Investigación")
    parser.add_argument("consigna", nargs="?", help="Consigna de investigación del usuario.")
    args = parser.parse_args()

    consigna = args.consigna
    if not consigna:
        consigna = input("Ingrese la consigna de investigación: ").strip()

    if not consigna:
        print("Error: Se requiere una consigna.", file=sys.stderr)
        sys.exit(1)

    resultado = identificar_tema(consigna)
    print(json.dumps(resultado, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
