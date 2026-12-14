#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Programa: creador_slide
Descripción: Genera una presentación PowerPoint (.pptx) de 2 diapositivas integradas
             con diseño estético y profesional sobre fondo de hoja cuadriculada:

             DIAPOSITIVA 1 (Portada y Debate):
             - Fondo estilo hoja cuadriculada (cuaderno universitario / técnico).
             - Título en fuente manuscrita / letras escritas a mano (Noteworthy / Chalkboard),
               en color vino tinto, ocupando 1 tercio del espacio total.
             - Texto del medio en mayor tamaño, en NEGRITA, entre comillas y SIN duplicar
               la pregunta de reflexión que va abajo, con ortografía y coherencia revisada.
             - Cuadro de texto color aceituna en la parte inferior con la pregunta de
               reflexión en texto color azul marino.

             DIAPOSITIVA 2 (Síntesis y Articulación Conceptual):
             - Fondo estilo hoja cuadriculada idéntico para unidad visual.
             - Título en fuente manuscrita vino tinto ("Articulación Conceptual y Síntesis").
             - Tarjeta blanca contenedora de alta legibilidad con bordes redondeados y filete aceituna.
             - Texto consolidado del módulo presentado en forma estética, SUBRAYANDO las palabras clave
               (y en negrita/vino tinto) para destacar los nodos estratégicos de interdependencia.
             - Cintillo inferior de claves de lectura analítica.
"""

import os
import sys
import re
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

from PIL import Image, ImageDraw, ImageFont
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN


def contar_palabras(texto: str) -> int:
    """Calcula la cantidad exacta de palabras de un texto."""
    return len(re.findall(r'\b[\wáéíóúüñÁÉÍÓÚÜÑ\'-]+\b', texto))


def limpiar_frase_medio(texto: str, max_palabras: int = 48) -> str:
    """
    Limpia y asegura que la frase central del Slide 1:
    1. No duplique la pregunta de reflexión que va abajo.
    2. Sea gramaticalmente coherente y fluida.
    3. Tenga estrictamente menos de 50 palabras.
    """
    t = texto.strip()
    t = re.split(r',?\s*(?:abriendo un debate|planteando un debate|abriendo una pregunta|planteando una pregunta|generando la pregunta)[:\s]+', t, flags=re.IGNORECASE)[0].strip()
    t = re.sub(r'[:\s]*¿.*?\?$', '', t).strip()
    
    t = re.sub(r'\s+', ' ', t).strip()
    if not t.endswith(('.', '!', '?', '”', '»')):
        t += '.'
        
    palabras = t.split()
    if len(palabras) > max_palabras:
        recorte = " ".join(palabras[:max_palabras])
        recorte = re.sub(r'[,;:\s]+$', '', recorte)
        if not recorte.endswith('.'):
            recorte += '.'
        t = recorte

    return t


def parsear_texto_con_palabras_clave(texto: str):
    """
    Separa el texto en fragmentos (texto, es_clave) para PPTX.
    Preserva exactamente la estructura y puntuación original.
    """
    partes = re.split(r'(\*\*.*?\*\*)', texto)
    segmentos = []
    
    tiene_asteriscos = any(p.startswith('**') and p.endswith('**') for p in partes)
    
    if tiene_asteriscos:
        for p in partes:
            if not p:
                continue
            if p.startswith('**') and p.endswith('**'):
                palabra = p[2:-2].strip()
                if palabra:
                    segmentos.append((palabra, True))
            else:
                segmentos.append((p, False))
    else:
        # Si no tiene asteriscos, buscar términos conceptuales comunes en mayúsculas
        palabras = texto.split()
        buffer = []
        for w in palabras:
            es_mayus = bool(re.match(r'^[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+', w)) and len(w) > 3
            if es_mayus:
                if buffer:
                    segmentos.append((" ".join(buffer) + " ", False))
                    buffer = []
                segmentos.append((w + " ", True))
            else:
                buffer.append(w)
        if buffer:
            segmentos.append((" ".join(buffer), False))
            
    return segmentos


def tokenizar_exacto_para_pil(texto: str):
    """
    Tokeniza el texto preservando palabras, signos de puntuación y espacios exactos
    con su respectiva bandera de si forma parte de una palabra clave o no.
    """
    partes = re.split(r'(\*\*.*?\*\*)', texto)
    tokens = []
    for p in partes:
        if not p:
            continue
        es_kw = p.startswith('**') and p.endswith('**')
        val = p[2:-2] if es_kw else p
        # Captura tokens no-espacio o secuencias de espacio
        for item in re.findall(r'\S+|\s+', val):
            tokens.append((item, es_kw))
    return tokens


def generar_textura_hoja_cuadriculada(ruta_imagen: Path, ancho: int = 1920, alto: int = 1080):
    """
    Crea una textura de fondo de alta resolución que simula una hoja de papel
    cuadriculada (papel suave marfil/blanco con cuadrícula técnica tenue).
    """
    img = Image.new("RGB", (ancho, alto), (249, 250, 251))
    draw = ImageDraw.Draw(img)

    tamanio_cuadricula = 40
    color_linea_fina = (226, 234, 240)
    color_linea_guia = (205, 218, 229)

    for x in range(0, ancho, tamanio_cuadricula):
        color = color_linea_guia if (x // tamanio_cuadricula) % 5 == 0 else color_linea_fina
        draw.line([(x, 0), (x, alto)], fill=color, width=1)

    for y in range(0, alto, tamanio_cuadricula):
        color = color_linea_guia if (y // tamanio_cuadricula) % 5 == 0 else color_linea_fina
        draw.line([(0, y), (ancho, y)], fill=color, width=1)

    img.save(ruta_imagen, "PNG")


def obtener_fuente_manuscrita_pil(tamanio: int):
    """Busca y carga una fuente estilo letra escrita a mano en el sistema."""
    fuentes_manuscritas = [
        "/System/Library/Fonts/Noteworthy.ttc",
        "/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf",
        "/System/Library/Fonts/Supplemental/ChalkboardSE.ttc",
        "/System/Library/Fonts/Supplemental/Chalkboard.ttc",
        "/Library/Fonts/Comic Sans MS.ttf",
        "/System/Library/Fonts/Supplemental/Comic Sans MS.ttf"
    ]
    for ruta in fuentes_manuscritas:
        if os.path.exists(ruta):
            try:
                return ImageFont.truetype(ruta, tamanio)
            except Exception:
                continue
    return ImageFont.load_default()


def obtener_fuente_sistema(tamanio: int, negrita: bool = False, cursiva: bool = False):
    """Obtiene fuentes estándar del sistema."""
    if negrita:
        rutas = [
            "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
            "/System/Library/Fonts/Helvetica.ttc",
            "/Library/Fonts/Arial Bold.ttf"
        ]
    elif cursiva:
        rutas = [
            "/System/Library/Fonts/Supplemental/Arial Italic.ttf",
            "/System/Library/Fonts/Helvetica.ttc",
            "/Library/Fonts/Arial Italic.ttf"
        ]
    else:
        rutas = [
            "/System/Library/Fonts/Supplemental/Arial.ttf",
            "/System/Library/Fonts/Helvetica.ttc",
            "/Library/Fonts/Arial.ttf"
        ]
    for r in rutas:
        if os.path.exists(r):
            try:
                return ImageFont.truetype(r, tamanio)
            except Exception:
                continue
    return ImageFont.load_default()


def generar_preview_slide1(
    ruta_salida_png: Path,
    titulo: str,
    frase: str,
    pregunta: str,
    ancho: int = 1920,
    alto: int = 1080
):
    """Genera la imagen PNG del Slide 1 (Portada y Debate)."""
    img = Image.new("RGB", (ancho, alto), (249, 250, 251))
    draw = ImageDraw.Draw(img)

    tamanio_cuadricula = 40
    color_linea_fina = (226, 234, 240)
    color_linea_guia = (205, 218, 229)

    for x in range(0, ancho, tamanio_cuadricula):
        c = color_linea_guia if (x // tamanio_cuadricula) % 5 == 0 else color_linea_fina
        draw.line([(x, 0), (x, alto)], fill=c, width=1)

    for y in range(0, alto, tamanio_cuadricula):
        c = color_linea_guia if (y // tamanio_cuadricula) % 5 == 0 else color_linea_fina
        draw.line([(0, y), (ancho, y)], fill=c, width=1)

    font_title = obtener_fuente_manuscrita_pil(58)
    font_quote = obtener_fuente_sistema(36, negrita=True)
    font_q = obtener_fuente_sistema(31, negrita=True)

    def dibujar_texto_envuelto(d, texto, x, y, fuente, color, max_ancho, interlineado=14):
        palabras = texto.split()
        lineas = []
        linea_act = ""
        for p in palabras:
            prueba = f"{linea_act} {p}".strip()
            bbox = fuente.getbbox(prueba)
            if (bbox[2] - bbox[0]) <= max_ancho:
                linea_act = prueba
            else:
                if linea_act:
                    lineas.append(linea_act)
                linea_act = p
        if linea_act:
            lineas.append(linea_act)

        curr_y = y
        for l in lineas:
            d.text((x, curr_y), l, font=fuente, fill=color)
            bbox = fuente.getbbox(l)
            curr_y += (bbox[3] - bbox[1]) + interlineado
        return curr_y

    # SECCIÓN 1: TÍTULO (Ocupa 1 tercio del espacio total: y ~ 90 a 350)
    color_vino_tinto = (128, 0, 32)
    dibujar_texto_envuelto(draw, titulo, 140, 85, font_title, color_vino_tinto, ancho - 280, interlineado=14)

    # SECCIÓN 2: TEXTO DEL MEDIO (Mayor tamaño, NEGRITA, entre comillas)
    color_frase = (35, 40, 50)
    chars_strip = '“”"\' '
    frase_limpia = frase.strip(chars_strip)
    frase_formateada = f'“{frase_limpia}”'
    dibujar_texto_envuelto(draw, frase_formateada, 140, 420, font_quote, color_frase, ancho - 280, interlineado=16)

    # SECCIÓN 3: CUADRO ACEITUNA CON PREGUNTA EN AZUL MARINO
    bx0, by0, bx1, by1 = 140, 755, ancho - 140, 985
    color_aceituna_fondo = (218, 226, 192)
    color_aceituna_borde = (107, 124, 60)
    draw.rounded_rectangle([bx0, by0, bx1, by1], radius=20, fill=color_aceituna_fondo, outline=color_aceituna_borde, width=4)

    color_azul_marino = (11, 37, 69)
    dibujar_texto_envuelto(draw, pregunta, bx0 + 50, by0 + 45, font_q, color_azul_marino, (bx1 - bx0) - 100, interlineado=12)

    img.save(ruta_salida_png, "PNG")
    return img


def generar_preview_slide2(
    ruta_salida_png: Path,
    titulo_slide2: str,
    texto_parrafo: str,
    ancho: int = 1920,
    alto: int = 1080
):
    """Genera la imagen PNG del Slide 2 (Síntesis con palabras clave subrayadas)."""
    img = Image.new("RGB", (ancho, alto), (249, 250, 251))
    draw = ImageDraw.Draw(img)

    # Cuadrícula técnica de fondo
    tamanio_cuadricula = 40
    color_linea_fina = (226, 234, 240)
    color_linea_guia = (205, 218, 229)

    for x in range(0, ancho, tamanio_cuadricula):
        c = color_linea_guia if (x // tamanio_cuadricula) % 5 == 0 else color_linea_fina
        draw.line([(x, 0), (x, alto)], fill=c, width=1)

    for y in range(0, alto, tamanio_cuadricula):
        c = color_linea_guia if (y // tamanio_cuadricula) % 5 == 0 else color_linea_fina
        draw.line([(0, y), (ancho, y)], fill=c, width=1)

    # 1. TÍTULO SUPERIOR (Manuscrita Noteworthy en Vino Tinto)
    font_header = obtener_fuente_manuscrita_pil(52)
    font_sub = obtener_fuente_sistema(22, cursiva=True)
    color_vino_tinto = (128, 0, 32)
    color_sub = (90, 110, 85)

    draw.text((140, 75), titulo_slide2, font=font_header, fill=color_vino_tinto)
    draw.text((145, 150), "Lectura integradora de interdependencias y análisis de nodos estratégicos", font=font_sub, fill=color_sub)

    # 2. CONTENEDOR ESTÉTICO (Tarjeta marfil/blanco con filete aceituna)
    card_x0, card_y0, card_x1, card_y1 = 140, 205, ancho - 140, 890
    color_card_fill = (255, 255, 255)
    color_card_borde = (150, 170, 115)
    draw.rounded_rectangle([card_x0, card_y0, card_x1, card_y1], radius=22, fill=color_card_fill, outline=color_card_borde, width=3)

    # 3. TEXTO ENVOLVENTE EXACTO CON PALABRAS CLAVE SUBRAYADAS CONTINUAMENTE
    font_regular = obtener_fuente_sistema(29, negrita=False)
    font_bold = obtener_fuente_sistema(29, negrita=True)
    color_regular = (40, 45, 55)
    color_kw = (128, 0, 32) # Vino tinto para palabras clave subrayadas

    tokens = tokenizar_exacto_para_pil(texto_parrafo.strip())

    start_x = card_x0 + 60
    cur_x = start_x
    cur_y = card_y0 + 55
    max_x = card_x1 - 60
    line_h = 50

    for idx, (item, es_kw) in enumerate(tokens):
        if item.isspace():
            if cur_x == start_x:
                continue
            sp_w = font_regular.getbbox(' ')[2]
            if cur_x + sp_w <= max_x:
                # Si este espacio une dos palabras de una misma frase clave, extiende el subrayado
                next_is_kw = (idx + 1 < len(tokens)) and tokens[idx + 1][1] and es_kw
                if next_is_kw:
                    draw.line([(cur_x, cur_y + 36), (cur_x + sp_w, cur_y + 36)], fill=color_kw, width=3)
                cur_x += sp_w
            continue

        f = font_bold if es_kw else font_regular
        col = color_kw if es_kw else color_regular
        bbox = f.getbbox(item)
        w = bbox[2] - bbox[0]

        if cur_x + w > max_x:
            cur_x = start_x
            cur_y += line_h

        draw.text((cur_x, cur_y), item, font=f, fill=col)

        # SUBRAYADO ESTÉTICO CONTINUO
        if es_kw:
            draw.line([(cur_x, cur_y + 36), (cur_x + w, cur_y + 36)], fill=color_kw, width=3)

        cur_x += w

    # 4. INSIGNIA / FOOTER INFERIOR (Cintillo explicativo en verde suave sin caracteres rotos)
    foot_x0, foot_y0, foot_x1, foot_y1 = 140, 920, ancho - 140, 995
    color_foot_bg = (235, 240, 222)
    color_foot_border = (165, 185, 130)
    draw.rounded_rectangle([foot_x0, foot_y0, foot_x1, foot_y1], radius=14, fill=color_foot_bg, outline=color_foot_border, width=2)

    font_foot = obtener_fuente_sistema(21, negrita=True)
    color_foot_text = (11, 37, 69) # Azul marino
    draw.text(
        (foot_x0 + 40, foot_y0 + 22),
        "• Claves de lectura: Los términos subrayados corresponden a los nodos estratégicos de interdependencia.",
        font=font_foot,
        fill=color_foot_text
    )

    img.save(ruta_salida_png, "PNG")
    return img


def generar_preview_compuesta(
    ruta_salida_compuesta: Path,
    img_slide1: Image.Image,
    img_slide2: Image.Image
):
    """Crea una vista previa vertical unificada con ambas diapositivas apiladas."""
    ancho, alto_individual = img_slide1.size
    separador_h = 70
    alto_total = alto_individual * 2 + separador_h * 2 + 30

    compuesta = Image.new("RGB", (ancho, alto_total), (230, 235, 240))
    draw = ImageDraw.Draw(compuesta)

    font_label = obtener_fuente_sistema(28, negrita=True)
    color_label = (25, 45, 65)

    # Etiqueta Diapositiva 1
    draw.text((60, 20), "DIAPOSITIVA 1: Portada, Frase y Debate Reflexivo", font=font_label, fill=color_label)
    compuesta.paste(img_slide1, (0, 65))

    # Etiqueta Diapositiva 2
    pos_y_label2 = 65 + alto_individual + 30
    draw.text((60, pos_y_label2), "DIAPOSITIVA 2: Síntesis y Articulación Conceptual (Términos Subrayados)", font=font_label, fill=color_label)
    compuesta.paste(img_slide2, (0, pos_y_label2 + 45))

    compuesta.save(ruta_salida_compuesta, "PNG")


def crear_presentacion_pptx(
    ruta_salida_pptx: Path,
    titulo: str,
    frase: str,
    pregunta: str,
    texto_slide2: str,
    titulo_slide2: str = "Articulación Conceptual y Síntesis"
) -> Path:
    """
    Construye la presentación PowerPoint .pptx con AMBAS diapositivas juntas:
    - Diapositiva 1: Portada, Frase central destacada y Caja aceituna de reflexión.
    - Diapositiva 2: Síntesis conceptual y didáctica con palabras clave subrayadas.
    """
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    layout_vacio = prs.slide_layouts[6]

    ruta_temp_grid = ruta_salida_pptx.parent / "temp_grid_background.png"
    generar_textura_hoja_cuadriculada(ruta_temp_grid, 1920, 1080)

    left_margin = Inches(1.0)
    content_width = Inches(11.333)

    # =========================================================================
    # DIAPOSITIVA 1: PORTADA Y DEBATE REFLEXIVO
    # =========================================================================
    slide1 = prs.slides.add_slide(layout_vacio)
    slide1.shapes.add_picture(str(ruta_temp_grid), 0, 0, prs.slide_width, prs.slide_height)

    # 1. Título Manuscrito (1/3 del espacio total, Noteworthy en Vino Tinto)
    top_titulo = Inches(0.6)
    height_titulo = Inches(2.3)
    title_box = slide1.shapes.add_textbox(left_margin, top_titulo, content_width, height_titulo)
    tf1 = title_box.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0

    p_title = tf1.paragraphs[0]
    p_title.text = titulo.strip()
    p_title.font.name = "Noteworthy"
    p_title.font.size = Pt(44)
    p_title.font.bold = True
    p_title.font.color.rgb = RGBColor(128, 0, 32) # Vino tinto

    # 2. Texto del Medio: Mayor Tamaño (25pt), En Negrita, Entre Comillas y Sin Duplicación
    frase_limpia = limpiar_frase_medio(frase)
    chars_strip = '“”"\' '
    frase_formateada = f'“{frase_limpia.strip(chars_strip)}”'

    top_frase = Inches(3.2)
    height_frase = Inches(1.8)
    quote_box = slide1.shapes.add_textbox(left_margin, top_frase, content_width, height_frase)
    qf = quote_box.text_frame
    qf.word_wrap = True
    qf.margin_left = qf.margin_top = qf.margin_right = qf.margin_bottom = 0

    p_quote = qf.paragraphs[0]
    p_quote.text = frase_formateada
    p_quote.font.name = "Calibri"
    p_quote.font.size = Pt(25)
    p_quote.font.bold = True
    p_quote.font.color.rgb = RGBColor(40, 45, 55)

    # 3. Cuadro Aceituna Inferior con Pregunta de Reflexión en Azul Marino
    top_box = Inches(5.3)
    box_height = Inches(1.7)
    cuadro_aceituna = slide1.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        left_margin,
        top_box,
        content_width,
        box_height
    )
    cuadro_aceituna.fill.solid()
    cuadro_aceituna.fill.fore_color.rgb = RGBColor(218, 226, 192) # Aceituna suave
    cuadro_aceituna.line.color.rgb = RGBColor(107, 124, 60)       # Borde aceituna oscuro
    cuadro_aceituna.line.width = Pt(2.5)

    q_tf = cuadro_aceituna.text_frame
    q_tf.word_wrap = True
    q_tf.margin_left = Inches(0.4)
    q_tf.margin_right = Inches(0.4)
    q_tf.margin_top = Inches(0.25)
    q_tf.margin_bottom = Inches(0.25)

    p_pregunta = q_tf.paragraphs[0]
    p_pregunta.text = pregunta.strip()
    p_pregunta.font.name = "Calibri"
    p_pregunta.font.size = Pt(21)
    p_pregunta.font.bold = True
    p_pregunta.font.color.rgb = RGBColor(11, 37, 69) # Azul marino

    # =========================================================================
    # DIAPOSITIVA 2: SÍNTESIS CONCEPTUAL Y PALABRAS CLAVE SUBRAYADAS
    # =========================================================================
    slide2 = prs.slides.add_slide(layout_vacio)
    slide2.shapes.add_picture(str(ruta_temp_grid), 0, 0, prs.slide_width, prs.slide_height)

    # 1. Cabecera Diapositiva 2
    header_box = slide2.shapes.add_textbox(left_margin, Inches(0.55), content_width, Inches(1.0))
    hf = header_box.text_frame
    hf.word_wrap = True
    hf.margin_left = hf.margin_top = hf.margin_right = hf.margin_bottom = 0

    p_h = hf.paragraphs[0]
    p_h.text = titulo_slide2.strip()
    p_h.font.name = "Noteworthy"
    p_h.font.size = Pt(36)
    p_h.font.bold = True
    p_h.font.color.rgb = RGBColor(128, 0, 32) # Vino tinto

    p_sub = hf.add_paragraph()
    p_sub.text = "Lectura integradora de interdependencias y análisis de nodos estratégicos"
    p_sub.font.name = "Calibri"
    p_sub.font.size = Pt(15)
    p_sub.font.italic = True
    p_sub.font.color.rgb = RGBColor(90, 110, 85) # Tono aceituna elegante

    # 2. Contenedor Blanco Estético con Borde Suave
    top_card = Inches(1.68)
    card_height = Inches(4.55)
    card = slide2.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        left_margin,
        top_card,
        content_width,
        card_height
    )
    card.fill.solid()
    card.fill.fore_color.rgb = RGBColor(255, 255, 255)
    card.line.color.rgb = RGBColor(150, 170, 115) # Verde aceituna fino
    card.line.width = Pt(2.0)

    ctf = card.text_frame
    ctf.word_wrap = True
    ctf.margin_left = Inches(0.55)
    ctf.margin_right = Inches(0.55)
    ctf.margin_top = Inches(0.4)
    ctf.margin_bottom = Inches(0.35)

    # 3. Formateo de Texto con Palabras Clave Subrayadas y en Negrita
    segmentos_slide2 = parsear_texto_con_palabras_clave(texto_slide2.strip())
    p_body = ctf.paragraphs[0]
    p_body.line_spacing = 1.35

    for txt_seg, es_clave in segmentos_slide2:
        run = p_body.add_run()
        run.text = txt_seg
        run.font.name = "Calibri"
        run.font.size = Pt(20.5)

        if es_clave:
            # SUBRAYADO ESTRICTO + NEGRITA + VINO TINTO
            run.font.bold = True
            run.font.underline = True
            run.font.color.rgb = RGBColor(128, 0, 32)
        else:
            run.font.bold = False
            run.font.underline = False
            run.font.color.rgb = RGBColor(40, 45, 55)

    # 4. Cintillo Inferior Explicativo en Slide 2
    top_badge = Inches(6.38)
    badge_height = Inches(0.65)
    badge = slide2.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        left_margin,
        top_badge,
        content_width,
        badge_height
    )
    badge.fill.solid()
    badge.fill.fore_color.rgb = RGBColor(235, 240, 222)
    badge.line.color.rgb = RGBColor(165, 185, 130)
    badge.line.width = Pt(1.5)

    btf = badge.text_frame
    btf.word_wrap = True
    btf.margin_left = Inches(0.3)
    btf.margin_right = Inches(0.3)
    btf.margin_top = Inches(0.12)
    btf.margin_bottom = Inches(0.12)

    p_badge = btf.paragraphs[0]
    p_badge.text = "• Claves de lectura: Los términos subrayados corresponden a los nodos estratégicos de interdependencia."
    p_badge.font.name = "Calibri"
    p_badge.font.size = Pt(14)
    p_badge.font.bold = True
    p_badge.font.color.rgb = RGBColor(11, 37, 69) # Azul marino

    # Guardar presentación completa
    prs.save(ruta_salida_pptx)

    # Limpiar textura temporal
    if ruta_temp_grid.exists():
        try:
            ruta_temp_grid.unlink()
        except Exception:
            pass

    # Generar Previsualizaciones en Imagen
    try:
        ruta_p1 = ruta_salida_pptx.parent / f"{ruta_salida_pptx.stem}_slide1.png"
        ruta_p2 = ruta_salida_pptx.parent / f"{ruta_salida_pptx.stem}_slide2.png"
        ruta_comp = ruta_salida_pptx.with_suffix(".png")

        img1 = generar_preview_slide1(ruta_p1, titulo, frase_limpia, pregunta)
        img2 = generar_preview_slide2(ruta_p2, titulo_slide2, texto_slide2)
        generar_preview_compuesta(ruta_comp, img1, img2)
    except Exception as err:
        print(f"⚠️ Aviso al generar previsualización gráfica: {err}", file=sys.stderr)

    return ruta_salida_pptx


def obtener_elementos_por_defecto(ruta_carpeta: Path):
    """Obtiene o extrae los valores predeterminados para las diapositivas."""
    titulo = "La encrucijada del gas natural: la tensión crítica frente a la alimentación mundial en el siglo XXI"
    frase = (
        "La disponibilidad de gas natural condiciona la producción y la alimentación mundial: "
        "los fertilizantes nitrogenados constituyen el insumo crítico que sostiene la seguridad alimentaria global."
    )
    pregunta = (
        "Pregunta de reflexión: ¿Cómo garantizar la sostenibilidad del sistema ante las dependencias estratégicas del presente?"
    )

    f_parrafo = ruta_carpeta / "2_parrafo_didactico.txt"
    if f_parrafo.is_file():
        texto_slide2 = f_parrafo.read_text(encoding="utf-8").strip()
    else:
        texto_slide2 = (
            "La articulación estructural entre **Gas Natural**, **Alimentación Mundial** y **Materia Prima** "
            "configura un engranaje estratégico donde la viabilidad de cada componente depende de su interacción directa "
            "con los otros dos. Por un lado, la disponibilidad de **Gas Natural** constituye el insumo crítico indispensable "
            "que sostiene a **Alimentación Mundial**, evitando interrupciones operativas a lo largo del proceso. A su vez, esta dinámica "
            "productiva encuentra su verdadero propósito al materializarse en **Materia Prima**, garantizando la estabilidad requerida "
            "para responder a las demandas del contexto contemporáneo."
        )

    return titulo, frase, pregunta, texto_slide2


def main():
    parser = argparse.ArgumentParser(
        description="CREADOR_SLIDE — Genera presentación PPTX de 2 diapositivas: Slide 1 (Portada y Debate) y Slide 2 (Síntesis con palabras clave subrayadas)."
    )
    parser.add_argument("-t", "--titulo", help="Título del Slide 1 (fuente manuscrita Noteworthy y vino tinto).")
    parser.add_argument("-f", "--frase", help="Frase central del Slide 1 (en negrita y mayor tamaño).")
    parser.add_argument("-p", "--pregunta", help="Pregunta de reflexión del Slide 1 dentro del cuadro aceituna.")
    parser.add_argument("-s", "--segundo-texto", "--texto-segundo-slide", help="Texto o ruta de archivo para el Slide 2 (texto didáctico consolidado).")
    parser.add_argument("-t2", "--titulo-slide2", default="Articulación Conceptual y Síntesis", help="Título del Slide 2.")
    parser.add_argument("-o", "--output", default="slide_reflexion.pptx", help="Archivo de salida .pptx.")

    args = parser.parse_args()

    directorio_actual = Path(__file__).resolve().parent

    t_def, f_def, p_def, s2_def = obtener_elementos_por_defecto(directorio_actual)

    titulo = args.titulo or t_def
    frase = args.frase or f_def
    pregunta = args.pregunta or p_def

    # Obtener contenido del Slide 2
    if args.segundo_texto:
        p_candidato = Path(args.segundo_texto)
        if len(args.segundo_texto) < 260 and "\n" not in args.segundo_texto and p_candidato.is_file():
            texto_slide2 = p_candidato.read_text(encoding="utf-8").strip()
        else:
            texto_slide2 = args.segundo_texto.strip()
    else:
        texto_slide2 = s2_def

    frase = limpiar_frase_medio(frase, max_palabras=48)
    n_palabras = contar_palabras(frase)

    ruta_salida = directorio_actual / args.output if not Path(args.output).is_absolute() else Path(args.output)
    if ruta_salida.suffix.lower() != ".pptx":
        ruta_salida = ruta_salida.with_suffix(".pptx")

    print(f"\n🎨 Generando presentación PPTX de 2 Diapositivas en: {ruta_salida.name}...")
    print(f"   ▶ Diapositiva 1:")
    print(f"     • Título: \"{titulo}\" (Manuscrita / Noteworthy, Vino tinto, 1/3 de espacio)")
    print(f"     • Frase Central: {n_palabras} palabras (Mayor tamaño, NEGRITA, entre comillas, sin pregunta)")
    print(f"     • Cuadro Aceituna: Pregunta de reflexión en Azul Marino")
    print(f"   ▶ Diapositiva 2:")
    print(f"     • Título: \"{args.titulo_slide2}\" (Manuscrita / Noteworthy, Vino tinto)")
    print(f"     • Contenido: Párrafo didáctico consolidado con palabras clave SUBRAYADAS")
    print(f"     • Fondo unificado: Hoja cuadriculada técnica")

    archivo_generado = crear_presentacion_pptx(
        ruta_salida,
        titulo,
        frase,
        pregunta,
        texto_slide2,
        titulo_slide2=args.titulo_slide2
    )

    archivo_png_comp = archivo_generado.with_suffix(".png")
    archivo_png_s1 = archivo_generado.parent / f"{archivo_generado.stem}_slide1.png"
    archivo_png_s2 = archivo_generado.parent / f"{archivo_generado.stem}_slide2.png"

    print(f"\n✅ Presentación de 2 diapositivas generada exitosamente:")
    print(f"   📄 Archivo PPTX (2 slides juntos): {archivo_generado}")
    if archivo_png_comp.exists():
        print(f"   🖼️  Previsualización Completa:     {archivo_png_comp}")
    if archivo_png_s1.exists():
        print(f"   🖼️  Previsualización Slide 1:       {archivo_png_s1}")
    if archivo_png_s2.exists():
        print(f"   🖼️  Previsualización Slide 2:       {archivo_png_s2}")


if __name__ == "__main__":
    main()
