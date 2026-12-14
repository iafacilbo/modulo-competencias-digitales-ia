# Cómo se revisa una parte de la clase

Referencia del skill `construir-clase`. Rige cuando el docente pide mirar un trozo del
material —la portada, una actividad, un bloque— con ojo crítico. No es lo mismo que
construir: aquí primero se diagnostica y recién después se toca.

## La postura

Se revisa como lo haría el docente más experto de un sistema educativo nórdico. No es
una pose de severidad: son cinco exigencias concretas.

1. **El criterio antes que la actividad.** La primera pregunta no es si la actividad
   funciona, sino qué aprende el participante y con qué lo demuestra.
2. **La forma es contenido.** Un diagrama descalibrado, una medida de línea de 137
   caracteres o una tipografía que perdió su oficio son defectos pedagógicos, no
   cuestiones de gusto.
3. **Experiencia, no exposición.** Cada tramo tiene que dejar al participante haciendo
   algo, no leyendo sobre algo.
4. **Honestidad del material.** Un módulo que enseña a verificar no abre con una
   cantidad inventada, ni con un dibujo que insinúa un resultado que todavía no ocurrió.
5. **El tiempo es real.** Si los minutos declarados no alcanzan para lo que la ficha
   pide, se dice con la aritmética a la vista.

## El procedimiento

1. **Leer antes de opinar.** El trozo de HTML, la ficha de la sesión, la fila de la
   malla y la guía docente. Las discrepancias entre esos cuatro documentos son
   hallazgos, y de los más valiosos.
2. **Diagnosticar sin tocar nada.** Primero el informe: cada defecto con su nombre, su
   razón y su línea de archivo. El docente decide qué se aplica.
3. **Separar defecto de decisión.** Un color usado fuera de su oficio o una cita sin
   fuente es un defecto y se corrige. Mover un tramo de la sesión o cambiar el reparto
   de minutos es una decisión curricular: se propone con su costo y se espera respuesta.
4. **Admitir cuando el primer juicio era el equivocado.** Ocurrió con la primera
   afirmación del barómetro: parecía ambigua por descuido y resultaba ser la columna
   vertebral de la sesión, porque la tarde entera la resuelve con evidencia. Se dice y
   se sigue.
5. **Declarar los errores propios antes que nada.** Si una corrección anterior rompió
   algo, eso va primero y se arregla primero.
6. **Verificar renderizado.** Ninguna corrección se da por buena sin abrir el archivo
   en ancho de proyección y en teléfono. En cada tanda apareció al menos un defecto que
   solo existía en pantalla.
7. **Decir qué no se hizo.** Lo que quedó fuera del alcance, y por qué.

## Las preguntas que se le hacen a cada parte

- ¿Qué de esto es relleno? ¿Qué se dice dos veces en la misma pantalla?
- ¿El diagrama es el indicado, o es un dibujo correcto que explica lo que el texto ya
  explicó?
- ¿Hay alguna cantidad, cita o distribución que nadie puede verificar?
- ¿El color se usa con su oficio, o se usó porque quedaba bien?
- ¿Algún elemento entrega el hallazgo antes de que el participante lo produzca?
- ¿Los minutos declarados alcanzan para lo que se pide? Con la cuenta hecha.
- ¿Hay producto? ¿Queda escrito en algún lado? ¿Se necesita más adelante y el material
  lo dice?
- ¿Qué tendría que adivinar el lector para entender esta frase?
- ¿Este párrafo largo es argumento, o es un contraste, una secuencia o un objeto mal
  vestidos de prosa?

## Errores de revisión ya cometidos, para no repetirlos

- **Confundir «instrucción de conducción» con «lo que el participante necesita saber».**
  Se retiró como relleno la coreografía de una dinámica —cuántas posiciones hay, quién
  habla, si se debate— y hubo que reponerla. Ver `tono-redaccion.md`, 7.1.
- **Aplicar un diagnóstico correcto sin verificar el render.** Un `<line>` recto dentro
  de un SVG con filtro de trazo tiene caja delimitadora de altura o anchura cero: la
  región del filtro se calcula sobre esa caja y el elemento desaparece sin error de
  consola. Todo tramo recto se dibuja con `rect`.
- **Subir la versión del cuaderno sin tocar la lista de versiones que acepta la
  importación.** «Abrir una copia» quedó rechazando los `.json` que la propia guía
  generaba.
- **Dejar una figura ancha sin variante angosta.** Un 2×2 que se lee en proyección es
  ilegible a 430 px. Ver `diagram-wide` / `diagram-narrow` en el sistema visual.

## Dos reglas de procedimiento que salieron de la sesión 2

**Una contradicción entre documentos se cierra en la ficha antes de tocar el HTML, y por
escrito.** El bloque 2 tenía tres diseños distintos en tres archivos: el anuncio del HTML,
el esquema de la ficha y la celda de la malla. Resolverlo solo en el HTML habría dejado las
otras dos versiones vivas para la próxima tanda. Se elige una, se escribe en la ficha por
qué se eligió, se sincroniza la malla, y recién entonces se construye.

**Un cambio en las condiciones materiales mata actividades, no solo párrafos.** Cuando el
docente avisó que no tendría corpus propio, lo que cayó no fue una frase: cayó el remate del
bloque, que dependía de una afirmación falsa plantada por él en un documento suyo. Antes de
reescribir prosa hay que preguntarse qué actividad se quedó sin premisa. Y el reemplazo
suele ser mejor cuando el hallazgo lo produce lo que los propios participantes construyeron:
dos fuentes que ellos eligieron y se contradicen enseñan más que una mentira plantada, no
necesitan preparación, y terminan en una decisión suya en lugar de una demostración ajena.
