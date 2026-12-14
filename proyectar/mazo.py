#!/usr/bin/env python3
"""Máquina común de los mazos de proyección del módulo ESD 527.

No contiene contenido de ninguna sesión: contiene lo que las seis comparten. De la guía
del estudiante extrae las tipografías en base64, el sistema de estilos, los filtros de
trazo, el retrato del docente, el logotipo de la UCB y los diagramas SVG; monta con todo
eso un archivo autocontenido de 16:9 que se abre con doble clic.

Cada sesión aporta dos cosas y nada más: su lista de diapositivas (un módulo
`slides_sNN.py`) y su constructor (`construir-slides*.py`), que declara qué activos de la
guía usa y cómo se llama la salida.

La escala es lo único que cambia respecto de la guía: la distancia de lectura es de ocho
metros, no de cincuenta centímetros.
"""

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FUENTE = RAIZ / "clases-html" / "modulo-esd527.html"


# ── Extracción de activos de la guía ───────────────────────────────────────────

def leer_guia(fuente=FUENTE):
    if not fuente.exists():
        sys.exit(f"No se encuentra {fuente}")
    return fuente.read_text(encoding="utf-8")


def css_de_la_guia(html):
    """El bloque <style> completo: tipografías en base64 más el sistema visual."""
    bloques = re.findall(r"<style[^>]*>([\s\S]*?)</style>", html)
    if not bloques:
        sys.exit("La guía no tiene bloque <style>.")
    return "\n".join(bloques)


def filtros_de_trazo(html):
    """El <svg class="sk-defs"> con skRough y skRoughFino, que usan los diagramas."""
    i = html.find('class="sk-defs"')
    if i < 0:
        sys.exit("No se encuentran los filtros de trazo.")
    ini = html.rfind("<svg", 0, i)
    fin = html.find("</svg>", i) + len("</svg>")
    return html[ini:fin]


def retrato(html):
    """La etiqueta <img> del retrato del docente, tal como está en la portada."""
    m = re.search(r'<img[^>]*class="pt-foto"[^>]*>', html) or \
        re.search(r'<img[^>]*pt-foto[^>]*>', html)
    if not m:
        sys.exit("No se encuentra el retrato del docente.")
    return m.group(0)


def logotipo(html):
    """La tarjeta blanca con el logotipo de la UCB, tal como está en la portada."""
    i = html.find('<div class="pt-logo">')
    if i < 0:
        sys.exit("No se encuentra el logotipo de la UCB.")
    return html[i:html.find("</div>", i) + len("</div>")]


def indice_svg(html, desde=None, hasta=None):
    """Todos los SVG del tramo pedido de la guía, en orden de aparición.

    `desde` y `hasta` son subcadenas de la guía, no posiciones: así el índice sigue
    valiendo cuando la guía crece por arriba. Sin argumentos devuelve el archivo entero.
    """
    ini = 0 if desde is None else html.find(desde)
    fin = len(html) if hasta is None else html.find(hasta)
    if ini < 0 or fin < 0:
        sys.exit(f"No se encuentra el tramo pedido de la guía ({desde} → {hasta}).")
    piezas = []
    for m in re.finditer(r"<svg\b", html[ini:fin]):
        a = ini + m.start()
        piezas.append(html[a:html.find("</svg>", a) + len("</svg>")])
    return piezas


# ── Piezas de composición que usan todas las sesiones ──────────────────────────

def ic(svg, color=""):
    """Un icono de trazo de la guía, al tamaño de proyección."""
    return f'<span class="ic {color}">{svg}</span>'


def buho(svg, tam=None, acento=None):
    """El envoltorio lleva también la clase `.buho` de la guía: ahí viven el plumaje,
    el pico dorado y el halo de papel. Sin ella el dibujo sale negro, porque sus
    rellenos son variables declaradas en esa regla.

    Sin `tam` se posa en la esquina superior derecha de la diapositiva; con `tam` va
    en el flujo del texto, al tamaño que se le pida. `acento` toma el color de la
    sección en el iris y en la utilería, como en la guía.
    """
    ac = f" buho--{acento}" if acento else ""
    if tam:
        return f'<div class="buho{ac}" style="--b-size:{tam}px">{svg}</div>'
    return f'<div class="buho mascota{ac}">{svg}</div>'


# ── Hoja de estilo del mazo ────────────────────────────────────────────────────
# Va después del CSS de la guía y lo vence donde hace falta.

CSS_MAZO = r"""
/* ══ Mazo de proyección · ESD 527 sesión 1 ══════════════════════════════════ */

html,body{margin:0;padding:0;height:100%;overflow:hidden;background:#1A1024;}
body{background-image:none;}

/* El lienzo se centra con posición absoluta y no con una rejilla: una rejilla
   centrada alinea al inicio cuando el hijo es más ancho que el contenedor, y en un
   proyector de 1024 px eso corta la diapositiva por la derecha. */
#escenario{position:fixed;inset:0;overflow:hidden;background:#1A1024;}
#mazo{position:absolute;left:50%;top:50%;width:1280px;height:720px;
 transform-origin:center center;transform:translate(-50%,-50%);
 box-shadow:0 30px 90px rgba(0,0,0,.55);}

.dia{position:absolute;inset:0;background:var(--paper);color:var(--ink);
 background-image:radial-gradient(var(--punto) 1.15px,transparent 1.15px);
 background-size:26px 26px;
 padding:50px 70px 76px;box-sizing:border-box;
 display:flex;flex-direction:column;justify-content:center;gap:26px;
 opacity:0;visibility:hidden;transition:opacity .22s ease;}
.dia.viva{opacity:1;visibility:visible;}
#mazo.negro .dia{opacity:0;}

/* ── Las tres voces, recalibradas para proyectar ── */
.dia :where(p),.dia :where(li){font-family:var(--prosa);font-size:33px;line-height:1.46;
 margin:0;max-width:46ch;}
.k{font-family:var(--ui);font-weight:600;font-size:21px;letter-spacing:.13em;
 text-transform:uppercase;color:var(--purple);margin:0;max-width:none;}
.k b{color:var(--copper);font-weight:600;}
.t{font-family:var(--hand);font-weight:800;font-style:italic;color:var(--plum);
 font-size:84px;line-height:.98;margin:0;letter-spacing:-.01em;max-width:none;}
.t.chica{font-size:70px;}
.t.grande{font-size:112px;}
.sub{font-family:var(--prosa);font-size:33px;line-height:1.46;color:var(--muted);
 max-width:46ch;margin:0;}
.lead{font-size:36px;line-height:1.42;}
.nota{font-family:var(--prosa);font-size:26px;line-height:1.42;color:var(--muted);
 max-width:58ch;}
.dia strong{font-weight:700;color:var(--plum);}
.dia em{font-style:italic;}
.hand{font-family:var(--hand);font-weight:800;font-style:italic;color:var(--plum);}

/* ── Composiciones ── */
.fila{display:flex;gap:32px;align-items:center;}
.fila.arriba{align-items:flex-start;}
.col{display:flex;flex-direction:column;gap:18px;min-width:0;}
.centrada{text-align:center;align-items:center;justify-content:center;}
.centrada :where(p),.centrada .sub{margin-inline:auto;}
.ancha :where(p),.ancha li{max-width:none;}

/* ── Tarjetas ── */
.tj{background:var(--white);border:2.6px solid var(--trazo);border-radius:var(--r-a);
 box-shadow:6px 7px 0 rgba(48,32,63,.14);padding:24px 28px;box-sizing:border-box;
 display:flex;flex-direction:column;gap:10px;}
.tj:nth-child(2n){border-radius:var(--r-b);}
.tj:nth-child(3n){border-radius:var(--r-c);}
.tj:nth-child(4n){border-radius:var(--r-d);}
.tj h3{font-family:var(--hand);font-weight:800;font-style:italic;font-size:38px;
 color:var(--plum);margin:0;line-height:1.05;}
.tj p{font-size:27px;line-height:1.38;color:var(--ink);max-width:40ch;}
.tj.lima{background:var(--lime);border-color:var(--plum);}
.tj.acero{background:var(--bruma);border-color:var(--acero);}
.tj.acero h3{color:var(--acero);}
.tj.cobre{background:var(--peach);border-color:var(--copper);}
.tj.cobre h3{color:var(--copper);}
.tj.menta{background:var(--mint);border-color:var(--teal);}
.tj.menta h3{color:var(--teal);}
.tj.lavanda{background:var(--lavender);border-color:var(--purple);}
.cifra{font-family:var(--hand);font-weight:800;font-style:italic;font-size:46px;
 line-height:.9;color:var(--purple);opacity:.45;max-width:none;}
.tj.menta .cifra{color:var(--teal);}
.tj.cobre .cifra{color:var(--copper);}
.tj.acero .cifra{color:var(--acero);}
.rej{display:grid;gap:26px;}
.rej.c2{grid-template-columns:1fr 1fr;}
.rej.c3{grid-template-columns:repeat(3,1fr);}
.rej.c5{grid-template-columns:repeat(5,1fr);}
.rej.c5 .tj{padding:18px 18px 20px;}
.rej.c5 h3{font-size:27px;}
.rej.c5 p{font-size:21px;line-height:1.32;max-width:none;}

/* ── Diapositivas densas: las que llevan figura y tarjetas a la vez ── */
.dia.densa{gap:18px;}
.dia.densa :where(p){font-size:28px;line-height:1.38;}
.dia.densa .lead{font-size:30px;}
.dia.densa .nota{font-size:22px;}
.dia.densa .tj{padding:17px 21px;gap:7px;}
.dia.densa .tj p{font-size:23px;line-height:1.32;}
.dia.densa .tj h3{font-size:30px;}
.dia.densa .ic{width:44px;height:44px;}
.dia.densa .pie{font-size:20px;}

/* ── Iconos y diagramas heredados de la guía ── */
.dia .diagram-narrow{display:none!important;}
.dia .diagram-wide{display:block!important;width:100%;height:auto;max-width:none;}
.dia svg{max-width:100%;}
.ic{width:54px;height:54px;flex:0 0 auto;color:var(--purple);}
.ic svg{width:100%;height:100%;display:block;}
.ic.acero{color:var(--acero);}
.ic.cobre{color:var(--copper);}
.ic.teal{color:var(--teal);}
.fig{display:flex;justify-content:center;align-items:center;}
.fig svg{height:auto;}
.pie{font-family:var(--prosa);font-size:22px;color:var(--muted);text-align:center;
 max-width:60ch;margin:6px auto 0;}

/* ── El retrato de la portada, a escala de proyección ── */
.dia .pt-foto{width:230px;height:230px;border-width:4px;}

/* ── Bernardo ── */
/* El envoltorio lleva también la clase `.buho` de la guía: ahí viven el plumaje,
   el pico dorado, el disco de la cara y el halo de papel. Sin ella el dibujo sale
   negro, porque sus rellenos son variables declaradas en esa regla. */
.mascota{position:absolute;right:58px;top:34px;z-index:7;--b-size:116px;}
.mascota.grande{--b-size:184px;}
.dia.uva .mascota,.dia.plancha .mascota{--halo:rgba(255,253,249,.92);}

/* ── La escala del barómetro ── */
.escala{width:860px;margin:0 auto;}
.escala-rot{display:flex;justify-content:space-between;font-family:var(--ui);
 font-weight:600;font-size:20px;color:var(--muted);letter-spacing:.04em;
 width:860px;margin:10px auto 0;}

/* ── La afirmación, que es la diapositiva más simple y la más exigente ── */
.dia.afirmacion{justify-content:center;gap:46px;padding:60px 90px;}
.af-n{font-family:var(--ui);font-weight:600;font-size:21px;letter-spacing:.16em;
 text-transform:uppercase;color:var(--copper);text-align:center;}
.af-t{font-family:var(--hand);font-weight:800;font-style:italic;color:var(--plum);
 font-size:80px;line-height:1.08;text-align:center;max-width:26ch;margin:0 auto;
 text-wrap:balance;}
.af-t.corta{font-size:94px;}

/* ── La instrucción que se le pega a la máquina ── */
.instruccion{background:var(--bruma);border:2.6px solid var(--acero);
 border-radius:var(--r-c);padding:22px 26px;font-family:var(--mono);font-size:21px;
 line-height:1.52;color:#102F43;white-space:pre-wrap;max-width:none;box-sizing:border-box;}
.instruccion b{font-weight:400;background:var(--lime);padding:0 4px;}

/* ── Plantillas que se completan ── */
.plantilla{font-family:var(--hand);font-weight:800;font-style:italic;font-size:42px;
 line-height:1.42;color:var(--plum);background:var(--white);
 border:2.6px solid var(--trazo);border-radius:var(--r-b);
 box-shadow:6px 7px 0 rgba(48,32,63,.14);padding:28px 34px;max-width:none;}
.plantilla .hueco{display:inline-block;min-width:3.2em;border-bottom:3px solid var(--copper);
 vertical-align:-2px;}
.plantilla .campo{color:var(--copper);}

/* ── Campos que se escriben sobre la pantalla proyectada ── */
.vivo{font-family:var(--hand);font-weight:800;font-style:italic;font-size:40px;
 line-height:1.3;color:var(--plum);background:var(--white);
 border:2.6px dashed var(--purple);border-radius:var(--r-c);padding:20px 24px;
 width:100%;box-sizing:border-box;resize:none;outline:none;}
.vivo:focus{border-style:solid;border-color:var(--copper);
 box-shadow:5px 6px 0 rgba(161,61,47,.16);}
.vivo.lista{font-family:var(--prosa);font-weight:400;font-style:normal;font-size:26px;
 line-height:1.45;}
.vivo::placeholder{color:#B4A8C2;}

/* ── Botones ── */
.boton{font-family:var(--ui);font-weight:600;font-size:20px;color:var(--white);
 background:var(--acero);border:2.6px solid #102F43;border-radius:var(--r-btn);
 padding:12px 22px;box-shadow:3px 3px 0 #102F43;cursor:pointer;align-self:flex-start;}
.boton:active{transform:translate(3px,3px);box-shadow:0 0 0;}
.boton.ok{background:var(--teal);border-color:#15382F;box-shadow:3px 3px 0 #15382F;}

/* ── Dos columnas idénticas, con revelado ── */
.paso{opacity:0;transition:opacity .3s ease;}
.paso.vista{opacity:1;}

/* ── Distintivos ── */
.chapa{font-family:var(--ui);font-weight:600;font-size:19px;letter-spacing:.1em;
 text-transform:uppercase;border-radius:var(--r-pill);padding:7px 16px;
 border:2.2px solid currentColor;display:inline-flex;align-items:center;gap:8px;}
.chapa.con{background:var(--acero);color:var(--white);border-color:#102F43;}
.chapa.sin{background:transparent;color:var(--acero);}
.chapa.dur{color:var(--plum);background:var(--white);}

/* ── Cronómetro y pausas ── */
.dia.uva .reloj-grande{color:var(--lime);}
.reloj-grande{font-family:var(--ui);font-weight:600;font-size:150px;color:var(--plum);
 letter-spacing:.02em;line-height:1;font-variant-numeric:tabular-nums;}

/* ── Pie ── */
.pie-dia{position:absolute;left:76px;right:76px;bottom:30px;display:flex;
 align-items:center;justify-content:space-between;gap:20px;
 font-family:var(--ui);font-weight:600;font-size:17px;color:var(--muted);
 letter-spacing:.05em;}
.pie-dia .tramo{color:var(--purple);}
.pie-dia .der{display:flex;align-items:center;gap:16px;}
.crono:empty{display:none;}
.crono{font-variant-numeric:tabular-nums;color:var(--plum);background:var(--white);
 border:2.2px solid var(--line);border-radius:var(--r-pill);padding:4px 12px;}
.crono.corriendo{border-color:var(--teal);color:var(--teal);}
.crono.poco{border-color:var(--copper);color:var(--copper);}
.crono.cero{background:var(--copper);color:var(--white);border-color:var(--copper);}
.barra{position:absolute;left:0;right:0;bottom:0;height:7px;background:rgba(48,32,63,.09);}
.barra i{display:block;height:100%;background:var(--lime);
 border-right:2px solid var(--plum);transition:width .22s ease;}

.dia.limpia .pie-dia,.dia.limpia .barra{display:none;}

/* ── Fondo de uva: el de la portada de la guía, sin retocar ── */
.dia.uva,.dia.plancha{
 background-color:var(--uva-2);
 background-image:
  radial-gradient(rgba(226,201,250,.17) 1.25px,transparent 1.25px),
  linear-gradient(168deg,var(--uva-1) 0%,var(--uva-2) 46%,var(--uva-3) 100%);
 background-size:23px 23px,auto;
 color:var(--uva-clara);
}
.dia.uva .t{color:#FFFFFF;text-shadow:3px 4px 0 rgba(20,10,31,.35);}
.dia.uva .k{color:var(--lime);}
.dia.uva .k b{color:#FFFFFF;}
.dia.uva :where(p),.dia.uva .sub{color:var(--uva-clara);}
.dia.uva strong,.dia.uva b{color:#FFFFFF;}
.dia.uva .nota{color:#C9B6E2;}
.dia.uva .pie-dia{color:#A595BA;}
.dia.uva .pie-dia .tramo{color:var(--lime);}
.dia.uva .crono{background:rgba(255,255,255,.09);border-color:#6B5287;color:#EDE4F7;}
.dia.uva .barra{background:rgba(255,255,255,.14);}
.dia.uva .tj,.dia.plancha .tj{box-shadow:8px 9px 0 rgba(20,10,31,.42);}
.dia.plancha .tj :where(p){color:var(--ink);}
.dia.plancha .tj .t{text-shadow:none;}
/* Dentro de una tarjeta clara, el texto vuelve a ser de papel: ni la sombra del
   titular ni el blanco de los realces del fondo uva tienen nada que hacer ahí. */
.dia.uva .tj .t,.dia.uva .tj blockquote{text-shadow:none;}
.dia.uva .tj :where(p){color:var(--ink);}
.dia.uva .tj strong,.dia.uva .tj b{color:var(--plum);}
.dia.uva .sub b{color:var(--lime);}

/* La tira lima: la instrucción que se lee desde la puerta */
.tira{align-self:flex-start;border:2.4px dashed var(--lime);border-radius:var(--r-btn);
 padding:12px 22px;color:var(--lime);font-family:var(--ui);font-weight:600;font-size:23px;
 line-height:1.4;max-width:none;}

/* El subrayado lima dibujado a mano del titular de la portada */
.sublima{display:inline-block;width:fit-content;padding-bottom:.06em;
 background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 300 14' preserveAspectRatio='none'><path d='M3 9C58 3 122 11 180 5c44-4 88 4 117 1' fill='none' stroke='%23E2F2AC' stroke-width='9' stroke-linecap='round'/></svg>") no-repeat left bottom/100% .26em;}

/* La afirmación del barómetro, sobre uva: es el único momento en que la sala entera
   levanta la vista hacia una sola frase, y esa frase es la voz del módulo. */
.dia.uva .af-n{color:var(--lime);}
.dia.uva .af-t{color:#FFFFFF;text-shadow:3px 4px 0 rgba(20,10,31,.35);}
.dia.uva .vivo{background:#FFFFFF;color:var(--plum);border-color:var(--lime);}
.dia.uva .vivo:focus{border-color:#FFFFFF;box-shadow:5px 6px 0 rgba(20,10,31,.40);}
.dia.uva .vivo::placeholder{color:#AB9EBA;}

/* El momento de la máquina: acero sobre bruma, que es el oficio de esa familia.
   La diapositiva entera cambia de aire cuando entra la inteligencia artificial. */
.dia.maquina{
 background-color:var(--bruma);
 background-image:radial-gradient(rgba(28,93,133,.17) 1.2px,transparent 1.2px);
 background-size:26px 26px;
}
.dia.maquina .k{color:var(--acero);}
.dia.maquina .t{color:#10354C;}
.dia.maquina .instruccion{background:#FFFFFF;box-shadow:6px 7px 0 rgba(16,47,67,.18);}
.dia.maquina .pie-dia .tramo{color:var(--acero);}
.dia.maquina .barra i{background:var(--acero);border-right-color:#10354C;}

/* El resaltador, a escala de proyección. Sobre uva el texto es claro, y sobre el
   lima desaparecería: dentro del resaltador vuelve a ser tinta. */
.dia mark{padding:.04em .3em;}
.dia.uva mark,.dia.plancha mark{color:var(--plum);}

/* El logotipo institucional sobre papel blanco */
.dia .pt-logo{box-shadow:7px 8px 0 var(--uva-sombra);}
.dia .pt-logo img{width:188px;}
.dia .pt-logo.chico img{width:150px;}

/* ── Fondo lavanda: para la diapositiva que es, sobre todo, una figura ── */
.dia.lavanda{
 background-color:var(--lavender);
 background-image:radial-gradient(rgba(104,67,143,.22) 1.2px,transparent 1.2px);
 background-size:26px 26px;
}
.dia.lavanda .tj{box-shadow:8px 9px 0 rgba(104,67,143,.22);}

/* ── Plancha de capítulo, para las portadas de acto ── */
.dia.plancha{color:var(--lavender);}
.dia.plancha .t{color:var(--white);}
.dia.plancha .k{color:var(--lilac);}
.dia.plancha :where(p){color:var(--lavender);}
.dia.plancha .sub{color:#CDBEE0;}
.dia.plancha .pie-dia{color:#9C8CB0;}
.dia.plancha .pie-dia .tramo{color:var(--lilac);}
.dia.plancha .crono{background:rgba(255,255,255,.08);border-color:#5A4571;color:var(--lavender);}
.dia.plancha .numeral{font-family:var(--hand);font-weight:800;font-style:italic;
 font-size:200px;line-height:.8;color:rgba(215,183,242,.22);}
.dia.plancha .chapa.sin{color:var(--lilac);}
.dia.plancha .barra{background:rgba(255,255,255,.12);}

/* ── Respaldo ── */
.dia.respaldo .k{color:var(--copper);}

/* ── Ayuda de teclas ── */
#ayuda{position:fixed;inset:0;background:rgba(26,16,36,.93);color:#EDE6F5;
 display:none;place-items:center;z-index:50;font-family:var(--ui);}
#ayuda.viva{display:grid;}
#ayuda table{border-collapse:collapse;font-size:19px;}
#ayuda td{padding:9px 20px;border-bottom:1px solid rgba(255,255,255,.12);}
#ayuda kbd{font-family:var(--mono);background:rgba(255,255,255,.12);border-radius:5px;
 padding:3px 9px;}
#ayuda h2{font-family:var(--hand);font-style:italic;font-size:40px;margin:0 0 18px;}
#salto{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);z-index:60;
 font-family:var(--hand);font-style:italic;font-weight:800;font-size:90px;color:#fff;
 background:rgba(26,16,36,.9);border-radius:24px;padding:16px 44px;display:none;}
#salto.viva{display:block;}

@media print{
 html,body{overflow:visible;background:#fff;}
 #escenario{position:static;display:block;}
 #mazo{position:static;width:auto;height:auto;transform:none!important;box-shadow:none;}
 .dia{position:static;opacity:1!important;visibility:visible!important;
  page-break-after:always;height:720px;border:1px solid #999;margin-bottom:12px;}
}
"""


# ── Guion de teclas ────────────────────────────────────────────────────────────

JS_MAZO = r"""
(function(){
 var mazo=document.getElementById('mazo');
 var dias=[].slice.call(document.querySelectorAll('.dia'));
 var barras=[].slice.call(document.querySelectorAll('.barra i'));
 var actual=0, paso=0, tecleo='', tecleoT=null;
 var crono=null, cronoQueda=0, cronoDia=-1;

 function escalar(){
  var v=window.visualViewport,
      an=(v&&v.width)||window.innerWidth||document.documentElement.clientWidth,
      al=(v&&v.height)||window.innerHeight||document.documentElement.clientHeight;
  mazo.style.transform='translate(-50%,-50%) scale('+Math.min(an/1280,al/720)+')';
 }
 /* Un proyector cambia la resolución de la pantalla sin que medie un `resize`
    fiable: se vigila también la caja del documento y la entrada a pantalla
    completa. Sin esto el mazo se proyecta a 1280 fijos y se corta por la derecha. */
 window.addEventListener('resize',escalar);
 window.addEventListener('orientationchange',escalar);
 document.addEventListener('fullscreenchange',escalar);
 document.addEventListener('webkitfullscreenchange',escalar);
 if(window.visualViewport) window.visualViewport.addEventListener('resize',escalar);
 if(window.ResizeObserver) new ResizeObserver(escalar).observe(document.documentElement);
 escalar(); requestAnimationFrame(escalar); setTimeout(escalar,300);
 /* Red de seguridad: hay proyectores y adaptadores que cambian la resolución sin
    emitir ningún evento. Medio segundo de comprobación cuesta nada y evita que la
    clase empiece con el mazo cortado por la derecha. */
 var ultAn=0, ultAl=0;
 setInterval(function(){
  var v=window.visualViewport,
      an=(v&&v.width)||window.innerWidth,
      al=(v&&v.height)||window.innerHeight;
  if(an!==ultAn||al!==ultAl){ultAn=an;ultAl=al;escalar();}
 },500);

 function pasos(i){return [].slice.call(dias[i].querySelectorAll('.paso'));}

 function pintar(){
  dias.forEach(function(d,i){d.classList.toggle('viva',i===actual);});
  pasos(actual).forEach(function(p,i){p.classList.toggle('vista',i<paso);});
  var vis=dias.filter(function(d){return !d.classList.contains('respaldo');}).length;
  barras.forEach(function(b,i){
   var d=dias[i];
   b.style.width=(d.classList.contains('respaldo')?100:((actual+1)/vis*100))+'%';
  });
  pintarCrono();
  try{location.hash='d'+(actual+1);}catch(e){}
 }

 function ir(i,alFinal){
  if(i<0||i>=dias.length) return;
  actual=i;
  paso=alFinal?pasos(i).length:0;
  pararCrono();
  pintar();
 }
 function avanzar(){
  if(paso<pasos(actual).length){paso++;pintar();return;}
  ir(actual+1,false);
 }
 function retroceder(){
  if(paso>0){paso--;pintar();return;}
  ir(actual-1,true);
 }

 /* ── Cronómetro: cuenta regresiva de la duración de la diapositiva ── */
 function fmt(s){
  var m=Math.floor(Math.abs(s)/60),r=Math.abs(s)%60;
  return (s<0?'+':'')+m+':'+(r<10?'0':'')+r;
 }
 function pintarCrono(){
  dias.forEach(function(d,i){
   var c=d.querySelector('.crono'); if(!c) return;
   var dur=parseFloat(d.getAttribute('data-dur')||'0');
   if(i===cronoDia){
    c.textContent=fmt(cronoQueda);
    c.className='crono '+(cronoQueda<0?'cero':(cronoQueda<60?'poco':'corriendo'));
   }else{
    c.textContent=dur?(dur+' min'):'';
    c.className='crono';
   }
   var g=d.querySelector('.reloj-grande');
   if(g){g.textContent=(i===cronoDia)?fmt(cronoQueda):fmt(dur*60);}
  });
 }
 function pararCrono(){ if(crono){clearInterval(crono);crono=null;} }
 function alternarCrono(){
  var dur=parseFloat(dias[actual].getAttribute('data-dur')||'0');
  if(crono&&cronoDia===actual){pararCrono();pintarCrono();return;}
  if(cronoDia!==actual||cronoQueda===0){cronoQueda=Math.round(dur*60);}
  cronoDia=actual; pararCrono();
  crono=setInterval(function(){cronoQueda--;pintarCrono();},1000);
  pintarCrono();
 }

 /* ── Campos que se escriben sobre la pantalla ── */
 var CLAVE=(mazo.getAttribute('data-clave')||'mazo')+'.';
 function guardar(k,v){try{localStorage.setItem(CLAVE+k,v);}catch(e){}}
 function leer(k){try{return localStorage.getItem(CLAVE+k)||'';}catch(e){return '';}}
 function sincronizar(k,v){
  [].slice.call(document.querySelectorAll('[data-eco="'+k+'"]')).forEach(function(e){
   if(e.tagName==='TEXTAREA'||e.tagName==='INPUT'){ if(e.value!==v) e.value=v; }
   else e.textContent=v||e.getAttribute('data-vacio')||'';
  });
 }
 [].slice.call(document.querySelectorAll('[data-vivo]')).forEach(function(c){
  var k=c.getAttribute('data-vivo');
  c.value=leer(k);
  c.addEventListener('input',function(){guardar(k,c.value);sincronizar(k,c.value);});
 });
 /* Los ecos se enumeran del documento y no de una lista escrita a mano: una
    diapositiva nueva con `data-eco` queda sincronizada sin tocar el guion. */
 var ecos={};
 [].slice.call(document.querySelectorAll('[data-eco]')).forEach(function(e){
  ecos[e.getAttribute('data-eco')]=1;});
 Object.keys(ecos).forEach(function(k){sincronizar(k,leer(k));});

 /* ── Copiar la instrucción ── */
 [].slice.call(document.querySelectorAll('[data-copiar]')).forEach(function(b){
  b.addEventListener('click',function(){
   var o=document.getElementById(b.getAttribute('data-copiar'));
   var t=(o.innerText||o.textContent).replace(/ /g,' ').trim();
   var fin=function(){
    var v=b.textContent; b.textContent='Copiada'; b.classList.add('ok');
    setTimeout(function(){b.textContent=v;b.classList.remove('ok');},1600);
   };
   if(navigator.clipboard&&navigator.clipboard.writeText){
    navigator.clipboard.writeText(t).then(fin,fin);
   }else{
    var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);
    a.select();try{document.execCommand('copy');}catch(e){}
    document.body.removeChild(a);fin();
   }
  });
 });

 /* ── Teclas ── */
 var ayuda=document.getElementById('ayuda'), salto=document.getElementById('salto');
 document.addEventListener('keydown',function(e){
  var t=e.target.tagName;
  if(t==='TEXTAREA'||t==='INPUT'){ if(e.key==='Escape') e.target.blur(); return; }
  var k=e.key;
  if(k==='ArrowRight'||k==='ArrowDown'||k===' '||k==='PageDown'||k==='Enter'){
   if(tecleo){ir(parseInt(tecleo,10)-1,false);tecleo='';salto.classList.remove('viva');}
   else avanzar();
   e.preventDefault();return;
  }
  if(k==='ArrowLeft'||k==='ArrowUp'||k==='PageUp'){retroceder();e.preventDefault();return;}
  if(k==='Home'){ir(0,false);return;}
  if(k==='End'){ir(dias.length-1,false);return;}
  if(k==='f'||k==='F'){
   if(document.fullscreenElement) document.exitFullscreen();
   else document.documentElement.requestFullscreen();
   return;
  }
  if(k==='.'||k==='b'||k==='B'){mazo.classList.toggle('negro');return;}
  if(k==='t'||k==='T'){alternarCrono();return;}
  if(k==='r'||k==='R'){cronoQueda=0;cronoDia=-1;pararCrono();pintarCrono();return;}
  if(k==='?'||k==='h'||k==='H'){ayuda.classList.toggle('viva');return;}
  if(k==='Escape'){ayuda.classList.remove('viva');tecleo='';salto.classList.remove('viva');return;}
  if(/^[0-9]$/.test(k)){
   tecleo+=k; salto.textContent=tecleo; salto.classList.add('viva');
   clearTimeout(tecleoT);
   tecleoT=setTimeout(function(){
    if(tecleo){ir(parseInt(tecleo,10)-1,false);tecleo='';salto.classList.remove('viva');}
   },900);
  }
 });

 /* ── Clic para avanzar, salvo sobre lo que se opera ── */
 mazo.addEventListener('click',function(e){
  if(e.target.closest('textarea,input,button,a')) return;
  avanzar();
 });

 var h=(location.hash||'').match(/^#d(\d+)$/);
 ir(h?Math.min(parseInt(h[1],10)-1,dias.length-1):0,false);
})();
"""


# ── Montaje ────────────────────────────────────────────────────────────────────

AYUDA = """
<div id="ayuda" aria-hidden="true"><div>
<h2>Teclas</h2>
<table>
<tr><td><kbd>→</kbd> <kbd>espacio</kbd></td><td>Avanzar (y revelar por pasos)</td></tr>
<tr><td><kbd>←</kbd></td><td>Volver</td></tr>
<tr><td><kbd>número</kbd></td><td>Ir a esa diapositiva</td></tr>
<tr><td><kbd>F</kbd></td><td>Pantalla completa</td></tr>
<tr><td><kbd>.</kbd></td><td>Pantalla en negro</td></tr>
<tr><td><kbd>T</kbd></td><td>Arrancar o detener la cuenta regresiva</td></tr>
<tr><td><kbd>R</kbd></td><td>Reponer el cronómetro</td></tr>
<tr><td><kbd>H</kbd></td><td>Cerrar esta ayuda</td></tr>
</table>
</div></div>
<div id="salto" aria-hidden="true"></div>
"""


def pie(dia, n, total):
    if dia.get("limpia"):
        return '<div class="barra"><i></i></div>'
    tramo = dia.get("tramo", "")
    minuto = dia.get("min", "")
    numero = dia.get("num") or f"{n}/{total}"
    izq = f'<span class="tramo">{tramo}</span>'
    der = f'<span>{minuto}</span><span class="crono"></span><span>{numero}</span>'
    return (
        f'<div class="pie-dia">{izq}<span class="der">{der}</span></div>'
        f'<div class="barra"><i></i></div>'
    )


def montar(dias, salida, titulo, clave, html=None, css_extra=""):
    """Escribe el archivo autocontenido.

    `clave` es el cajón de almacenamiento del navegador (`s1p`, `s2p`): separa lo que
    se escribe en vivo en una sesión de lo que se escribió en otra.
    """
    html = html if html is not None else leer_guia()
    total = len([d for d in dias if not d.get("respaldo")])

    piezas = []
    for n, d in enumerate(dias, start=1):
        clases = ["dia"]
        if d.get("cls"):
            clases.append(d["cls"])
        if d.get("respaldo"):
            clases.append("respaldo")
        if d.get("limpia"):
            clases.append("limpia")
        piezas.append(
            f'<section class="{" ".join(clases)}" id="dia-{n}" '
            f'data-dur="{d.get("dur", 0)}">{d["html"]}{pie(d, n, total)}</section>'
        )

    doc = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo}</title>
<style>
{css_de_la_guia(html)}
{CSS_MAZO}
{css_extra}
</style>
</head>
<body>
{filtros_de_trazo(html)}
<div id="escenario"><div id="mazo" data-clave="{clave}">
{chr(10).join(piezas)}
</div></div>
{AYUDA}
<script>
{JS_MAZO}
</script>
</body>
</html>
"""
    salida.write_text(doc, encoding="utf-8")
    kb = len(doc.encode("utf-8")) / 1024
    print(f"{salida.relative_to(RAIZ)} · {len(dias)} diapositivas "
          f"({total} en el recorrido, {len(dias) - total} de respaldo) · {kb:.0f} KB")
    return doc
