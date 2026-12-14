#!/usr/bin/env python3
"""Construye el mazo de proyección de la sesión 2.

Declara qué activos de la guía usa esta sesión y pide el montaje. La máquina común
—extracción de activos, hoja de estilo, teclas y armado del archivo— vive en `mazo.py`,
y el contenido de las diapositivas en `slides_s02.py`: para cambiar una diapositiva se
edita ahí y se vuelve a generar.

    python3 proyectar/construir-slides-s02.py

Salida: proyectar/sesion-02-proyeccion.html
"""

import html as H
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import mazo  # noqa: E402

SALIDA = mazo.RAIZ / "proyectar" / "sesion-02-proyeccion.html"
PANTALLA = 'id="pantalla-s2"'

# Posiciones verificadas contra `modulo-esd527.html`, contadas sobre los SVG de la
# pantalla de la sesión 2. Si la guía cambia de diagramas o de iconos, vuelva a
# enumerarlos antes de tocar estos números.
#
# Los cinco diagramas grandes son los `diagram-wide` de la guía; los demás son los
# iconos de trazo de la familia `.ico`, que heredan el color del componente en que
# viven. Cada bloque tiene además su propio Bernardo, con su pose y su acento.
SVG = {
    # Bernardo, uno por tramo
    "buho_hero": 1,
    "buho_apertura": 3,
    "buho_jornada": 9,
    "buho_b1": 12,
    "buho_b2": 35,
    "buho_b3": 56,
    "buho_b4": 71,
    "buho_cierre": 81,
    "buho_quiebre": 86,
    "buho_cuaderno": 96,
    # Los cinco diagramas
    "capas": 7,
    "relevo": 22,
    "componentes": 25,
    "suelo": 40,
    "digcompedu": 83,
    # Apertura
    "ico_unidad": 2,
    "ico_escenario": 4,
    "ico_jornada": 6,
    # Bloque 1 · Orden
    "ico_desafio1": 13,
    "ico_colega": 15,
    "ico_escriba": 16,
    "ico_silencio": 17,
    "ico_ejecuta": 19,
    "ico_noaclare": 20,
    "ico_ladoalado": 21,
    "ico_vivo": 24,
    "ico_regla": 27,
    "ico_vago": 28,
    "ico_auditable": 29,
    "ico_reescriba": 30,
    "ico_revancha": 31,
    "ico_cosecha1": 32,
    # Bloque 2 · Suelo
    "ico_desafio2": 36,
    "ico_testigo": 37,
    "ico_bunker": 38,
    "ico_notebook": 39,
    "ico_control": 42,
    "ico_autoria": 43,
    "ico_vigencia": 44,
    "ico_evidencia": 45,
    "ico_tres": 46,
    "ico_prueba1": 47,
    "ico_prueba2": 48,
    "ico_prueba3": 49,
    "ico_si": 50,
    "ico_no": 51,
    "ico_decision": 52,
    "ico_cosecha2": 53,
    # Bloque 3 · Freno
    "ico_desafio3": 57,
    "ico_paso1": 58,
    "ico_paso2": 59,
    "ico_studio": 60,
    "ico_filtro": 61,
    "ico_seleccion": 62,
    "ico_paso3": 63,
    "ico_paso4": 64,
    "ico_cita": 65,
    "ico_paso5": 66,
    "ico_guardar": 67,
    "ico_cosecha3": 68,
    # Bloque 4 · Forma
    "ico_desafio4": 72,
    "ico_acabado": 73,
    "ico_pida": 74,
    "ico_lista": 76,
    "ico_trampa": 77,
    "ico_rigor": 78,
    "ico_veredicto": 79,
    "ico_par": 80,
    # Cierre
    "ico_digcomp": 82,
    "ico_quiebre": 85,
    "ico_blindaje": 87,
    "ico_inversion": 88,
    "ico_limite": 89,
    "ico_rendimiento": 90,
}

# Las siete instrucciones se toman del propio `<pre class="prompt">` de la guía y no
# se vuelven a escribir aquí: así ni una coma puede separarse de lo que el participante
# tiene en su pantalla.
PROMPTS = {
    "conexiones": "s2-prompt-conexiones",
    "ensenar": "s2-prompt-ensenar",
    "preguntas": "s2-prompt-preguntas",
    "respuestas": "s2-prompt-respuestas",
    "sesion": "s2-prompt-sesion",
    "kit": "s2-prompt-kit",
    "material": "s2-forma-prompt-material",
}


def instrucciones(html):
    """El texto literal de cada `<pre class="prompt">` de la guía, por su id."""
    crudos = dict(
        re.findall(r'<pre class="prompt" id="([^"]+)">([\s\S]*?)</pre>', html)
    )
    fuera = [i for i in PROMPTS.values() if i not in crudos]
    if fuera:
        sys.exit(f"La guía ya no tiene estas instrucciones: {', '.join(fuera)}")
    return {
        nombre: H.escape(H.unescape(re.sub(r"<[^>]+>", "", crudos[ident])).strip())
        for nombre, ident in PROMPTS.items()
    }


def corregir_relevo(svg):
    """Separa los dos rótulos de la tercera escena del diagrama del relevo.

    En la guía están centrados en x=556 y x=660 a 13,5 px: «la ejecutó el colega» mide
    más que el hueco que le queda, de modo que pisa a «la ejecutó usted» y se sale por
    la derecha del lienzo de 720. Es un defecto del diagrama, no de la escala, y se ve
    igual en la guía impresa. Aquí se corrige para proyectar; conviene arreglarlo
    también en `clases-html`.
    """
    arreglo = (
        ('font-size="13.5" font-weight="600" text-anchor="middle" x="556" y="144"',
         'font-size="11.5" font-weight="600" text-anchor="middle" x="552" y="144"'),
        ('font-size="13.5" font-weight="600" text-anchor="middle" x="660" y="144"',
         'font-size="11.5" font-weight="600" text-anchor="middle" x="664" y="144"'),
    )
    for viejo, nuevo in arreglo:
        if viejo not in svg:
            sys.exit("El diagrama del relevo cambió: revise `corregir_relevo`.")
        svg = svg.replace(viejo, nuevo)
    return svg


def construir():
    html = mazo.leer_guia()
    svgs = mazo.indice_svg(html, desde=PANTALLA)

    activos = {nombre: svgs[i] for nombre, i in SVG.items()}
    activos["relevo"] = corregir_relevo(activos["relevo"])
    activos["logo"] = mazo.logotipo(html)
    activos["prompt"] = instrucciones(html)

    from slides_s02 import CSS_S2, diapositivas  # noqa: E402

    mazo.montar(
        diapositivas(activos),
        salida=SALIDA,
        titulo="ESD 527 · Sesión 2 · proyección",
        clave="s2p",
        html=html,
        css_extra=CSS_S2,
    )


if __name__ == "__main__":
    construir()
