#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Escribe esd527-programa.html: el programa del módulo, en una página lista para
imprimir a PDF desde el navegador (Archivo → Imprimir → Guardar como PDF).

    python3 construir-programa.py

Documento de uso interno. No entra en OUT/ y por eso no se publica.
"""
import base64, io, os, re, sys

RAIZ = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(RAIZ, 'esd527-programa.html')
FUENTE_TIPOS = os.path.join(RAIZ, 'clases-html', 'sesion-01.html')
LOGO = os.path.join(RAIZ, 'LOGO UCB.png')

DOCENTE = 'Iván Fabricio Pedraza Araujo'

# --------------------------------------------------------------- datos

SECUENCIA = [
    ('ESD 528', 'Diseño con TIC e IA', False),
    ('ESD 527', 'Este módulo', True),
    ('ESD 529', 'Recursos didácticos', False),
    ('ESD 530', 'Ciberseguridad', False),
    ('ESD 531', 'Proyecto integrador', False),
]

COMPETENCIA = ('Integrar estratégicamente la competencia digital docente y el uso de la '
               'inteligencia artificial como herramienta pedagógica en la educación superior, '
               'considerando criterios éticos, didácticos y tecnológicos.')

EJES = [('eje-etico', 'Ético'), ('eje-didactico', 'Didáctico'), ('eje-tecnologico', 'Tecnológico')]

FRAGMENTOS = [
    ('F1', 'Integrar estratégicamente la competencia digital docente'),
    ('F2', 'El uso de la IA como herramienta pedagógica'),
    ('F3', 'En la educación superior'),
    ('F4', 'Considerando criterios éticos, didácticos y tecnológicos'),
]

ARCO = [
    ('Usar', 'S1 · S2', '¿Qué produce la herramienta y qué queda sin verificar?'),
    ('Entender', 'S3 · S4', '¿Cómo se nombra y se mide la competencia en juego?'),
    ('Decidir', 'S4 · S5', '¿Qué se delega, qué se protege y bajo qué regla declarada?'),
    ('Liderar', 'S6', '¿Qué postura se sostiene ante la transformación institucional?'),
]

# Cobertura: 2 = contenido principal del bloque · 1 = se toca como instrumento
# o como apoyo · 0 = no se trata. Derivada de los contenidos de cada sesión,
# que están más abajo en SESIONES.
CONTENIDOS_MINIMOS = [
    ('CM1', 'Marcos de competencia digital docente',
     'DigCompEdu · UNESCO ICT-CFT · ISTE', [1, 1, 2, 1, 0, 2]),
    ('CM2', 'Alfabetización digital e IA para docentes',
     'Verificación, anclaje documental y criterio agéntico', [2, 2, 2, 1, 2, 0]),
    ('CM3', 'Rol y práctica docente frente a la IA',
     'Delegación declarada, integridad académica y política de uso', [2, 2, 1, 2, 2, 2]),
    ('CM4', 'Transformación digital en educación superior',
     'Diagnóstico institucional con un marco internacional', [0, 0, 0, 0, 0, 2]),
]

SESIONES = [
    (1, 'Viernes 1', '3 h', 'Usar', 'usar',
     'Diagnóstico de la práctica docente propia con IA',
     'Discrimina qué produjo el modelo y qué exigió juicio docente; entrega una regla '
     'de delegación verificable por un tercero.',
     ['Alineación constructiva (Biggs y Tang, 2014)',
      'Verificación de salidas: qué retiene el modelo y qué inventa',
      'Referencia apócrifa: mecanismo y detección práctica',
      'Autodiagnóstico DigCompEdu, competencias 1.3 y 6.4'],
     ['Gemini', 'Instrumento DigCompEdu (JRC)'],
     ['F2', 'F4']),
    (2, 'Sábado 1', '4 h', 'Usar', 'usar',
     'Instrucción verificable, corpus propio y datos protegidos',
     'Escribe instrucciones con criterio de verificación integrado, construye un corpus '
     'documental como fuente anclada y declara qué información docente no se delega a '
     'ningún sistema.',
     ['Seis componentes de una instrucción auditable',
      'Generación aumentada por recuperación (RAG)',
      'Dato identificable y anonimización de registros académicos',
      'Flujo de varios pasos: verificación y veredicto escrito'],
     ['Gemini', 'Gemini Notebook', 'Perplexity'],
     ['F1', 'F2', 'F4']),
    (3, 'Viernes 2', '3 h', 'Entender', 'entender',
     'Marcos de competencia digital e IA agéntica',
     'Ubica su nivel en los tres marcos internacionales con evidencia propia y configura '
     'su primer asistente con punto de parada humano obligatorio.',
     ['DigCompEdu: seis áreas, niveles A1 a C2',
      'UNESCO ICT-CFT: tres niveles de apropiación',
      'ISTE Educators: siete roles',
      'Conversación frente a agente: cinco señales que obligan a elegir',
      'Configuración: instrucciones permanentes, fuentes adjuntas y punto de parada'],
     ['Gemini Notebook', 'Asistente configurable de Gemini', 'Google Antigravity'],
     ['F1', 'F2']),
    (4, 'Sábado 2', '4 h', 'Entender → decidir', 'bisagra',
     'Auditoría del diseño propio y construcción del programa de materia',
     'Aplica la rúbrica de tres ejes al material de ESD 528 y construye el programa de una '
     'materia propia: objetivos alineados y mapa de actividades con criterio de delegación '
     'declarado por tarea.',
     ['Rúbrica de tres ejes (ético, didáctico, tecnológico): construcción por descarte',
      'Auditoría triple: propia, automática y cruzada con un par',
      'Programa de asignatura: objetivos, actividades y categoría de delegación',
      'Criterio agéntico: cinco señales que definen cuándo una tarea exige un agente'],
     ['Gemini', 'Obsidian', 'Moodle'],
     ['F1', 'F3', 'F4']),
    (5, 'Viernes 3', '3 h', 'Decidir', 'decidir',
     'Diseño de una sesión e integridad académica',
     'Diseña una sesión completa de la materia construida en la sesión 4 (guía del '
     'estudiante, instrucciones de IA verificables y recursos adjuntos) y la somete a una '
     'prueba de elusión.',
     ['Diseño de sesión: detonante, guía del estudiante y producto calificado',
      'Instrucciones de IA verificables para las actividades de la sesión',
      'Falsos positivos en detección: por qué no son evidencia disciplinaria',
      'Prueba de elusión: verificar que la tarea no tiene atajos automáticos'],
     ['Detector de texto generado', 'Perplexity', 'Gemini en modo adversario'],
     ['F2', 'F3', 'F4']),
    (6, 'Sábado 3', '4 h', 'Liderar', 'liderar',
     'Instrumento de evaluación, transformación digital y defensa',
     'Construye el instrumento de evaluación de su materia con política de uso de IA '
     'integrada, diagnostica el nivel digital de su institución y defiende el portafolio '
     'ante un jurado de pares.',
     ['Rúbrica o instrumento objetivo: criterios verificables por tarea',
      'Política de uso de IA incorporada al instrumento, no como anexo',
      'Digitización, digitalización y transformación: tres procesos distintos',
      'UNESCO ICT-CFT aplicado sobre un documento institucional real'],
     ['Gemini Notebook', 'Obsidian', 'Moodle'],
     ['F1', 'F3', 'F4']),
]

PORTAFOLIO = [
    ('P1', 'Autodiagnóstico DigCompEdu con las evidencias de las sesiones 1 y 2', 'S3', 20),
    ('P2', 'Programa de una materia propia: objetivos alineados, actividades y criterio '
           'de delegación por tarea', 'S4', 25),
    ('P3', 'Diseño de una sesión de esa materia: guía del estudiante, instrucciones de IA '
           'verificables y recursos adjuntos', 'S5', 20),
    ('P4', 'Instrumento de evaluación objetivo con política de uso de IA integrada', 'S6', 15),
    ('', 'Defensa oral en tríada, grabada y subida a Moodle', 'S6', 10),
    ('', 'Evidencias de sesión: cinco entregables, dos puntos cada uno por completitud',
     'S1–S6', 10),
]


# --------------------------------------------------------------- piezas

def tipografias():
    """Toma de la guía de la sesión 1 las caras que este documento usa."""
    with open(FUENTE_TIPOS, encoding='utf-8') as fh:
        guia = fh.read()
    caras = re.findall(r'@font-face\{[^}]*\}', guia)
    quiero = [('Literata', 'normal'), ('Literata', 'italic'), ('IBM Plex Sans', 'normal')]
    salida = []
    for familia, estilo in quiero:
        for cara in caras:
            if ('font-family:"%s"' % familia) in cara and ('font-style:%s' % estilo) in cara:
                salida.append(cara)
                break
    if len(salida) != len(quiero):
        sys.exit('ERROR: no se encontraron todas las tipografías en ' + FUENTE_TIPOS)
    return '\n'.join(salida)


def logo():
    if not os.path.exists(LOGO):
        return None
    datos = open(LOGO, 'rb').read()
    try:
        from PIL import Image
        im = Image.open(io.BytesIO(datos)).convert('RGBA')
        caja = im.getbbox()
        if caja:
            im = im.crop(caja)
        ancho = 520
        im = im.resize((ancho, max(1, round(im.height * ancho / im.width))), Image.LANCZOS)
        im = im.quantize(colors=64, method=Image.FASTOCTREE)
        buf = io.BytesIO()
        im.save(buf, 'PNG', optimize=True)
        datos = buf.getvalue()
    except Exception:
        pass
    return 'data:image/png;base64,' + base64.b64encode(datos).decode('ascii')


def tabla_cobertura():
    cabecera = ''.join('<th>S%d</th>' % n for n in range(1, 7))
    filas = []
    for codigo, nombre, glosa, marcas in CONTENIDOS_MINIMOS:
        celdas = []
        for grado in marcas:
            if grado == 2:
                celdas.append('<td><span class="punto lleno" title="Contenido principal"></span></td>')
            elif grado == 1:
                celdas.append('<td><span class="punto hueco" title="Se toca como instrumento o apoyo"></span></td>')
            else:
                celdas.append('<td><span class="punto vacio"></span></td>')
        filas.append('<tr><th scope="row"><b>%s</b> %s<small>%s</small></th>%s</tr>'
                     % (codigo, nombre, glosa, ''.join(celdas)))
    return ('<table class="cobertura"><thead><tr><th scope="col">Contenido mínimo oficial</th>'
            + cabecera + '</tr></thead><tbody>' + ''.join(filas) + '</tbody></table>')


def tabla_sesiones():
    filas = []
    for (n, dia, horas, etapa, clase, titulo, resultado,
         contenidos, herramientas, frags) in SESIONES:
        lista = ''.join('<li>%s</li>' % c for c in contenidos)
        herr = ' · '.join(herramientas)
        chips = ''.join('<span class="chip f">%s</span>' % f for f in frags)
        filas.append(
            '<tr class="ses">'
            '<td class="ses-n"><b>%d</b><span>%s</span><span>%s</span>'
            '<span class="etapa %s">%s</span></td>'
            '<td class="ses-cuerpo">'
            '<p class="ses-t">%s</p><p class="ses-r">%s</p>'
            '<ul class="ses-c">%s</ul>'
            '<p class="ses-h"><b>Herramientas</b> %s</p></td>'
            '<td class="ses-f">%s</td>'
            '</tr>' % (n, dia, horas, clase, etapa, titulo, resultado, lista, herr, chips))
    return ('<table class="sesiones"><thead><tr>'
            '<th scope="col">Sesión</th>'
            '<th scope="col">Título, resultado de aprendizaje y contenidos</th>'
            '<th scope="col">Frag.</th></tr></thead><tbody>'
            + ''.join(filas) + '</tbody></table>')


def tabla_portafolio():
    filas = []
    for codigo, texto, cierra, puntos in PORTAFOLIO:
        etiqueta = ('<b>%s</b> ' % codigo) if codigo else ''
        filas.append('<tr><td>%s%s</td><td class="c">%s</td><td class="p">%d</td></tr>'
                     % (etiqueta, texto, cierra, puntos))
    total = sum(p for _, _, _, p in PORTAFOLIO)
    filas.append('<tr class="total"><td>Total</td><td class="c"></td><td class="p">%d</td></tr>'
                 % total)
    return ('<table class="portafolio"><thead><tr>'
            '<th scope="col">Pieza</th><th scope="col" class="c">Cierra en</th>'
            '<th scope="col" class="p">Pts.</th></tr></thead><tbody>'
            + ''.join(filas) + '</tbody></table>')


HOJA = r'''
:root{
 --paper:#FAF8FC;--white:#FFFFFF;--ink:#282133;--muted:#645B70;--line:#DED7E6;
 --plum:#30203F;--purple:#68438F;--lavender:#F0E9F8;--lilac:#D7B7F2;
 --lime:#E2F2AC;--teal:#235B53;--mint:#EAF3EF;--copper:#A13D2F;--peach:#FFF0E9;
 --amber:#815511;--sand:#FCF3DA;--acero:#1C5D85;--bruma:#E7F0F7;
 --prosa:'Literata',Georgia,serif;
 --ui:'IBM Plex Sans','Helvetica Neue',Arial,sans-serif;
}
*{box-sizing:border-box}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{
 margin:0;background:var(--paper);color:var(--ink);
 font:400 10pt/1.5 var(--prosa);
}
.hoja{
 width:216mm;margin:0 auto 10mm;padding:14mm 13mm 16mm;
 background:var(--white);box-shadow:0 2px 14px rgba(48,32,63,.14);
}
.hoja+.hoja{margin-top:0}
h1,h2,h3{margin:0;font-weight:700;color:var(--plum);letter-spacing:-.01em}

/* --- Cabecera ----------------------------------------------------- */
.cab{display:flex;justify-content:space-between;align-items:flex-start;gap:16mm;
 border-bottom:2.4pt solid var(--plum);padding-bottom:5mm;margin-bottom:6mm}
.cab-inst{font:600 7.4pt/1.45 var(--ui);letter-spacing:.07em;text-transform:uppercase;
 color:var(--muted);margin:0 0 3mm}
.sigla{display:inline-block;font:700 8pt/1 var(--ui);letter-spacing:.14em;
 background:var(--plum);color:var(--lime);padding:2.2mm 3.4mm;margin-bottom:3mm}
h1{font-size:19pt;line-height:1.16;max-width:150mm}
.cab img{width:42mm;height:auto;display:block;flex:none}

/* --- Ficha de identificación --------------------------------------- */
.ficha{border-collapse:collapse;width:100%;margin:0 0 6mm}
.ficha th{width:30mm;text-align:left;vertical-align:top;padding:1.3mm 0;
 font:600 8pt/1.5 var(--ui);letter-spacing:.05em;text-transform:uppercase;color:var(--purple)}
.ficha td{padding:1.3mm 0;vertical-align:top;font-size:9.6pt}
.cadena{display:flex;flex-wrap:wrap;align-items:center;gap:1.6mm;font:500 8.4pt/1.3 var(--ui)}
.cadena span{border:.8pt solid var(--line);padding:1.4mm 2.4mm;color:var(--muted);white-space:nowrap}
.cadena span b{color:var(--ink);font-weight:600}
.cadena .aqui{background:var(--lavender);border-color:var(--purple);color:var(--plum)}
.cadena .aqui b{color:var(--plum)}
.cadena i{font-style:normal;color:var(--lilac)}

/* --- Rótulo de sección --------------------------------------------- */
.rot{font:600 8.2pt/1 var(--ui);letter-spacing:.13em;text-transform:uppercase;
 color:var(--purple);margin:5.5mm 0 2.6mm;padding-bottom:1.4mm;
 border-bottom:.8pt solid var(--line)}
.rot:first-of-type{margin-top:0}

/* --- Competencia oficial ------------------------------------------- */
.competencia{border-left:3pt solid var(--plum);background:var(--lavender);
 padding:3.4mm 4.4mm;margin:0 0 3.4mm}
.competencia p{margin:0;font-size:10.4pt;line-height:1.52;color:var(--plum)}
.ejes{display:flex;gap:2.4mm;flex-wrap:wrap;align-items:center;margin:0}
.ejes span{font:600 8pt/1 var(--ui);letter-spacing:.08em;text-transform:uppercase;
 padding:2mm 3.4mm;border:1pt solid}
.eje-etico{background:var(--peach);border-color:var(--copper);color:var(--copper)}
.eje-didactico{background:var(--lavender);border-color:var(--purple);color:var(--purple)}
.eje-tecnologico{background:var(--bruma);border-color:var(--acero);color:var(--acero)}
.ejes em{font-style:normal;font-family:var(--prosa);font-size:9pt;color:var(--muted)}

/* --- Arco ----------------------------------------------------------- */
.arco{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;margin:0 0 2mm}
.arco div{border-top:2.4pt solid;padding-top:2.4mm}
.arco b{display:block;font:600 8.6pt/1.2 var(--ui);letter-spacing:.09em;text-transform:uppercase}
.arco span{display:block;font:500 7.6pt/1.3 var(--ui);color:var(--muted);margin:.8mm 0 1.6mm}
.arco p{margin:0;font-size:8.8pt;line-height:1.42;color:var(--ink)}
.arco div:nth-child(1){border-color:var(--lilac)}
.arco div:nth-child(1) b{color:var(--purple)}
.arco div:nth-child(2){border-color:var(--purple)}
.arco div:nth-child(2) b{color:var(--purple)}
.arco div:nth-child(3){border-color:var(--acero)}
.arco div:nth-child(3) b{color:var(--acero)}
.arco div:nth-child(4){border-color:var(--plum)}
.arco div:nth-child(4) b{color:var(--plum)}
.nota{margin:2.4mm 0 0;font-size:8.6pt;line-height:1.45;color:var(--muted)}

/* --- Cobertura ------------------------------------------------------ */
.cobertura{border-collapse:collapse;width:100%;margin:0}
.cobertura th,.cobertura td{border-bottom:.8pt solid var(--line);padding:1.7mm 1.6mm}
.cobertura thead th{border-bottom:1.6pt solid var(--plum);
 font:600 8pt/1 var(--ui);letter-spacing:.06em;text-transform:uppercase;color:var(--purple);
 text-align:center}
.cobertura thead th:first-child{text-align:left}
.cobertura tbody th{text-align:left;font-weight:400;font-size:9.4pt;line-height:1.35}
.cobertura tbody th b{color:var(--plum);font-weight:700;margin-right:1.2mm}
.cobertura tbody th small{display:block;font:400 8pt/1.35 var(--ui);color:var(--muted);margin-top:.5mm}
.cobertura td{text-align:center;width:11mm}
.punto{display:inline-block;width:3.4mm;height:3.4mm;border-radius:50%}
.punto.lleno{background:var(--plum)}
.punto.hueco{background:var(--white);border:1.1pt solid var(--purple)}
.punto.vacio{background:transparent}
.leyenda{display:flex;gap:6mm;flex-wrap:wrap;margin:3mm 0 0;
 font:400 8.4pt/1.4 var(--ui);color:var(--muted)}
.leyenda i{display:inline-block;width:3.2mm;height:3.2mm;border-radius:50%;
 margin-right:1.6mm;vertical-align:-.3mm}
.leyenda .l1{background:var(--plum)}
.leyenda .l2{background:var(--white);border:1.1pt solid var(--purple)}

/* --- Sesiones -------------------------------------------------------- */
.sesiones{border-collapse:collapse;width:100%}
.sesiones thead th{border-bottom:1.6pt solid var(--plum);padding:0 1.6mm 2mm;
 font:600 8pt/1 var(--ui);letter-spacing:.06em;text-transform:uppercase;
 color:var(--purple);text-align:left}
.sesiones td{border-bottom:.8pt solid var(--line);padding:2.6mm 1.6mm;vertical-align:top}
.ses{break-inside:avoid;page-break-inside:avoid}
.ses-n{width:26mm}
.ses-n b{display:block;font:700 15pt/1 var(--prosa);color:var(--plum)}
.ses-n span{display:block;font:500 8pt/1.4 var(--ui);color:var(--muted)}
.etapa{margin-top:1.6mm!important;font-weight:600!important;letter-spacing:.07em;
 text-transform:uppercase;font-size:7.4pt!important;padding:1.2mm 2mm;text-align:center}
.etapa.usar{background:var(--lavender);color:var(--purple)!important}
.etapa.entender{background:var(--lilac);color:var(--plum)!important}
.etapa.bisagra{background:var(--sand);color:var(--amber)!important}
.etapa.decidir{background:var(--bruma);color:var(--acero)!important}
.etapa.liderar{background:var(--plum);color:var(--lime)!important}
.ses-t{margin:0 0 1.4mm;font:700 10.6pt/1.3 var(--prosa);color:var(--plum)}
.ses-r{margin:0 0 2.4mm;font-size:9.2pt;line-height:1.48;color:var(--ink)}
.ses-c{margin:0;padding-left:4mm;font-size:8.8pt;line-height:1.45;color:var(--muted)}
.ses-c li{margin-bottom:.8mm}
.ses-h{margin:2.4mm 0 0;font:400 8.4pt/1.4 var(--ui);color:var(--acero)}
.ses-h b{font-weight:600;letter-spacing:.06em;text-transform:uppercase;font-size:7.6pt;
 color:var(--muted);margin-right:1.6mm}
.ses-f{width:16mm;text-align:right}
.chip{display:inline-block;margin:0 0 1.2mm 1.2mm;font:600 7.6pt/1 var(--ui);
 letter-spacing:.04em;padding:1.4mm 2mm;border:.9pt solid var(--lilac);
 background:var(--lavender);color:var(--purple)}

/* --- Fragmentos ------------------------------------------------------ */
.frags{display:grid;grid-template-columns:repeat(2,1fr);gap:1.6mm 6mm;margin:0;
 font-size:8.8pt;line-height:1.45}
.frags div{display:flex;gap:2.4mm;align-items:baseline}
.frags b{flex:none;font:600 7.6pt/1 var(--ui);letter-spacing:.04em;padding:1.4mm 2mm;
 border:.9pt solid var(--lilac);background:var(--lavender);color:var(--purple)}

/* --- Portafolio ------------------------------------------------------ */
.intro{margin:0 0 4mm;font-size:9.6pt;line-height:1.52}
.portafolio{border-collapse:collapse;width:100%}
.portafolio th,.portafolio td{border-bottom:.8pt solid var(--line);padding:2.6mm 1.6mm;
 vertical-align:top}
.portafolio thead th{border-bottom:1.6pt solid var(--plum);
 font:600 8pt/1 var(--ui);letter-spacing:.06em;text-transform:uppercase;color:var(--purple);
 text-align:left}
.portafolio td{font-size:9.4pt;line-height:1.45}
.portafolio td b{color:var(--plum)}
.portafolio .c{width:22mm;text-align:center;font-family:var(--ui);font-size:8.6pt}
.portafolio .p{width:16mm;text-align:right;font-weight:700;color:var(--plum)}
.portafolio .total td{border-bottom:none;border-top:1.6pt solid var(--plum);
 font:600 9.6pt/1.4 var(--ui);color:var(--plum)}

/* --- Pie -------------------------------------------------------------- */
.firma{margin-top:8mm;padding-top:4mm;border-top:.8pt solid var(--line)}
.firma b{display:block;font-size:10.4pt;color:var(--plum)}
.firma span{font:400 8.6pt/1.5 var(--ui);color:var(--muted)}
.pie{display:flex;justify-content:space-between;gap:8mm;
 margin-top:6mm;padding-top:2.4mm;border-top:.8pt solid var(--line);
 font:500 7.4pt/1 var(--ui);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
@media screen{.hoja .pie{margin-top:8mm}}

@media print{
 @page{size:letter;margin:14mm 13mm 15mm}
 body{background:#FFF}
 .hoja{box-shadow:none;margin:0;padding:0;width:auto}
 /* el renglón no arranca pegado al borde: las tildes de las mayúsculas
    sobresalen de su caja y se imprimirían en la hoja anterior */
 .hoja+.hoja{break-before:page;page-break-before:always;padding-top:2mm}
 table,.arco,.competencia,.ficha{break-inside:auto}
 /* Chrome deja medio renglón del encabezado repetido pegado al corte:
    se escribe una sola vez. */
 thead{display:table-row-group}
 .rot{break-after:avoid;page-break-after:avoid}
}
'''


def construir():
    marca = logo()
    cadena = ''.join(
        ('<span class="aqui"><b>%s</b> %s</span>' if aqui else '<span><b>%s</b> %s</span>')
        % (sigla, nombre) + ('<i>→</i>' if i < len(SECUENCIA) - 1 else '')
        for i, (sigla, nombre, aqui) in enumerate(SECUENCIA))

    arco = ''.join('<div><b>%s</b><span>%s</span><p>%s</p></div>' % (n, s, p)
                   for n, s, p in ARCO)
    ejes = ''.join('<span class="%s">%s</span>' % (c, n) for c, n in EJES)
    frags = ''.join('<div><b>%s</b><span>%s</span></div>' % (c, t) for c, t in FRAGMENTOS)

    documento = '''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ESD 527 · Programa del módulo</title>
<style>
%(tipos)s
%(hoja)s
</style>
</head>
<body>

<section class="hoja">
  <header class="cab">
    <div>
      <p class="cab-inst">Universidad Católica Boliviana «San Pablo» · Sede Santa Cruz<br>
      Maestría en Educación Superior</p>
      <span class="sigla">ESD 527</span>
      <h1>Competencias digitales para docentes e IA en educación superior</h1>
    </div>
    %(logo)s
  </header>

  <table class="ficha">
    <tr><th>Docente</th><td>%(docente)s</td></tr>
    <tr><th>Carga horaria</th><td>21 horas · 3 viernes de 3 h y 3 sábados de 4 h ·
      6 sesiones presenciales</td></tr>
    <tr><th>Secuencia</th><td><div class="cadena">%(cadena)s</div></td></tr>
  </table>

  <p class="rot">Competencia oficial del módulo</p>
  <div class="competencia"><p>%(competencia)s</p></div>
  <p class="ejes">%(ejes)s<em>Los tres criterios son transversales: toda decisión del
   participante se justifica en ellos.</em></p>

  <p class="rot">Cobertura de los contenidos mínimos oficiales</p>
  %(cobertura)s
  <p class="leyenda">
    <span><i class="l1"></i>Contenido principal de la sesión</span>
    <span><i class="l2"></i>Se trata como instrumento o como apoyo</span>
    <span>Esta tabla es la única declaración de cobertura del programa.</span>
  </p>

  <div class="pie"><span>ESD 527 · Programa del módulo</span><span>Documento de uso interno</span></div>
</section>

<section class="hoja">
  <p class="rot">Arco pedagógico</p>
  <div class="arco">%(arco)s</div>
  <p class="nota">La sesión 4 es bisagra: cierra el trabajo con marcos de competencia y
   abre la etapa de decisión.</p>

  <p class="rot">Las seis sesiones</p>
  %(sesiones)s

  <div class="pie"><span>ESD 527 · Programa del módulo</span><span>Documento de uso interno</span></div>
</section>

<section class="hoja">
  <p class="rot">Fragmentos de la competencia oficial</p>
  <div class="frags">%(frags)s</div>

  <p class="rot">Producto integrador · Portafolio de criterio digital docente</p>
  <p class="intro">El portafolio reúne entregas docentes reales: el programa de una materia,
   el diseño de una sesión y un instrumento de evaluación, todos producidos en clase con
   herramientas de inteligencia artificial verificadas. No se asignan tareas calificadas
   fuera del aula. Cada pieza se califica con rúbrica del docente; la defensa, sobre la
   grabación.</p>
  %(portafolio)s

  <div class="firma">
    <b>%(docente)s</b>
    <span>Docente titular del módulo · ESD 527 · Maestría en Educación Superior ·
     UCB Sede Santa Cruz</span>
  </div>

  <div class="pie"><span>ESD 527 · Programa del módulo</span><span>Documento de uso interno</span></div>
</section>

</body>
</html>
''' % {
        'tipos': tipografias(),
        'hoja': HOJA,
        'logo': ('<img src="%s" alt="Universidad Católica Boliviana «San Pablo»">' % marca)
                if marca else '',
        'docente': DOCENTE,
        'cadena': cadena,
        'competencia': COMPETENCIA,
        'ejes': ejes,
        'arco': arco,
        'cobertura': tabla_cobertura(),
        'sesiones': tabla_sesiones(),
        'frags': frags,
        'portafolio': tabla_portafolio(),
    }

    with open(SALIDA, 'w', encoding='utf-8') as fh:
        fh.write(documento)
    print('Escrito %s · %d KB' % (os.path.basename(SALIDA), len(documento.encode()) // 1024))
    print('Ábralo e imprima a PDF (Archivo → Imprimir → Guardar como PDF, sin márgenes).')


if __name__ == '__main__':
    construir()
