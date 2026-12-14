#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Construye clases-html/modulo-esd527.html: la portada del módulo más las guías
de sesión, en un solo archivo autocontenido.

    python3 construir-integrado.py

Cada guía de sesión sigue siendo la fuente. Este archivo no las modifica: las
lee, les pone prefijo a los identificadores para que dos sesiones puedan convivir
en el mismo documento, y las monta dentro de una pantalla propia.

Para sumar la sesión 3, basta agregarla a SESIONES.
"""
import base64, os, re, sys

RAIZ = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(RAIZ, 'clases-html', 'modulo-esd527.html')
PUBLICAR = os.path.join(RAIZ, 'OUT')
FOTO = os.path.join(RAIZ, 'foto.jpeg')
LOGO = os.path.join(RAIZ, 'LOGO UCB.png')

SESIONES = [
    {
        'clave': 's1',
        'archivo': 'clases-html/sesion-01.html',
        'rotulo': 'Sesión 1',
        # Desde este comentario hasta el final del <style> va lo propio de la sesión.
        'css_propio': 'SESIÓN 1 · COMPONENTES PROPIOS',
        # Dentro de lo propio, este tramo es de la mascota y ya viene de la base.
        'css_quitar': [('BERNARDO · utilería, andén y poses', 'ACTIVIDAD 01 · EL BARÓMETRO')],
    },
    {
        'clave': 's2',
        'archivo': 'clases-html/sesion-02.html',
        'rotulo': 'Sesión 2',
        'css_propio': '===== Sesión 2 · ajustes propios =====',
        'css_quitar': [('===== BERNARDO · MASCOTA DEL MÓDULO', 'PARTE 2: EL QUIEBRE NARRATIVO')],
        # De esta sesión salen la base común de la hoja de estilo, la mascota,
        # la cabecera del documento y los filtros de trazo.
        'base': True,
        'css_base_hasta': '===== Sesión 2 · ajustes propios =====',
        'mascota_desde': '===== BERNARDO · MASCOTA DEL MÓDULO',
        'mascota_hasta': 'PARTE 2: EL QUIEBRE NARRATIVO',
    },
]

# Identificadores que NO se prefijan: son compartidos por todo el documento.
COMPARTIDOS = {'skRough', 'skRoughFino'}

# Identificadores que el CSS usa como selector y que pasan a ser clase, para que
# la misma regla valga en las dos sesiones.
ID_A_CLASE = {'cierre': 'sec-cierre',
              'form-digcompedu': 'form-digcompedu',
              'bloque-3': 'bloque-3'}


def leer(ruta):
    with open(os.path.join(RAIZ, ruta), encoding='utf-8') as fh:
        return fh.read()


def exigir(condicion, mensaje):
    if not condicion:
        sys.exit('ERROR: ' + mensaje)


# ---------------------------------------------------------------- CSS

def partir_css(texto):
    """Devuelve las líneas del <style> de un archivo de sesión."""
    ini = texto.index('<style>') + len('<style>')
    fin = texto.index('</style>')
    return texto[ini:fin].split('\n')


def cortar(lineas, desde=None, hasta=None):
    """Corta por comentario de cabecera. `desde` y `hasta` son subcadenas."""
    i = 0
    if desde is not None:
        i = next(n for n, l in enumerate(lineas) if desde in l)
    j = len(lineas)
    if hasta is not None:
        j = next(n for n, l in enumerate(lineas) if hasta in l and n > i)
    return lineas[i:j]


def quitar_tramo(lineas, desde, hasta):
    """Saca de `lineas` el tramo que va de un comentario a otro."""
    i = next((n for n, l in enumerate(lineas) if desde in l), None)
    exigir(i is not None, 'no se encontró el tramo «' + desde + '»')
    j = next((n for n, l in enumerate(lineas) if hasta in l and n > i), len(lineas))
    return lineas[:i] + lineas[j:]


def nodos_css(texto):
    """Parte una hoja en nodos de primer nivel: comentarios, arrobas y reglas."""
    salida, i, n = [], 0, len(texto)
    while i < n:
        if texto[i].isspace():
            j = i
            while j < n and texto[j].isspace():
                j += 1
            salida.append(('espacio', texto[i:j]))
            i = j
        elif texto.startswith('/*', i):
            j = texto.find('*/', i)
            j = n if j == -1 else j + 2
            salida.append(('comentario', texto[i:j]))
            i = j
        else:
            # prelude hasta '{' respetando comentarios y comillas
            j, comilla = i, None
            while j < n:
                c = texto[j]
                if comilla:
                    if c == '\\':
                        j += 2
                        continue
                    if c == comilla:
                        comilla = None
                elif c in '"\'':
                    comilla = c
                elif texto.startswith('/*', j):
                    j = texto.find('*/', j)
                    j = n if j == -1 else j + 1
                elif c == '{':
                    break
                j += 1
            if j >= n:
                salida.append(('espacio', texto[i:]))
                break
            prelude = texto[i:j]
            k, nivel, comilla = j, 0, None
            while k < n:
                c = texto[k]
                if comilla:
                    if c == '\\':
                        k += 2
                        continue
                    if c == comilla:
                        comilla = None
                elif c in '"\'':
                    comilla = c
                elif texto.startswith('/*', k):
                    k = texto.find('*/', k)
                    k = n if k == -1 else k + 1
                elif c == '{':
                    nivel += 1
                elif c == '}':
                    nivel -= 1
                    if nivel == 0:
                        k += 1
                        break
                k += 1
            cuerpo = texto[j + 1:k - 1]
            tipo = 'arroba' if prelude.lstrip().startswith('@') else 'regla'
            salida.append((tipo, prelude, cuerpo))
            i = k
    return salida


ANIDABLES = ('@media', '@supports', '@layer', '@container')


def acotar(texto, ambito):
    """Antepone `ambito` a cada selector de primer nivel de la hoja."""
    fuera = []
    for nodo in nodos_css(texto):
        if nodo[0] in ('espacio', 'comentario'):
            fuera.append(nodo[1])
        elif nodo[0] == 'arroba':
            prelude, cuerpo = nodo[1], nodo[2]
            nombre = prelude.lstrip().split()[0].split('(')[0].lower()
            if nombre in ANIDABLES:
                fuera.append(prelude + '{' + acotar(cuerpo, ambito) + '}')
            else:
                fuera.append(prelude + '{' + cuerpo + '}')
        else:
            prelude, cuerpo = nodo[1], nodo[2]
            sangria = prelude[:len(prelude) - len(prelude.lstrip())]
            partes, actual, nivel, comilla = [], '', 0, None
            for c in prelude.strip():
                if comilla:
                    actual += c
                    if c == comilla:
                        comilla = None
                    continue
                if c in '"\'':
                    comilla = c
                elif c in '([':
                    nivel += 1
                elif c in ')]':
                    nivel -= 1
                if c == ',' and nivel == 0:
                    partes.append(actual)
                    actual = ''
                else:
                    actual += c
            partes.append(actual)
            nuevos = []
            for s in partes:
                s = s.strip()
                if not s:
                    continue
                if re.match(r'^(:root|html|body|from|to|\d+%)\b', s):
                    nuevos.append(s)
                else:
                    nuevos.append(ambito + ' ' + s)
            fuera.append(sangria + ',\n'.join(nuevos) + '{' + cuerpo + '}')
    return ''.join(fuera)


def id_a_clase_css(texto):
    for ident, clase in ID_A_CLASE.items():
        texto = re.sub(r'#' + re.escape(ident) + r'(?![\w-])', '.' + clase, texto)
    return texto


# ---------------------------------------------------------------- HTML

ATRIBUTOS_REF = ('for', 'aria-labelledby', 'aria-controls', 'aria-describedby',
                 'headers', 'list', 'form')


def prefijar_html(html, pref):
    def ident(m):
        valor = m.group(2)
        if valor in COMPARTIDOS:
            return m.group(0)
        return m.group(1) + pref + valor + m.group(3)

    html = re.sub(r'(\sid=")([^"]+)(")', ident, html)
    for attr in ATRIBUTOS_REF:
        def refs(m, attr=attr):
            vals = m.group(2).split()
            vals = [v if v in COMPARTIDOS else pref + v for v in vals]
            return m.group(1) + ' '.join(vals) + m.group(3)
        html = re.sub(r'(\s' + attr + r'=")([^"]+)(")', refs, html)
    html = re.sub(r'(\shref="#)([^"]+)(")',
                  lambda m: m.group(1) + pref + m.group(2) + m.group(3), html)
    html = re.sub(r'(\sdata-nav=")([^"]+)(")',
                  lambda m: m.group(1) + pref + m.group(2) + m.group(3), html)
    return html


def marcar_clases(html, pref):
    """Añade la clase equivalente a los identificadores que el CSS usaba."""
    for ident, clase in ID_A_CLASE.items():
        objetivo = 'id="' + pref + ident + '"'
        if objetivo not in html:
            continue
        pos = html.index(objetivo)
        ini = html.rindex('<', 0, pos)
        fin = html.index('>', pos)
        etiqueta = html[ini:fin + 1]
        if 'class="' in etiqueta:
            nueva = etiqueta.replace('class="', 'class="' + clase + ' ', 1)
        else:
            nueva = etiqueta[:-1] + ' class="' + clase + '">'
        html = html[:ini] + nueva + html[fin + 1:]
    return html


def insertar_saltos(html, indice, fuentes):
    """Pone en la barra lateral el salto a la portada y a la sesión vecina."""
    botones = ['<a class="salto-btn es-portada" href="#pantalla-portada" '
               'aria-label="Volver a la portada del módulo">'
               '<span aria-hidden="true">←</span>Portada</a>']
    if indice + 1 < len(fuentes):
        vecina = fuentes[indice + 1]
        botones.append('<a class="salto-btn es-siguiente" href="#pantalla-' + vecina['clave'] +
                       '">' + vecina['rotulo'] + '<span aria-hidden="true">→</span></a>')
    elif indice > 0:
        vecina = fuentes[indice - 1]
        botones.append('<a class="salto-btn" href="#pantalla-' + vecina['clave'] +
                       '"><span aria-hidden="true">←</span>' + vecina['rotulo'] + '</a>')
    bloque = '<div class="pant-salto">' + ''.join(botones) + '</div>'
    ancla = '<div class="sidefoot">'
    exigir(html.count(ancla) == 1, 'no se encontró el pie de la barra lateral')
    return html.replace(ancla, bloque + ancla)


def cuerpo_sesion(texto):
    ini = texto.index('<div class="layout">')
    fin = texto.index('</main></div>') + len('</main></div>')
    return texto[ini:fin]


# ---------------------------------------------------------------- guion

def borrar_entre(texto, inicio, fin, que):
    exigir(texto.count(inicio) == 1, 'no se encontró el inicio de ' + que)
    exigir(texto.count(fin) == 1, 'no se encontró el final de ' + que)
    i = texto.index(inicio)
    j = texto.index(fin) + len(fin)
    exigir(j > i, 'el final de ' + que + ' va antes del inicio')
    return texto[:i] + texto[j:]


def reemplazar_una(texto, viejo, nuevo, que):
    exigir(texto.count(viejo) == 1, 'no se pudo sustituir ' + que)
    return texto.replace(viejo, nuevo)


def mapa_secciones(guion, pref):
    bruto = re.search(r'const sectionMap=\{(.*?)\};', guion, re.S)
    exigir(bruto is not None, 'no se encontró sectionMap')
    pares = re.findall(r"'?([\w-]+)'?\s*:\s*'([^']*)'", bruto.group(1))
    return {pref + k: pref + v for k, v in pares}


def mapa_carril(guion, pref):
    bruto = re.search(r'const railSteps=\{(.*?)\};', guion)
    if not bruto:
        return {}
    pares = re.findall(r"'?([\w-]+)'?\s*:\s*(\d+)", bruto.group(1))
    return {pref + k: int(v) for k, v in pares}


def adaptar_guion(guion, pref, clave):
    """Deja en el guion de la sesión solo lo suyo: cuaderno, copiado y Word."""
    guion = reemplazar_una(
        guion,
        'const $=id=>document.getElementById(id),all=selector=>Array.from(document.querySelectorAll(selector));',
        "const P='" + pref + "',RAIZ=document.getElementById('pantalla-" + clave + "');\n"
        "if(!RAIZ)return;\n"
        "const $=id=>document.getElementById(P+id),all=selector=>Array.from(RAIZ.querySelectorAll(selector));",
        'el localizador de elementos')

    guion = reemplazar_una(
        guion,
        'fields.forEach(field=>state.values[field.id]=field.value);',
        'fields.forEach(field=>state.values[field.id.slice(P.length)]=field.value);',
        'el guardado de campos')

    guion = reemplazar_una(
        guion,
        "fields.forEach(field=>{const value=data.values[field.id];next.values[field.id]=typeof value==='string'?value:'';});",
        "fields.forEach(field=>{const clave=field.id.slice(P.length);const value=data.values[clave];next.values[clave]=typeof value==='string'?value:'';});",
        'la lectura de campos')

    guion = reemplazar_una(
        guion,
        "fields.forEach(field=>field.value=state.values[field.id]||'');",
        "fields.forEach(field=>field.value=state.values[field.id.slice(P.length)]||'');",
        'el volcado de campos')

    guion = borrar_entre(
        guion,
        'function navigate(id){',
        "window.addEventListener('scroll',()=>{if(!scrollScheduled){scrollScheduled=true;requestAnimationFrame(updateNav);}},{passive:true});",
        'la navegación (pasa al guion de pantallas)')

    guion = borrar_entre(
        guion,
        'let printDetails=[];',
        "window.addEventListener('afterprint',()=>{printDetails.forEach(([detail,open])=>detail.open=open);fields.filter(field=>field.tagName==='TEXTAREA').forEach(field=>field.style.height='');});",
        'la impresión (pasa al guion de pantallas)')

    guion = reemplazar_una(guion, "navigate('cuaderno')", "ESD.ir(P+'cuaderno')",
                           'el salto al cuaderno')
    guion = reemplazar_una(guion, 'render();updateNav();', 'render();',
                           'el arranque')
    guion = reemplazar_una(
        guion,
        "if(location.hash&&$(location.hash.slice(1)))requestAnimationFrame(()=>navigate(location.hash.slice(1)));",
        '', 'el salto inicial por ancla')
    return guion


# ---------------------------------------------------------------- datos

DATOS = {
    'universidad': 'Universidad Católica Boliviana «San Pablo»',
    'sede': 'Santa Cruz de la Sierra',
    'programa': 'Maestría en Educación Superior',
    'sigla': 'ESD 527',
    'modulo': 'Competencias digitales para docentes + IA en educación superior',
    'docente': 'Iván Fabricio Pedraza Araujo',
    'cargo': 'Docente titular del módulo',
}

# Las seis fechas, con la sesión que cae en cada una.
# (día, mes abreviado, día de la semana, duración, título, etapa, clase de etapa)
CALENDARIO = [
    ('6',  'nov', 'viernes', '3 h', 'Diagnóstico de la práctica propia',        'Usar',               'et-usar'),
    ('7',  'nov', 'sábado',  '4 h', 'Del enunciado suelto al flujo verificable', 'Usar',               'et-usar'),
    ('13', 'nov', 'viernes', '3 h', 'Los marcos de competencia digital',         'Entender',           'et-entender'),
    ('14', 'nov', 'sábado',  '4 h', 'Auditoría del diseño propio',               'Entender · decidir', 'et-entender'),
    ('20', 'nov', 'viernes', '3 h', 'Integridad académica y política de uso',    'Decidir',            'et-decidir'),
    ('21', 'nov', 'sábado',  '4 h', 'Transformación digital y defensa',          'Liderar',            'et-liderar'),
]

# Los tres ejes en que se justifica toda decisión del módulo.
# Literal de referencia/modulo-esd527.md: «criterios éticos, didácticos y tecnológicos».
EJES = [
    ('af-etico', 'Criterio ético',
     'Qué datos no salen nunca del aula y qué uso se declara.'),
    ('af-didactico', 'Criterio didáctico',
     'Qué enseña una tarea, y qué deja de enseñar si se delega.'),
    ('af-tecnologico', 'Criterio tecnológico',
     'Qué hace bien la máquina, qué no puede hacer y cómo se comprueba.'),
]

# Los cuatro contenidos mínimos oficiales, literales en referencia/modulo-esd527.md,
# y la sesión en que cada uno se trata. El color de cada contenido es el del oficio
# que le toca en el sistema visual. En la cadena de seis signos, uno por sesión:
#   '#'  contenido principal de la sesión
#   'o'  se trata como instrumento o como apoyo
#   '.'  no se trata en esa sesión
CONTENIDOS = [
    ('st-marco',   'CM1', 'Marco de competencias digitales docentes',
     'DigCompEdu · UNESCO ICT-CFT · ISTE',                           'oo#o.#'),
    ('st-maquina', 'CM2', 'Alfabetización digital e IA para docentes',
     'Verificación, anclaje documental y criterio agéntico',         '###o#.'),
    ('st-humano',  'CM3', 'Rol y práctica docente frente a la IA',
     'Delegación declarada, integridad académica y política de uso', '##o###'),
    ('st-plan',    'CM4', 'Transformación digital en la educación superior',
     'Diagnóstico institucional con un marco internacional',         '.....#'),
]

# Qué dice cada signo, para quien lee con lector de pantalla.
MARCAS = {
    '#': ('es-principal', 'contenido principal de la sesión'),
    'o': ('es-apoyo',     'se trata como instrumento o como apoyo'),
    '.': ('es-ausente',   'no se trata en esa sesión'),
}


def cobertura_html():
    """La matriz que cruza los cuatro contenidos oficiales con las seis sesiones."""
    cabecera = ''.join(
        '<th scope="col"><abbr title="Sesión ' + str(n) + '">S' + str(n) + '</abbr></th>'
        for n in range(1, 7))

    filas = []
    for clase, sigla, titulo, glosa, marcas in CONTENIDOS:
        exigir(len(marcas) == 6, 'el contenido ' + sigla + ' no tiene seis sesiones')
        celdas = ''.join(
            '<td class="' + MARCAS[m][0] + '"><span class="cm-sr">Sesión ' +
            str(i + 1) + ': ' + MARCAS[m][1] + '</span></td>'
            for i, m in enumerate(marcas))
        filas.append(
            '<tr class="' + clase + '">'
            '<th scope="row"><span class="cm-fila">'
            '<span class="cm-n">' + sigla + '</span>'
            '<span class="cm-txt"><b>' + titulo + '</b><small>' + glosa + '</small></span>'
            '</span></th>' + celdas + '</tr>')

    return ('<figure class="pt-cobertura">'
            '<div class="cm-scroll"><table class="cm-tabla">'
            '<caption class="cm-sr">Cada contenido mínimo oficial del módulo y la '
            'sesión en que se trata.</caption>'
            '<thead><tr><th scope="col">Contenido mínimo oficial</th>' + cabecera +
            '</tr></thead><tbody>' + ''.join(filas) + '</tbody></table></div>'
            '<figcaption class="cm-leyenda">'
            '<span class="es-principal"><i aria-hidden="true"></i>Contenido principal de la sesión</span>'
            '<span class="es-apoyo"><i aria-hidden="true"></i>Se trata como instrumento o como apoyo</span>'
            '<span class="es-ausente"><i aria-hidden="true"></i>No se trata en esa sesión</span>'
            '</figcaption></figure>')


def buho_portada(s2):
    """Toma a Bernardo de la sesión 2 y le pone birrete y una placa de circuito."""
    bruto = re.findall(r'<svg class="buho-svg".*?</svg>', s2, re.S)
    exigir(bool(bruto), 'no se encontró a Bernardo en la sesión 2')
    base = next((b for b in bruto if 'b-sello' in b), None)
    exigir(base is not None, 'no se encontró la pose del ala extendida')
    base = re.sub(r'<g class="b-utileria">.*?</g>\s*</svg>', '</svg>', base, flags=re.S)
    exigir('b-utileria' not in base, 'quedó utilería vieja en Bernardo')

    chip = ('<g class="b-utileria">'
            '<g class="b-prop-linea">'
            '<path d="M100 48v-6M107 48v-6M114 48v-6"/>'
            '<path d="M100 70v6M107 70v6M114 70v6"/>'
            '<path d="M96 53h-6M96 59h-6M96 65h-6"/>'
            '</g>'
            '<rect class="b-prop-relleno" x="96" y="48" width="22" height="22" rx="4"/>'
            '<rect class="b-chip-nucleo" x="102" y="54" width="10" height="10" rx="2"/>'
            '</g>')
    birrete = ('<g class="b-birrete">'
               '<path class="b-birrete-copa" d="M47 24h26v7c0 3-5.8 5-13 5s-13-2-13-5Z"/>'
               '<path class="b-birrete-tabla" d="M60 10 97 19 60 28 23 19Z"/>'
               '<path class="b-birrete-cordon" d="M94 20v13"/>'
               '<circle class="b-birrete-nudo" cx="94" cy="35" r="3.2"/>'
               '<path class="b-birrete-borla" d="M94 37.5v8"/>'
               '</g>')
    svg = base.replace('</svg>', chip + birrete + '</svg>')
    return ('<span aria-hidden="true" class="buho buho--acero buho--portada" '
            'style="--b-delay:1.1s">' + svg + '</span>')


def logo_base64():
    """Recorta el margen del logotipo y lo incrusta. Sin PIL, lo usa tal cual."""
    if not os.path.exists(LOGO):
        return None
    datos = open(LOGO, 'rb').read()
    try:
        from PIL import Image
        import io as _io
        im = Image.open(_io.BytesIO(datos)).convert('RGBA')
        caja = im.getbbox()
        if caja:
            im = im.crop(caja)
        ancho = 660
        im = im.resize((ancho, max(1, round(im.height * ancho / im.width))), Image.LANCZOS)
        # el logotipo son tres tintas planas: con paleta pesa seis veces menos
        im = im.quantize(colors=64, method=Image.FASTOCTREE)
        buf = _io.BytesIO()
        im.save(buf, 'PNG', optimize=True)
        datos = buf.getvalue()
    except Exception:
        pass
    return 'data:image/png;base64,' + base64.b64encode(datos).decode('ascii')


def foto_base64():
    if not os.path.exists(FOTO):
        return None
    with open(FOTO, 'rb') as fh:
        return 'data:image/jpeg;base64,' + base64.b64encode(fh.read()).decode('ascii')


def portada_html(s2):
    foto = foto_base64()

    pasos = []
    for i, (dia, mes, semana, horas, titulo, etapa, clase) in enumerate(CALENDARIO):
        n = i + 1
        abierta = n <= len(SESIONES)
        enlace = ('<a class="pt-cubre" href="#pantalla-' + SESIONES[i]['clave'] +
                  '" aria-label="Abrir la guía de la sesión ' + str(n) + '"></a>') if abierta else ''
        pasos.append(
            '<li class="pt-paso ' + clase + (' pt-paso--abierto' if abierta else ' pt-paso--pronto') + '">'
            + enlace +
            '<span class="pt-fecha"><b>' + dia + '</b><i>' + mes + '</i></span>'
            '<span class="pt-meta"><span class="pt-n">' + str(n) + '</span>'
            '<span class="pt-dia">' + semana + ' · ' + horas + '</span></span>'
            '<b class="pt-t">' + titulo + '</b>'
            '<span class="pt-pie"><span class="pt-etapa">' + etapa + '</span>'
            + ('<span class="pt-abrir">Abrir la guía <i aria-hidden="true">→</i></span>'
               if abierta else '') +
            '</span></li>')

    iconos = {
        'af-etico': ('<path d="M24 9v30"/><path d="M11.5 15h25"/>'
                     '<path d="M11.5 15 5 29h13z"/><path d="M5 29a6.5 6.5 0 0 0 13 0"/>'
                     '<path d="M36.5 15 30 29h13z"/><path d="M30 29a6.5 6.5 0 0 0 13 0"/>'
                     '<path d="M18 41h12"/>'),
        'af-didactico': ('<path d="M24 14c-4.5-4.5-11-5.5-17-4v24c6-1.5 12.5-.5 17 4"/>'
                         '<path d="M24 14c4.5-4.5 11-5.5 17-4v24c-6-1.5-12.5-.5-17 4"/>'
                         '<path d="M24 14v24"/>'),
        'af-tecnologico': ('<rect x="15" y="15" width="18" height="18" rx="3"/>'
                           '<rect x="21" y="21" width="6" height="6" rx="1"/>'
                           '<path d="M20 15V9M28 15V9M20 33v6M28 33v6"/>'
                           '<path d="M15 20H9M15 28H9M33 20h6M33 28h6"/>'),
    }
    afiches = ''.join(
        '<article class="afiche ' + clase + '">'
        '<svg class="afiche-ico" viewBox="0 0 48 48" aria-hidden="true" fill="none" '
        'stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
        + iconos[clase] + '</svg>'
        '<h3>' + titulo + '</h3><p>' + linea + '</p></article>'
        for clase, titulo, linea in EJES)

    bloque_foto = ('<img class="pt-foto" src="' + foto + '" alt="Retrato de ' +
                   DATOS['docente'] + '">') if foto else ''

    logo = logo_base64()
    bloque_logo = ('<div class="pt-logo"><img src="' + logo +
                   '" alt="Universidad Católica Boliviana «San Pablo»"></div>') if logo else ''

    return '''
<div class="pantalla portada-uva" id="pantalla-portada">
<main class="main portada" id="portada">

<header class="pt-cabeza">
  <div class="pt-cabeza-texto">
    <p class="pt-eyebrow">{universidad} · {sede}</p>
    <p class="pt-programa">{programa}</p>
    <h1 class="pt-titulo" id="pt-titulo">Qué delega.<em>Qué protege.</em></h1>
    <p class="pt-modulo"><b>{sigla}</b> · {modulo}</p>
  </div>
  <div class="pt-insignias">
    {logo}
    {buho}
  </div>
</header>

<section class="pt-objetivo" aria-label="Competencia del módulo">
  <p class="pt-objetivo-rotulo">La competencia del módulo</p>
  <p class="pt-objetivo-texto">«Integrar estratégicamente la competencia digital docente
  y el uso de la <mark>inteligencia artificial como herramienta pedagógica</mark> en la
  educación superior, considerando criterios éticos, didácticos y tecnológicos.»</p>
  <div class="pt-claves">
    <p class="pt-clave es-delega"><b><svg aria-hidden="true" class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3.4" y="4.6" width="17.2" height="12.4" rx="2"/><path d="M8.2 20.4h7.6"/><path d="M12 17v3.4"/></svg>Se delega</b>Lo que la máquina hace y usted puede comprobar.</p>
    <p class="pt-clave es-protege"><b><svg aria-hidden="true" class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3.2 4.6 6.4v5.2c0 4.4 3 8.2 7.4 9.2 4.4-1 7.4-4.8 7.4-9.2V6.4z"/><path d="M9.3 12.1 11.4 14.3 15 10.4"/></svg>Se protege</b>Lo que, si se delega, deja de enseñarse.</p>
  </div>
</section>

<p class="pt-rotulo">Seis encuentros · noviembre de 2026 · veintiún horas</p>
<ol class="pt-ruta">
{pasos}
</ol>

<p class="pt-rotulo">Toda decisión se justifica en tres ejes</p>
<div class="pt-afiches">
{afiches}
</div>

<p class="pt-rotulo">Cobertura de los contenidos mínimos oficiales</p>
{cobertura}

<div class="pt-docente">
  {bloque_foto}
  <div>
    <p class="pt-nombre">{docente}</p>
    <p class="pt-cargo">{cargo}</p>
  </div>
  <span class="pt-sello" aria-hidden="true">UCB · {sigla}<br><b>Gestión 2026</b></span>
</div>

<footer class="footer pt-footer">
  <p>{sigla} · UCB {sede}<br>{docente}</p>
  <p>{modulo}</p>
</footer>
</main>
</div>
'''.format(universidad=DATOS['universidad'], sede=DATOS['sede'],
           programa=DATOS['programa'], sigla=DATOS['sigla'], modulo=DATOS['modulo'],
           docente=DATOS['docente'], cargo=DATOS['cargo'],
           pasos='\n'.join(pasos), afiches=afiches, cobertura=cobertura_html(),
           buho=buho_portada(s2), bloque_foto=bloque_foto, logo=bloque_logo)


CSS_PORTADA = r'''
/* ======================================================================
   EL MÓDULO INTEGRADO
   Pantallas, conmutador de la barra superior y portada. Mismos tokens,
   mismas cuatro voces tipográficas, mismo trazo dibujado a mano.
   La portada va sobre uva: el ciruela del módulo, abierto a luz.
   ====================================================================== */

.pantalla[hidden]{display:none!important}

:root{
 --uva-1:#412659;--uva-2:#56337A;--uva-3:#361E4D;
 --uva-sombra:rgba(20,10,31,.46);
 --uva-clara:#E3D2F6;
}

/* --- Conmutador de pantallas en la barra superior ------------------ */
.pantallas{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.pant-btn{
 font-family:var(--hand);font-style:italic;font-weight:800;font-size:var(--t-sec);
 background:var(--white);color:var(--plum);
 border:2.2px solid var(--lilac);border-radius:var(--r-pill);
 padding:6px 16px;line-height:1.3;white-space:nowrap;cursor:pointer;
 transition:transform .08s ease,background .12s ease,border-color .12s ease;
}
.pant-btn:hover{background:var(--lavender);border-color:var(--purple)}
.pant-btn[aria-current]{background:var(--plum);color:var(--lime);border-color:var(--plum)}
body[data-pantalla="portada"] .mobilemenu{display:none!important}

/* la barra se tiñe de uva mientras se mira la portada */
body[data-pantalla="portada"] .topbar{background:#2C1940;border-bottom-color:#5A3A7C}
body[data-pantalla="portada"] .brand{color:#FFFFFF}
body[data-pantalla="portada"] .brand-sub{color:var(--uva-clara)}
body[data-pantalla="portada"] .pant-btn{background:transparent;color:var(--uva-clara);border-color:#73519A}
body[data-pantalla="portada"] .pant-btn:hover{background:#45295F;border-color:var(--lilac)}
body[data-pantalla="portada"] .pant-btn[aria-current]{background:var(--lime);color:var(--plum);border-color:var(--lime)}
body[data-pantalla="portada"] .topactions .btn{border-color:var(--lilac);box-shadow:3px 3px 0 #5A3A7C}

@media(max-width:860px){
 .pant-btn{padding:5px 11px;font-size:14px}
 .topbar .brand-sub{display:none}
}
@media(max-width:560px){.pant-btn{padding:4px 9px;font-size:13px;border-width:2px}}
@media print{.pantallas{display:none}}

/* --- Botones de salto en la barra lateral de cada sesión ----------- */
.pant-salto{display:flex;flex-wrap:wrap;gap:6px;margin:14px 0 0;flex:none}
.pant-salto .salto-btn{
 flex:1 1 0;min-width:0;margin:0;
 display:flex;align-items:center;justify-content:center;gap:6px;
 font-family:var(--hand);font-style:italic;font-weight:800;font-size:13.5px;
 color:var(--plum);background:var(--white);
 border:2.2px solid var(--lilac);border-radius:var(--r-pill);
 padding:5px 8px;text-decoration:none;line-height:1.25;white-space:nowrap;
}
.pant-salto .salto-btn:hover{background:var(--lavender);border-color:var(--purple)}
.pant-salto .es-portada{background:var(--lavender);border-color:var(--purple);color:var(--purple)}
.pant-salto .es-siguiente{background:var(--plum);border-color:var(--plum);color:var(--lime)}
.pant-salto .es-siguiente:hover{background:var(--purple);border-color:var(--purple)}
.pant-salto .salto-btn span{flex:none;font-size:14px;line-height:1}
/* En el cajón del móvil hay sitio: el botón vuelve a tamaño de dedo. */
@media(max-width:850px){
 .pant-salto{gap:8px;margin:18px 0 0}
 .pant-salto .salto-btn{padding:9px 12px;font-size:15px}
}
@media print{.pant-salto{display:none}}

/* --- La portada, sobre uva ----------------------------------------- */
.portada-uva{
 background-color:var(--uva-2);
 background-image:
  radial-gradient(rgba(226,201,250,.17) 1.25px,transparent 1.25px),
  linear-gradient(168deg,var(--uva-1) 0%,var(--uva-2) 46%,var(--uva-3) 100%);
 background-size:23px 23px,auto;
}
.main.portada{max-width:1140px;margin:0 auto;padding-bottom:60px}

/* rótulos que van directamente sobre el fondo uva */
.pt-rotulo{
 margin:34px 0 14px;max-width:none;
 font-family:var(--hand);font-style:italic;font-weight:700;font-size:19px;
 color:var(--lime);
}
.pt-nota{
 margin:12px 0 0;max-width:62ch;
 font-family:var(--ui);font-size:var(--t-ui);line-height:1.6;color:var(--uva-clara);
}

/* --- Cabecera ------------------------------------------------------ */
.pt-cabeza{
 display:grid;grid-template-columns:minmax(0,1fr) auto;gap:30px;align-items:center;
 padding:34px 0 12px;margin:0 0 26px;
}
.pt-eyebrow{
 margin:0 0 6px;max-width:none;
 font-family:var(--ui);font-size:var(--t-ui);font-weight:700;
 letter-spacing:.03em;color:var(--uva-clara);
}
.pt-programa{
 margin:0 0 18px;max-width:none;
 font-family:var(--hand);font-style:italic;font-weight:800;font-size:21px;color:var(--lime);
}
.pt-titulo{
 margin:0 0 20px;max-width:none;color:#FFFFFF;
 font-size:clamp(46px,6.2vw,86px);line-height:1.02;letter-spacing:-.018em;
 text-shadow:3px 4px 0 rgba(20,10,31,.35);
}
.pt-titulo em{
 display:block;font-style:italic;color:#FFFFFF;width:fit-content;padding-bottom:.06em;
 background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 300 14' preserveAspectRatio='none'><path d='M3 9C58 3 122 11 180 5c44-4 88 4 117 1' fill='none' stroke='%23E2F2AC' stroke-width='9' stroke-linecap='round'/></svg>") no-repeat left bottom/100% .28em;
}
.pt-modulo{
 margin:0;max-width:56ch;
 font-family:var(--ui);font-size:var(--t-sec);line-height:1.55;color:var(--uva-clara);
}
.pt-modulo b{color:var(--lime);font-weight:800}
.buho--portada{--b-size:184px;margin-left:auto}

/* El logotipo va sobre papel blanco: el azul institucional no se lee sobre uva. */
.pt-insignias{display:flex;flex-direction:column;align-items:flex-end;gap:18px}
.pt-logo{
 background:#FFFFFF;
 border:2.6px solid var(--trazo);
 border-radius:var(--r-b);
 box-shadow:6px 7px 0 var(--uva-sombra);
 padding:14px 20px;
}
.pt-logo img{display:block;width:230px;height:auto}

/* --- El objetivo: cuadro y letra dibujados a mano ------------------ */
.pt-objetivo{
 position:relative;
 background:var(--lavender);
 border:3px solid var(--trazo);
 border-radius:var(--r-hero);
 box-shadow:8px 9px 0 var(--lilac);
 padding:30px 36px 28px;
 margin:0 0 10px;
}
.pt-objetivo-rotulo{
 margin:0 0 10px;max-width:none;
 font-family:var(--hand);font-style:italic;font-weight:800;font-size:18px;
 color:var(--purple);
}
.pt-objetivo-texto{
 margin:0;max-width:40ch;
 font-family:var(--hand);font-style:italic;font-weight:700;
 font-size:clamp(23px,2.3vw,30px);line-height:1.42;color:var(--plum);
}
.pt-objetivo-texto mark{color:var(--plum)}
/* Las dos claves: explican el título ahí donde el lector se lo pregunta. */
.pt-claves{
 display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px 26px;
 margin:24px 0 0;padding-top:20px;border-top:2.2px dashed var(--lilac);
}
.pt-clave{
 margin:0;max-width:34ch;padding-left:16px;border-left:4px solid;
 font-family:var(--prosa);font-size:var(--t-sec);line-height:1.55;color:var(--plum);
}
.pt-clave b{
 display:flex;align-items:center;gap:9px;margin-bottom:5px;
 font-family:var(--ui);font-size:12px;font-weight:800;
 letter-spacing:.14em;text-transform:uppercase;
}
.pt-clave .ico{width:1.45em;height:1.45em}
.es-delega{border-color:var(--acero)}
.es-delega b,.es-delega .ico{color:var(--acero)}
.es-protege{border-color:var(--copper)}
.es-protege b,.es-protege .ico{color:var(--copper)}
@media(max-width:680px){.pt-claves{grid-template-columns:1fr}}

/* --- El recorrido: seis fichas con su fecha ------------------------ */
.pt-ruta{
 list-style:none;padding:0;margin:0;
 display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;
}
@media(max-width:940px){.pt-ruta{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){.pt-ruta{grid-template-columns:1fr}}

.pt-paso{
 position:relative;margin:0;max-width:none;
 display:grid;grid-template-columns:auto minmax(0,1fr);gap:12px 14px;align-items:center;
 background:var(--white);border:2.6px solid var(--trazo);border-top-width:9px;
 border-radius:var(--r-a);box-shadow:6px 7px 0 var(--uva-sombra);
 padding:16px 20px 16px;
 transition:transform .15s ease,box-shadow .15s ease;
}
.pt-paso:nth-child(2n){border-radius:var(--r-b)}
.pt-paso:nth-child(3n){border-radius:var(--r-c)}
.pt-paso--abierto:hover{transform:translate(-2px,-3px);box-shadow:9px 11px 0 var(--uva-sombra)}
.pt-paso--pronto{opacity:.9}
.pt-cubre{position:absolute;inset:0;z-index:3;border-radius:inherit}
.pt-cubre:focus-visible{outline:3px solid var(--lime);outline-offset:3px}

.pt-fecha{
 display:flex;flex-direction:column;align-items:center;justify-content:center;
 width:64px;padding:8px 0 6px;flex:none;
 background:var(--peach);border:2.4px solid var(--copper);border-radius:var(--r-btn);
}
.pt-fecha b{
 font-family:var(--hand);font-style:italic;font-weight:800;
 font-size:28px;line-height:1;color:var(--copper);
}
.pt-fecha i{
 font-style:normal;font-family:var(--ui);font-size:11px;font-weight:800;
 letter-spacing:.12em;text-transform:uppercase;color:var(--copper);margin-top:2px;
}
.pt-meta{display:flex;align-items:center;gap:10px;min-width:0}
.pt-dia{
 font-family:var(--ui);font-size:12.5px;font-weight:700;color:var(--muted);
 letter-spacing:.02em;
}
.pt-n{
 display:inline-flex;align-items:center;justify-content:center;
 width:34px;height:34px;flex:none;
 border:2.4px solid var(--trazo);
 border-radius:52% 48% 50% 50%/50% 52% 48% 50%;
 font-family:var(--hand);font-style:italic;font-weight:800;font-size:18px;
}
.pt-t{
 grid-column:1/-1;
 font-family:var(--prosa);font-weight:700;font-size:17px;line-height:1.38;
 color:var(--plum);max-width:26ch;
}
.pt-pie{
 grid-column:1/-1;display:flex;align-items:baseline;justify-content:space-between;
 gap:12px;flex-wrap:wrap;
}
.pt-etapa{
 font-family:var(--ui);font-size:12px;font-weight:800;
 letter-spacing:.11em;text-transform:uppercase;
}
.pt-abrir{
 font-family:var(--hand);font-style:italic;font-weight:800;font-size:15px;
 color:var(--purple);white-space:nowrap;
}
.pt-abrir i{font-style:normal;margin-left:3px}
.pt-paso--abierto:hover .pt-abrir{color:var(--plum)}
.pt-paso--pronto{border-style:dashed;border-top-style:solid;box-shadow:4px 5px 0 rgba(20,10,31,.3)}
.pt-ruta .et-usar{border-top-color:#C49BE8}
.pt-ruta .et-usar .pt-n{background:var(--lavender);color:var(--purple)}
.pt-ruta .et-usar .pt-etapa{color:var(--purple)}
.pt-ruta .et-entender{border-top-color:var(--lilac);background:#FBF6FF}
.pt-ruta .et-entender .pt-n{background:var(--lilac);color:var(--plum)}
.pt-ruta .et-entender .pt-etapa{color:#5E3A8C}
.pt-ruta .et-decidir{border-top-color:var(--purple);background:var(--lavender)}
.pt-ruta .et-decidir .pt-n{background:var(--purple);color:#FFFFFF}
.pt-ruta .et-decidir .pt-etapa{color:var(--purple)}
.pt-ruta .et-liderar{border-top-color:var(--lime);background:var(--plum)}
.pt-ruta .et-liderar .pt-t{color:#FFFFFF}
.pt-ruta .et-liderar .pt-dia{color:var(--lilac)}
.pt-ruta .et-liderar .pt-n{background:var(--lime);color:var(--plum);border-color:var(--lime)}
.pt-ruta .et-liderar .pt-etapa{color:var(--lime)}

/* --- Las dos fichas de la tesis ------------------------------------ */
.ico{width:1.3em;height:1.3em;flex:none;vertical-align:-.26em;overflow:visible}

/* --- Los tres ejes, como afiches ----------------------------------- */
.pt-afiches{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
@media(max-width:820px){.pt-afiches{grid-template-columns:1fr}}
.afiche{
 display:flex;flex-direction:column;align-items:flex-start;gap:12px;
 border:2.6px solid var(--trazo);border-radius:var(--r-b);
 box-shadow:6px 7px 0 var(--uva-sombra);padding:24px 24px 22px;
}
.afiche:nth-child(2){border-radius:var(--r-c)}
.afiche:nth-child(3){border-radius:var(--r-a)}
.afiche-ico{width:54px;height:54px;flex:none}
.afiche h3{margin:0;font-size:25px;line-height:1.12}
.afiche p{
 margin:0;font-family:var(--prosa);font-size:var(--t-sec);line-height:1.58;max-width:30ch;
}
.af-etico{background:var(--peach);border-color:var(--copper)}
.af-etico .afiche-ico,.af-etico h3{color:var(--copper)}
.af-etico p{color:#5A2F26}
.af-didactico{background:var(--lavender);border-color:var(--purple)}
.af-didactico .afiche-ico,.af-didactico h3{color:var(--purple)}
.af-didactico p{color:var(--plum)}
.af-tecnologico{background:var(--bruma);border-color:var(--acero)}
.af-tecnologico .afiche-ico,.af-tecnologico h3{color:var(--acero)}
.af-tecnologico p{color:#163E57}

/* --- La cobertura del contenido mínimo oficial ---------------------
   Cuatro contenidos por seis sesiones. El punto lleno marca la sesión
   que lo lleva como contenido principal; el hueco, la que lo usa como
   instrumento. La píldora de la izquierda lleva el color del oficio.
   ------------------------------------------------------------------ */
.pt-cobertura{
 margin:0;
 background:var(--white);
 border:2.6px solid var(--trazo);
 border-radius:var(--r-c);
 box-shadow:6px 7px 0 var(--uva-sombra);
 padding:26px 30px 22px;
}
.cm-sr{
 position:absolute;width:1px;height:1px;padding:0;margin:-1px;
 overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0;
}
.cm-scroll{overflow-x:auto}
.cm-tabla{border-collapse:collapse;width:100%;min-width:640px;font-size:inherit}
.cm-tabla th,.cm-tabla td{border:0;background:none;padding:0;max-width:none}
/* `th` viene en versalita desde la hoja base: aquí el nombre se lee tal cual. */
.cm-tabla tbody th{text-transform:none;letter-spacing:normal}
.cm-tabla tbody tr{background:none}

.cm-tabla thead th{
 padding:0 0 13px;vertical-align:bottom;text-align:center;
 border-bottom:3px solid var(--trazo);
 font-family:var(--ui);font-size:12.5px;font-weight:800;
 letter-spacing:.13em;text-transform:uppercase;color:var(--purple);
}
.cm-tabla thead th:first-child{text-align:left}
.cm-tabla thead abbr{text-decoration:none;border:0}

.cm-tabla tbody th,.cm-tabla tbody td{
 padding:15px 0;border-top:2px solid var(--lavender);
}
.cm-tabla tbody tr:first-child th,.cm-tabla tbody tr:first-child td{border-top:0}
.cm-tabla tbody th{text-align:left;vertical-align:middle;padding-right:20px;font-weight:400}
.cm-tabla tbody td{width:52px;text-align:center;vertical-align:middle}

.cm-fila{display:flex;align-items:center;gap:13px}
.cm-n{
 flex:none;display:inline-flex;align-items:center;justify-content:center;
 min-width:48px;padding:4px 10px;
 border:2.2px solid currentColor;border-radius:var(--r-pill);
 font-family:var(--ui);font-size:12.5px;font-weight:800;letter-spacing:.07em;
}
.cm-txt{display:block;min-width:0}
.cm-txt b{
 display:block;font-family:var(--prosa);font-weight:700;
 font-size:17px;line-height:1.32;color:var(--plum);
}
.cm-txt small{
 display:block;margin-top:4px;
 font-family:var(--ui);font-size:13.5px;line-height:1.45;color:var(--muted);
}
.cm-tabla .st-marco .cm-n{background:var(--lavender);color:var(--purple)}
.cm-tabla .st-maquina .cm-n{background:var(--bruma);color:var(--acero)}
.cm-tabla .st-humano .cm-n{background:var(--peach);color:var(--copper)}
.cm-tabla .st-plan .cm-n{background:var(--lime);color:var(--plum)}

/* Los tres signos. Valen igual en la tabla y en la leyenda. */
.cm-tabla tbody td:before,.cm-leyenda i{
 content:'';display:inline-block;width:19px;height:19px;flex:none;
 border:2.4px solid var(--purple);border-radius:50%;vertical-align:middle;
}
.cm-tabla tbody td.es-principal:before,.cm-leyenda .es-principal i{
 background:var(--plum);border-color:var(--plum);
}
.cm-tabla tbody td.es-apoyo:before,.cm-leyenda .es-apoyo i{background:var(--white)}
.cm-tabla tbody td.es-ausente:before,.cm-leyenda .es-ausente i{
 height:0;width:15px;border:0;border-top:2.4px solid var(--lilac);border-radius:0;
}

.main .cm-leyenda{
 display:flex;flex-wrap:wrap;gap:10px 30px;align-items:center;
 margin:20px 0 0;padding-top:17px;max-width:none;
 border-top:2.2px dashed var(--lilac);
 font-family:var(--ui);font-style:normal;font-size:13.5px;line-height:1.5;
 color:var(--muted);
}
.cm-leyenda span{display:inline-flex;align-items:center;gap:10px}

@media(max-width:820px){
 .pt-cobertura{padding:20px 18px 18px}
 .cm-txt b{font-size:16.5px}
 .cm-leyenda{gap:9px 22px}
}

/* --- El docente ---------------------------------------------------- */
.pt-docente{
 display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:26px;align-items:center;
 background:var(--white);border:2.6px solid var(--trazo);
 border-radius:var(--r-c);box-shadow:6px 7px 0 var(--uva-sombra);
 padding:22px 28px;margin:34px 0 0;
}
.pt-foto{
 display:block;width:136px;height:136px;
 object-fit:cover;object-position:50% 14%;
 border:3px solid var(--copper);border-radius:var(--r-b);
 box-shadow:5px 5px 0 var(--peach);
}
.pt-nombre{
 margin:0 0 4px;max-width:none;
 font-family:var(--hand);font-style:italic;font-weight:800;font-size:30px;color:var(--plum);
}
.pt-cargo{
 margin:0;max-width:none;
 font-family:var(--ui);font-size:var(--t-sec);font-weight:600;color:var(--muted);
}
.pt-sello{
 flex:none;align-self:center;
 border:2.4px dashed var(--copper);border-radius:var(--r-btn);
 background:var(--peach);padding:10px 16px;
 font-family:var(--hand);font-style:italic;font-weight:700;font-size:var(--t-ui);
 line-height:1.4;color:var(--copper);text-align:center;transform:rotate(-3deg);
}
.pt-sello b{display:block;font-weight:800;font-size:16px}

/* --- La competencia oficial, al pie -------------------------------- */
.pt-footer{border-top-color:#6B4792}
.pt-footer p{color:var(--uva-clara)}

@media(max-width:860px){
 .pt-cabeza{grid-template-columns:1fr;gap:14px;padding-top:24px}
 .buho--portada{--b-size:132px}
 .pt-insignias{flex-direction:row;align-items:center;justify-content:flex-start;gap:14px}
 .pt-logo img{width:170px}
 .pt-docente{grid-template-columns:auto minmax(0,1fr);gap:16px}
 .pt-sello{grid-column:1/-1;justify-self:start}
 .pt-objetivo{padding:24px 24px 22px}
}
@media(max-width:560px){
 .buho--portada{--b-size:106px}
 .pt-logo{padding:10px 14px}
 .pt-logo img{width:128px}
 .pt-objetivo-texto{font-size:21px}
}

@media print{
 .portada-uva{background:#FFF!important;background-image:none!important}
 .pt-eyebrow,.pt-programa,.pt-titulo,.pt-modulo,.pt-modulo b,.pt-rotulo,
 .pt-footer p{color:#000!important}
 .pt-titulo{text-shadow:none}
 .pt-titulo em{background:none}
 .pt-objetivo,.pt-docente,.pt-paso,.afiche{
  background:#FFF!important;border:1pt solid #000;border-radius:0;box-shadow:none;break-inside:avoid}
 .pt-paso{border-top-width:3pt}
 .pt-ruta .et-liderar .pt-t,.pt-ruta .et-liderar .pt-dia,
 .pt-ruta .et-liderar .pt-etapa{color:#000!important}
 .pt-abrir{display:none}
 .pt-n,.pt-fecha{border:1pt solid #000;border-radius:0;background:#FFF!important}
 .pt-n,.pt-fecha b,.pt-fecha i,.pt-etapa,.pt-nombre,.pt-cargo{color:#000!important}
 .afiche h3,.afiche p,.afiche-ico{color:#000!important}
 .pt-foto{border:1pt solid #000;border-radius:0;box-shadow:none}
 .pt-sello{border:1pt dashed #000;border-radius:0;background:#FFF!important;color:#000!important;transform:none}
 .pt-logo{border:1pt solid #999;border-radius:0;box-shadow:none;padding:6pt}
 .pt-logo img{width:150pt}
 .pt-claves{border-top:1pt dashed #999}
 .pt-clave,.pt-clave b,.pt-clave .ico{color:#000!important}
 .pt-clave{border-left:2pt solid #000}
 .pt-cobertura{background:#FFF!important;border:1pt solid #000;border-radius:0;
   box-shadow:none;padding:8pt 10pt;break-inside:avoid}
 .cm-scroll{overflow:visible}
 .cm-tabla{min-width:0}
 .cm-tabla thead th{color:#000!important;border-bottom:1.2pt solid #000;font-size:8pt}
 .cm-tabla tbody th,.cm-tabla tbody td{border-top:.5pt solid #999;padding:7pt 0}
 .cm-tabla tbody td{width:9%}
 .cm-n{background:#FFF!important;color:#000!important;border:1pt solid #000;
   border-radius:0;min-width:0;font-size:8pt}
 .cm-txt b{font-size:10.5pt;color:#000!important}
 .cm-txt small,.cm-leyenda{font-size:8.5pt;color:#333!important}
 .cm-leyenda{border-top:1pt dashed #999}
 .cm-tabla tbody td:before,.cm-leyenda i{
  width:10pt;height:10pt;border:1pt solid #000;
  -webkit-print-color-adjust:exact;print-color-adjust:exact}
 .cm-tabla tbody td.es-principal:before,.cm-leyenda .es-principal i{
  background:#000!important;border-color:#000!important}
 .cm-tabla tbody td.es-apoyo:before,.cm-leyenda .es-apoyo i{background:#FFF!important}
 .cm-tabla tbody td.es-ausente:before,.cm-leyenda .es-ausente i{
  height:0;width:8pt;border:0;border-top:1pt solid #777}
}

/* --- Bernardo en la portada: birrete y placa de circuito ----------- */
.b-chip-nucleo{fill:#FFFFFF;stroke:var(--pluma-osc);stroke-width:1.4}
.b-birrete-tabla{fill:var(--pluma-osc);stroke:var(--pluma-osc);stroke-width:2.2;stroke-linejoin:round}
.b-birrete-copa{fill:#3B2850;stroke:var(--pluma-osc);stroke-width:1.9;stroke-linejoin:round}
.b-birrete-cordon,.b-birrete-borla{fill:none;stroke:var(--acento);stroke-width:2.6;stroke-linecap:round}
.b-birrete-nudo{fill:var(--acento)}
'''


GUION_PANTALLAS = r'''
(function(){
'use strict';
const $=id=>document.getElementById(id);
const PANTALLAS=__PANTALLAS__;
const MAPA=__MAPA__;
const CARRIL=__CARRIL__;
let actual=PANTALLAS[0];

function actualizarNav(){
 const pant=$('pantalla-'+actual);
 if(!pant)return;
 const barra=pant.querySelector('[id$="progressFill"]');
 if(barra)barra.style.width=Math.min(100,100*scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight))+'%';
 const mapa=MAPA[actual];
 if(!mapa)return;
 const secciones=pant.querySelectorAll('main>section');
 if(!secciones.length)return;
 let activa=secciones[0];
 secciones.forEach(s=>{if(s.getBoundingClientRect().top<innerHeight*.35)activa=s;});
 pant.querySelectorAll('[data-nav]').forEach(enlace=>{
  if(enlace.dataset.nav===mapa[activa.id])enlace.setAttribute('aria-current','location');
  else enlace.removeAttribute('aria-current');
 });
 const pasos=CARRIL[actual];
 if(pasos){
  const indice=pasos[activa.id];
  pant.querySelectorAll('.rail li').forEach((li,i)=>{
   if(indice!==undefined&&i===indice)li.setAttribute('aria-current','step');
   else if(indice!==undefined&&i<indice)li.setAttribute('aria-current','done');
   else li.removeAttribute('aria-current');
  });
 }
}

function mostrar(nombre,foco){
 if(PANTALLAS.indexOf(nombre)===-1)nombre=PANTALLAS[0];
 PANTALLAS.forEach(p=>{const el=$('pantalla-'+p);if(el)el.hidden=(p!==nombre);});
 document.querySelectorAll('.pant-btn').forEach(b=>{
  if(b.dataset.pantalla===nombre)b.setAttribute('aria-current','page');
  else b.removeAttribute('aria-current');
 });
 actual=nombre;
 document.body.dataset.pantalla=nombre;
 document.body.classList.remove('menu-open');
 const menu=$('menuButton');if(menu)menu.setAttribute('aria-expanded','false');
 if(foco!==false)window.scrollTo({top:0,behavior:'instant'});
 actualizarNav();
}

window.ESD={
 pantalla:mostrar,
 ir:function(id){
  const destino=$(id);
  if(!destino)return;
  const pant=destino.closest('.pantalla');
  if(pant&&pant.hidden)mostrar(pant.id.replace('pantalla-',''),false);
  let padre=destino.closest('details');
  while(padre){padre.open=true;padre=padre.parentElement?padre.parentElement.closest('details'):null;}
  document.body.classList.remove('menu-open');
  const menu=$('menuButton');if(menu)menu.setAttribute('aria-expanded','false');
  destino.scrollIntoView({behavior:'instant',block:'start'});
  const foco=destino.matches('section,main')?destino.querySelector('h1,h2'):(destino.querySelector?destino.querySelector('summary'):null)||destino;
  if(foco){
   if(!foco.matches('input,button,select,textarea,a,summary'))foco.setAttribute('tabindex','-1');
   foco.focus({preventScroll:true});
  }
 }
};

document.querySelectorAll('.pant-btn').forEach(b=>{
 b.addEventListener('click',()=>mostrar(b.dataset.pantalla));
});
document.addEventListener('click',evento=>{
 const enlace=evento.target.closest('a[href^="#"]');
 if(!enlace)return;
 const destino=enlace.getAttribute('href').slice(1);
 if(!destino||!$(destino))return;
 evento.preventDefault();
 window.ESD.ir(destino);
});

const menu=$('menuButton');
if(menu){
 menu.addEventListener('click',()=>{
  const abierto=document.body.classList.toggle('menu-open');
  menu.setAttribute('aria-expanded',String(abierto));
 });
 document.addEventListener('keydown',evento=>{
  if(evento.key==='Escape'&&document.body.classList.contains('menu-open')){
   document.body.classList.remove('menu-open');
   menu.setAttribute('aria-expanded','false');
   menu.focus();
  }
 });
}

let pendiente=false;
window.addEventListener('scroll',()=>{
 if(pendiente)return;
 pendiente=true;
 requestAnimationFrame(()=>{pendiente=false;actualizarNav();});
},{passive:true});

let plegados=[];
const imprimir=$('printPage');
if(imprimir)imprimir.addEventListener('click',()=>window.print());
window.addEventListener('beforeprint',()=>{
 plegados=Array.from(document.querySelectorAll('details')).map(d=>[d,d.open]);
 plegados.forEach(([d])=>d.open=true);
 Array.from(document.querySelectorAll('textarea')).forEach(campo=>{
  campo.style.height='auto';campo.style.height=Math.max(80,campo.scrollHeight)+'px';
 });
});
window.addEventListener('afterprint',()=>{
 plegados.forEach(([d,abierto])=>d.open=abierto);
 Array.from(document.querySelectorAll('textarea')).forEach(campo=>campo.style.height='');
});

mostrar(PANTALLAS[0]);
if(location.hash&&$(location.hash.slice(1)))requestAnimationFrame(()=>window.ESD.ir(location.hash.slice(1)));
})();
'''


def construir():
    import json
    fuentes = [dict(s, texto=leer(s['archivo'])) for s in SESIONES]
    maestra = next(s for s in fuentes if s.get('base'))

    # --- hoja de estilo --------------------------------------------------
    base = cortar(partir_css(maestra['texto']), hasta=maestra['css_base_hasta'])
    mascota = cortar(partir_css(maestra['texto']),
                     desde=maestra['mascota_desde'], hasta=maestra['mascota_hasta'])
    exigir(len(base) > 800, 'la base de la hoja de estilo salió demasiado corta')
    exigir(any('.buho{' in l or '.buho {' in l for l in mascota),
           'el bloque de la mascota no contiene a .buho')

    piezas = ['\n'.join(base), id_a_clase_css('\n'.join(mascota))]
    for s in fuentes:
        propio = cortar(partir_css(s['texto']), desde=s['css_propio'])
        for desde, hasta in s.get('css_quitar', []):
            propio = quitar_tramo(propio, desde, hasta)
        propio = id_a_clase_css('\n'.join(propio))
        piezas.append('\n/* ===== ' + s['rotulo'] + ' ===== */\n' + acotar(propio, '.' + s['clave']))
    piezas[0] = id_a_clase_css(piezas[0])
    piezas.append(RECONCILIACION)
    piezas.append(CSS_PORTADA)
    hoja = '\n'.join(piezas)

    # --- cuerpo ----------------------------------------------------------
    cuerpos, guiones, mapa, carril, botones = [], [], {}, {}, []
    for indice, s in enumerate(fuentes):
        pref = s['clave'] + '-'
        html = prefijar_html(cuerpo_sesion(s['texto']), pref)
        html = marcar_clases(html, pref)
        html = insertar_saltos(html, indice, fuentes)
        exigir('id="' + pref + 'cuaderno"' in html, 'no se prefijó el cuaderno de ' + s['rotulo'])
        cuerpos.append('<div class="pantalla ' + s['clave'] + '" id="pantalla-' +
                       s['clave'] + '" hidden>' + html + '</div>')
        guion = s['texto'][s['texto'].index('<script>') + len('<script>'):
                           s['texto'].rindex('</script>')]
        mapa[s['clave']] = mapa_secciones(guion, pref)
        carril[s['clave']] = mapa_carril(guion, pref)
        guiones.append(adaptar_guion(guion, pref, s['clave']))
        botones.append('<button type="button" class="pant-btn" data-pantalla="' +
                       s['clave'] + '">' + s['rotulo'] + '</button>')

    pantallas = ['portada'] + [s['clave'] for s in fuentes]
    shell = (GUION_PANTALLAS
             .replace('__PANTALLAS__', json.dumps(pantallas, ensure_ascii=False))
             .replace('__MAPA__', json.dumps(mapa, ensure_ascii=False))
             .replace('__CARRIL__', json.dumps(carril, ensure_ascii=False)))

    bruto_defs = re.search(r'<svg[^>]*sk-defs.*?</svg>', maestra['texto'], re.S)
    exigir(bruto_defs is not None, 'no se encontraron los filtros de trazo')
    defs = bruto_defs.group(0)
    cabecera = (
        '<a class="skip" href="#portada">Ir al contenido</a>'
        '<header class="topbar">'
        '<div class="brand"><b>UCB</b> <span class="brand-sub">/ ' + DATOS['programa'] + '</span></div>'
        '<nav class="pantallas" aria-label="Partes del módulo">'
        '<button type="button" class="pant-btn" data-pantalla="portada">Portada</button>' +
        ''.join(botones) +
        '</nav>'
        '<div class="topactions">'
        '<button id="menuButton" type="button" class="btn sec small mobilemenu" aria-expanded="false">Índice</button>'
        '<button class="btn small" type="button" id="printPage">Guardar PDF</button>'
        '</div></header>')

    cabeza = maestra['texto'][:maestra['texto'].index('<style>')]
    cabeza = re.sub(r'<title>.*?</title>',
                    '<title>' + DATOS['sigla'] + ' · ' + DATOS['modulo'] + '</title>',
                    cabeza, flags=re.S)

    documento = (cabeza + '<style>' + hoja + '</style>\n</head>\n<body>\n' + defs +
                 cabecera + portada_html(maestra['texto']) + '\n'.join(cuerpos) +
                 '\n<script>' + shell + '</script>\n' +
                 '\n'.join('<script>' + g + '</script>' for g in guiones) +
                 '\n</body>\n</html>\n')

    with open(SALIDA, 'w', encoding='utf-8') as fh:
        fh.write(documento)
    print('Escrito %s · %d KB' % (os.path.relpath(SALIDA, RAIZ), len(documento.encode()) // 1024))
    print('Portada: %d sesiones en el calendario, %d guías montadas.'
          % (len(CALENDARIO), len(fuentes)))
    publicar(documento, fuentes)


PAGINA_404 = '''<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Esa página no existe · ESD 527</title>
<style>
 html{height:100%}
 body{margin:0;min-height:100%;display:flex;align-items:center;justify-content:center;
  padding:40px 24px;box-sizing:border-box;color:#F0E9F8;
  font:400 18px/1.6 Georgia,"Times New Roman",serif;
  background-color:#56337A;
  background-image:radial-gradient(rgba(226,201,250,.17) 1.25px,transparent 1.25px),
   linear-gradient(168deg,#412659 0%,#56337A 46%,#361E4D 100%);
  background-size:23px 23px,auto}
 .caja{background:#FFFFFF;color:#30203F;max-width:460px;
  border:3px solid #30203F;border-radius:20px 26px 16px 22px/26px 18px 24px 16px;
  box-shadow:8px 9px 0 rgba(20,10,31,.46);padding:30px 32px}
 h1{margin:0 0 10px;font-size:27px;line-height:1.2;color:#30203F}
 p{margin:0 0 20px;color:#645B70;font-size:17px}
 a{display:inline-block;background:#30203F;color:#E2F2AC;text-decoration:none;
  font-weight:700;padding:11px 22px;border:2.5px solid #30203F;
  border-radius:12px 18px 13px 16px/16px 12px 18px 13px;box-shadow:3px 3px 0 #D7B7F2}
</style></head>
<body><div class="caja">
 <h1>Esa página no existe</h1>
 <p>El módulo entero vive en una sola dirección: la portada, y desde ahí cada sesión.</p>
 <a href="/">Ir a la portada del módulo</a>
</div></body></html>
'''

CABECERAS = '''/*
  Referrer-Policy: strict-origin-when-cross-origin
  X-Content-Type-Options: nosniff
  Cache-Control: public, max-age=0, must-revalidate
'''

ROBOTS = '''# El material es de la cohorte, no de los buscadores.
# Borre este archivo si quiere que el módulo se indexe.
User-agent: *
Disallow: /
'''


def publicar(documento, fuentes):
    """Deja en OUT/ todo lo que Netlify necesita, listo para arrastrar."""
    if not os.path.isdir(PUBLICAR):
        os.makedirs(PUBLICAR)
    escritos = []

    def escribir(nombre, contenido):
        ruta = os.path.join(PUBLICAR, nombre)
        with open(ruta, 'w', encoding='utf-8') as fh:
            fh.write(contenido)
        escritos.append((nombre, os.path.getsize(ruta)))

    escribir('index.html', documento)
    for s in fuentes:
        escribir(os.path.basename(s['archivo']), s['texto'])
    escribir('404.html', PAGINA_404)
    escribir('_headers', CABECERAS)
    escribir('robots.txt', ROBOTS)
    escribir('LEEME.txt', TEXTO_LEEME(fuentes))

    print('\nCarpeta OUT lista para arrastrar a Netlify:')
    for nombre, peso in escritos:
        print('  %-22s %6d KB' % (nombre, max(1, peso // 1024)))


def TEXTO_LEEME(fuentes):
    lineas = [
        'ESD 527 · Competencias digitales para docentes + IA en educación superior',
        'Universidad Católica Boliviana «San Pablo» · Santa Cruz de la Sierra',
        '',
        'CÓMO PUBLICAR',
        '',
        '1. Entre a https://app.netlify.com/drop',
        '2. Arrastre esta carpeta OUT entera sobre la página.',
        '3. Netlify devuelve una dirección. Esa es la del módulo.',
        '',
        'No hace falta compilar nada ni instalar nada: los tres archivos HTML',
        'son autónomos y llevan dentro las tipografías y las imágenes.',
        '',
        'QUÉ HAY EN LA CARPETA',
        '',
        '  index.html      La portada del módulo con las guías de sesión dentro.',
    ]
    for s in fuentes:
        lineas.append('  %-15s La guía de la %s, suelta, para subir a Moodle.'
                      % (os.path.basename(s['archivo']), s['rotulo'].lower()))
    lineas += [
        '  404.html        Lo que se ve si alguien escribe mal la dirección.',
        '  _headers        Pide al navegador que no guarde en caché el HTML,',
        '                  para que una corrección se vea al recargar.',
        '  robots.txt      Pide a los buscadores que no indexen el sitio.',
        '                  Bórrelo si quiere que el módulo sea público en Google.',
        '',
        'PARA ACTUALIZARLO',
        '',
        'Vuelva a ejecutar  python3 construir-integrado.py  y arrastre OUT otra vez.',
        '',
        'UN AVISO SOBRE LOS CUADERNOS',
        '',
        'Lo que cada estudiante escribe se guarda en su propio navegador y queda',
        'atado a la dirección desde donde abrió la guía. Si alguien empezó a',
        'escribir en el archivo descargado y después entra por la dirección de',
        'Netlify, no va a encontrar ahí lo anterior. Conviene decidir una sola vía',
        'desde el principio y avisarlo en Moodle.',
        '',
    ]
    return '\n'.join(lineas)


RECONCILIACION = r'''
/* ======================================================================
   RECONCILIACIÓN
   Las dos reglas en que las sesiones discrepaban sobre una misma clase.
   La plantilla para completar a mano es prosa en la sesión 1 y
   monoespaciada en la sesión 2; aquí cada una recupera la suya.
   ====================================================================== */
/* La cabecera del cierre sostiene a la mascota: necesita ser el ancla. */
.sec-cierre .block-head{position:relative}
@media print{.sec-cierre .block-head{padding-right:0}}

.s1 .wb-prompt{font-family:var(--prosa);font-size:18px;line-height:1.75;max-width:66ch}
.s1 .wb-prompt u{display:inline;width:auto;height:auto;padding:0 1.6em;vertical-align:baseline}
.buho-anden>*+*{margin-top:0}
'''


if __name__ == '__main__':
    construir()
