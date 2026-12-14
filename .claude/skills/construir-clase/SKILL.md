---
name: construir-clase
description: Construye o revisa la guía del estudiante en HTML de una sesión de ESD 527 aplicando el sistema visual del módulo (paleta con significado, tres voces tipográficas, trazo dibujado a mano) y la voz de anfitrión. Usar al crear el HTML de una sesión nueva, al corregir uno existente, al escribir o reescribir cualquier prosa dirigida al estudiante, y cuando se pida revisar tono, tipografía, color, medida de línea o tiempos de una clase.
---

# Construir una clase de ESD 527

El archivo canónico es `clases-html/sesion-01.html`. Ante cualquier duda que estas
instrucciones no resuelvan, se copia de ahí. Lo que sigue existe para no tener que
releer 436 KB cada vez.

## Lo que nunca cambia

- **Un archivo autocontenido por sesión**: `clases-html/sesion-NN.html`. CSS, JS y
  tipografías incrustadas en base64. Sin CDN, sin servidor, sin red. Abre con doble
  clic y funciona en un aula sin internet, porque además se descarga desde Moodle.
- **Doble uso**: se proyecta en el aula y se lee después en la laptop del estudiante.
- **Imprimible**: la capa `@media print` convierte el trazo en línea negra y quita
  fondos, sombras y filtros.
- **El HTML es la puesta en escena de la ficha**, nunca una fuente de contenido nueva.
  Si algo no está en `contenido/sesion-NN-*.md`, primero se agrega a la ficha.
- **Los tiempos suman exactamente la duración de la sesión.** Verificar siempre que la
  suma de los pasos de cada bloque coincida con la duración declarada del bloque, que
  la línea de tiempo cuadre, y que el total coincida con la malla. Ver `verificar.md`.

## Procedimiento

Si lo que se pide es **revisar** un trozo ya escrito y no construirlo, el procedimiento
es otro: `referencias/revisar.md`. Primero se diagnostica, el docente decide, y recién
después se toca el archivo.

1. **Leer la ficha de la sesión** en `contenido/` y la fila correspondiente de
   `contenido/malla.md`. Si discrepan, resolver antes de escribir una línea de HTML.
2. **Copiar `sesion-01.html` como base.** No empezar de cero: se perdería el sistema
   de componentes, los estilos de impresión, el cuaderno con guardado local y la
   exportación a Word.
3. **Sustituir el contenido** sección por sección, respetando la estructura:
   héroe → apertura → presentación de la actividad → bloques → cierre → cuaderno → fuentes.
4. **Escribir toda la prosa en voz de anfitrión.** Las ocho reglas están en
   `.claude/rules/tono-redaccion.md`. No son negociables y no son de estilo: definen
   el registro de todo el módulo.
5. **Aplicar el sistema visual.** Ver `referencias/sistema-visual.md`.
6. **Ajustar el cuaderno**: los campos `data-save`, el objeto `FORMS` del script y los
   botones `data-docx` deben corresponderse uno a uno. Ver `referencias/cuaderno.md`.
7. **Verificar** con la lista de `referencias/verificar.md` antes de dar por terminado.

## Las cuatro decisiones de diseño que sostienen el sistema

Si alguna vez hay que elegir, estas son las razones.

**El color marca significado, no decora.** Cada familia tiene un oficio y solo uno. El
lima señala el producto que el participante se lleva; el acero marca lo que pasa por la
máquina; el cobre es la marca de lápiz; el ciruela es la voz del módulo. Agregar un
color exige retirar un uso de otro.

**Tres voces tipográficas, no dos.** La prosa que se lee de corrido, el microdato de
interfaz y la anotación humana son tres trabajos distintos. Cuando dos de ellos
comparten familia, el sistema se afloja por el lado del texto pequeño.

**La medida manda sobre la familia.** Ningún renglón pasa de 66 caracteres. Es el
defecto más frecuente y el más invisible: un aviso a 16 px heredando el ancho completo
de la columna llega a 137 caracteres por línea y nadie lo nota hasta que alguien lee
tres horas seguidas.

**La pantalla no compite con la sala.** La interacción verdadera de estas sesiones es
física. Un control en pantalla se justifica solo si captura una decisión del
participante para reutilizarla después, o si hace visible una relación que una imagen
fija no puede. Todo lo demás distrae. En particular, **nunca** poner en la guía del
estudiante un control que revele algo que el docente debe revelar en el aula.

## Errores ya cometidos, para no repetirlos

- Un botón «mostrar la respuesta» en la guía del estudiante gastó el remate de una
  dinámica antes de que ocurriera. Se retiró.
- Un pie de figura que decía qué concluir en lugar de dónde mirar le robó el hallazgo
  al participante.
- Una cita apócrifa plantada a propósito en un caso quedó sin declarar en el material
  del estudiante. Si se planta un error, el material **debe** desmentirlo de forma
  inequívoca, después de que el participante lo busque.
- Un dibujo representó, como si ya hubiera ocurrido, el resultado de una dinámica que
  todavía no ocurrió. Un diagrama ilustra el procedimiento; nunca adelanta el hallazgo
  ni inventa una distribución.
- Un `<line>` recto dentro de un SVG con filtro de trazo desapareció sin aviso: su caja
  delimitadora mide cero en un eje y la región del filtro se anula. Los tramos rectos se
  dibujan con `rect`.
- El filtro SVG de trazo tembloroso, calibrado demasiado alto, rompió el relleno de
  unas barras con vetas blancas. Ver la calibración exacta en el sistema visual.
- La regla base de prosa, escrita con especificidad de clase, venció a los rótulos
  manuscritos y los pasó a serif. Se resuelve con `:where()`.
- Un recuadro conceptual transcribió, palabra por palabra, la figura que tenía encima. De
  cinco líneas una era nueva: esa se escribió dentro del dibujo y el recuadro se borró.
- Un encabezado que prometía un nombre («Cómo se llama lo que falta») nunca lo daba.
- Un paso se llamó «Segundo relevo» con una palabra que solo existía en la ficha del
  docente y que el estudiante no había leído nunca.
- La línea en lima del encabezado de bloque, que es del producto, acabó sosteniendo una
  regla de agrupamiento. El producto se nombra una vez, en el remate del bloque.
- Una regla de ancho mínimo de 72 px para una etiqueta que necesita 66 partió «Apertura»
  por la mitad en pantallas anchas. `overflow-wrap:anywhere` en un rótulo corto autoriza a
  cortar palabras: va solo en la glosa larga.

## Referencias

- `referencias/sistema-visual.md` — tokens, tipografía, componentes, trazo, impresión.
- `referencias/tipografias.md` — cómo instanciar, subsetear e incrustar las familias.
- `referencias/cuaderno.md` — campos, guardado local y exportación.
- `referencias/registro-operativo.md` — el registro de taller fijado por el docente en la
  sesión 5: título, paso, señal, ejemplo, aviso, traspaso y plantilla, con los cuatro puntos
  en que choca con la regla de tono. Leerlo antes de escribir una sesión con roles y reloj.
- `referencias/revisar.md` — cómo se audita un trozo ya escrito, y con qué postura.
- `referencias/verificar.md` — la lista de comprobación final.
- `.claude/rules/tono-redaccion.md` — la voz de anfitrión, obligatoria.
