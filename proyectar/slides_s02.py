#!/usr/bin/env python3
"""Contenido del mazo de proyección de la sesión 2.

Cada diapositiva corresponde a una operación de la sala: elegir la unidad, pasarle un
texto al colega en silencio, pegar una instrucción, escribir la lista antes de abrir la
pantalla. Si una diapositiva no corresponde a ninguna operación, no entra.

El texto es el de la guía, recortado, y traducido al registro del módulo donde la guía
quedó escrita en tuteo o con signos de admiración (regla 7.5 de `tono-redaccion.md`): se
conserva la idea entera y se cambia la persona gramatical. Las siete instrucciones no se
reescriben en absoluto: se extraen del `<pre class="prompt">` de la guía al construir.

Lo que el docente revela en el aula no lo adelanta la pantalla. El cierre formula la
pregunta de la jornada y se calla: la contesta la sesión 3.

Las claves de cada entrada:
  tramo   rótulo del pie            min     minuto absoluto de la jornada
  dur     minutos de la cuenta regresiva (0 = sin cronómetro)
  cls     plancha | maquina | lavanda | uva | centrada | densa
  limpia  sin pie ni cronómetro: la pantalla solo tiene que ser legible
"""

from mazo import buho, ic

# ── Ajustes propios de este mazo ───────────────────────────────────────────────

CSS_S2 = r"""
/* ══ Mazo de proyección · ESD 527 sesión 2 ══════════════════════════════════ */

/* Las instrucciones son el artefacto de la jornada y son siete. Las tres largas
   bajan de cuerpo para caber enteras: lo que la sala necesita de una instrucción de
   ciento sesenta palabras es verla completa, no leerla en voz alta. */
.instruccion.media{font-size:17.5px;line-height:1.4;}
.instruccion.larga{font-size:15px;line-height:1.34;padding:13px 18px;}
/* Siete diapositivas de instrucción seguidas: el aire entre sus cuatro elementos se
   aprieta para que la instrucción quepa entera, que es lo único que no se negocia. */
.dia.maquina.densa{gap:14px;}
/* El pie de una instrucción es una línea, no una tarjeta: la tarjeta le robaba a la
   instrucción los treinta píxeles que necesitaba para caber entera. */
.ins-pie{font-family:var(--prosa);font-size:21px;line-height:1.34;color:#17506F;
 max-width:none;margin:0;}
.ins-pie strong{color:#10354C;}

/* El sello de cada instrucción: el mismo número con que vive en la guía */
.sello{display:flex;align-items:baseline;gap:13px;max-width:none;}
.sello b{font-family:var(--hand);font-weight:800;font-style:italic;font-size:34px;
 line-height:.86;color:var(--acero);}
.sello span{font-family:var(--ui);font-weight:600;font-size:18px;letter-spacing:.11em;
 text-transform:uppercase;color:var(--acero);}
.sello i{font-family:var(--prosa);font-style:italic;font-size:20px;color:var(--muted);}

/* La jornada, repartida por minutos.

   Los nueve tramos se tocan: comparten borde y no hay separación entre ellos. Un
   hueco entre dos cajas sería tiempo que no existe, y la escala de minutos de abajo
   dejaría de coincidir con el dibujo. Así el ancho es la duración de verdad —la
   apertura mide cinco minutos y se ve como cinco minutos— y la escala de abajo cae
   exactamente donde tiene que caer.

   De ese reparto honesto salen tres anchos distintos y tres modos de rotular:
   lo ancho se nombra en horizontal, los huecos se nombran en vertical, y el tramo
   de cinco minutos no cabe y lleva su rótulo colgado arriba. */
.jor{max-width:none;}

/* El rótulo colgado de la apertura, con su plomada hasta la banda. */
.jor-rotulo{position:relative;display:flex;align-items:baseline;gap:11px;
 margin:0 0 13px;padding-left:3px;max-width:none;}
.jor-rotulo::after{content:"";position:absolute;left:15px;top:100%;width:2.4px;
 height:13px;background:var(--purple);}
.jor-rotulo b{font-family:var(--ui);font-weight:600;font-size:23px;color:var(--purple);
 font-variant-numeric:tabular-nums;}
.jor-rotulo span{font-family:var(--hand);font-weight:800;font-style:italic;
 font-size:25px;color:var(--plum);}

/* La banda: un solo objeto dibujado a mano con nueve tramos adentro. */
.jor-banda{display:grid;height:208px;box-sizing:border-box;
 grid-template-columns:5fr 50fr 10fr 50fr 15fr 50fr 10fr 30fr 20fr;
 border:2.6px solid var(--trazo);border-radius:var(--r-b);background:var(--white);
 box-shadow:6px 7px 0 rgba(48,32,63,.14);overflow:hidden;}
.jor-b{box-sizing:border-box;min-width:0;display:flex;flex-direction:column;
 align-items:center;justify-content:center;gap:6px;padding:14px 4px;text-align:center;
 border-right:2.4px solid var(--trazo);}
.jor-b:last-child{border-right:0;}
.jor-m{font-family:var(--ui);font-weight:600;font-size:40px;line-height:1;
 color:var(--plum);font-variant-numeric:tabular-nums;max-width:none;}
.jor-n{font-family:var(--hand);font-weight:800;font-style:italic;font-size:25px;
 line-height:1.04;color:var(--plum);max-width:none;}
.jor-q{font-family:var(--ui);font-weight:600;font-size:17px;letter-spacing:.1em;
 text-transform:uppercase;color:var(--muted);max-width:none;}

/* Los cuatro bloques: acero, que es lo que pasa por la máquina. */
.jor-b.ia{background:var(--bruma);}
.jor-b.ia .jor-m,.jor-b.ia .jor-n{color:#10354C;}
.jor-b.ia .jor-q{color:var(--acero);}
/* La apertura y el cierre: ciruela, que es la voz del módulo. */
.jor-b.voz{background:var(--lavender);}
/* Las pausas son el papel de la diapositiva asomando por un hueco de la banda: ni
   acero ni ciruela, porque en una pausa no trabaja ninguno de los dos. */
.jor-b.ds{background-color:var(--paper);padding-left:2px;padding-right:2px;
 background-image:radial-gradient(rgba(104,67,143,.15) 1.2px,transparent 1.2px);
 background-size:18px 18px;}
/* El minuto de una pausa se lee igual que el de un bloque, en la misma letra y
   más chico, porque una pausa no es un bloque. */
.jor-b.ds .jor-m{font-size:24px;color:var(--muted);}
/* Cuarenta y un píxeles de hueco no admiten una palabra acostada: la suya se lee de
   abajo hacia arriba, lo que además la distingue del trabajo de un vistazo. */
.jor-v{writing-mode:vertical-rl;transform:rotate(180deg);font-family:var(--ui);
 font-weight:600;font-size:16px;letter-spacing:.13em;text-transform:uppercase;
 color:var(--muted);max-width:none;}
.jor-taza{width:31px;height:31px;color:var(--muted);flex:0 0 auto;}
.jor-taza svg{width:100%;height:100%;display:block;}

/* La escala, en el ancho exacto del interior de la banda. */
.jor-eje{position:relative;height:38px;margin:15px 2.6px 0;}
.jor-t{position:absolute;top:0;display:flex;flex-direction:column;align-items:center;
 gap:6px;transform:translateX(-50%);}
.jor-t i{display:block;width:2.4px;height:12px;background:var(--trazo);opacity:.45;}
.jor-t b{font-family:var(--ui);font-weight:600;font-size:19px;color:var(--muted);
 font-variant-numeric:tabular-nums;}
.jor-t.ini{transform:none;align-items:flex-start;}
.jor-t.fin{transform:translateX(-100%);align-items:flex-end;}

/* Las dos columnas del quiebre del cierre: la de hoy se llena, la del viernes
   queda con una sola línea. La pantalla pregunta y se calla. */
.quiebre{display:grid;grid-template-columns:1fr auto 1fr;gap:24px;align-items:center;}
.flecha{font-family:var(--ui);font-weight:600;font-size:64px;line-height:1;
 color:var(--purple);max-width:none;}
.lin{display:flex;gap:13px;align-items:flex-start;}
.lin .ic{width:34px;height:34px;}
.lin p{font-size:23px;line-height:1.34;max-width:none;}
"""


# ── Piezas dibujadas ───────────────────────────────────────────────────────────

# El reparto real de los doscientos cuarenta minutos. Los minutos de esta tabla son
# también el ancho de cada tramo en la banda, así que cambiar un número aquí cambia el
# dibujo: no hay dos sitios que puedan discrepar. Y tienen que coincidir con los pies
# de las diapositivas del tramo (`min 05–55`, `min 65–115`, …), que son la misma cuenta
# contada minuto a minuto.
#
#   familia  ia  los cuatro bloques, que operan con IA   · acero
#            voz la apertura y el cierre                 · ciruela
#            ds  las tres pausas                         · papel
JORNADA = [
    (5,  "",         "",      "voz"),
    (50, "Bloque 1", "Orden", "ia"),
    (10, "",         "",      "ds"),
    (50, "Bloque 2", "Suelo", "ia"),
    (15, "",         "café",  "ds"),
    (50, "Bloque 3", "Freno", "ia"),
    (10, "",         "",      "ds"),
    (30, "Bloque 4", "Forma", "ia"),
    (20, "Cierre",   "",      "voz"),
]

# La escala de abajo, en cuartos de hora de sesenta minutos. Marca las cuatro horas y
# no los nueve límites: dos límites consecutivos separados por cinco minutos caerían
# uno encima del otro, y una escala ilegible no es una escala.
EJE = (0, 60, 120, 180, 240)

# La taza de la pausa larga, en la línea de los iconos de la guía: un objeto dibujado,
# que dice «café» sin gastar los catorce píxeles que la palabra necesitaría.
TAZA = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"'
    ' stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M3.6 9.6h12.2v5.6a4.2 4.2 0 0 1-4.2 4.2H7.8a4.2 4.2 0 0 1-4.2-4.2V9.6Z"/>'
    '<path d="M15.8 11.4h2.3a2.6 2.6 0 0 1 0 5.2h-2.3"/>'
    '<path d="M7.8 6.4V4.3M11.7 6.4V4.3"/></svg>'
)


def jornada():
    """La jornada de cuatro horas, con el ancho de cada tramo igual a su duración.

    Tres anchos piden tres modos de rotular, y los tres salen del mismo número:

    - Los cuatro bloques y el cierre son anchos: llevan dentro su duración, su nombre
      y, los bloques, el nombre de la capa que construyen.
    - Las tres pausas son huecos de entre cuarenta y setenta píxeles: su rótulo se
      lee de abajo hacia arriba, y el de quince minutos lleva además la taza.
    - La apertura mide cinco minutos, que a esta escala son veinticuatro píxeles. No
      cabe ningún rótulo adentro, de modo que el suyo va colgado arriba de la banda.
      Que el tramo más corto del día sea el único que no puede rotularse es la lección
      de la figura, no un defecto suyo.
    """
    total = sum(m for m, _, _, _ in JORNADA)
    tramos = []
    for minutos, nombre, capa, familia in JORNADA:
        if familia == "ds":
            taza = f'<span class="jor-taza">{TAZA}</span>' if capa else ""
            dentro = (f'{taza}<p class="jor-m">{minutos}′</p>'
                      f'<p class="jor-v">Pausa</p>')
        elif nombre:
            q = f'<p class="jor-q">{capa}</p>' if capa else ""
            dentro = (f'<p class="jor-m">{minutos}′</p>'
                      f'<p class="jor-n">{nombre}</p>{q}')
        else:
            dentro = ""
        tramos.append(f'<div class="jor-b {familia}">{dentro}</div>')

    marcas = []
    for n in EJE:
        sitio = {0: " ini", total: " fin"}.get(n, "")
        marcas.append(f'<span class="jor-t{sitio}" style="left:{n / total * 100:.4g}%">'
                      f'<i></i><b>{n}</b></span>')

    return f"""<div class="jor">
 <div class="jor-rotulo"><b>{JORNADA[0][0]}′</b><span>Apertura</span></div>
 <div class="jor-banda">{"".join(tramos)}</div>
 <div class="jor-eje">{"".join(marcas)}</div>
</div>"""


def prompt(texto, sello, rotulo, glosa="", cuerpo="", ident="ins", pie=""):
    """Una instrucción de la guía, tal como se le pega a la máquina.

    `cuerpo` baja el cuerpo tipográfico («media» o «larga») cuando la instrucción es
    larga: la pantalla tiene que mostrarla entera y la sala no la lee en voz alta.
    `pie` es la única línea que puede acompañarla, y va junto al botón.
    """
    g = f"<i>{glosa}</i>" if glosa else ""
    acompana = f'<p class="ins-pie">{pie}</p>' if pie else ""
    return f"""
<div class="sello"><b>{sello}</b><span>{rotulo}</span>{g}</div>
<div class="instruccion {cuerpo}" id="{ident}">{texto}</div>
<div class="fila" style="gap:22px;align-items:center">
 <button class="boton" data-copiar="{ident}"
  style="align-self:center;flex:0 0 auto;white-space:nowrap">Copiar la instrucción</button>
 {acompana}
</div>
"""


def plancha(numeral, capa, pregunta, minutos, lead, buho_svg, acento):
    """La portada de un bloque: plancha de capítulo con su numeral manuscrito."""
    return f"""
<div class="fila" style="gap:44px;align-items:center">
 <p class="numeral">{numeral}</p>
 <div class="col" style="gap:14px">
  <p class="k">{capa} · con IA</p>
  <h2 class="t">{pregunta}</h2>
  <div class="fila" style="gap:12px">
   <span class="chapa dur">{minutos} minutos</span><span class="chapa con">Con IA</span>
  </div>
 </div>
</div>
<p class="lead" style="max-width:54ch;margin-top:16px">{lead}</p>
{buho(buho_svg, acento=acento)}
"""


def llevar(texto, buho_svg):
    """Lo que el participante se lleva de un bloque. Lima: es el producto."""
    return f"""
{buho(buho_svg)}
<p class="k">Lo que usted se lleva de este bloque</p>
<div class="tj lima" style="max-width:none">
 <p style="font-size:30px;max-width:56ch">{texto}</p>
</div>
"""


def pausa(minutos, linea, buho_svg, acento=None):
    return f"""
<p class="k">Pausa · {minutos} minutos</p>
<p class="reloj-grande">{minutos}:00</p>
<p class="lead" style="max-width:42ch">{linea}</p>
{buho(buho_svg, tam=122, acento=acento)}
"""


def diapositivas(a):
    """Devuelve la lista de diapositivas. `a` son los activos extraídos de la guía."""
    d = []
    p = a["prompt"]

    # ══ Tramo 0 · Portada y apertura · 5 min · min 00–05 ══════════════════════

    d.append({
        "limpia": True, "cls": "uva",
        "html": f"""
<div class="fila arriba" style="gap:40px;align-items:flex-start">
 <div class="col" style="flex:1 1 0;gap:0">
  <p class="k" style="color:var(--uva-clara);font-size:22px;text-transform:none;
   letter-spacing:.03em;font-weight:700">Universidad Católica Boliviana «San Pablo» ·
   Santa Cruz de la Sierra</p>
  <p class="hand" style="color:var(--lime);font-size:30px;margin-top:10px">Maestría en
   Educación Superior</p>
  <h1 class="t" style="font-size:78px;line-height:1.08;margin-top:16px">Funcionó una
   vez.<br>Ahora hágalo<br>
   <em class="sublima" style="font-style:italic;display:inline-block">verificable.</em></h1>
  <p class="sub" style="max-width:none;margin-top:22px;font-size:29px"><b>ESD 527 ·
   sesión 2 de 6</b><br>Del enunciado aislado al flujo verificable</p>
 </div>
 <div class="col" style="flex:0 0 auto;align-items:flex-end;gap:10px">
  {a['logo']}
  {buho(a['buho_hero'], tam=178)}
 </div>
</div>
<p class="tira" style="margin-top:6px">Mientras se acomoda: abra la guía de hoy y tenga a
 mano las tres fuentes de ayer.</p>
""",
    })

    d.append({
        "tramo": "Apertura · la unidad del día", "min": "min 00–05", "cls": "centrada",
        "html": f"""
{buho(a['buho_apertura'])}
<p class="k">Apertura · la unidad del día</p>
<h2 class="t">Una unidad,<br>todo el día.</h2>
<p class="lead" style="max-width:48ch">Hoy se trabaja sobre una sola unidad de su materia;
 basta con que sea una que de verdad vaya a enseñar.</p>
<p class="nota">Tenga a mano las tres fuentes que seleccionó ayer.</p>
""",
    })

    d.append({
        "cls": "uva centrada", "limpia": True,
        "html": """
<p class="k">El escenario de partida</p>
<p class="t" style="font-size:66px;max-width:26ch;line-height:1.14">«El lunes hay clase:
 para ese día necesita el texto que leerán sus estudiantes y la consigna que resolverán
 después.»</p>
""",
    })

    d.append({
        "tramo": "Apertura · la unidad del día", "min": "min 02–05", "dur": 3,
        "html": f"""
<p class="k">Defina su punto de partida · 3 min</p>
<div class="rej c2" style="margin-top:4px">
 <div class="tj lavanda">{ic(a['ico_escenario'])}<h3>¿En qué materia, y con cuántos
  estudiantes?</h3><p>Disciplina, semestre o nivel.</p></div>
 <div class="tj lima">{ic(a['ico_unidad'])}<h3>¿Qué unidad preparará hoy?</h3>
  <p>El nombre como figura en su programa.</p></div>
</div>
<p class="nota" style="max-width:60ch;margin-top:6px">Se escribe en la guía y se guarda
 solo. No se vuelve a elegir nada el resto del día.</p>
""",
    })

    d.append({
        "tramo": "Cómo se arma el día", "min": "min 02–05", "cls": "lavanda densa",
        "html": f"""
<p class="k">Cuatro capas, una sola tarea</p>
<p class="lead" style="max-width:none">Lo que produce en un bloque alimenta al siguiente.</p>
<div class="tj" style="padding:14px 20px 8px;gap:4px">
 <div class="fig" style="width:97%;margin:0 auto">{a['capas']}</div>
 <p class="pie" style="margin:0 auto;font-size:21px;max-width:none">La IA redacta
  borradores; el criterio final y la verificación los pone siempre usted.</p>
</div>
""",
    })

    d.append({
        "tramo": "Cómo se arma el día", "min": "min 02–05",
        "html": f"""
{buho(a['buho_jornada'])}
<p class="k">Cómo se reparten las cuatro horas · en minutos</p>
<p class="lead" style="max-width:none">Tres de las cuatro horas pasan por la máquina.</p>
{jornada()}
<p class="nota" style="max-width:none">«min 05–55», abajo en cada diapositiva, es el
 bloque 1.</p>
""",
    })

    # ══ Tramo 1 · Bloque 1 · Orden · 50 min · min 05–55 ═══════════════════════

    d.append({
        "tramo": "Bloque 1 · Orden", "min": "min 05–55", "cls": "plancha",
        "html": plancha(
            "1", "Primera capa · Orden", "¿Lo puede<br>ejecutar otro?", "50",
            "Una orden que solo funciona en sus manos no es un procedimiento. "
            "Aquí se escribe la que sobrevive en las de cualquier colega.",
            a["buho_b1"], "acero"),
    })

    d.append({
        "tramo": "Bloque 1 · Orden", "min": "min 05–08", "cls": "centrada",
        "html": f"""
<p class="k">El desafío del bloque 1</p>
<h2 class="t chica">¿Qué pasa cuando la máquina<br>no puede leernos la mente?</h2>
<p class="lead" style="max-width:52ch">Dos personas entregan la misma orden y reciben
 respuestas distintas. En este bloque se escriben los seis componentes que corrigen eso.</p>
""",
    })

    d.append({
        "tramo": "Bloque 1 · acto 1 · el experimento a ciegas", "min": "min 05–08",
        "dur": 3, "cls": "densa",
        "html": f"""
<p class="k">Su primera versión: un pedido al colega · 3 min</p>
<div class="rej c3" style="margin-top:4px">
 <div class="tj lavanda">{ic(a['ico_colega'])}<h3>Busque a un colega al lado</h3>
  <p>No hace falta que sea de su área (de otra disciplina funciona mejor).</p></div>
 <div class="tj menta">{ic(a['ico_escriba'], 'teal')}<h3>Escriba la orden</h3>
  <p>Tal como se la pediría hoy a la máquina para armar esa unidad.</p></div>
 <div class="tj cobre">{ic(a['ico_silencio'], 'cobre')}<h3>Pásesela en silencio</h3>
  <p>Sin explicar con gestos ni palabras lo que quiso decir.</p></div>
</div>
<p class="nota" style="max-width:none;margin-top:4px">Se va a medir enseguida; alcanza con
 dejarla tal cual. Si alguien queda sin pareja se arma una tríada.</p>
""",
    })

    d.append({
        "tramo": "Bloque 1 · acto 1 · el experimento a ciegas", "min": "min 08–19",
        "dur": 11, "cls": "maquina densa",
        "html": f"""
{buho(a['buho_b1'], acento='acero')}
<p class="k">Las dos manos: la misma orden a prueba · 11 min</p>
<div class="tj" style="padding:10px 16px;border-color:var(--acero)">
 <div class="fig" style="width:88%;margin:0 auto">{a['relevo']}</div>
</div>
<div class="rej c3" style="gap:20px">
 <div class="tj" style="border-color:var(--acero)">{ic(a['ico_ejecuta'], 'acero')}
  <p>Cada uno ejecuta las dos órdenes. <strong>Una sola vez cada una, sin
   tocarlas.</strong></p></div>
 <div class="tj cobre">{ic(a['ico_noaclare'], 'cobre')}
  <p>Si responde raro, no aclare nada; esa diferencia es el dato del día.</p></div>
 <div class="tj" style="border-color:var(--acero)">{ic(a['ico_ladoalado'], 'acero')}
  <p>Las dos pantallas lado a lado.</p></div>
</div>
""",
    })

    d.append({
        "cls": "uva centrada", "limpia": True,
        "html": """
<p class="t" style="font-size:74px;max-width:24ch;line-height:1.14">Dos personas ejecutaron
 exactamente el mismo texto. ¿Llegaron al mismo lugar?</p>
""",
    })

    d.append({
        "tramo": "Bloque 1 · acto 1 · el experimento a ciegas", "min": "min 08–19",
        "html": f"""
<p class="k">Lo que anotan los dos colegas</p>
<div class="rej c2" style="margin-top:4px">
 <div class="tj"><h3>¿Las dos salidas permiten tomar la misma decisión docente?</h3>
  <p>Sí, o no.</p></div>
 <div class="tj cobre"><h3>¿En qué se diferencian?</h3><p>Una sola cosa concreta. Basta con
  decir qué decisión pedagógica cambiaba.</p></div>
</div>
""",
    })

    d.append({
        "tramo": "Bloque 1 · acto 2 · la receta", "min": "min 19–31", "dur": 12,
        "cls": "lavanda densa",
        "html": f"""
<p class="k">Los seis componentes de una instrucción · 12 min</p>
<div class="tj" style="padding:10px 16px 4px;gap:2px">
 <div class="fig" style="width:91%;margin:0 auto">{a['componentes']}</div>
 <p class="pie" style="margin:2px auto 0;font-size:22px;max-width:none">Mire el componente
  6: es lo que separa esperar suerte de <mark>tener certeza</mark>.</p>
</div>
""",
    })

    d.append({
        "cls": "plancha centrada", "limpia": True,
        "html": """
<p class="k">Regla de oro de la claridad docente</p>
<p class="t" style="font-size:62px;max-width:27ch;line-height:1.16">«Si para aplicar su
 criterio hay que llamarlo a usted por teléfono a preguntarle qué quiso decir, el criterio
 todavía no existe.»</p>
""",
    })

    d.append({
        "tramo": "Bloque 1 · acto 2 · la receta", "min": "min 19–31",
        "html": f"""
<p class="k">La misma exigencia, escrita de dos maneras</p>
<div class="rej c2" style="margin-top:4px">
 <div class="tj cobre">{ic(a['ico_vago'], 'cobre')}<h3>Vago</h3>
  <p style="font-size:26px">«Que el resultado esté bien hecho.»</p>
  <p class="nota" style="font-size:22px;max-width:none">Hay que preguntarle al autor qué
   significa «bien».</p></div>
 <div class="tj lima">{ic(a['ico_auditable'])}<h3>Auditable</h3>
  <p style="font-size:26px">«Que cada fuente citada exista y se pueda encontrar con
   enlace.»</p>
  <p class="nota" style="font-size:22px;max-width:none">Cualquiera comprueba el resultado y
   llega al mismo veredicto.</p></div>
</div>
<p class="nota" style="max-width:none;margin-top:4px">No se arregla escribiendo párrafos más
 largos; se arregla definiendo la regla con la que se audita.</p>
""",
    })

    componentes = [
        ("1 · Rol", "«Actúe como…»", ""),
        ("2 · Contexto", "«La materia es…»", ""),
        ("3 · Tarea", "«Diseñe / Revise…»", ""),
        ("4 · Restricciones", "«No agregue…»", ""),
        ("5 · Formato", "«Entregue en tabla…»", ""),
        ("6 · Verificación", "«Comprobaré que…»", "lima"),
    ]
    tarjetas = "".join(
        f'<div class="tj {cls}"><h3 style="font-size:26px">{n}</h3>'
        f'<p style="font-size:24px">{f}</p></div>'
        for n, f, cls in componentes
    )
    d.append({
        "tramo": "Bloque 1 · acto 3 · la revancha", "min": "min 31–42", "dur": 11,
        "cls": "densa",
        "html": f"""
<p class="k">Reescriba su instrucción con los seis componentes · 11 min</p>
<p class="lead" style="max-width:none">Sobre la misma unidad de la apertura, en su pantalla
 y cada uno por su cuenta.</p>
<div class="rej c3" style="margin-top:2px">{tarjetas}</div>
<p class="nota" style="max-width:none;margin-top:2px">El <mark><strong>criterio de
 verificación</strong></mark> se copia además aparte: es la pieza que audita todo lo que la
 máquina produzca hoy.</p>
""",
    })

    d.append({
        "tramo": "Bloque 1 · acto 3 · la revancha", "min": "min 42–50", "dur": 8,
        "cls": "maquina",
        "html": f"""
{buho(a['buho_b1'], acento='acero')}
<p class="k">Otra vez, las dos manos · 8 min</p>
<h2 class="t chica" style="color:#10354C">Con la versión nueva, ¿las dos salidas
 permiten tomar la misma decisión?</h2>
<p class="lead" style="max-width:58ch">Repitan el relevo del paso 2: se pasan las
 instrucciones en silencio y se ejecutan sin cambiar una coma.</p>
<p class="nota" style="max-width:58ch">Lo único que cambió fue ordenar las ideas en los seis
 componentes.</p>
""",
    })

    d.append({
        "tramo": "Bloque 1 · consolidación", "min": "min 50–55", "dur": 5,
        "html": f"""
<p class="k">Una frase de cada pareja · 5 min</p>
<div class="fila arriba" style="gap:30px">
 <div class="col" style="flex:0 0 36%;gap:12px">
  <h2 class="t chica" style="font-size:44px">¿Cuál fue el componente decisivo?</h2>
  <p class="nota" style="max-width:26ch">Lo dice quien desee de los dos.</p>
 </div>
 <div class="col" style="flex:1 1 0">
  <p class="k">Lo que anota la sala</p>
  <textarea class="vivo lista" data-vivo="cosecha1" data-eco="cosecha1" rows="6"
   placeholder="El patrón que se repite en el pizarrón"></textarea>
 </div>
</div>
""",
    })

    d.append({
        "tramo": "Bloque 1 · Orden", "min": "min 50–55",
        "html": llevar(
            "Su primera instrucción docente con los seis componentes, y el "
            "<strong>criterio de verificación</strong> guardado aparte para auditar todo lo "
            "que produzca la máquina.", a["buho_b1"]),
    })

    d.append({
        "tramo": "Pausa", "min": "min 55–65", "dur": 10, "cls": "uva centrada",
        "html": pausa("10", "Al volver, la máquina deja de responder de memoria: entra el "
                            "<mark>cuaderno de fuentes</mark>.", a["buho_b2"], "teal"),
    })

    # ══ Tramo 2 · Bloque 2 · Suelo · 50 min · min 65–115 ══════════════════════

    d.append({
        "tramo": "Bloque 2 · Suelo", "min": "min 65–115", "cls": "plancha",
        "html": plancha(
            "2", "Segunda capa · Suelo", "¿De dónde sale<br>cada frase?", "50",
            "La máquina responde con la misma seguridad cuando inventa. Aquí cada "
            "afirmación queda colgada de un autor real de su disciplina.",
            a["buho_b2"], "teal"),
    })

    d.append({
        "tramo": "Bloque 2 · acto 1 · el testigo a ciegas", "min": "min 65–68", "dur": 3,
        "cls": "maquina",
        "html": f"""
<p class="k">Pregúntele sin nada: el testigo de control · 3 min</p>
<p class="lead" style="max-width:58ch">Conversación nueva, sin adjuntar ningún archivo ni
 dar pistas. Una pregunta técnica real de su disciplina, de las que un estudiante curioso
 haría en clase.</p>
<div class="tj" style="max-width:none;border-color:var(--acero)">
 <p style="max-width:58ch">Guarde la respuesta <strong>tal cual</strong>, sin juzgarla
 todavía: es el testigo con el que se compara dentro de media hora.</p>
</div>
""",
    })

    d.append({
        "tramo": "Bloque 2 · acto 1 · el testigo a ciegas", "min": "min 68–82", "dur": 14,
        "cls": "densa",
        "html": f"""
{buho(a['buho_b2'], acento='teal')}
<p class="k">Arme el cuaderno de la tríada · 14 min</p>
<p class="lead" style="max-width:none">En equipo, sumando dos clases de material: los
 documentos que cada uno preparó, y dos fuentes que buscan juntos ahora.</p>
<div class="tj" style="padding:12px 18px 6px;gap:3px">
 <div class="fig" style="width:92%;margin:0 auto">{a['suelo']}</div>
 <p class="pie" style="margin:0 auto;font-size:21px;max-width:none">Mire de dónde cuelga
  cada frase: a la izquierda se cree, a la derecha se comprueba.</p>
</div>
""",
    })

    d.append({
        "tramo": "Bloque 2 · acto 1 · el testigo a ciegas", "min": "min 68–82",
        "cls": "densa",
        "html": f"""
<p class="k">Las tres preguntas de admisión de una fuente</p>
<div class="rej c3" style="margin-top:4px">
 <div class="tj lavanda">{ic(a['ico_autoria'])}<h3>1 · Autoría</h3>
  <p><strong>¿Quién la firma?</strong> Una persona o institución con trayectoria y
   filiación académica verificable.</p></div>
 <div class="tj menta">{ic(a['ico_vigencia'], 'teal')}<h3>2 · Vigencia</h3>
  <p><strong>¿De qué año es?</strong> Si su disciplina avanzó desde entonces, el dato
   quedó viejo.</p></div>
 <div class="tj acero">{ic(a['ico_evidencia'], 'acero')}<h3>3 · Evidencia</h3>
  <p><strong>¿En qué se apoya?</strong> Si el documento no cita nada, nosotros tampoco
   podemos confiar en él.</p></div>
</div>
<p class="nota" style="max-width:none;margin-top:4px">Es un filtro de aduana mínimo: separa
 el material con respaldo de la opinión sin firma.</p>
""",
    })

    d.append({
        "tramo": "Bloque 2 · acto 2 · la prueba de estrés", "min": "min 82–100", "dur": 18,
        "cls": "densa",
        "html": f"""
<p class="k">Tres preguntas, a propósito distintas · 18 min</p>
<p class="lead" style="max-width:none">No las elijan por el tema; elíjanlas por la trampa
 que le tienden al modelo.</p>
<div class="rej c3" style="margin-top:2px">
 <div class="tj lavanda">{ic(a['ico_prueba1'])}<h3>1 · La que sí está</h3>
  <p>La respuesta vive en uno de los documentos. Se comprueba si cita la página y si
   reproduce la idea sin torcerla.</p></div>
 <div class="tj cobre">{ic(a['ico_prueba2'], 'cobre')}<h3>2 · La que los enfrenta</h3>
  <p>Dos autores del cuaderno sostienen posturas distintas. Se comprueba si advierte la
   discrepancia o si la disimula.</p></div>
 <div class="tj acero">{ic(a['ico_prueba3'], 'acero')}<h3>3 · La que no está</h3>
  <p>Ningún documento la responde. Es la prueba de oro: o declara que no figura en sus
   fuentes, o la inventa.</p></div>
</div>
""",
    })

    d.append({
        "tramo": "Bloque 2 · acto 2 · la prueba de estrés", "min": "min 82–100",
        "html": f"""
<p class="k">Lo que anota la tríada</p>
<div class="rej c2" style="margin-top:4px">
 <div class="tj"><h3>¿Qué citó en cada una de las tres?</h3>
  <p>Tres líneas breves; el nombre del documento o la página alcanza.</p></div>
 <div class="tj menta"><h3>La primera, frente al testigo del paso 1</h3>
  <p>¿Qué cambió? Mire los números exactos y la ausencia de vaguedad.</p></div>
</div>
""",
    })

    d.append({
        "tramo": "Bloque 2 · acto 2 · la prueba de estrés", "min": "min 82–100",
        "cls": "centrada",
        "html": f"""
<p class="k">Qué queda comprobado, y qué no</p>
<div class="rej c2" style="margin-top:4px;text-align:left">
 <div class="tj lima">{ic(a['ico_si'])}<h3>Sí garantiza</h3>
  <p>Decir de qué documento y de qué página proviene cada frase.</p></div>
 <div class="tj cobre">{ic(a['ico_no'], 'cobre')}<h3>No garantiza</h3>
  <p>Que ese documento tenga razón, ni que su postura sea la única válida.</p></div>
</div>
""",
    })

    d.append({
        "tramo": "Bloque 2 · acto 3 · el criterio en el timón", "min": "min 100–110",
        "dur": 10,
        "html": f"""
<p class="k">Una fuente se queda, la otra sale · 10 min</p>
<h2 class="t chica">¿Cuál retiran del cuaderno,<br>y con qué razón?</h2>
<p class="lead" style="max-width:60ch">La segunda pregunta destapó dos autores que discrepan
 en sus datos. Debatan en la tríada y tomen postura.</p>
<div class="tj cobre" style="max-width:none">
 <p style="max-width:62ch">La razón debe poder auditarla cualquier colega.
 <mark><strong>«Me parece más seria» no es un criterio académico.</strong></mark></p>
</div>
""",
    })

    d.append({
        "tramo": "Bloque 2 · consolidación", "min": "min 110–115", "dur": 5,
        "html": f"""
<p class="k">Una frase de cada tríada · 5 min</p>
<div class="fila arriba" style="gap:30px">
 <div class="col" style="flex:0 0 40%;gap:12px">
  <p class="plantilla" style="font-size:33px;padding:22px 26px">«El suelo documental
   garantiza <span class="hueco"></span> y no garantiza
   <span class="hueco"></span>.»</p>
 </div>
 <div class="col" style="flex:1 1 0">
  <p class="k">Lo que anota la sala</p>
  <textarea class="vivo lista" data-vivo="cosecha2" data-eco="cosecha2" rows="6"
   placeholder="La síntesis que se arma en el pizarrón"></textarea>
 </div>
</div>
""",
    })

    d.append({
        "tramo": "Bloque 2 · Suelo", "min": "min 110–115",
        "html": llevar(
            "Un cuaderno de fuentes verificadas, y <strong>un criterio de descarte "
            "documentado</strong> que protege a sus estudiantes de las afirmaciones sin "
            "respaldo.", a["buho_b2"]),
    })

    d.append({
        "tramo": "Pausa central", "min": "min 115–130", "dur": 15, "cls": "uva centrada",
        "html": pausa("15", "Al volver, el cuaderno ya no se amplía: se <mark>poda</mark>.",
                      a["buho_b3"], "cobre"),
    })

    # ══ Tramo 3 · Bloque 3 · Freno · 50 min · min 130–180 ═════════════════════

    d.append({
        "tramo": "Bloque 3 · Freno", "min": "min 130–180", "cls": "plancha",
        "html": plancha(
            "3", "Tercera capa · Freno", "¿Qué vale<br>la pena mostrar?", "50",
            "El cuaderno devuelve todo lo que hay en sus fuentes; el estudiante solo "
            "puede asimilar unas pocas conexiones. Aquí no se resume: se poda.",
            a["buho_b3"], "cobre"),
    })

    d.append({
        "tramo": "Bloque 3 · acto 1 · la red de conexiones", "min": "min 130–136",
        "dur": 6, "cls": "maquina",
        "html": f"""
{buho(a['buho_b3'], acento='acero')}
<p class="k">Paso 1 · las ideas base que sostienen el tema · 6 min</p>
{prompt(p['conexiones'], "1", "Prompt de conexión",
        "no resume ni define: conecta", "media", "ins-conexiones")}
<p class="nota" style="max-width:62ch">Anote en la guía cuántas conexiones sólidas
 identificó el cuaderno.</p>
""",
    })

    d.append({
        "tramo": "Bloque 3 · acto 1 · la red de conexiones", "min": "min 136–143",
        "dur": 7, "cls": "maquina densa",
        "html": f"""
<p class="k">Paso 2 · entendimiento para poder enseñar · 7 min</p>
{prompt(p['ensenar'], "2", "Prompt pedagógico",
        "lo que se confunde, el ejemplo, la señal de alerta", "media", "ins-ensenar",
        pie="Al pie de la respuesta, <strong>«Guardar en nota»</strong>: queda en el "
            "panel Studio y el bloque 4 la usa.")}
""",
    })

    d.append({
        "tramo": "Bloque 3 · acto 1 · la red de conexiones", "min": "min 136–143",
        "html": f"""
<p class="k">Dos descartes que no se parecen</p>
<div class="rej c2" style="margin-top:4px">
 <div class="tj acero">{ic(a['ico_filtro'], 'acero')}<h3>El filtro del bloque 2</h3>
  <p style="font-size:26px">«Esta fuente no entra al cuaderno porque no tiene evidencia ni
   rigor.»</p>
  <p class="nota" style="font-size:22px;max-width:none">Quedó fuera de la raíz.</p></div>
 <div class="tj cobre">{ic(a['ico_seleccion'], 'cobre')}<h3>La selección de hoy</h3>
  <p style="font-size:26px">«Esta conexión es verdadera, pero mi estudiante no la necesita
   este lunes.»</p>
  <p class="nota" style="font-size:22px;max-width:none">Se queda en el cuaderno; no entra a
   la clase.</p></div>
</div>
""",
    })

    d.append({
        "tramo": "Bloque 3 · acto 1 · la red de conexiones", "min": "min 136–143",
        "html": f"""
<p class="k">Lo que escribe en la guía</p>
<div class="rej c2" style="margin-top:4px">
 <div class="tj lima"><h3>Mis tres conexiones maestras</h3>
  <p>Las tres ideas conectadas que ningún estudiante puede salir del aula sin
   comprender.</p></div>
 <div class="tj cobre"><h3>La que dejo fuera, y por qué</h3>
  <p>La razón pedagógica por la que queda para otra ocasión.</p></div>
</div>
""",
    })

    d.append({
        "tramo": "Bloque 3 · acto 2 · el detector de ilusiones", "min": "min 143–149",
        "dur": 6, "cls": "maquina densa",
        "html": f"""
<p class="k">Paso 3 · las preguntas que desenmascaran la memoria · 6 min</p>
{prompt(p['preguntas'], "3", "Prompt de evaluación",
        "razonamiento cruzado, no memoria", "media", "ins-preguntas")}
<p class="nota" style="max-width:62ch">Elija la que mejor ponga a prueba su conexión número
 1 y ajústela con su voz docente.</p>
""",
    })

    d.append({
        "tramo": "Bloque 3 · acto 2 · el detector de ilusiones", "min": "min 149–154",
        "dur": 5, "cls": "maquina densa",
        "html": f"""
<p class="k">Paso 4 · la calibración de sus propias respuestas · 5 min</p>
{prompt(p['respuestas'], "4", "Prompt de calibración",
        "qué es superficial, qué fuente repasar", "media", "ins-respuestas")}
<div class="tj" style="max-width:none;border-color:var(--acero);padding:14px 20px">
 <p style="font-size:24px;max-width:none">Observe que cita la fuente concreta en que funda
 la crítica: un clic abre el pasaje.</p>
</div>
""",
    })

    d.append({
        "tramo": "Bloque 3 · acto 3 · la fábrica de artefactos", "min": "min 154–160",
        "dur": 3, "cls": "maquina densa",
        "html": f"""
<p class="k">Paso 5 · artefacto A · el guión de la clase</p>
{prompt(p['sesion'], "5", "Artefacto A · guión docente",
        "cuatro momentos, 90 minutos", "larga", "ins-sesion")}
""",
    })

    d.append({
        "tramo": "Bloque 3 · acto 3 · la fábrica de artefactos", "min": "min 154–160",
        "dur": 3, "cls": "maquina densa",
        "html": f"""
<p class="k">Paso 5 · artefacto B · el kit del estudiante</p>
{prompt(p['kit'], "6", "Artefacto B · kit del estudiante",
        "la hoja que recibe el alumno", "larga", "ins-kit",
        pie="<strong>«Guardar en nota»</strong> en las dos: el bloque 4 las fusiona con "
            "su criterio de verificación.")}
""",
    })

    d.append({
        "tramo": "Bloque 3 · consolidación", "min": "min 160–180", "dur": 5,
        "html": f"""
<p class="k">Cosecha en el pizarrón · 5 min</p>
<div class="fila arriba" style="gap:30px">
 <div class="col" style="flex:0 0 38%;gap:12px">
  <h2 class="t chica" style="font-size:42px">Una conexión elegida, y la que dejó fuera.</h2>
  <p class="nota" style="max-width:28ch">Con su razón pedagógica.</p>
 </div>
 <div class="col" style="flex:1 1 0">
  <p class="k">El mapa colectivo</p>
  <textarea class="vivo lista" data-vivo="cosecha3" data-eco="cosecha3" rows="6"
   placeholder="Qué conceptos se repiten · qué criterios de exclusión aparecen"></textarea>
 </div>
</div>
""",
    })

    d.append({
        "tramo": "Bloque 3 · Freno", "min": "min 160–180",
        "html": llevar(
            "Sus <strong>tres conexiones maestras</strong> ordenadas, la que descartó con su "
            "argumento, la pregunta que detecta la memoria superficial, y sus dos artefactos "
            "guardados en Studio.", a["buho_b3"]),
    })

    d.append({
        "tramo": "Pausa", "min": "min 180–190", "dur": 10, "cls": "uva centrada",
        "html": pausa("10", "Al volver se genera el material, y se juzga <mark>a ciegas</mark>.",
                      a["buho_b4"], "acero"),
    })

    # ══ Tramo 4 · Bloque 4 · Forma · 30 min · min 190–220 ═════════════════════

    d.append({
        "tramo": "Bloque 4 · Forma", "min": "min 190–220", "cls": "plancha",
        "html": plancha(
            "4", "Cuarta capa · Forma", "¿Con qué<br>se lo entrega?", "30",
            "La máquina redacta con elocuencia, y la elocuencia no prueba nada. Aquí se "
            "escribe la lista de aceptación antes de abrir la pantalla.",
            a["buho_b4"], "acero"),
    })

    d.append({
        "tramo": "Bloque 4 · acto 1 · la fusión", "min": "min 190–192", "dur": 2,
        "cls": "centrada",
        "html": f"""
<p class="k">Paso 1 · la trampa del acabado · 2 min</p>
<h2 class="t chica">¿Una buena redacción garantiza<br>que sirva en el aula?</h2>
<p class="lead" style="max-width:54ch">Un material elocuente puede sonar perfecto y estar
 pedagógicamente vacío.</p>
<p class="nota" style="max-width:56ch">La validez no se ve en la pantalla: se comprueba
 contra su intención docente.</p>
""",
    })

    d.append({
        "tramo": "Bloque 4 · acto 1 · la fusión", "min": "min 192–200", "dur": 8,
        "cls": "maquina densa",
        "html": f"""
<p class="k">Paso 2 · pida la guía desde la conversación viva · 8 min</p>
{prompt(p['material'], "7", "Prompt definitivo",
        "el guión, el kit y las tres conexiones, fundidos", "larga", "ins-material",
        pie="Escríbalo <strong>en el chat de su cuaderno</strong>, donde viven sus notas "
            "de Studio; un botón del panel olvida sus conexiones.")}
""",
    })

    d.append({
        "tramo": "Bloque 4 · acto 2 · la lista a ciegas", "min": "min 200–205", "dur": 5,
        "cls": "densa",
        "html": f"""
<p class="k">Paso 3 · la lista de control, antes de abrir · 5 min</p>
<h2 class="t chica" style="font-size:44px">Mientras el material se genera,<br>no mire la
 pantalla.</h2>
<div class="rej c2" style="margin-top:2px">
 <div class="tj cobre">{ic(a['ico_trampa'], 'cobre')}<h3>La trampa</h3>
  <p>Leer primero y acomodar la vara a lo que la máquina devolvió.</p></div>
 <div class="tj lima">{ic(a['ico_rigor'])}<h3>El rigor</h3>
  <p>Fijar la vara antes. Si no cumple los tres puntos, no se aprueba.</p></div>
</div>
<p class="nota" style="max-width:none;margin-top:2px">Tres renglones: su criterio de
 verificación, sus tres conexiones en orden, y las fuentes citadas con la conexión
 descartada ausente.</p>
""",
    })

    d.append({
        "tramo": "Bloque 4 · acto 2 · la lista a ciegas", "min": "min 205–213", "dur": 8,
        "html": f"""
<p class="k">Paso 4 · veredicto y corrección a mano · 8 min</p>
<p class="lead" style="max-width:60ch">Abra el resultado y coteje su lista renglón por
 renglón.</p>
<div class="rej c2" style="margin-top:2px">
 <div class="tj"><h3>¿Cumplió cada uno de sus tres puntos?</h3>
  <p>Y dónde se demuestra.</p></div>
 <div class="tj cobre"><h3>Lo que corrijo a mano</h3>
  <p>Antes de que lo vea un estudiante. Ningún material sale de la máquina directo al
   alumno.</p></div>
</div>
""",
    })

    d.append({
        "tramo": "Bloque 4 · acto 3 · validación limpia", "min": "min 213–219", "dur": 6,
        "cls": "centrada",
        "html": f"""
<p class="k">Paso 5 · prueba limpia con un colega · 6 min</p>
<p class="t" style="font-size:58px;max-width:28ch;line-height:1.16">«Después de leer esta
 guía, ¿qué tres cosas sabrá hacer o resolver un estudiante?»</p>
<p class="nota" style="max-width:58ch">Quien lee contesta sin que el autor intervenga.
 Después se compara con sus tres conexiones.</p>
""",
    })

    d.append({
        "tramo": "Bloque 4 · Forma", "min": "min 219–220",
        "html": llevar(
            "Su <strong>Guía de Aprendizaje terminada</strong>, anclada a fuentes primarias, "
            "juzgada a ciegas contra una lista escrita antes de abrirla, y validada por un "
            "colega.", a["buho_b4"]),
    })

    # ══ Tramo 5 · Cierre · 20 min · min 220–240 ═══════════════════════════════

    d.append({
        "tramo": "Cierre de la jornada", "min": "min 220–222", "cls": "uva centrada",
        "html": f"""
{buho(a['buho_cierre'])}
<p class="k">Cierre de la jornada · 20 minutos</p>
<h2 class="t grande">¿Dónde se<br>para hoy?</h2>
<p class="lead" style="max-width:52ch">Primero sitúe lo de hoy en el marco europeo; después
 mire el procedimiento completo. <strong>No se califica.</strong></p>
""",
    })

    d.append({
        "tramo": "Cierre · parte 1 · su mapa DigCompEdu", "min": "min 222–232", "dur": 10,
        "cls": "densa",
        "html": f"""
<p class="k">Parte 1 · su mapa DigCompEdu · 10 min</p>
<div class="fila arriba" style="gap:30px">
 <div class="col" style="flex:0 0 32%;gap:10px">
  <h2 class="t chica" style="font-size:46px">Tres competencias más</h2>
  <p style="font-size:25px;max-width:28ch">En morado, las dos de ayer. En cobre, las tres
   que suma hoy.</p>
  <p class="nota" style="max-width:28ch">Ninguna de las cinco trata de herramientas.</p>
 </div>
 <div class="fig" style="flex:1 1 0">{a['digcompedu']}</div>
</div>
""",
    })

    d.append({
        "tramo": "Cierre · parte 1 · su mapa DigCompEdu", "min": "min 222–232",
        "cls": "densa",
        "html": f"""
<p class="k">Las tres de hoy</p>
<div class="rej c3" style="margin-top:4px">
 <div class="tj lavanda"><h3 style="font-size:27px">2.1 · Búsqueda y selección</h3>
  <p>Hoy armó una tríada de fuentes confiables y descartó material dudoso.</p></div>
 <div class="tj lima"><h3 style="font-size:27px">2.2 · Creación y modificación</h3>
  <p>Hoy produjo una guía anclada a fuentes primarias, con veredicto a ciegas.</p></div>
 <div class="tj menta"><h3 style="font-size:27px">3.1 · Enseñanza y diseño</h3>
  <p>Hoy diseñó una sesión de noventa minutos con andamiaje y preguntas socráticas.</p></div>
</div>
<p class="nota" style="max-width:none;margin-top:4px">Elija un nivel de A1 a C2 en cada una,
 y el producto de hoy que lo sostiene.</p>
""",
    })

    d.append({
        "tramo": "Cierre · parte 1 · su mapa DigCompEdu", "min": "min 222–232",
        "cls": "centrada",
        "html": """
<p class="k">Y la última pregunta del marco</p>
<h2 class="t chica">Para subir un nivel,<br>¿qué tendría que haber producido?</h2>
<p class="lead" style="max-width:52ch">Una sola cosa concreta y que se pueda mostrar: un
 cuaderno de fuentes, una guía auditada, una rúbrica verificada.</p>
<p class="nota">En la sesión 6 esto es su plan a doce meses.</p>
""",
    })

    d.append({
        "tramo": "Cierre · parte 2 · el quiebre de la jornada", "min": "min 232–237",
        "dur": 5, "cls": "densa",
        "html": f"""
{buho(a['buho_quiebre'])}
<p class="k">Parte 2 · el quiebre de la jornada</p>
<h2 class="t chica" style="font-size:46px">Lo que costó, y lo que rinde</h2>
<div class="rej c3" style="margin-top:4px">
 <div class="tj acero">{ic(a['ico_blindaje'], 'acero')}<h3 style="font-size:26px">Cuatro
  capas</h3><p>Orden, suelo documental, poda, y auditoría a ciegas.</p></div>
 <div class="tj cobre">{ic(a['ico_inversion'], 'cobre')}<h3 style="font-size:26px">Cuatro
  horas</h3><p>Para una sola unidad de una sola materia.</p></div>
 <div class="tj">{ic(a['ico_rendimiento'])}<h3 style="font-size:26px">Una unidad</h3>
  <p>Y el lunes siguiente hay otra.</p></div>
</div>
<p class="lead" style="max-width:none;margin-top:4px">Si cada clase exige convencer otra vez
 a la máquina, la tecnología no libera tiempo docente.</p>
""",
    })

    d.append({
        "tramo": "Cierre · parte 2 · el quiebre de la jornada", "min": "min 232–237",
        "cls": "densa",
        "html": f"""
<p class="k">El procedimiento, mirado con la pregunta de esta mañana</p>
<div class="quiebre">
 <div class="tj lima" style="padding:20px 24px">
  <h3 style="font-size:28px">Lo que queda hecho</h3>
  <p style="font-size:24px">El material de su unidad, anclado y auditado.</p>
 </div>
 <p class="flecha">→</p>
 <div class="tj cobre" style="padding:20px 24px">
  <h3 style="font-size:28px">Lo que no queda</h3>
  <p style="font-size:24px">El orden en que preguntó, la conexión que dejó fuera y la lista
   con que lo juzgó.</p>
 </div>
</div>
<div class="paso">
 <p class="t chica" style="font-size:50px;text-align:center;margin-top:10px">Eso vivió en una
  conversación. <mark>¿Lo puede ejecutar otro?</mark></p>
</div>
""",
    })

    d.append({
        "cls": "uva centrada", "limpia": True,
        "html": f"""
<p class="t" style="font-size:60px;max-width:26ch;line-height:1.16;color:var(--lilac)">El
 material está hecho.</p>
<p class="t" style="font-size:70px;max-width:25ch;line-height:1.16">Lo que lo produjo
 <em class="sublima" style="font-style:italic;display:inline-block">no se puede volver a
 correr.</em></p>
{buho(a['buho_cierre'], tam=118)}
""",
    })

    d.append({
        "tramo": "Cierre · entrega", "min": "min 237–240", "dur": 3,
        "html": f"""
{buho(a['buho_cuaderno'])}
<p class="k">Antes de salir</p>
<h2 class="t chica">Descargue su cuaderno</h2>
<p class="lead" style="max-width:60ch">Escriba su nombre, descargue el Word y súbalo a
 Moodle antes de salir del aula.</p>
<div class="rej c2" style="margin-top:2px">
 <div class="tj"><p style="font-size:27px">Se califica por estar completo, no por la calidad
  de lo que escribió. Eso se evalúa en las piezas del portafolio.</p></div>
 <div class="tj cobre"><p style="font-size:27px">Si está en una computadora compartida,
  borre el borrador local cuando termine.</p></div>
</div>
""",
    })

    d.append({
        "tramo": "El próximo viernes · sesión 3", "min": "min 237–240", "cls": "centrada",
        "html": f"""
<p class="k">El próximo viernes · sesión 3 de 6</p>
<h2 class="t chica">Los marcos de competencia<br>digital docente</h2>
<p class="lead" style="max-width:54ch">Allí se recoge la pregunta que queda abierta hoy: qué
 hace falta para que un procedimiento de varios pasos se repita sin volver a caminarlo a
 mano.</p>
<p class="nota">No hace falta traer nada.</p>
""",
    })

    # ══ Despedida · queda proyectada mientras la sala se desarma ═════════════

    d.append({
        "limpia": True, "cls": "uva",
        "html": f"""
<div class="fila arriba" style="gap:40px;align-items:flex-start">
 <div class="col" style="flex:1 1 0;gap:0">
  <p class="hand" style="color:var(--lime);font-size:30px">Sesión 2 de 6 · 7 de noviembre</p>
  <h2 class="t" style="font-size:92px;margin-top:12px">Hasta el<br>
   <em class="sublima" style="font-style:italic;display:inline-block">viernes.</em></h2>
  <p class="sub" style="max-width:40ch;margin-top:24px;font-size:30px">Hoy convirtió una
   unidad real en un procedimiento de cuatro capas, con su <b>criterio de verificación</b>
   escrito.</p>
 </div>
 <div class="col" style="flex:0 0 auto;align-items:flex-end;gap:10px">
  <div class="pt-logo chico">{a['logo'][a['logo'].find('<img'):a['logo'].rfind('</div>')]}</div>
  {buho(a['buho_cierre'], tam=164)}
 </div>
</div>
<p class="tira">La pregunta queda abierta hasta la sesión 3.</p>
""",
    })

    # ══ Respaldo · fuera del recorrido, se alcanzan escribiendo el número ═════
    # Las cuatro contingencias que la ficha de la sesión encarga preparar antes de
    # entrar al aula. Cada una reserva su sitio en el mazo.

    d.append({
        "respaldo": True, "tramo": "Respaldo R1", "min": "si el relevo no se entiende",
        "html": """
<p class="k">Respaldo · el ejemplo resuelto del bloque 1</p>
<h2 class="t chica" style="font-size:40px">Los seis componentes, en otra disciplina</h2>
<div class="instruccion media" style="background:#FFFFFF">1 · «Actúe como revisor de consignas de evaluación en educación superior.»
2 · «La materia es Nutrición comunitaria, segundo semestre, treinta estudiantes.»
3 · «Revise la consigna que sigue y señale qué no permite observar el resultado de aprendizaje declarado.»
4 · «No reescriba la consigna y no agregue criterios nuevos.»
5 · «Entregue una tabla de dos columnas: lo que la consigna permite observar y lo que no.»
6 · «Comprobaré que cada fila de la segunda columna cite una frase textual de la consigna; la fila que no la cite, la descarto.»</div>
<p class="nota" style="max-width:none">Está plegado en la guía, en el acto 3. Se proyecta
 solo si la sala se traba.</p>
""",
    })

    d.append({
        "respaldo": True, "tramo": "Respaldo R2", "min": "si falla la conexión en el bloque 1",
        "html": """
<p class="k">Respaldo · las dos salidas del relevo</p>
<h2 class="t chica">Pegue aquí las dos salidas pregeneradas</h2>
<div class="tj cobre" style="max-width:none">
 <p style="max-width:62ch">Dos respuestas de una misma instrucción, generadas antes de la
 clase. Se proyectan en lugar del relevo si la sala no tiene conexión.</p>
</div>
<p class="nota">Las dos versiones de la instrucción se escriben igual: no usan IA.</p>
""",
    })

    d.append({
        "respaldo": True, "tramo": "Respaldo R3", "min": "si ninguna tríada halla discrepancia",
        "html": """
<p class="k">Respaldo · el caso de discrepancia del bloque 2</p>
<h2 class="t chica">Dos fuentes que se contradicen</h2>
<div class="tj cobre" style="max-width:none">
 <p style="max-width:62ch">El cuaderno con dos fuentes en desacuerdo, preparado antes de la
 clase. Se proyecta si en alguna tríada las dos fuentes coincidían.</p>
</div>
<p class="nota">El ejercicio de descarte se hace igual, sobre este caso.</p>
""",
    })

    d.append({
        "respaldo": True, "tramo": "Respaldo R4", "min": "si falla la conexión en 3 o en 4",
        "html": """
<p class="k">Respaldo · las dos salidas largas</p>
<h2 class="t chica">La red de conexiones, y el material terminado</h2>
<div class="rej c2" style="margin-top:4px">
 <div class="tj cobre"><h3>Para el bloque 3</h3><p>La salida del paso 1 sobre un cuaderno
  propio, con quince o veinte conceptos y sus relaciones.</p></div>
 <div class="tj cobre"><h3>Para el bloque 4</h3><p>Un material terminado, generado sobre un
  cuaderno que la sala no conoce.</p></div>
</div>
<p class="nota" style="max-width:none">Las dos van además impresas: son la contingencia de
 los dos bloques enteros.</p>
""",
    })

    return d
