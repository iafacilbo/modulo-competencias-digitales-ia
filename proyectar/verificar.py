#!/usr/bin/env python3
"""Comprueba un mazo de proyección antes de llevarlo al aula.

No juzga el contenido: comprueba lo que, si falla, deja al docente parado delante de la
sala. El cronograma sobre todo, que es lo que hace ejecutable un mazo.

    python3 proyectar/verificar.py sesion-02-proyeccion.html 240

El segundo argumento son los minutos de la jornada. Sin él no se revisa el cronograma.
"""

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent


def secciones(html):
    return re.findall(r'<section class="([^"]*)" id="dia-(\d+)" data-dur="([^"]*)">'
                      r'([\s\S]*?)</section>', html)


def minutos(pie):
    """El tramo «min 08–19» del pie, en números. Devuelve None si no lo lleva."""
    m = re.search(r'min (\d+)[–-](\d+)', pie)
    return (int(m.group(1)), int(m.group(2))) if m else None


def verificar(ruta, total=None):
    html = ruta.read_text(encoding="utf-8")
    dias = secciones(html)
    fallas, avisos = [], []

    if not dias:
        sys.exit(f"{ruta.name}: no se reconoce ninguna diapositiva.")

    # ── Lo que rompe la clase si falla ────────────────────────────────────────
    ids = set(re.findall(r'id="([^"]+)"', html))
    for destino in re.findall(r'data-copiar="([^"]+)"', html):
        if destino not in ids:
            fallas.append(f"el botón de copiar apunta a «{destino}», que no existe")

    for campo in re.findall(r'<textarea[^>]*>', html):
        vivo = re.search(r'data-vivo="([^"]+)"', campo)
        eco = re.search(r'data-eco="([^"]+)"', campo)
        if vivo and not eco:
            fallas.append(f"el campo «{vivo.group(1)}» se guarda pero no se sincroniza")
        if vivo and eco and vivo.group(1) != eco.group(1):
            fallas.append(f"el campo «{vivo.group(1)}» hace eco de otro nombre")

    if 'data-clave=' not in html:
        fallas.append("el lienzo no declara su cajón de almacenamiento")

    for clases, n, dur, cuerpo in dias:
        if not re.sub(r"<[^>]+>", "", cuerpo).strip():
            fallas.append(f"la diapositiva {n} no tiene texto")

    # ── El cronograma ─────────────────────────────────────────────────────────
    tramos, suma = [], 0
    for clases, n, dur, cuerpo in dias:
        if "respaldo" in clases:
            continue
        suma += float(dur or 0)
        r = minutos(cuerpo)
        if r:
            tramos.append((int(n), r))

    for (na, (ia, fa)), (nb, (ib, fb)) in zip(tramos, tramos[1:]):
        if ib < ia:
            fallas.append(f"la diapositiva {nb} retrocede en el reloj ({ib} tras {ia})")
        if ia > fa or ib > fb:
            fallas.append(f"la diapositiva {nb} tiene un tramo invertido")
        if ib > fa:
            avisos.append(f"entre la {na} y la {nb} quedan {ib - fa} min sin diapositiva")

    if tramos:
        primero, ultimo = tramos[0][1][0], max(f for _, (_, f) in tramos)
        if primero != 0:
            avisos.append(f"la jornada no arranca en el minuto 0 sino en el {primero}")
        if total and ultimo != total:
            fallas.append(f"la jornada termina en el minuto {ultimo} y no en {total}")

    # ── Informe ───────────────────────────────────────────────────────────────
    recorrido = [d for d in dias if "respaldo" not in d[0]]
    print(f"{ruta.name} · {len(recorrido)} diapositivas en el recorrido, "
          f"{len(dias) - len(recorrido)} de respaldo")
    print(f"  cronómetros: {suma:.0f} min repartidos en "
          f"{sum(1 for d in recorrido if float(d[2] or 0))} diapositivas")
    if total:
        print(f"  jornada: minuto 0 al {max(f for _, (_, f) in tramos)} de {total}")
    print(f"  campos en vivo: {len(re.findall(r'data-vivo=', html))} · "
          f"botones de copiar: {len(re.findall(r'data-copiar=', html))}")
    for a in avisos:
        print(f"  aviso · {a}")
    for f in fallas:
        print(f"  FALLA · {f}")
    return not fallas


if __name__ == "__main__":
    archivo = AQUI / (sys.argv[1] if len(sys.argv) > 1 else "sesion-02-proyeccion.html")
    tope = int(sys.argv[2]) if len(sys.argv) > 2 else None
    sys.exit(0 if verificar(archivo, tope) else 1)
