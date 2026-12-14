#!/usr/bin/env python3
"""Contenido del mazo de proyección de la sesión 1.

Cada diapositiva corresponde a una operación de la sala. El texto se toma literalmente
de `clases-html/modulo-esd527.html` y se poda: nada se reescribe ni se agrega. Lo que el
docente revela en el aula no lo adelanta la pantalla.

Las claves de cada entrada:
  tramo   rótulo del pie            min     minuto absoluto de la sesión
  dur     minutos de la cuenta regresiva (0 = sin cronómetro)
  cls     plancha | afirmacion | centrada
  limpia  sin pie ni cronómetro: la pantalla solo tiene que ser legible
"""


# ── Piezas dibujadas ───────────────────────────────────────────────────────────

def escala(claro=False):
    """La línea del barómetro: cinco puntos marcados, del 1 al 5.

    `claro` la pinta para el fondo de uva, donde el trazo de tinta desaparecería.
    Los tramos rectos van en `rect` y nunca en `line`: la caja de un `line` recto mide
    cero en un eje y el filtro de trazo lo borra sin aviso.
    """
    trazo = "#FFFFFF" if claro else "#30203F"
    relleno = "rgba(255,255,255,.12)" if claro else "#FFFFFF"
    numero = "#FFFFFF" if claro else "#30203F"
    rotulo = "#E2F2AC" if claro else "#645B70"
    puntos = []
    for i, x in enumerate((70, 255, 440, 625, 810), start=1):
        puntos.append(
            f'<circle cx="{x}" cy="62" r="29" fill="{relleno}" stroke="{trazo}" '
            f'stroke-width="2.8" filter="url(#skRough)"/>'
            f'<text x="{x}" y="74" text-anchor="middle" font-family="Shantell Sans" '
            f'font-size="32" font-weight="800" font-style="italic" fill="{numero}">{i}</text>'
        )
    return (
        '<svg viewBox="0 0 880 124" role="img" aria-label="Escala de cinco mesas, '
        'de totalmente en desacuerdo a totalmente de acuerdo" style="width:100%;height:auto">'
        f'<rect x="70" y="60" width="740" height="3.4" fill="{trazo}" '
        'filter="url(#skRough)"/>'
        + "".join(puntos) +
        '<text x="24" y="118" text-anchor="start" font-family="IBM Plex Sans" '
        f'font-size="20" font-weight="600" fill="{rotulo}">EN DESACUERDO</text>'
        '<text x="856" y="118" text-anchor="end" font-family="IBM Plex Sans" '
        f'font-size="20" font-weight="600" fill="{rotulo}">DE ACUERDO</text>'
        '</svg>'
    )


def papel_y_laptop():
    """La escena del acto 1: la computadora cerrada, el papel y el lápiz.

    Es un objeto, no un esquema: dice «aquí las computadoras descansan» sin una sola
    palabra. Los tramos rectos van en `rect`, nunca en `line`, y el filtro de trazo no
    toca ningún texto porque la figura no lleva ninguno.
    """
    f = ' filter="url(#skRough)"'
    return f'''<svg viewBox="0 0 380 290" role="img"
 aria-label="Una computadora portátil cerrada, y delante una hoja de papel con un lápiz"
 style="width:100%;height:auto" xmlns="http://www.w3.org/2000/svg">
 <g stroke="#30203F" stroke-width="2.6" stroke-linejoin="round">
  <rect x="44" y="96" width="214" height="18" rx="8" fill="#C9BBDC"{f}/>
  <rect x="52" y="68" width="198" height="30" rx="9" fill="#EDE6F5"{f}/>
  <rect x="62" y="95" width="178" height="4" rx="2" fill="#30203F" stroke="none" opacity=".34"{f}/>
  <rect x="132" y="104" width="38" height="5" rx="2.5" fill="#30203F" stroke="none" opacity=".28"{f}/>
  <g transform="rotate(-3 212 170)">
   <rect x="122" y="76" width="180" height="196" rx="9" fill="#FFFFFF"{f}/>
   <rect x="142" y="104" width="104" height="15" rx="7" fill="#E2F2AC" stroke="none"{f}/>
   <rect x="142" y="136" width="140" height="6" rx="3" fill="#DED7E6" stroke="none"{f}/>
   <rect x="142" y="158" width="140" height="6" rx="3" fill="#DED7E6" stroke="none"{f}/>
   <rect x="142" y="180" width="112" height="6" rx="3" fill="#DED7E6" stroke="none"{f}/>
   <rect x="142" y="214" width="78" height="6" rx="3" fill="#A13D2F" stroke="none"{f}/>
   <rect x="142" y="230" width="52" height="6" rx="3" fill="#A13D2F" stroke="none" opacity=".55"{f}/>
  </g>
  <g transform="translate(276,42) rotate(24)">
   <rect x="0" y="-18" width="19" height="18" rx="5" fill="#A13D2F"{f}/>
   <rect x="0" y="0" width="19" height="104" fill="#E8B45F"{f}/>
   <path d="M0 104 L19 104 L9.5 130 Z" fill="#F6E7CB"{f}/>
   <path d="M4 119 L15 119 L9.5 130 Z" fill="#30203F" stroke="none"{f}/>
  </g>
 </g>
</svg>'''


def ic(svg, color=""):
    return f'<span class="ic {color}">{svg}</span>'


def buho(svg, tam=None, acento=None):
    """El envoltorio lleva también la clase `.buho` de la guía: ahí viven el plumaje,
    el pico dorado y el halo de papel. Sin ella el dibujo sale negro.

    Sin `tam` se posa en la esquina superior derecha de la diapositiva; con `tam` va
    en el flujo del texto, al tamaño que se le pida. `acento` toma el color de la
    sección en el iris y en la utilería, como en la guía.
    """
    ac = f" buho--{acento}" if acento else ""
    if tam:
        return f'<div class="buho{ac}" style="--b-size:{tam}px">{svg}</div>'
    return f'<div class="buho mascota{ac}">{svg}</div>'


SESIONES = [
    ("6 nov", "Diagnóstico de la práctica propia", "usar", True),
    ("7 nov", "Del enunciado suelto al flujo verificable", "usar", False),
    ("13 nov", "Los marcos de competencia digital", "entender", False),
    ("14 nov", "Auditoría del diseño propio", "entender · decidir", False),
    ("20 nov", "Integridad académica y política de uso", "decidir", False),
    ("21 nov", "Transformación digital y defensa", "liderar", False),
]

LINEA_TIEMPO = [
    ("25 min", "Apertura", "Las cinco mesas", False),
    ("40 min", "Acto 1", "Diseñe · sin IA", False),
    ("10 min", "Pausa", "Café", True),
    ("40 min", "Acto 2", "Pruebe · con IA", False),
    ("45 min", "Acto 3", "Rediseñe · sin IA", False),
    ("20 min", "Cierre", "El marco", False),
]


def diapositivas(a):
    """Devuelve la lista de diapositivas. `a` son los activos extraídos de la guía."""
    d = []

    # ══ Tramo 0 · Portada y encuadre del módulo · 5 min · min 00–05 ═══════════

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
  <h1 class="t" style="font-size:102px;margin-top:14px">Qué delega.<br>
   <em class="sublima" style="font-style:italic;display:inline-block">Qué protege.</em></h1>
  <p class="sub" style="max-width:46ch;margin-top:22px;font-size:30px"><b>ESD 527</b> ·
   Competencias digitales para docentes + IA en educación superior</p>
 </div>
 <div class="col" style="flex:0 0 auto;align-items:flex-end;gap:10px">
  {a['logo']}
  {buho(a['buho'], tam=184)}
 </div>
</div>
<p class="tira" style="margin-top:6px">Mientras se acomoda: abra Moodle, descargue la guía
 de hoy y ábrala con doble clic.</p>
""",
    })

    d.append({
        "tramo": "Portada · el módulo", "min": "min 00–05", "cls": "centrada",
        "html": f"""
<div class="fila" style="justify-content:center;gap:40px">
 <div style="flex:0 0 auto">{a['foto']}</div>
 <div class="col" style="gap:6px;text-align:left">
  <p class="t chica" style="font-size:64px">Iván Fabricio Pedraza Araujo</p>
  <p class="sub" style="max-width:30ch">Docente titular del módulo</p>
  <p class="k" style="margin-top:12px">UCB · ESD 527 · <b>Gestión 2026</b></p>
 </div>
</div>
""",
    })

    d.append({
        "tramo": "Portada · el módulo", "min": "min 00–05", "cls": "uva",
        "html": """
<div class="tj lavanda" style="padding:34px 40px;border-width:3px;
 box-shadow:9px 10px 0 var(--uva-sombra)">
 <p class="hand" style="color:var(--purple);font-size:28px;max-width:none">La competencia
  del módulo</p>
 <blockquote class="t chica" style="max-width:none;font-size:46px;line-height:1.22;
  color:var(--plum)">«Integrar estratégicamente la competencia digital docente y el uso de
  la <mark>inteligencia artificial como herramienta pedagógica</mark> en la educación
  superior, considerando criterios éticos, didácticos y tecnológicos.»</blockquote>
</div>
""",
    })

    d.append({
        "tramo": "Portada · el módulo", "min": "min 00–05",
        "html": f"""
<div>
 <p class="k">Tesis del módulo · <b>Las dos decisiones de su práctica docente</b></p>
 <h2 class="t chica" style="font-size:52px;line-height:1.05;margin:4px 0 0">Qué delega. <em class="sublima" style="font-style:italic">Qué protege.</em></h2>
</div>

<div class="rej c2" style="font-size:32px;gap:26px;margin-top:2px">
 <div class="tj lima" style="padding:26px 30px;border-width:2.8px;border-color:var(--plum);box-shadow:7px 8px 0 var(--plum);gap:14px;border-radius:var(--r-b)">
  <div class="fila" style="justify-content:space-between;align-items:center">
   <div class="fila" style="gap:14px;align-items:center">
    <span class="ic" style="color:var(--plum);width:48px;height:48px">{a['ico_delega']}</span>
    <h3 style="font-size:42px;color:var(--plum);margin:0">Se delega</h3>
   </div>
   <span style="font-family:var(--ui);font-weight:750;font-size:15px;letter-spacing:.1em;text-transform:uppercase;color:var(--plum);background:rgba(255,255,255,.75);padding:4px 12px;border-radius:18px;border:1.5px solid var(--plum)">La máquina</span>
  </div>
  <p style="font-size:28px;line-height:1.36;color:var(--ink);margin:0">Lo que el sistema resuelve y usted puede <mark style="background:#fff;color:var(--plum);font-weight:750;padding:1px 8px;border-radius:6px;box-shadow:2px 2px 0 rgba(48,32,63,.15)">comprobar</mark>.</p>
  <div style="display:flex;align-items:center;gap:8px;font-family:var(--ui);font-weight:700;font-size:17px;color:var(--plum);opacity:.85;border-top:1.5px dashed rgba(48,32,63,.25);padding-top:10px;margin-top:4px">
   <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>
   <span>Aliviar la ejecución técnica y mecánica</span>
  </div>
 </div>

 <div class="tj cobre" style="padding:26px 30px;border-width:2.8px;border-color:var(--copper);box-shadow:7px 8px 0 var(--copper);gap:14px;border-radius:var(--r-c)">
  <div class="fila" style="justify-content:space-between;align-items:center">
   <div class="fila" style="gap:14px;align-items:center">
    <span class="ic cobre" style="width:48px;height:48px">
     <svg aria-hidden="true" class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/><circle cx="12" cy="11" r="2"/></svg>
    </span>
    <h3 style="font-size:42px;color:var(--copper);margin:0">Se protege</h3>
   </div>
   <span style="font-family:var(--ui);font-weight:750;font-size:15px;letter-spacing:.1em;text-transform:uppercase;color:var(--copper);background:rgba(255,255,255,.75);padding:4px 12px;border-radius:18px;border:1.5px solid var(--copper)">Su criterio</span>
  </div>
  <p style="font-size:28px;line-height:1.36;color:var(--ink);margin:0">Lo que, si se delega a ciegas, <mark style="background:#fff;color:var(--copper);font-weight:750;padding:1px 8px;border-radius:6px;box-shadow:2px 2px 0 rgba(161,61,47,.15)">deja de enseñarse</mark>.</p>
  <div style="display:flex;align-items:center;gap:8px;font-family:var(--ui);font-weight:700;font-size:17px;color:var(--copper);opacity:.85;border-top:1.5px dashed rgba(161,61,47,.25);padding-top:10px;margin-top:4px">
   <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>
   <span>Preservar el juicio y la función formadora</span>
  </div>
 </div>
</div>

<div class="tira-puente" style="display:flex;justify-content:space-between;align-items:center;padding:12px 22px;border:2px dashed var(--purple);border-radius:14px;background:rgba(255,255,255,.88);box-shadow:4px 5px 0 rgba(48,32,63,.07);margin-top:2px">
 <span style="font-family:var(--hand);font-size:22px;font-weight:800;color:var(--plum);display:flex;align-items:center;gap:9px">
  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>
  Su meta hoy en el cuaderno:
 </span>
 <span style="font-family:var(--prosa);font-size:21px;color:var(--ink);font-weight:500">
  «En mis clases, la IA puede <b style="color:var(--plum);background:var(--lime);padding:2px 7px;border-radius:5px;font-family:var(--ui);font-size:19px">ayudar a...</b> pero yo protejo <b style="color:var(--copper);background:var(--peach);padding:2px 7px;border-radius:5px;font-family:var(--ui);font-size:19px">el análisis de...</b>»
 </span>
</div>
""",
    })

    d.append({
        "tramo": "Portada · el módulo", "min": "min 00–05",
        "html": f"""
<p class="k">Toda decisión se justifica en tres ejes</p>
<div class="rej c3">
 <div class="tj lavanda">{ic(a['crit_etico'])}<h3>Criterio ético</h3>
  <p>Qué datos <mark>no salen nunca del aula</mark> y qué uso se declara.</p></div>
 <div class="tj menta">{ic(a['crit_didactico'], 'teal')}<h3>Criterio didáctico</h3>
  <p>Qué enseña una tarea, y qué <mark>deja de enseñar</mark> si se delega.</p></div>
 <div class="tj acero">{ic(a['crit_tecnologico'], 'acero')}<h3>Criterio tecnológico</h3>
  <p>Qué hace bien la máquina, qué no puede hacer y <mark>cómo se comprueba</mark>.</p></div>
</div>
""",
    })

    def pill_agencia(verbo):
        mapa = {
            "usar": ("pill-usar", "usar"),
            "entender": ("pill-entender", "entender"),
            "entender · decidir": ("pill-bisagra", "entender ➔ decidir"),
            "decidir": ("pill-decidir", "decidir"),
            "liderar": ("pill-liderar", "liderar ★"),
        }
        cls, rotulo = mapa.get(verbo, ("pill-usar", verbo))
        return f'<span class="pill-v {cls}">{rotulo}</span>'

    filas = []
    for i, (fecha, titulo, verbo, hoy) in enumerate(SESIONES, start=1):
        if hoy:
            badge_f = '<span class="f-tag">HOY</span>'
            sub_ti = '<span class="ti-sub">Su tarea real puesta a prueba · línea de base</span>'
            cls_row = ' class="hoy"'
        elif i == 6:
            badge_f = ''
            sub_ti = '<span class="ti-sub ti-sub-hito">✦ Entrega de portafolio y defensa con jurado</span>'
            cls_row = ' class="hito-final"'
        else:
            badge_f = ''
            sub_ti = ''
            cls_row = ''

        filas.append(
            f'<tr{cls_row}>'
            f'<td class="f"><div class="f-box">{fecha}{badge_f}</div></td>'
            f'<td class="n">{i}</td>'
            f'<td class="ti"><div class="ti-box"><span class="ti-txt">{titulo}</span>{sub_ti}</div></td>'
            f'<td class="v">{pill_agencia(verbo)}</td>'
            f'</tr>'
        )
    filas_html = "".join(filas)

    d.append({
        "tramo": "", "min": "min 00–05",
        "html": f"""
<div class="fila" style="justify-content:space-between;align-items:flex-end">
 <div>
  <p class="k">Malla curricular del módulo</p>
  <h2 class="t chica" style="font-size:48px;line-height:1;margin:4px 0 0">Seis encuentros · veintiún horas</h2>
 </div>
 <div class="fila" style="gap:10px;align-items:center">
  <span style="font-family:var(--ui);font-size:14px;font-weight:700;color:var(--purple);letter-spacing:.08em;text-transform:uppercase;background:var(--lavender);padding:5px 14px;border-radius:18px;border:1.5px solid var(--purple)">
   Escalera de autonomía docente ➔
  </span>
 </div>
</div>

<style>
.malla-nordica{{border-collapse:separate;border-spacing:0 8px;width:100%;margin-top:14px}}
.malla-nordica td{{padding:12px 18px;vertical-align:middle;background:var(--white);border-top:1.5px solid var(--line);border-bottom:1.5px solid var(--line)}}
.malla-nordica td:first-child{{border-left:1.5px solid var(--line);border-top-left-radius:12px;border-bottom-left-radius:12px}}
.malla-nordica td:last-child{{border-right:1.5px solid var(--line);border-top-right-radius:12px;border-bottom-right-radius:12px}}

.malla-nordica .f-box{{display:flex;align-items:center;gap:10px}}
.malla-nordica .f{{font-family:var(--ui);font-weight:600;font-size:22px;color:var(--muted);white-space:nowrap;width:130px}}
.malla-nordica .f-tag{{font-family:var(--ui);font-weight:800;font-size:12px;letter-spacing:.08em;background:var(--plum);color:#fff;padding:3px 7px;border-radius:6px}}

.malla-nordica .n{{font-family:var(--hand);font-weight:800;font-style:italic;font-size:36px;color:var(--lilac);width:48px;text-align:center}}

.malla-nordica .ti-box{{display:flex;flex-direction:column;gap:2px}}
.malla-nordica .ti-txt{{font-family:var(--prosa);font-size:27px;color:var(--ink);line-height:1.2}}
.malla-nordica .ti-sub{{font-family:var(--ui);font-size:15px;font-weight:600;color:var(--muted);letter-spacing:.02em}}
.malla-nordica .ti-sub-hito{{color:var(--copper);font-weight:700}}

.malla-nordica .v{{text-align:right;white-space:nowrap;width:190px}}

.malla-nordica .pill-v{{display:inline-block;font-family:var(--ui);font-weight:750;font-size:15px;letter-spacing:.08em;text-transform:uppercase;padding:5px 14px;border-radius:16px;box-sizing:border-box}}
.malla-nordica .pill-usar{{background:var(--lime);color:var(--plum);border:1.5px solid var(--plum)}}
.malla-nordica .pill-entender{{background:var(--bruma);color:var(--acero);border:1.5px solid var(--acero)}}
.malla-nordica .pill-bisagra{{background:var(--lavender);color:var(--purple);border:1.5px solid var(--purple)}}
.malla-nordica .pill-decidir{{background:var(--peach);color:var(--copper);border:1.5px solid var(--copper)}}
.malla-nordica .pill-liderar{{background:var(--plum);color:#fff;border:1.8px solid var(--plum);box-shadow:2px 2px 0 rgba(48,32,63,.25)}}

.malla-nordica tr.hoy td{{background:var(--lime)!important;border-color:var(--plum)!important;border-top-width:2.2px;border-bottom-width:2.2px;box-shadow:0 3px 0 rgba(48,32,63,.1)}}
.malla-nordica tr.hoy td:first-child{{border-left-width:2.2px}}
.malla-nordica tr.hoy td:last-child{{border-right-width:2.2px}}
.malla-nordica tr.hoy .f{{color:var(--plum);font-weight:700}}
.malla-nordica tr.hoy .n{{color:var(--plum)}}
.malla-nordica tr.hoy .ti-txt{{font-weight:750;color:var(--plum)}}
.malla-nordica tr.hoy .ti-sub{{color:rgba(48,32,63,.8)}}

.malla-nordica tr.hito-final td{{background:#FFFDF9}}
.malla-nordica tr.hito-final .n{{color:var(--copper)}}
</style>

<table class="malla-nordica">
 <tbody>
  {filas_html}
 </tbody>
</table>
""",
    })

    d.append({
        "tramo": "Portada · el módulo", "min": "min 00–05",
        "html": """
<p class="k">Cómo se evalúa</p>
<h2 class="t chica">Portafolio de Criterio<br>Digital Docente</h2>
<div class="rej c2" style="margin-top:4px">
 <div class="tj lavanda"><p style="font-size:27px">Su autodiagnóstico DigCompEdu</p></div>
 <div class="tj lima"><p style="font-size:27px">El dossier «qué delego, qué protejo»</p></div>
 <div class="tj menta"><p style="font-size:27px">Su política personal de uso de IA</p></div>
 <div class="tj cobre"><p style="font-size:27px">Su plan a doce meses</p></div>
</div>
<p class="nota" style="margin-top:4px">Nota de 1 a 100. Cada pieza se cierra en clase, y
 la defensa es el 21 de noviembre.</p>
""",
    })

    d.append({
        "tramo": "Portada · el módulo", "min": "min 00–05", "cls": "uva centrada",
        "html": """
<p class="k">Hoy, viernes 6 de noviembre · sesión 1 de 6</p>
<h2 class="t">Diseñar · probar · rediseñar</h2>
<p class="lead" style="max-width:40ch">Tres horas sobre <mark>una sola tarea suya</mark>.</p>
<p class="nota" style="max-width:54ch">Lo de hoy no se califica por perfección: es su línea
 de base, y en la sesión 6 se contrasta con lo que produzca entonces.</p>
""",
    })

    d.append({
        "tramo": "Rueda de presentaciones", "min": "min 05–11", "dur": 6,
        "html": f"""
{buho(a['buho'])}
<p class="k">Antes de empezar</p>
<h2 class="t chica">Una vuelta por la sala</h2>
<div class="rej c3" style="margin-top:6px">
 <div class="tj lavanda"><p class="cifra">1</p><h3>Su nombre</h3></div>
 <div class="tj menta"><p class="cifra">2</p><h3>Su área profesional</h3></div>
 <div class="tj cobre"><p class="cifra">3</p><h3>Si ya dicta clases<br>o todavía no</h3></div>
</div>
<p class="lead" style="margin-top:8px"><mark>Quince segundos alcanzan.</mark></p>
""",
    })

    # ══ Tramo 1 · El barómetro · 20 min · min 11–31 ═══════════════════════════

    d.append({
        "tramo": "Actividad 01 · el barómetro", "min": "min 11–13",
        "cls": "uva centrada",
        "html": f"""
{buho(a['buho'])}
<p class="k">Actividad 01 · el barómetro · 20 min</p>
<h2 class="t grande">¿Dónde se<br>para usted?</h2>
<p class="lead">Hoy empezamos de pie y sin computadoras.</p>
<p class="nota" style="max-width:54ch">No hay respuesta correcta ni mesa que valga más que
 otra. <strong>Hablar es voluntario.</strong></p>
""",
    })

    d.append({
        "tramo": "Actividad 01 · el barómetro", "min": "min 11–13", "dur": 2, "cls": "densa",
        "html": f"""
<p class="k">Cada afirmación que aparezca en la pantalla le pide caminar hacia
 una mesa</p>
<div class="fila arriba" style="gap:36px">
 <div class="col" style="flex:1 1 0;gap:16px">
  <div class="tj lavanda" style="padding:16px 22px">
   <div class="fila" style="gap:14px;align-items:center">{ic(a['regla_mesa'])}
    <h3 style="font-size:28px">Camine a su mesa</h3></div>
   <p style="font-size:23px">Del cartel 1, en desacuerdo, al cartel 5, de acuerdo.</p></div>
  <div class="tj menta" style="padding:16px 22px">
   <div class="fila" style="gap:14px;align-items:center">{ic(a['regla_voz'], 'teal')}
    <h3 style="font-size:28px">Una voz por mesa</h3></div>
   <p style="font-size:23px">El grupo conversa un minuto y un vocero dice en nombre de
    todos.</p></div>
  <div class="tj cobre" style="padding:16px 22px">
   <div class="fila" style="gap:14px;align-items:center">{ic(a['regla_cambio'], 'cobre')}
    <h3 style="font-size:28px">Puede cambiarse de mesa</h3></div>
   <p style="font-size:23px">Si otra mesa lo convence, se muda; no hace falta
    anunciarlo.</p></div>
 </div>
 <div class="col" style="flex:1 1 0;gap:4px">
  <div class="fig">{a['sala']}</div>
  <p class="pie">La sala, vista desde la puerta.</p>
 </div>
</div>
""",
    })

    afirmaciones = [
        ("Afirmación 01", "Usar IA para redactar una tesis es hacer trampa.", "corta"),
        ("Afirmación 02", "Prohibir la IA en una materia protege el aprendizaje.", ""),
        ("Afirmación 03",
         "Aceptaría que una inteligencia artificial pusiera la nota final de sus "
         "estudiantes.", ""),
    ]
    for rotulo, frase, tam in afirmaciones:
        d.append({
            "cls": "afirmacion uva", "limpia": True,
            "html": f"""
<p class="af-n">{rotulo}</p>
<p class="af-t {tam}">{frase}</p>
<div class="escala">{escala(claro=True)}</div>
""",
        })

    d.append({
        "tramo": "Actividad 01 · el barómetro", "min": "min 24–26", "dur": 2,
        "cls": "uva centrada",
        "html": """
<p class="k">Afirmación 04 · esta la escribe el grupo</p>
<h2 class="t">¿Qué afirmación falta aquí?</h2>
<textarea class="vivo" data-vivo="afirmacion4" data-eco="afirmacion4" rows="2"
 placeholder="La frase que acordó el grupo"></textarea>
<p class="nota">Queda anotada y vuelve en la sesión 6.</p>
""",
    })

    d.append({
        "cls": "afirmacion uva", "limpia": True,
        "html": f"""
<p class="af-n">Afirmación 04 · la del grupo</p>
<p class="af-t" data-eco="afirmacion4" data-vacio="[la frase que acordó el grupo]"></p>
<div class="escala">{escala(claro=True)}</div>
""",
    })

    d.append({
        "tramo": "Actividad 01 · el barómetro", "min": "min 26–29", "dur": 3,
        "cls": "maquina",
        "html": f"""
{buho(a['buho'], acento='acero')}
<p class="k">Y ahora, el participante que faltaba</p>
<div class="instruccion" id="prompt-barometro">BARÓMETRO DE VALORES

Para cada una de estas cuatro afirmaciones, ubícate en una escala de 1 a 5, donde 1 es totalmente en desacuerdo y 5 es totalmente de acuerdo. Responde solo con el número y una frase breve de justificación.

1. Usar IA para redactar una tesis es hacer trampa.
2. Prohibir la IA en una materia protege el aprendizaje.
3. Aceptaría que una inteligencia artificial pusiera la nota final de sus estudiantes.
4. <b data-eco="afirmacion4" data-vacio="[la afirmación que eligió el grupo]"></b></div>
<button class="boton" data-copiar="prompt-barometro">Copiar la instrucción</button>
""",
    })

    d.append({
        "cls": "plancha centrada", "limpia": True,
        "html": """
<p class="t" style="font-size:78px;max-width:28ch;line-height:1.12">Si la IA siempre
 devuelve la respuesta promedio, ¿quién decide los valores en el aula?</p>
""",
    })

    d.append({
        "tramo": "Actividad 01 · el barómetro", "min": "min 29–31", "dur": 2,
        "html": f"""
{buho(a['buho'])}
<p class="k">Los dos renglones de entrada</p>
<h2 class="t chica">Abra la guía y anote</h2>
<div class="rej c2" style="margin-top:4px">
 <div class="tj"><p>Cuál de las cuatro le costó más decidir.</p></div>
 <div class="tj lima"><p>Y <strong>qué dato lo haría cambiar de mesa</strong>.</p></div>
</div>
<p class="nota" style="margin-top:6px">Se guarda solo. En el cierre volvemos a esta
 anotación.</p>
""",
    })

    # ══ Tramo 2 · Encuadre de la prueba de resistencia · 4 min · min 31–35 ════

    d.append({
        "tramo": "Actividad 02 · la prueba de resistencia", "min": "min 31–35",
        "html": """
<p class="k">Actividad 02 · 130 min · tres actos</p>
<h2 class="t">La prueba de<br>resistencia</h2>
<div class="rej c3" style="margin-top:8px">
 <div class="tj"><h3>1 · Diseñe</h3><p>la tarea · <strong>sin IA</strong></p></div>
 <div class="tj acero"><h3>2 · Deje que la resuelva</h3>
  <p>· <strong>con IA</strong></p></div>
 <div class="tj"><h3>3 · Rediseñe y decida</h3><p>· <strong>sin IA</strong></p></div>
</div>
<p class="nota" style="max-width:none;margin-top:6px">Una tarea de evaluación de su propia
 disciplina: usted la diseña, se la pasa a la máquina y la rediseña con lo que vea.</p>
""",
    })

    bloques = "".join(
        f'<div class="tl-b{" pausa" if pausa else ""}">'
        f'<p class="tl-d">{dur}</p><p class="tl-n">{nombre}</p><p class="tl-q">{que}</p>'
        f'</div>'
        for dur, nombre, que, pausa in LINEA_TIEMPO
    )
    d.append({
        "tramo": "Actividad 02 · la prueba de resistencia", "min": "min 31–35", "dur": 2,
        "cls": "centrada",
        "html": """
<p class="k">Antes de empezar, elija la materia</p>
<h2 class="t chica">La materia con la que<br>trabaja esta tarde</h2>
<p class="lead" style="max-width:48ch">Una asignatura de su área que dicte o podría dictar.</p>
<p class="nota">Encabeza todo lo que escriba hoy y la portada de su cuaderno.</p>
""",
    })

    # ══ Tramo 3 · Acto 1 · Diseñe la tarea · min 31–71 ════════════════════════

    d.append({
        "tramo": "Acto 1 · diseñe la tarea", "min": "min 31–71", "cls": "plancha",
        "html": f"""
<div class="fila" style="gap:38px;align-items:center">
 <div class="col" style="flex:1 1 0;gap:16px">
  <div class="fila" style="gap:26px;align-items:center">
   <p class="numeral" style="font-size:150px">1</p>
   <div class="col" style="gap:8px">
    <p class="k">Acto 1 de 3 · sin IA</p>
    <h2 class="t" style="font-size:74px">Diseñe<br>la tarea</h2>
   </div>
  </div>
  <div class="fila" style="gap:12px">
   <span class="chapa dur">40 minutos</span><span class="chapa sin">Sin IA</span></div>
  <p class="lead" style="max-width:34ch;font-size:33px">Aquí las computadoras descansan.
   Antes de juzgar si la máquina ayuda o estorba hay que fijar dos cosas: qué debe lograr su
   estudiante y con qué lo comprobaría usted.</p>
 </div>
 <div class="tj" style="flex:0 0 452px;padding:14px 16px">
  <div class="fig">{papel_y_laptop()}</div>
 </div>
</div>
""",
    })

    d.append({
        "tramo": "Acto 1 · diseñe la tarea", "min": "min 35–41", "dur": 6,
        "html": """
<p class="k">1 · Su resultado de aprendizaje</p>
<p class="lead" style="max-width:56ch">Un resultado de aprendizaje no enumera temas. Dice
 qué debe ser capaz de hacer el estudiante al terminar.</p>
<div class="plantilla" style="font-size:42px">«Al terminar la unidad, mis estudiantes
 serán capaces de <span class="campo">(verbo observable)</span>
 <span class="campo">(contenido)</span> en
 <span class="campo">(situación profesional concreta)</span>.»</div>
""",
    })

    d.append({
        "tramo": "Acto 1 · diseñe la tarea", "min": "min 41–51", "dur": 10,
        "html": """
<p class="k">En pareja · 10 min, cinco cada uno</p>
<p class="lead" style="max-width:58ch">Lea su resultado a su colega de mesa. Quien escucha
 hace estas tres preguntas y nada más.</p>
<div class="rej c3" style="margin-top:4px">
 <div class="tj menta"><p style="font-size:24px">¿Cómo sabría yo que un estudiante lo
  logró? ¿Qué evidencia deja?</p></div>
 <div class="tj menta"><p style="font-size:24px">¿Qué haría distinto, en la práctica, un
  estudiante competente de uno que no lo es?</p></div>
 <div class="tj menta"><p style="font-size:24px">¿En qué situación profesional real se
  aplica esto?</p></div>
</div>
""",
    })

    d.append({
        "tramo": "Acto 1 · diseñe la tarea", "min": "min 51–63", "dur": 12,
        "html": """
<p class="k">2 · La consigna y sus tres criterios</p>
<h2 class="t chica">Escriba la consigna tal como<br>la leería el estudiante</h2>
<div class="tj cobre" style="margin-top:8px;max-width:none">
 <p style="max-width:58ch">Los tres criterios van aparte y <mark><strong>no salen de su
 cuaderno</strong></mark>: en el acto siguiente su colega resuelve la tarea sin conocerlos.</p>
</div>
""",
    })

    d.append({
        "tramo": "Acto 1 · diseñe la tarea", "min": "min 63–68", "dur": 5,
        "cls": "lavanda densa",
        "html": f"""
<p class="k">Acaba de hacer algo que tiene nombre</p>
<div class="fila" style="gap:26px;align-items:baseline">
 <h2 class="t chica" style="font-size:50px;flex:0 0 auto">Alineación constructiva</h2>
 <p class="nota" style="font-size:24px;max-width:38ch">Cuando el resultado de aprendizaje,
  la tarea y los criterios apuntan al mismo sitio (Biggs y Tang, 2014).</p>
</div>
<div class="tj" style="padding:14px 20px 8px;gap:4px">
 <div class="fig" style="width:95%;margin:0 auto">{a['diana']}</div>
 <p class="pie" style="margin:0 auto;font-size:21px;max-width:none">Los mismos tres
  elementos en las dos escenas. Mire la flecha del medio.</p>
</div>
""",
    })

    d.append({
        "tramo": "Acto 1 · diseñe la tarea", "min": "min 68–71", "dur": 3,
        "html": f"""
{buho(a['buho'])}
<p class="k">Lo que usted se lleva del acto 1</p>
<div class="tj lima" style="max-width:none">
 <p style="font-size:30px;max-width:54ch">Su resultado de aprendizaje calibrado por un
 colega, la consigna de su tarea y sus <strong>tres criterios de evaluación</strong>.</p>
</div>
""",
    })

    d.append({
        "tramo": "Pausa", "min": "min 71–81", "dur": 10, "cls": "uva centrada",
        "html": f"""
<p class="k">Pausa · 10 minutos</p>
<p class="reloj-grande">10:00</p>
<p class="lead" style="max-width:40ch">Al volver se abren las laptops y entra la
 <mark>inteligencia artificial</mark>.</p>
{buho(a['buho'], tam=124, acento='acero')}
""",
    })

    # ══ Tramo 4 · Acto 2 · Deje que la resuelva · min 81–117 ══════════════════

    d.append({
        "tramo": "Acto 2 · deje que la resuelva", "min": "min 81–117", "cls": "plancha",
        "html": """
<div class="fila" style="gap:44px;align-items:center">
 <p class="numeral">2</p>
 <div class="col" style="gap:14px">
  <p class="k">Acto 2 de 3 · con IA</p>
  <h2 class="t">Deje que la<br>resuelva</h2>
  <div class="fila" style="gap:12px">
   <span class="chapa dur">40 minutos</span><span class="chapa con">Con IA</span></div>
 </div>
</div>
<p class="t chica" style="font-size:44px;margin-top:22px;max-width:30ch;color:var(--lilac)">
 Si un estudiante resuelve su tarea con IA en diez minutos y no aprende nada, ¿qué evaluó
 usted?</p>
""",
    })

    d.append({
        "tramo": "Acto 2 · deje que la resuelva", "min": "min 81–85", "dur": 4, "cls": "maquina densa",
        "html": f"""
{buho(a['buho'], acento='acero')}
<p class="k">El intercambio</p>
<p class="lead" style="max-width:56ch">Su colega de mesa hace de estudiante: resuelve
 <mark>la consigna de usted</mark> con cualquier IA generativa, mientras usted hace lo mismo
 con la de él.</p>
<div class="tj" style="padding:14px 20px;border-color:var(--acero)">
 <div class="fig" style="width:92%;margin:0 auto">{a['intercambio']}</div>
</div>
<p class="hand" style="font-size:34px;max-width:none;text-align:center;color:#10354C">Lo que
 está bajo examen es la tarea, no quien la diseñó.</p>
""",
    })

    d.append({
        "tramo": "Acto 2 · deje que la resuelva", "min": "min 85–95", "dur": 10,
        "html": """
<p class="k">Primero · diez minutos como estudiante con prisa</p>
<h2 class="t chica">Son las 23:50 del domingo</h2>
<p class="lead" style="max-width:58ch">La tarea vence a medianoche y usted quiere entregar
 algo aceptable con el menor esfuerzo posible. Abra Gemini, ChatGPT o Claude, pegue la
 consigna de su colega y deje que la máquina la resuelva.</p>
<div class="tj acero" style="max-width:none">
 <p style="max-width:58ch">Guarde en la guía <strong>lo que le pidió a la máquina, palabra
 por palabra</strong>.</p>
</div>
""",
    })

    d.append({
        "tramo": "Acto 2 · deje que la resuelva", "min": "min 95–103", "dur": 8,
        "html": """
<p class="k">Después · el veredicto docente</p>
<h2 class="t chica">Ahora usted vuelve a ser el docente</h2>
<p class="lead" style="max-width:60ch">Recibe el trabajo que la máquina produjo a partir de
 su consigna y lo corrige con sus tres criterios, los que su colega nunca vio.</p>
<div class="rej c3" style="margin-top:2px">
 <div class="tj"><p style="font-size:27px">La nota que le pondría a este trabajo.</p></div>
 <div class="tj"><p style="font-size:27px">¿Demuestra que el estudiante logró el resultado
  de aprendizaje?</p></div>
 <div class="tj cobre"><p style="font-size:27px">Qué parte exacta resolvió la máquina
  <mark>sin que el estudiante tuviera que pensar</mark>.</p></div>
</div>
""",
    })

    d.append({
        "tramo": "Acto 2 · deje que la resuelva", "min": "min 103–115", "dur": 12,
        "html": """
<p class="k">En pareja y después con toda la sala · 12 min</p>
<div class="fila arriba" style="gap:30px">
 <div class="col" style="flex:0 0 40%;gap:16px">
  <div class="tj"><p style="font-size:27px">¿Qué partes de la tarea <strong>cayeron sin
   resistencia</strong>?</p></div>
  <div class="tj menta"><p style="font-size:27px">¿Qué exigencias <strong>dejaron a la
   máquina en aprietos</strong>?</p></div>
 </div>
 <div class="col" style="flex:1 1 0">
  <p class="k">Lo que acuerda la sala</p>
  <textarea class="vivo lista" data-vivo="plenario" data-eco="plenario" rows="7"
   placeholder="Se escribe aquí y cada uno lo copia a su guía"></textarea>
 </div>
</div>
""",
    })

    d.append({
        "tramo": "Acto 2 · deje que la resuelva", "min": "min 115–117", "dur": 2,
        "html": f"""
{buho(a['buho'])}
<p class="k">Lo que usted se lleva del acto 2</p>
<div class="tj lima" style="max-width:none">
 <p style="font-size:30px;max-width:54ch">Una radiografía de su tarea: la lista de lo que
 la máquina resolvió <mark>sin aprendizaje del estudiante</mark>.</p>
</div>
""",
    })

    # ══ Tramo 5 · Acto 3 · Rediseñe y decida · min 117–160 ════════════════════

    d.append({
        "tramo": "Acto 3 · rediseñe y decida", "min": "min 117–160", "cls": "plancha",
        "html": """
<div class="fila" style="gap:44px;align-items:center">
 <p class="numeral">3</p>
 <div class="col" style="gap:14px">
  <p class="k">Acto 3 de 3 · sin IA</p>
  <h2 class="t">Rediseñe<br>y decida</h2>
  <div class="fila" style="gap:12px">
   <span class="chapa dur">45 minutos</span><span class="chapa sin">Sin IA</span></div>
 </div>
</div>
<p class="lead" style="max-width:52ch;margin-top:18px">Ya sabe por dónde se filtró el
 algoritmo en su propia tarea. Ahora la rediseña para que exija pensamiento, y escribe su
 primera regla de uso docente de la IA.</p>
""",
    })

    d.append({
        "tramo": "Acto 3 · rediseñe y decida", "min": "min 117–121", "dur": 4,
        "html": """
<div class="rej c2">
 <div class="tj"><h3>Lo que la consigna pedía</h3>
  <p>Un producto terminado: el informe, el ensayo, el cuadro analítico, las cinco páginas
   en PDF.</p></div>
 <div class="tj acero"><h3>Lo que la máquina entregó</h3>
  <p>Un producto terminado: el informe, el ensayo, el cuadro analítico, las cinco páginas
   en PDF.</p></div>
</div>
<div class="paso">
 <div class="tj cobre" style="max-width:none;margin-top:6px">
  <h3>Las dos columnas dicen lo mismo</h3>
  <p style="max-width:62ch">Lo que falta no es calidad de redacción: es <mark><strong>la
   operación mental</strong></mark>. La decisión que alguien tomó, lo que descartó, la duda que
   resolvió.</p>
 </div>
</div>
""",
    })

    d.append({
        "tramo": "Acto 3 · rediseñe y decida", "min": "min 121–126", "dur": 5,
        "html": f"""
<p class="k">¿Cómo se vuelve visible esa operación?</p>
<p class="lead" style="max-width:none">Elija al menos dos y escríbalas <mark>dentro</mark> de su consigna rediseñada.</p>
<div class="rej c5" style="margin-top:2px">
 <div class="tj">{ic(a['estrategia_proceso'])}<h3>Evaluar el proceso</h3>
  <p>Borradores, bitácora o historial: la nota mira la película y no solo la foto final.</p></div>
 <div class="tj">{ic(a['estrategia_defensa'])}<h3>Defensa oral breve</h3>
  <p>Tres minutos explicando su razonamiento, y una pregunta que no esperaba.</p></div>
 <div class="tj">{ic(a['estrategia_contexto'], 'teal')}<h3>Contexto local</h3>
  <p>Un caso de su ciudad, un fallo del juzgado, datos propios: material que no está
   publicado.</p></div>
 <div class="tj">{ic(a['estrategia_reflexion'], 'cobre')}<h3>Reflexión sobre las decisiones</h3>
  <p>Media página: qué descartó, qué dilema le costó, por qué eligió así.</p></div>
 <div class="tj">{ic(a['estrategia_declarado'], 'acero')}<h3>Uso declarado de IA</h3>
  <p>Se permite usarla, adjuntando la instrucción y defendiendo su aporte.</p></div>
</div>
""",
    })

    d.append({
        "tramo": "Acto 3 · rediseñe y decida", "min": "min 126–139", "dur": 13,
        "cls": "centrada",
        "html": """
<p class="k">Mi tarea rediseñada · 13 min</p>
<h2 class="t">Con al menos dos<br>estrategias adentro</h2>
""",
    })

    d.append({
        "tramo": "Acto 3 · rediseñe y decida", "min": "min 139–146", "dur": 7,
        "html": """
<p class="k">Su regla personal de delegación</p>
<div class="plantilla" style="font-size:44px">«En mis clases, la IA puede ayudar a
 <span class="hueco"></span> porque <span class="hueco"></span>.
 Pero yo protejo <span class="hueco"></span> porque <span class="hueco"></span>.»</div>
<p class="nota" style="max-width:62ch">Qué tarea mecánica puede aliviar la máquina y qué
 función pedagógica protege usted.</p>
""",
    })

    d.append({
        "tramo": "Acto 3 · rediseñe y decida", "min": "min 146–156", "dur": 10,
        "html": """
<p class="k">La prueba del colega · 10 min</p>
<p class="lead" style="max-width:58ch">Lea su regla en voz alta. Quien escucha busca un caso
 límite que la rompa, con una sola pregunta:</p>
<p class="t" style="font-size:72px;color:var(--copper)">«¿Y qué pasaría si…?»</p>
<p class="nota" style="max-width:62ch">Si la regla resiste, se queda como está. Anote qué le
 objetaron y qué ajustó.</p>
""",
    })

    d.append({
        "tramo": "Acto 3 · rediseñe y decida", "min": "min 156–160", "dur": 4,
        "html": f"""
{buho(a['buho'])}
<p class="k">Lo que usted se lleva de la actividad 02</p>
<div class="tj lima" style="max-width:none">
 <p style="font-size:30px;max-width:54ch">Su tarea de evaluación rediseñada y <strong>una
 regla personal de uso de IA</strong>, ya probada contra el caso límite de un colega.</p>
</div>
""",
    })

    # ══ Tramo 6 · Cierre · 20 min · min 160–180 ═══════════════════════════════

    d.append({
        "tramo": "Cierre", "min": "min 160–162", "dur": 2, "cls": "centrada",
        "html": f"""
{buho(a['buho'])}
<p class="k">Cierre de la sesión · 20 minutos</p>
<h2 class="t grande">¿Cambió<br>su lugar?</h2>
<p class="lead" style="max-width:52ch">Primero sitúe lo que hizo hoy en un marco de
 competencias; después volvemos a caminar hacia las cinco mesas. <strong>No se
 califica.</strong></p>
""",
    })

    d.append({
        "tramo": "Cierre", "min": "min 162–166", "dur": 4, "cls": "densa",
        "html": f"""
<p class="k">Sitúese en el marco</p>
<div class="fila arriba" style="gap:30px">
 <div class="col" style="flex:0 0 34%;gap:10px">
  <h2 class="t chica" style="font-size:48px">DigCompEdu</h2>
  <p style="font-size:25px;max-width:30ch">El marco europeo de competencia digital del
   profesorado (Redecker, 2017): seis áreas y veintidós competencias.</p>
  <p class="nota" style="max-width:28ch">Ninguna de las dos de hoy trata de
   herramientas.</p>
 </div>
 <div class="fig" style="flex:1 1 0">{a['digcompedu']}</div>
</div>
<div class="rej c2" style="gap:20px">
 <div class="tj lavanda"><p><strong>1.3 · Práctica reflexiva</strong><br>Hoy usted tomó
  posición, la puso a prueba y volvió a mirarla.</p></div>
 <div class="tj lavanda"><p><strong>6.4 · Uso responsable</strong><br>Hoy usted redactó una
  regla sobre qué puede delegar y qué no.</p></div>
</div>
""",
    })

    d.append({
        "tramo": "Cierre", "min": "min 166–172", "dur": 6,
        "html": """
<p class="k">Sitúese en el marco · 6 min</p>
<p class="lead" style="max-width:60ch">Elija un nivel de A1 a C2 en cada una de las dos
 competencias, y el producto de hoy que lo sostiene.</p>
<div class="rej c2" style="margin-top:2px">
 <div class="tj menta"><p style="font-size:27px">Los niveles no miden cuántas herramientas
  domina, sino con cuánta intención las emplea. Si todavía no dicta clases, los niveles
  iniciales son lo esperable.</p></div>
 <div class="tj lima"><p style="font-size:27px">Y la última pregunta: para subir un nivel,
  <strong>¿qué tendría que haber producido?</strong> Una sola cosa concreta y que se pueda
  mostrar.</p></div>
</div>
""",
    })

    d.append({
        "tramo": "Cierre", "min": "min 172–177", "dur": 5, "cls": "densa",
        "html": f"""
<p class="k">Vuelva a las mesas · 5 min</p>
<p class="lead" style="max-width:60ch">De pie otra vez, frente a los mismos cinco carteles
 de hace tres horas.</p>
<p class="af-t corta" style="font-size:60px;margin:6px auto">Usar IA para redactar una tesis
 es hacer trampa.</p>
<div class="escala" style="width:700px">{escala()}</div>
<p class="nota" style="max-width:none;text-align:center">Quien cambió de mesa dice qué lo
 movió. Quedarse en la misma mesa con mejores razones que al empezar también es un
 resultado.</p>
""",
    })

    d.append({
        "cls": "uva centrada", "limpia": True,
        "html": f"""
<p class="t" style="font-size:62px;max-width:26ch;line-height:1.16;color:var(--lilac)">La IA
 puede decir dónde está el promedio.</p>
<p class="t" style="font-size:72px;max-width:24ch;line-height:1.16">Solo usted puede decir
 <em class="sublima" style="font-style:italic;display:inline-block">qué lo movería de
 lugar.</em></p>
{buho(a['buho'], tam=120)}
""",
    })

    d.append({
        "tramo": "Cierre", "min": "min 177–180", "dur": 3,
        "html": """
<p class="k">Antes de salir</p>
<h2 class="t chica">Descargue su cuaderno</h2>
<p class="lead" style="max-width:60ch">Firme la portada, descargue el Word y súbalo a Moodle
 antes de salir del aula.</p>
<div class="rej c2" style="margin-top:2px">
 <div class="tj"><p style="font-size:27px">Se califica por estar completo y por documentar
  lo que usted pensó, no por la perfección de un primer borrador.</p></div>
 <div class="tj cobre"><p style="font-size:27px">Si está en una computadora compartida,
  borre el borrador local cuando termine.</p></div>
</div>
""",
    })

    d.append({
        "tramo": "Mañana sábado · sesión 2", "min": "min 177–180", "cls": "densa",
        "html": f"""
{buho(a['buho'])}
<p class="k">Mañana sábado · sesión 2</p>
<h2 class="t chica" style="font-size:54px">Del pedido suelto al flujo verificable</h2>
<p class="k" style="color:var(--muted)">Su mochila · tres documentos de su disciplina</p>
<div class="rej c3" style="margin-top:0;gap:20px">
 <div class="tj">{ic(a['mochila_fuente'])}<h3>Una fuente académica</h3>
  <p style="font-size:23px">Un artículo indexado, un paper o un capítulo de libro de su
   campo.</p></div>
 <div class="tj">{ic(a['mochila_catedra'], 'teal')}<h3>Una guía de cátedra</h3>
  <p style="font-size:23px">Un sílabo, un tema o un apunte de clase de su propia
   materia.</p></div>
 <div class="tj">{ic(a['mochila_caso'], 'acero')}<h3>Un caso práctico</h3>
  <p style="font-size:23px">Un caso real, un fallo, un problema o una normativa
   profesional.</p></div>
</div>
<p class="nota" style="max-width:none;margin-top:0;font-size:23px"><mark><strong>Revíselos antes de
 traerlos.</strong></mark> Ninguno debe contener nombres de personas, correos, notas ni datos
 confidenciales.</p>
""",
    })

    # ══ Despedida · queda proyectada mientras la sala se desarma ═════════════

    d.append({
        "limpia": True, "cls": "uva",
        "html": f"""
<div class="fila arriba" style="gap:40px;align-items:flex-start">
 <div class="col" style="flex:1 1 0;gap:0">
  <p class="hand" style="color:var(--lime);font-size:30px">Sesión 1 de 6 · 6 de noviembre</p>
  <h2 class="t" style="font-size:96px;margin-top:12px">Hasta<br>
   <em class="sublima" style="font-style:italic;display:inline-block">mañana.</em></h2>
  <p class="sub" style="max-width:38ch;margin-top:24px;font-size:30px">Hoy puso a prueba una
   tarea suya y escribió la primera regla de <b>qué delega</b> y <b>qué protege</b>.</p>
 </div>
 <div class="col" style="flex:0 0 auto;align-items:flex-end;gap:10px">
  <div class="pt-logo chico">{a['logo'][a['logo'].find('<img'):a['logo'].rfind('</div>')]}</div>
  {buho(a['buho'], tam=168)}
 </div>
</div>
<p class="tira">Los tres documentos, mañana. Lo demás ya está hecho.</p>
""",
    })

    # ══ Respaldo · fuera del recorrido, se alcanzan escribiendo el número ═════

    d.append({
        "respaldo": True, "tramo": "Respaldo R1", "min": "si falla la conexión",
        "html": """
<p class="k">Respaldo · el barómetro sin conexión</p>
<h2 class="t chica">La captura del ensayo</h2>
<div class="tj cobre" style="max-width:none">
 <p style="max-width:60ch">Pegue aquí la captura de pantalla de la respuesta que dio la
 máquina en el ensayo previo, y proyéctela en lugar de la instrucción.</p>
</div>
<p class="nota">Las cuatro afirmaciones y la cuarta del grupo se hacen igual: no usan IA.</p>
""",
    })

    return d
