# Sistema visual · guía del estudiante ESD 527

Referencia del skill `construir-clase`. El original funcionando está en
`clases-html/sesion-01.html`.

## 1. Tokens

```css
:root{
 /* Neutros */
 --paper:#FAF8FC;--white:#FFFFFF;--ink:#282133;--muted:#645B70;--line:#DED7E6;
 /* Ciruela: la voz del módulo */
 --plum:#30203F;--purple:#68438F;--lavender:#F0E9F8;--lilac:#D7B7F2;
 /* Lima: el producto que el participante se lleva */
 --lime:#E2F2AC;
 /* Acero: lo que pasa por la máquina */
 --acero:#1C5D85;--bruma:#E7F0F7;
 /* Cobre: marca de lápiz y alerta */
 --copper:#A13D2F;--peach:#FFF0E9;
 /* Teal y ámbar: apoyo y advertencia */
 --teal:#235B53;--mint:#EAF3EF;--amber:#815511;--sand:#FCF3DA;
 /* Tipografía */
 --prosa:'Literata',Georgia,'Times New Roman',serif;
 --ui:'IBM Plex Sans','Helvetica Neue',Arial,sans-serif;
 --hand:'Shantell Sans','Bradley Hand','Comic Sans MS',cursive;
 --mono:'IBM Plex Mono',ui-monospace,SFMono-Regular,Consolas,monospace;
 --sans:'IBM Plex Sans','Helvetica Neue',Arial,sans-serif; /* alias heredado */
 --quote:'Shantell Sans','Bradley Hand','Comic Sans MS',cursive;
 --t-prosa:18px;--t-sec:16px;--t-ui:14px;
 /* Trazo */
 --trazo:#30203F;--trazo-w:2.5px;
 --sombra:4px 4px 0 rgba(48,32,63,.14);
 --punto:rgba(104,67,143,.20);
 --r-a:16px 24px 18px 26px/24px 16px 26px 18px;
 --r-b:24px 16px 26px 18px/16px 26px 18px 24px;
 --r-c:20px 26px 16px 22px/26px 18px 24px 16px;
 --r-d:26px 18px 24px 16px/18px 24px 16px 26px;
 --r-btn:12px 18px 13px 16px/16px 12px 18px 13px;
 --r-pill:16px 11px 15px 12px/11px 16px 12px 15px;
 --r-hero:30px 38px 28px 36px/38px 28px 36px 30px;
 --radius:18px;--header:76px;
}
```

## 2. El color tiene oficio

| Familia | Significa | Dónde aparece |
|---|---|---|
| Ciruela y púrpura | La voz del módulo | Títulos, navegación, consigna, estructura |
| Lima | El producto que el participante se lleva | Solo los recuadros «Lo que usted se lleva» |
| Acero | Lo que pasa por la máquina | Distintivo «Con IA», su barra en la línea de tiempo |
| Cobre | Marca de lápiz y alerta | Elipse sobre una palabra, subrayado, error |
| Teal y menta | Apoyo y procedimiento | Consejos, soluciones |
| Ámbar y arena | Advertencia | Avisos |

El acero **nunca carga solo** con la distinción con IA / sin IA: va siempre acompañado
del contraste de relleno (sólido para «Con IA», contorno para «Sin IA») y de la palabra
escrita, porque el color se pierde al proyectar, al imprimir en gris y para quien no lo
discrimina. Púrpura 269°, teal 171°, cobre 7°, ámbar 36°, lima 74°, acero 203°: la zona
libre para un color nuevo está entre 195° y 215°, y ya está ocupada.

Contrastes medidos sobre papel `#FAF8FC`: tinta 14,7:1 · púrpura 7,1:1 · acero 6,7:1 ·
muted 6,1:1. Todos sobre AA.

## 3. Cuatro voces tipográficas

| Voz | Familia | Cuerpo | Dónde |
|---|---|---|---|
| Prosa | Literata 400 | 18 px / 1,68 / máx. 66ch | Párrafos, listas, consignas |
| Secundario | Literata 400 | 16 px / 1,62 / máx. 62ch | Avisos, pies de figura, tablas |
| Interfaz | IBM Plex Sans 600 | 14 px | Duraciones, encabezados de tabla, estados, controles densos |
| Anotación | Shantell Sans 800 cursiva | según nivel | h1 a h4, rótulos al margen, citas, enunciados |
| Instrucción | IBM Plex Mono 400 | 16 px | El bloque que se copia a la IA |

Cuatro cuerpos en el rango de texto: 18, 16, 14 y 12. Los rótulos dentro de los SVG
quedan fuera de esa escala a propósito: viven en un `viewBox` fijo y su tamaño está
ajustado al dibujo.

**La manuscrita es escasa por diseño.** Vive en títulos, rótulos al margen, citas, los
enunciados grandes y los pocos botones principales. En cuanto aparece en controles
pequeños y repetidos pierde legibilidad y deja de señalar nada.

## 4. La medida, que es el defecto más fácil de pasar por alto

```css
.main p,.main li,.main dd,.main blockquote,.main figcaption,
.main .wb-prompt,.main .intro{max-width:66ch}
```

El tope va en `ch`, que se recalcula contra el cuerpo del propio elemento: un aviso a
16 px queda más angosto que un párrafo a 18 sin escribir dos reglas. Hay que declarar
`max-width:none` en lo que no es prosa (celdas de tabla, distintivos, barras de la
línea de tiempo, rótulos).

**La capa base de prosa va con `:where()`** para que tenga especificidad de elemento y
cualquier regla de clase posterior la venza:

```css
:where(.main) p,:where(.main) li,:where(.main) dd{
 font-family:var(--prosa);font-size:var(--t-prosa);line-height:1.68;
}
```

Sin eso, `.main p` vence a `.small-label` y los rótulos manuscritos se vuelven serif.

## 5. El trazo

**Papel punteado** en el `body`:

```css
background-image:radial-gradient(var(--punto) 1.15px,transparent 1.15px);
background-size:22px 22px;background-attachment:fixed;
```

**Marcos dibujados a mano**: borde de 2,5 px, radio irregular rotando entre `--r-a` a
`--r-d` para que ningún marco repita el mismo trazo, y sombra sólida desplazada.

**Botones que se hunden** al pulsarlos: `box-shadow:3px 3px 0` y, en `:active`,
`transform:translate(3px,3px)` con la sombra a cero.

**Resaltador** sobre `mark`: degradado lineal a 101° en lima, con
`box-decoration-break:clone`.

**Elipse de lápiz** (`.circled`) y **subrayado** (`.subrayado`, `.subrayado-lapiz`):
SVG en `data:` como fondo. Máximo tres elipses de cobre en un documento largo; más allá
dejan de señalar.

**Filtro de trazo tembloroso** en los diagramas. La calibración importa:

```html
<filter id="skRough" x="-30%" y="-30%" width="160%" height="160%">
 <feTurbulence type="fractalNoise" baseFrequency="0.016" numOctaves="1" seed="11" result="ruido"/>
 <feDisplacementMap in="SourceGraphic" in2="ruido" scale="2.2"
   xChannelSelector="R" yChannelSelector="G"/>
</filter>
```

Se aplica por elemento (`path`, `rect`, `circle`, `ellipse`, `polygon`, `polyline`),
nunca a `text`. **Subir `numOctaves` o `scale` rompe el relleno de las barras finas con
vetas blancas**: el ruido de alta frecuencia desgarra el borde en lugar de desplazarlo.
Frecuencia baja y una sola octava desplazan el contorno de forma coherente, que es el
efecto buscado. En impresión, `filter:none !important`.

## 6. Impresión

La capa `@media print` quita el papel punteado, las sombras, los radios irregulares y
los filtros; convierte los marcos en línea negra de 1 pt; sustituye el resaltador por
un subrayado; y libera los topes de medida. Los títulos conservan la manuscrita.

## 7. Componentes añadidos en la sesión 2

Variación de distribución sobre la misma paleta. Ningún color nuevo; lo que cambia es la
forma. Viven en `clases-html/sesion-02.html` y se copian de ahí.

| Componente | Qué es | Dónde |
|---|---|---|
| `.block-rule` | Filete discontinuo de ancho completo con el rótulo «Empieza el bloque N de 4» | Entre secciones, antes de cada bloque |
| `.block-opener` | Plancha de capítulo en ciruela: numeral manuscrito grande, nombre de la capa, título, duración, distintivo de IA y las cuatro migas | Primer hijo de `.block-card` |
| `.layer-dots` | Las cuatro capas como migas, con `aria-current="step"` en la activa | Dentro del `.block-opener` |
| `.blockend` | Remate discontinuo: «Aquí termina el bloque N» | Último hijo de `.block-card` |
| `.rail` | Las cuatro capas en la barra lateral, con la activa en lima | Dentro de `.sidefoot` |
| `.pick` / `.pick-card` | Tarjetas de elección con letra en círculo dibujado | Apertura |
| `.sino` | Dos fichas enfrentadas: lo que la máquina sí garantiza, en acero, y lo que no, en cobre | Donde haya que separar dos cosas que se confunden |
| `.ico` | Familia de iconos de trazo, 24×24, que heredan el color del componente en que viven | Pasos, viñetas, encabezados de tarjeta |
| `.tool` | Marca de herramienta: objeto dibujado más el nombre, en línea con el texto | Donde se nombra una aplicación |
| `details.ejemplo` | Andamiaje opcional, plegado | Donde haya un ejemplo resuelto |

## 8. Bernardo, la mascota

Un búho. **Solo imagen: nunca lleva texto ni globo de diálogo.** Vive en
`clases-html/sesion-02.html` y se copia de ahí.

**Un cuerpo, muchas poses.** El dibujo se arma en cuatro capas, siempre en este orden
de pintado: patas → cuerpo y pecho → alas → cara → utilería. El cuerpo y la cara son
idénticos en todas las apariciones; lo único que cambia por sección es el ala derecha
y el objeto que sostiene.

**El plumaje es ciruela, siempre.** La mascota es la voz del módulo hecha personaje, así
que su color no señala nada: identifica. Lo que sí toma el color de la sección es el
**iris y la utilería**, con las clases `.buho--acero`, `.buho--teal`, `.buho--cobre` y
`.buho--lila` sobre la variable `--acento`. El pico queda en un dorado fijo porque es
anatomía, no señal.

**Nunca tapa nada: el andén.** Un `.buho-anden` envuelve la tarjeta que la mascota
custodia y reserva arriba el espacio que ocupa (`--b-reserva`), con el búho en posición
absoluta dentro de esa reserva. Así se posa en la esquina superior derecha sin pisar el
texto de arriba y —lo que importa— **sin que la recorte el `overflow:hidden` de la
tarjeta**, que fue el defecto de la primera versión: dos de las nueve apariciones eran
invisibles y una estaba sobre el titular del héroe.

**El contorno de papel.** En lugar de un trazo claro alrededor de la figura, seis
`drop-shadow` de desplazamiento cero apilados en el `filter` del contenedor. Rodea al
personaje entero, utilería incluida, sin tocar el SVG, y hace que se lea igual sobre el
papel, sobre el lavanda y sobre la plancha de ciruela.

**El movimiento es casi nada.** Un parpadeo cada 8,5 segundos (el párpado es el mismo
círculo del ojo, escalado en vertical desde su borde superior) con un `--b-delay`
distinto por aparición para que no parpadeen a la vez, y una inclinación al pasar el
cursor por la tarjeta, no por la mascota. Todo se apaga con `prefers-reduced-motion`.

**No se imprime.** Es decoración; la capa `@media print` la oculta y recupera la reserva
del andén.

| Dónde | Pose | Acento |
|---|---|---|
| Héroe | saluda con el ala en alto | púrpura |
| Apertura | planta un banderín | púrpura |
| Presentación de la jornada | sostiene el reloj del día | púrpura |
| Bloque 1 · Orden | escribe con un lápiz | acero |
| Bloque 2 · Suelo | mira con lupa | teal |
| Bloque 3 · Freno | levanta la señal de alto | cobre |
| Bloque 4 · Forma | entrega la guía sellada | acero |
| Cierre, plancha de capítulo | las dos alas en alto | lila |
| Cierre, quiebre | el ala en el mentón | acero |
| Cuaderno | alcanza el documento | púrpura |

Diez apariciones en una sesión de cuatro horas: alrededor de una por sección. Más que
eso deja de ser un guiño y pasa a ser ruido.

### Tres reglas que salieron de construirlos

**Al mover contenido de un hueco a otro, revisar el oficio del color del hueco.** La línea
en lima del `.block-opener` estaba hecha para nombrar el producto que el participante se
lleva. Al meterle una regla de agrupamiento, el lima pasó a marcar algo que no es un
producto y el sistema se rompió en el elemento más grande de la página. El producto se
nombra **una sola vez, en el `.takeaway` del final**, que es su sitio.

**Las marcas comerciales se dibujan como objeto, no se reproducen.** No hay modo de
verificar el logotipo vigente de un producto, y el módulo prohíbe inventar. Un cuaderno con
un destello, en el trazo de la casa, identifica la herramienta sin falsificar nada y además
cumple la regla de que los dibujos son objetos. El nombre escrito al lado hace el resto.

**El andamiaje va plegado.** Un ejemplo resuelto de noventa palabras abierto para todos es
una pared para los veinte que no lo necesitan. En `details.ejemplo` sigue a un clic de los
dos o tres que sí, y la capa de impresión lo abre solo. Es lo que el módulo llama andamiaje
opcional que no frena al resto.
