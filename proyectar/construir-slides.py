#!/usr/bin/env python3
"""Construye el mazo de proyección de la sesión 1.

Declara qué activos de la guía usa esta sesión y pide el montaje. La máquina común
—extracción de activos, hoja de estilo del mazo, teclas y armado del archivo— vive en
`mazo.py`, y el contenido de las diapositivas en `slides_s01.py`: para cambiar una
diapositiva se edita ahí y se vuelve a generar.

    python3 proyectar/construir-slides.py

Salida: proyectar/sesion-01-proyeccion.html
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import mazo  # noqa: E402

SALIDA = mazo.RAIZ / "proyectar" / "sesion-01-proyeccion.html"

# Posiciones verificadas contra `modulo-esd527.html`, contadas sobre los SVG que
# aparecen antes de la pantalla de la sesión 2. Si la guía cambia de diagramas, vuelva
# a enumerarlos antes de tocar estos números.
SVG = {
    "buho": 9,
    "ico_delega": 10,
    "ico_protege": 11,
    "crit_etico": 12,
    "crit_didactico": 13,
    "crit_tecnologico": 14,
    "hero_s1": 15,
    "sala": 19,
    "regla_mesa": 21,
    "regla_voz": 22,
    "regla_cambio": 23,
    "ia_participante": 24,
    "diana": 28,
    "intercambio": 30,
    "estrategia_proceso": 32,
    "estrategia_defensa": 33,
    "estrategia_contexto": 34,
    "estrategia_reflexion": 35,
    "estrategia_declarado": 36,
    "digcompedu": 38,
    "mochila_fuente": 44,
    "mochila_catedra": 45,
    "mochila_caso": 46,
}


def construir():
    html = mazo.leer_guia()
    svgs = mazo.indice_svg(html, hasta='id="pantalla-s2"')

    activos = {nombre: svgs[i] for nombre, i in SVG.items()}
    activos["foto"] = mazo.retrato(html)
    activos["logo"] = mazo.logotipo(html)

    from slides_s01 import diapositivas  # noqa: E402

    mazo.montar(
        diapositivas(activos),
        salida=SALIDA,
        titulo="ESD 527 · Sesión 1 · proyección",
        clave="s1p",
        html=html,
    )


if __name__ == "__main__":
    construir()
