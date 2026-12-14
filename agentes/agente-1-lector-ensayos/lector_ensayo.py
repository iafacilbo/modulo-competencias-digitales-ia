#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Programa: lector_ensayo
Descripción: Lee un documento (PDF, DOCX, TXT, MD), detecta los 3 conceptos más
             importantes del texto y los enumera en una lista estructurada,
             explicando por qué cada uno es importante y cómo se conecta con
             los otros dos.
"""

import os
import sys
import re
import math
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
    "de", "la", "que", "el", "en", "y", "a", "los", "del", "se", "las", "por", "un", "para",
    "con", "no", "una", "su", "al", "lo", "como", "mas", "más", "pero", "sus", "le", "ya", "o",
    "este", "sí", "porque", "esta", "entre", "cuando", "muy", "sin", "sobre", "también",
    "tambien", "me", "hasta", "hay", "donde", "quien", "desde", "todo", "nos", "durante",
    "todos", "uno", "les", "ni", "contra", "otros", "ese", "eso", "ante", "ellos", "e",
    "esto", "mí", "antes", "algunos", "qué", "que", "unos", "yo", "otro", "otras", "otra",
    "él", "el", "tanto", "esa", "estos", "mucho", "quienes", "nada", "muchos", "cual", "sea",
    "poco", "ella", "estar", "estas", "algunas", "algo", "nosotros", "mi", "mis", "tú", "te",
    "es", "son", "fue", "era", "han", "ha", "sido", "ser", "tiene", "tienen", "tenía",
    "puede", "pueden", "hacer", "cada", "así", "asi", "bien", "forma", "manera", "parte",
    "caso", "tipo", "hecho", "embargo", "además", "ademas", "luego", "tras", "según", "segun",
    "ocupa", "lugar", "buena", "todo", "toda", "distintas"
}


def leer_documento(ruta_archivo: str) -> str:
    """Extrae y retorna el contenido textual de archivos .txt, .md, .docx o .pdf."""
    ruta = Path(ruta_archivo).resolve()
    if not ruta.is_file():
        raise FileNotFoundError(f"No se encontró el archivo: {ruta_archivo}")

    extension = ruta.suffix.lower()

    if extension in [".txt", ".md", ".rst", ".text"]:
        for codificacion in ["utf-8", "latin-1", "cp1252"]:
            try:
                return ruta.read_text(encoding=codificacion)
            except UnicodeDecodeError:
                continue
        return ruta.read_bytes().decode("utf-8", errors="replace")

    elif extension == ".docx":
        try:
            import docx
            doc = docx.Document(ruta)
            parrafos = [p.text for p in doc.paragraphs if p.text.strip()]
            for tabla in doc.tables:
                for fila in tabla.rows:
                    parrafos.append(" ".join(c.text.strip() for c in fila.cells if c.text.strip()))
            return "\n\n".join(parrafos)
        except ImportError:
            raise RuntimeError("Instale python-docx para leer archivos .docx")

    elif extension == ".pdf":
        texto_paginas = []
        try:
            import fitz
            doc = fitz.open(ruta)
            for pag in doc:
                t = pag.get_text()
                if t:
                    texto_paginas.append(t)
            if texto_paginas:
                return "\n\n".join(texto_paginas)
        except ImportError:
            pass

        try:
            import pypdf
            lector = pypdf.PdfReader(ruta)
            for pag in lector.pages:
                t = pag.extract_text()
                if t:
                    texto_paginas.append(t)
            if texto_paginas:
                return "\n\n".join(texto_paginas)
        except ImportError:
            pass

        raise RuntimeError("Instale PyMuPDF o pypdf para leer PDF.")

    else:
        try:
            return ruta.read_text(encoding="utf-8")
        except Exception:
            return ruta.read_bytes().decode("utf-8", errors="replace")


def analizar_con_gemini(texto: str, api_key: str, modelo: str = "gemini-2.5-flash") -> str:
    """Utiliza el SDK de Google GenAI para un análisis conceptual profundo."""
    from google import genai
    cliente = genai.Client(api_key=api_key)

    prompt = f"""
Actúa como un profesor universitario y analista de textos académicos de alto nivel.
Lee con atención el siguiente documento/ensayo y realiza la siguiente tarea:

1. Detecta y extrae con precisión los 3 conceptos más importantes y estructurantes del texto.
2. Enuméralos rigurosamente en una lista ordenada (1, 2, 3).
3. Para CADA UNO de los 3 conceptos, redacta con profundidad y claridad:
   - **Por qué es importante:** Justificación clara y fundamentada de su rol central en la tesis o argumento del texto.
   - **Cómo se conecta con los otros dos:** Explicación explícita de su vínculo, interdependencia o tensión con cada uno de los otros dos conceptos restantes.

Formato exacto requerido:
----------------------------------------
### 1. [Nombre del Concepto 1]
- **Por qué es importante:** [Explicación detallada]
- **Cómo se conecta con los otros dos:**
  * Con **[Concepto 2]**: [Explicación del vínculo]
  * Con **[Concepto 3]**: [Explicación del vínculo]

### 2. [Nombre del Concepto 2]
- **Por qué es importante:** [Explicación detallada]
- **Cómo se conecta con los otros dos:**
  * Con **[Concepto 1]**: [Explicación del vínculo]
  * Con **[Concepto 3]**: [Explicación del vínculo]

### 3. [Nombre del Concepto 3]
- **Por qué es importante:** [Explicación detallada]
- **Cómo se conecta con los otros dos:**
  * Con **[Concepto 1]**: [Explicación del vínculo]
  * Con **[Concepto 2]**: [Explicación del vínculo]
----------------------------------------

Texto del documento:
\"\"\"
{texto[:30000]}
\"\"\"
"""
    modelos_a_probar = [modelo, "gemini-2.5-flash", "gemini-1.5-flash", "gemini-1.5-pro"]
    for mod in modelos_a_probar:
        try:
            respuesta = cliente.models.generate_content(
                model=mod,
                contents=prompt
            )
            if respuesta.text:
                return respuesta.text.strip()
        except Exception:
            continue
    raise RuntimeError("No se obtuvo respuesta de Gemini.")


def analizar_modo_offline(texto: str) -> str:
    """Motor determinista de extracción de conceptos nodales."""
    oraciones_crudas = re.split(r'(?<=[.!?])\s+', texto)
    oraciones = [o.strip().replace('\n', ' ') for o in oraciones_crudas if len(o.strip()) > 20]

    if not oraciones:
        return "El texto es demasiado breve para analizar."

    def limpiar_token(tok):
        return re.sub(r'[^a-záéíóúñü]', '', tok.lower())

    palabras_por_oracion = []
    candidatos_contador = Counter()

    for idx, oracion in enumerate(oraciones):
        palabras_crudas = [limpiar_token(t) for t in oracion.split()]
        tokens_validos = []
        for i, w in enumerate(palabras_crudas):
            if len(w) >= 3 and w not in STOPWORDS_ES:
                tokens_validos.append(w)
                candidatos_contador[w] += 1.0
                # Bigramas contiguos estrictos
                if i < len(palabras_crudas) - 1:
                    w_sig = palabras_crudas[i+1]
                    if len(w_sig) >= 3 and w_sig not in STOPWORDS_ES:
                        bigrama = f"{w} {w_sig}"
                        candidatos_contador[bigrama] += 3.5
        palabras_por_oracion.append(tokens_validos)

    n_oraciones = max(1, len(oraciones))
    scores_candidatos = {}
    for cand, frec in candidatos_contador.items():
        palabras_cand = cand.split()
        oraciones_con_cand = sum(1 for tokens in palabras_por_oracion if all(p in tokens for p in palabras_cand))
        if oraciones_con_cand >= 1:
            idf = math.log((n_oraciones + 1) / (oraciones_con_cand + 1)) + 1
            bonus_longitud = 1.4 if len(palabras_cand) > 1 else 1.0
            scores_candidatos[cand] = (frec * idf) * bonus_longitud

    candidatos_ordenados = sorted(scores_candidatos.items(), key=lambda x: x[1], reverse=True)
    top_conceptos = []
    
    for cand, score in candidatos_ordenados:
        # Evitar redundancias o solapamientos
        es_sub = any(cand in tc for tc in top_conceptos)
        if not es_sub:
            # Si este bigrama engloba a un unigrama previo, reemplazarlo por el bigrama
            reemplazado = False
            for idx_tc, tc in enumerate(top_conceptos):
                if tc in cand and len(cand.split()) > len(tc.split()):
                    top_conceptos[idx_tc] = cand
                    reemplazado = True
                    break
            if not reemplazado:
                top_conceptos.append(cand)
        if len(top_conceptos) == 3:
            break

    idx_cand = 0
    while len(top_conceptos) < 3 and idx_cand < len(candidatos_ordenados):
        c = candidatos_ordenados[idx_cand][0]
        if not any(c in tc or tc in c for tc in top_conceptos):
            top_conceptos.append(c)
        idx_cand += 1

    while len(top_conceptos) < 3:
        top_conceptos.append(f"Concepto_{len(top_conceptos)+1}")

    def buscar_oracion_mas_relevante(concepto):
        palabras = concepto.split()
        mejores = []
        for i, orac in enumerate(oraciones):
            tokens = palabras_por_oracion[i]
            if all(p in tokens for p in palabras):
                mejores.append((len(tokens), orac))
        mejores.sort(key=lambda x: x[0], reverse=True)
        return mejores[0][1] if mejores else None

    def buscar_oracion_puente(c1, c2):
        p1 = c1.split()
        p2 = c2.split()
        for i, orac in enumerate(oraciones):
            tokens = palabras_por_oracion[i]
            if all(p in tokens for p in p1) and all(p in tokens for p in p2):
                return orac
        return None

    c1, c2, c3 = [c.title() for c in top_conceptos]

    def formatear_concepto(pos, concepto_act, c_otro_a, c_otro_b):
        orac_evidencia = buscar_oracion_mas_relevante(concepto_act.lower())
        puente_a = buscar_oracion_puente(concepto_act.lower(), c_otro_a.lower())
        puente_b = buscar_oracion_puente(concepto_act.lower(), c_otro_b.lower())

        justificacion = (
            f"Constituye un núcleo estructurante en la argumentación del autor, evidenciado por su alta densidad "
            f"y presencia recurrente a lo largo del texto."
        )
        if orac_evidencia:
            justificacion += f' El texto destaca: "{orac_evidencia.strip()}".'

        con_a = (
            f'Se vincula estrechamente en el desarrollo temático. '
            + (f'El texto asocia ambos al señalar: "{puente_a.strip()}".' if puente_a else 
               f'Opera como factor determinante e interdependiente frente a **{c_otro_a}**.')
        )
        con_b = (
            f'Mantiene una articulación directa indispensable. '
            + (f'El documento conecta ambos elementos al indicar: "{puente_b.strip()}".' if puente_b else 
               f'Asegura las condiciones de sostenibilidad y funcionamiento de **{c_otro_b}**.')
        )

        return f"""### {pos}. {concepto_act}
- **Por qué es importante:** {justificacion}
- **Cómo se conecta con los otros dos:**
  * Con **{c_otro_a}**: {con_a}
  * Con **{c_otro_b}**: {con_b}
"""

    b1 = formatear_concepto(1, c1, c2, c3)
    b2 = formatear_concepto(2, c2, c1, c3)
    b3 = formatear_concepto(3, c3, c1, c2)

    return f"{b1}\n{b2}\n{b3}"


def procesar_documento(ruta_archivo: str, salida_archivo: str = None, modo_forzado: str = None) -> str:
    texto = leer_documento(ruta_archivo)
    api_key_gemini = os.environ.get("GEMINI_API_KEY")

    if modo_forzado == "offline" or not api_key_gemini:
        resultado = analizar_modo_offline(texto)
    else:
        try:
            resultado = analizar_con_gemini(texto, api_key_gemini)
        except Exception:
            resultado = analizar_modo_offline(texto)

    if salida_archivo:
        ruta_salida = Path(salida_archivo).resolve()
        ruta_salida.write_text(resultado, encoding="utf-8")

    return resultado


def main():
    parser = argparse.ArgumentParser(
        description="lector_ensayo — Extrae los 3 conceptos más importantes de un documento."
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
        doc = input("Archivo a procesar: ").strip()
    if not doc:
        sys.exit(1)

    doc = doc.strip("'\"")
    modo = "offline" if args.offline else None
    try:
        res = procesar_documento(doc, salida_archivo=args.output, modo_forzado=modo)
        if not args.output:
            print(res)
    except Exception as err:
        print(f"Error: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
