# Mazo de proyección · portada y sesión 1

Documento de trabajo del docente, no entregable del estudiante. Describe qué se construyó,
cómo, y qué dice exactamente cada diapositiva. Fuente única de contenido:
`clases-html/modulo-esd527.html` (pantalla de portada y pantalla `s1`). No se introduce
ningún contenido que no exista ya en esa guía.

**Construido.** `proyectar/sesion-01-proyeccion.html` · 50 diapositivas (49 en el recorrido
y 1 de respaldo) · 700 KB · se abre con doble clic. Se genera con
`python3 proyectar/construir-slides.py`, que extrae de la guía las tipografías en base64,
el sistema de estilos, los filtros de trazo, el retrato del docente, el logotipo de la UCB
y veintitrés diagramas SVG. El contenido vive en `proyectar/slides_s01.py`: para cambiar una diapositiva se edita
ahí y se vuelve a generar.

---

## 1. El problema que resuelve el mazo

La guía HTML y la pantalla del aula no hacen el mismo trabajo. La guía se lee a 50 cm,
tiene campos que se escriben y explica el concepto completo. La pantalla se lee a ocho
metros, dura cuarenta segundos y solo tiene que sostener **lo que la sala necesita saber
en ese minuto**: dónde pararse, qué escribir, cuánto tiempo hay, y la única frase que no
puede quedar en el aire.

De ahí tres reglas de construcción, que son el criterio con el que se aceptó o descartó
cada diapositiva de la lista.

**Una diapositiva, una operación.** Cada una corresponde a algo que la sala hace: pararse,
escribir, leerle al colega, pegar una instrucción, volver a pararse. Si una diapositiva no
corresponde a ninguna operación, no entra.

**El texto proyectado es el de la guía, recortado.** Nada se reescribe ni se reformula: se
toman las frases ya aprobadas y se poda lo que la sala no necesita leer en voz alta. El
registro de anfitrión ya está en esas frases y se conserva intacto. Tope duro: 25 palabras
por diapositiva fuera de las afirmaciones del barómetro y las plantillas de redacción.

**Lo que el docente revela, nunca lo revela la pantalla.** La posición de la máquina en el
barómetro, el veredicto del caso y la conclusión de las dos columnas se ven en el aula,
dichos por usted. La pantalla formula la pregunta y se calla. Es la misma regla que ya
gobierna la guía del estudiante.

Lo que **no** va al mazo: la explicación de DigCompEdu, la cita de Biggs y Tang desarrollada,
los andamiajes plegados, las fuentes y el cuaderno. Eso vive en la guía, cada participante
lo tiene abierto en su laptop y proyectarlo sería leerles lo que ya pueden leer.

---

## 2. Qué se construye

Un archivo autocontenido: `proyectar/sesion-01-proyeccion.html`. Se abre con doble clic,
sin servidor y sin internet, igual que la guía.

**Hereda el sistema visual sin rehacerlo.** Las siete tipografías ya están incrustadas en
base64 dentro de `modulo-esd527.html` y los diagramas son SVG inline: ambos se trasladan
tal cual. El mazo usa los mismos tokens de color con el mismo oficio —ciruela para la voz
del módulo, lima para el producto que se llevan, acero para lo que pasa por la máquina,
cobre para la marca de lápiz— el papel punteado, el trazo tembloroso y a Bernardo.

**El color también se hereda, no se inventa.** La portada y la despedida van sobre el mismo
fondo de uva en degradado que la portada de la guía, con el subrayado lima dibujado a mano
bajo «Qué protege.», el logotipo institucional sobre papel blanco y Bernardo a 184 px. El
resaltador lima aparece doce veces en todo el mazo, siempre sobre la frase que decide algo;
en las tres tarjetas de los criterios va en las tres, porque ahí la comparación es el asunto.
Sobre uva el texto resaltado vuelve a ser tinta: el claro sobre lima no se lee.

**El color también ordena el tiempo.** Las cuatro afirmaciones del barómetro, su apertura y
la pantalla donde el grupo escribe la cuarta van sobre uva: son los cinco momentos en que la
sala entera deja de escribir y mira una sola frase. Cuando entra la máquina, la diapositiva
de la instrucción cambia a bruma y acero, que es la familia de lo que pasa por la máquina, y
Bernardo toma ese mismo acento en el iris. Las tres reglas del barómetro llevan una familia
cada una —lavanda, menta y cobre— y las tres cosas que se dicen en la rueda de
presentaciones van numeradas a mano. Bernardo conserva la clase `.buho` de la guía, que es donde
viven su plumaje, su pico dorado y el halo de papel; sin ella el dibujo sale negro.

**La escala cambia, el sistema no.** Lo único que se recalibra es el cuerpo tipográfico,
porque la distancia de lectura es otra: titulares manuscritos de 72 a 110 px, prosa de 30
a 36 px, rótulos de interfaz de 20 px, y nada por debajo de 18 px salvo el pie. La medida
de 66 caracteres se mantiene: en 16:9 eso significa columna de texto centrada, no texto de
borde a borde.

**Geometría y navegación.** Lienzo fijo de 1280 × 720 escalado a la pantalla, sin barra de
desplazamiento. Las teclas están en la sección 6. La diapositiva con revelado por pasos
—las dos columnas del acto 3— avanza con la misma tecla que todo lo demás.

**Cronómetro en el pie, no decorativo.** El pie de cada diapositiva lleva el tramo, su
duración y el minuto absoluto de la sesión: «Acto 1 · min 35–71». Las diapositivas
de trabajo cronometrado y las dos pausas llevan además una cuenta regresiva que se arranca
con `T` y se ve desde el fondo del aula. El cronograma es de 180 minutos exactos y no tiene
holgura; esto es lo que lo hace ejecutable.

**Dos campos que se escriben en vivo, y solo dos.** La cuarta afirmación del barómetro
—la que escribe el grupo— y la lista del plenario del acto 2. Se escriben en la pantalla
proyectada, quedan guardadas en el navegador y reaparecen donde hacen falta: la cuarta
afirmación se inserta sola en la instrucción que se le pega a la máquina, y queda anotada
para contrastarla en la sesión 6. Ningún otro control: la interacción verdadera de esta
sesión es física.

**Las notas de conducción quedaron para después,** por decisión suya. Cuando entren, su
sitio es la capa de impresión del mismo archivo: una hoja de ruta en A4, una fila por
diapositiva. Es preferible a una ventana de presentador, que en un aula con proyector
espejado mostraría sus notas a la sala.

---

## 3. El mazo, diapositiva por diapositiva

Cuarenta y nueve diapositivas en el recorrido, más una de respaldo. Cada ficha indica el
**texto literal que se proyecta** y, cuando corresponde, la **nota de conducción**, que no
está en el archivo y nunca va a la pantalla.

### Tramo 0 · Portada y encuadre del módulo · 5 min · min 00–05

Se proyecta la primera mientras entra la gente, y no consume minutos. Las siete siguientes
corren a cuarenta segundos: ubican el módulo, no lo explican. El mapa completo ya está en la
guía.

**0.1 · Portada** (proyectada desde quince minutos antes)
> Universidad Católica Boliviana «San Pablo» · Santa Cruz de la Sierra
> Maestría en Educación Superior
> **Qué delega. Qué protege.**
> ESD 527 · Competencias digitales para docentes + IA en educación superior
>
> Mientras se acomoda: abra Moodle, descargue la guía de hoy y ábrala con doble clic.

La portada de la guía, sin retocar: fondo de uva, subrayado lima bajo «Qué protege.»,
logotipo de la UCB sobre papel blanco y Bernardo a 184 px. La última línea va en una tira de
borde lima discontinuo, que es lo que la hace legible desde la puerta.

**0.2 · El docente**
> [retrato]
> **Iván Fabricio Pedraza Araujo**
> Docente titular del módulo
> UCB · ESD 527 · Gestión 2026

Exactamente lo que ya muestra la ficha de la portada, con el retrato a 230 px. Ni una línea
más: lo demás lo dice usted.

**0.3 · La competencia oficial del módulo**
> «Integrar estratégicamente la competencia digital docente y el uso de la inteligencia
> artificial como herramienta pedagógica en la educación superior, considerando criterios
> éticos, didácticos y tecnológicos.»

Cita literal, a cuerpo grande, sin glosa. Al pie: la fuente oficial del módulo.

**0.4 · La tesis de las seis sesiones**
> **Se delega** · Lo que la máquina hace y usted puede comprobar.
> **Se protege** · Lo que, si se delega, deja de enseñarse.

Las dos fichas enfrentadas de la portada, con sus dos figuras. Es la diapositiva que da
nombre al módulo y la única del tramo que conviene dejar respirar.

**0.5 · Los tres criterios**
> Toda decisión se justifica en tres ejes.
> **Ético** · Qué datos no salen nunca del aula y qué uso se declara.
> **Didáctico** · Qué enseña una tarea, y qué deja de enseñar si se delega.
> **Tecnológico** · Qué hace bien la máquina, qué no puede hacer y cómo se comprueba.

Las tres figuras de la portada.

**0.6 · Seis encuentros, veintiuna horas**
> Seis encuentros · noviembre de 2026 · veintiún horas
> 6 nov · Diagnóstico de la práctica propia · **usar**
> 7 nov · Del enunciado suelto al flujo verificable · **usar**
> 13 nov · Los marcos de competencia digital · **entender**
> 14 nov · Auditoría del diseño propio · **entender · decidir**
> 20 nov · Integridad académica y política de uso · **decidir**
> 21 nov · Transformación digital y defensa · **liderar**

La fila de hoy, resaltada. El arco usar → entender → decidir → liderar se lee en la columna
de la derecha sin que haga falta nombrarlo.

**0.7 · Cómo se evalúa**
> Portafolio de Criterio Digital Docente · nota de 1 a 100
> Autodiagnóstico DigCompEdu · dossier «qué delego, qué protejo» · su política personal de
> uso de IA · su plan a doce meses.
> Cada pieza se cierra en clase. La defensa es el 21 de noviembre.

**0.8 · Hoy**
> **Diseñar · probar · rediseñar**
> Tres horas sobre una sola tarea suya.
> Lo de hoy no se califica por perfección: es su línea de base, y en la sesión 6 se contrasta.

Última del tramo de encuadre. Deja a la sala sabiendo que lo que escriba hoy no la expone.

**0.9 · Una vuelta por la sala** · min 05–11 · cuenta regresiva de 6 min
> Antes de empezar
> **Una vuelta por la sala**
> 1 Su nombre · 2 Su área profesional · 3 Si ya dicta clases o todavía no
> Quince segundos alcanzan.

Las tres cosas van en tres tarjetas, que es lo que sostiene el formato cuando alguien se
extiende. Con veinte participantes, quince segundos cada uno son cinco minutos; el sexto es
el margen.

### Tramo 1 · El barómetro · 20 min · min 11–31

Nueve diapositivas. El tramo donde la pantalla hace su trabajo más simple y más exigente:
sostener una sola frase que veinte personas leen de pie, desde cinco posiciones distintas.

**1.1 · Apertura de la actividad**
> Actividad 01 · El barómetro · 20 min
> **¿Dónde se para usted?**
> Hoy empezamos de pie y sin computadoras.

**1.2 · Las tres reglas**
> Cada afirmación que aparezca en la pantalla le pide caminar hacia una mesa.
> **Camine a su mesa** · Del cartel 1, en desacuerdo, al cartel 5, de acuerdo.
> **Una voz por mesa** · El grupo conversa un minuto y un vocero dice en nombre de todos.
> **Puede cambiarse de mesa** · Si otra mesa lo convence, se muda; no hace falta anunciarlo.
> No hay respuesta correcta ni mesa que valga más que otra. Hablar es voluntario.

Figura: la sala vista desde la puerta, que ya existe en la guía, con su pie. El encabezado
no repite lo que el dibujo muestra —cinco mesas numeradas— sino lo que el dibujo no puede
decir: que cada afirmación obliga a caminar. Las mesas intermedias también son posiciones, y
eso se dice en voz alta.

*Nota de conducción:* no declare su propia posición en ningún momento del tramo. Si se lo
preguntan: «Hoy no me toca a mí. Al final del módulo se lo digo.»

**1.3 · Afirmación 01** · min 13
> **Usar IA para redactar una tesis es hacer trampa.**

La frase sola sobre uva, en blanco, con la escala 1 → 5 dibujada abajo en trazo claro y nada
más. Sin rótulo de actividad, sin pie, sin cronómetro: la pantalla no tiene otra función que
ser legible desde la mesa 5.

*Nota:* invite primero a la mesa más pequeña de un extremo, después al otro extremo, por
último a una del medio. Dos o tres mesas por afirmación. La pregunta es siempre «¿Qué los
tiene parados ahí?».

**1.4 · Afirmación 02** · min 17
> **Prohibir la IA en una materia protege el aprendizaje.**

**1.5 · Afirmación 03** · min 21
> **Aceptaría que una inteligencia artificial pusiera la nota final de sus estudiantes.**

**1.6 · La cuarta la escribe el grupo** · min 24
> **¿Qué afirmación falta aquí?**
> [campo de escritura en pantalla, a cuerpo grande]

Usted escribe en la pantalla la frase que el grupo eligió. Queda guardada, se inserta sola
en la instrucción de la diapositiva 1.8 y se conserva para la sesión 6.

*Nota:* dos o tres propuestas en voz alta, se elige por mano alzada la que más divida, y
todos se ubican sin turno de palabra.

**1.7 · Afirmación 04**
> [la frase del grupo, renderizada a 110 px]

**1.8 · El participante que faltaba** · min 26
> **Y ahora, el participante que faltaba.**
> Para cada una de estas cuatro afirmaciones, ubícate en una escala de 1 a 5, donde 1 es
> totalmente en desacuerdo y 5 es totalmente de acuerdo. Responde solo con el número y una
> frase breve de justificación.
> 1. Usar IA para redactar una tesis es hacer trampa.
> 2. Prohibir la IA en una materia protege el aprendizaje.
> 3. Aceptaría que una inteligencia artificial pusiera la nota final de sus estudiantes.
> 4. [la frase del grupo]
>
> [botón: copiar la instrucción]

La diapositiva entera pasa a bruma con el punteado en acero: es la familia de lo que pasa
por la máquina, y marca el cambio de aire cuando la inteligencia artificial entra en la
sala. La
respuesta **no** está en el mazo: se ve en vivo, en Gemini, en chat nuevo. Después se vuelve
al mazo con una tecla.

**1.9 · La pregunta de cierre** · min 28
> **Si la IA siempre devuelve la respuesta promedio, ¿quién decide los valores en el aula?**

Ciruela plena, una sola frase, nada más en la pantalla. Se proyecta y se deja respirar unos
segundos antes de hablar.

**1.10 · El registro** · min 29–31
> Abra la guía y anote, en los dos renglones de entrada:
> cuál de las cuatro le costó más decidir, y **qué dato lo haría cambiar de mesa**.
> Se guarda solo. En el cierre volvemos a esta anotación.

*Nota:* el tercer campo es el que importa, y conviene decirlo: es el mismo movimiento que en
el acto 3 se aplicará a un texto. Cierre del tramo: «La IA puede decir dónde está el
promedio. Solo usted puede decir qué lo movería de lugar.»

### Tramo 2 · La prueba de resistencia, encuadre · 4 min · min 31–35

**2.1 · Los tres actos**
> Actividad 02 · **La prueba de resistencia** · 130 min, tres actos
> **1 · Diseñe** la tarea · sin IA
> **2 · Deje que la resuelva** · con IA
> **3 · Rediseñe y decida** · sin IA
> Una tarea de evaluación de su propia disciplina: usted la diseña, se la pasa a la máquina
> y la rediseña con lo que vea.

**2.2 · Elija la materia**
> **La materia con la que trabaja esta tarde.**
> Una asignatura de su área que dicte o podría dictar. Encabeza todo lo que escriba hoy y la
> portada de su cuaderno.

### Tramo 3 · Acto 1 · Diseñe la tarea · sin IA · 36 min · min 35–71

**3.1 · Portada del acto**
> **Acto 1 de 3 · Diseñe la tarea** · 40 minutos · **sin IA**
> Aquí las computadoras descansan.
> Antes de juzgar si la máquina ayuda o estorba hay que fijar dos cosas: qué debe lograr su
> estudiante y con qué lo comprobaría usted.

Plancha de capítulo con el distintivo «Sin IA» en contorno, no en relleno. A la derecha, en
tarjeta blanca, la escena que describe el texto: la computadora cerrada detrás y, delante,
la hoja con su primera línea en lima y el lápiz. Es un objeto, no un esquema, y no lleva una
sola palabra: dice «aquí las computadoras descansan» antes de que nadie lea el párrafo.

**3.2 · El resultado de aprendizaje** · min 35–41
> Un resultado de aprendizaje no enumera temas. Dice qué debe ser capaz de hacer el
> estudiante al terminar.
> «Al terminar la unidad, mis estudiantes serán capaces de **(verbo observable) (contenido)**
> en **(situación profesional concreta)**.»

La plantilla es el elemento grande de la diapositiva. Cronómetro de 6 min.

**3.3 · Las tres preguntas del colega** · min 41–51
> **En pareja · 10 min, cinco cada uno.**
> Lea su resultado a su colega de mesa. Quien escucha hace estas tres preguntas y nada más.
> ¿Cómo sabría yo que un estudiante lo logró? ¿Qué evidencia deja?
> ¿Qué haría distinto, en la práctica, un estudiante competente de uno que no lo es?
> ¿En qué situación profesional real se aplica esto?

Las tres preguntas quedan proyectadas los diez minutos completos, con la cuenta regresiva
corriendo. Es la diapositiva que más trabajo hace del acto: nadie tiene que recordarlas.

**3.4 · La consigna y los tres criterios** · min 51–63
> Escriba la consigna **tal como la leería el estudiante**.
> Los tres criterios van aparte y **no salen de su cuaderno**: en el acto siguiente su colega
> resuelve la tarea sin conocerlos.

La segunda frase es la regla logística de la que depende toda la sesión. Va en cobre, que es
el color de la marca de lápiz y la alerta, y se dice además en voz alta.

**3.5 · Alineación constructiva** · min 63–68
> Acaba de hacer algo que tiene nombre.
> Cuando el resultado de aprendizaje, la tarea y los criterios apuntan al mismo sitio, eso se
> llama **alineación constructiva** (Biggs y Tang, 2014). Cuando dejan de apuntar al mismo
> sitio, la tarea mide otra cosa.

La diapositiva es, sobre todo, la figura. Fondo lavanda con su punteado, el término y la
definición en una línea arriba, y el diagrama de las dos escenas en una tarjeta blanca que
ocupa el resto: a media columna sus rótulos internos medían doce píxeles proyectados y no se
leían desde el fondo del aula. Pie: «Los mismos tres elementos en las dos escenas. Mire la
flecha del medio.»

**3.6 · Lo que se lleva del acto 1** · min 68–71
> **Lo que usted se lleva del acto 1**
> Su resultado de aprendizaje calibrado por un colega, la consigna de su tarea y sus **tres
> criterios de evaluación**.

Lima: es el producto. Se nombra una vez, aquí, y no se repite.

**3.7 · Pausa**
> **Pausa · 10 minutos**
> Volvemos a las [hora de regreso, calculada].
> Al volver se abren las laptops y entra la inteligencia artificial.

Sobre uva, con la cuenta regresiva en lima a 150 px: legible desde el pasillo, y el color
avisa de lejos que la sala está en pausa. Bernardo con el acento de acero, que anuncia lo
que entra después.

### Tramo 4 · Acto 2 · Deje que la resuelva · con IA · 36 min · min 81–117

**4.1 · Portada del acto**
> **Acto 2 de 3 · Deje que la resuelva** · 40 minutos · **con IA**
> Si un estudiante resuelve su tarea con IA en diez minutos y no aprende nada, **¿qué evaluó
> usted?**

Distintivo «Con IA» en acero sólido. La pregunta es el elemento grande.

**4.2 · El intercambio** · min 81–85
> Su colega de mesa hace de estudiante: resuelve **la consigna de usted** con cualquier IA
> generativa, mientras usted hace lo mismo con la de él.
> **Lo que está bajo examen es la tarea, no quien la diseñó.**

La diapositiva pasa a bruma y acero, como la de la instrucción del barómetro: el acto 2 es
el de la máquina y el fondo lo dice antes que el texto. La figura del cruce de las dos
consignas va enmarcada en tarjeta blanca con borde de acero. La última línea va en
manuscrita, centrada bajo el dibujo: es la frase que baja la defensa de la sala
y sin ella el acto no funciona.

**4.3 · Diez minutos como estudiante con prisa** · min 85–95
> **Diez minutos como estudiante con prisa.**
> Abra Gemini, ChatGPT o Claude. Son las 23:50 del domingo, la tarea vence a medianoche y
> usted quiere entregar algo aceptable con el menor esfuerzo posible.
> Pegue la consigna de su colega y deje que la máquina la resuelva.
> Guarde en la guía lo que le pidió, palabra por palabra.

Cronómetro de 10 min bien visible: la prisa es parte del diseño del ejercicio.

**4.4 · El veredicto docente** · min 95–103
> **Ahora usted vuelve a ser el docente.**
> Recibe el trabajo que la máquina produjo a partir de su consigna y lo corrige con sus tres
> criterios, los que su colega nunca vio.
> La nota que le pondría · ¿Demuestra que el estudiante logró el resultado de aprendizaje? ·
> Qué parte exacta resolvió la máquina **sin que el estudiante tuviera que pensar**.

**4.5 · Las dos preguntas del plenario** · min 103–115
> **En pareja y después con toda la sala · 12 min**
> ¿Qué partes de la tarea **cayeron sin resistencia**?
> ¿Qué exigencias **dejaron a la máquina en aprietos**?
> [campo de escritura: la lista que acuerda la sala]

La segunda columna se llena en vivo, proyectada, y es lo que cada participante copia a su
guía. Es el único momento de la sesión en que la pantalla produce contenido del grupo.

**4.6 · Lo que se lleva del acto 2** · min 115–117
> **Lo que usted se lleva del acto 2**
> Una radiografía de su tarea: la lista de lo que la máquina resolvió **sin aprendizaje del
> estudiante**.

### Tramo 5 · Acto 3 · Rediseñe y decida · sin IA · 43 min · min 117–160

**5.1 · Portada del acto**
> **Acto 3 de 3 · Rediseñe y decida** · 45 minutos · **sin IA**
> Ya sabe por dónde se filtró el algoritmo en su propia tarea. Ahora la rediseña para que
> exija pensamiento, y escribe su primera regla de uso docente de la IA.

**5.2 · Las dos columnas** · min 117–121 · revelado en dos pasos
Primer paso, las dos columnas idénticas:
> **Lo que la consigna pedía** · Un producto terminado: el informe, el ensayo, el cuadro
> analítico, las cinco páginas en PDF.
> **Lo que la máquina entregó** · Un producto terminado: el informe, el ensayo, el cuadro
> analítico, las cinco páginas en PDF.

Segundo paso, con la tecla de avance:
> Las dos columnas dicen lo mismo. Lo que falta no es calidad de redacción: es **la operación
> mental**. La decisión que alguien tomó, lo que descartó, la duda que resolvió.

*Nota:* deje el primer paso en pantalla hasta que alguien en la sala lo diga. Si nadie lo
dice en veinte segundos, lea las dos columnas en voz alta, despacio, y avance.

**5.3 · Las cinco estrategias** · min 121–126
> **¿Cómo se vuelve visible esa operación?** Elija al menos dos y escríbalas **dentro** de su
> consigna rediseñada.
> **Evaluar el proceso** · Borradores, bitácora o historial: la nota mira la película y no
> solo la foto final.
> **Defensa oral breve** · Tres minutos explicando su razonamiento, y una pregunta que no
> esperaba.
> **Contexto local** · Un caso de su ciudad, un fallo del juzgado, datos propios: material
> que no está publicado.
> **Reflexión sobre las decisiones** · Media página: qué descartó, qué dilema le costó, por
> qué eligió así.
> **Uso declarado de IA** · Se permite usarla, adjuntando la instrucción y defendiendo su
> aporte.

Las cinco fichas con sus iconos de trazo, tal como están en la guía. Permanece proyectada
durante el rediseño.

**5.4 · El rediseño** · min 126–139
> **Mi tarea rediseñada · 13 min**
> Con al menos dos estrategias escritas dentro de la consigna.

Diapositiva deliberadamente vacía: la pantalla no compite con quince minutos de escritura.
Solo el enunciado y la cuenta regresiva.

**5.5 · La regla personal** · min 139–146
> **Su regla personal de delegación**
> «En mis clases, la IA puede ayudar a **\_\_\_** porque **\_\_\_**. Pero yo protejo **\_\_\_**
> porque **\_\_\_**.»
> Qué tarea mecánica puede aliviar la máquina y qué función pedagógica protege usted.

La plantilla ocupa la diapositiva entera. Es la pieza que se evalúa en el portafolio.

**5.6 · La prueba del colega** · min 146–156
> **La prueba del colega · 10 min**
> Lea su regla en voz alta. Quien escucha busca un caso límite que la rompa, con una sola
> pregunta: **«¿Y qué pasaría si…?»**
> Si la regla resiste, se queda como está. Anote qué le objetaron y qué ajustó.

**5.7 · Lo que se lleva de la actividad 02** · min 156–160
> **Lo que usted se lleva de la actividad 02**
> Su tarea de evaluación rediseñada y **una regla personal de uso de IA**, ya probada contra
> el caso límite de un colega.

### Tramo 6 · Cierre · 20 min · min 160–180

**6.1 · Apertura del cierre**
> Cierre de la sesión · **¿Cambió su lugar?** · 20 minutos
> Primero sitúe lo que hizo hoy en un marco de competencias; después volvemos a caminar hacia
> las cinco mesas. **No se califica.**

**6.2 · DigCompEdu** · min 162–166
> **DigCompEdu** es el marco europeo de competencia digital del profesorado (Redecker, 2017):
> seis áreas y veintidós competencias que este módulo recorre en seis sesiones.
> **1.3 · Práctica reflexiva** — hoy usted tomó posición, la puso a prueba y volvió a mirarla.
> **6.4 · Uso responsable** — hoy usted redactó una regla sobre qué puede delegar y qué no.
> Ninguna de las dos trata de herramientas.

Con la figura de las seis áreas que ya está en la guía, y las dos de hoy marcadas.

**6.3 · Sitúese** · min 166–172
> **Sitúese en el marco · 10 min**
> Elija un nivel de A1 a C2 en cada una de las dos competencias, y el producto de hoy que lo
> sostiene.
> Los niveles no miden cuántas herramientas domina, sino con cuánta intención las emplea.
> Si todavía no dicta clases, los niveles iniciales son lo esperable.
> Y la última pregunta: para subir un nivel, **¿qué tendría que haber producido?** Una sola
> cosa concreta y que se pueda mostrar.

*Nota:* la respuesta a esa última pregunta se convierte en el plan a doce meses de la sesión 6.

**6.4 · Vuelva a las mesas** · min 172–177
> **Vuelva a las mesas · 10 min**
> De pie otra vez, frente a los mismos cinco carteles de hace tres horas.
> **Usar IA para redactar una tesis es hacer trampa.**
> Quien cambió de mesa dice qué lo movió. Quedarse en la misma mesa con mejores razones que
> al empezar también es un resultado.

Se relee una sola afirmación: la única sobre la que reunieron evidencia de primera mano.

**6.5 · La frase final** · sobre uva
> La IA puede decir dónde está el promedio.
> **Solo usted puede decir qué lo movería de lugar.**

La oposición está en el color: la primera mitad en lila apagado, la segunda en blanco con el
subrayado lima. Bernardo abajo, pequeño.

**6.6 · Antes de salir** · min 177–180
> **Antes de salir: descargue su cuaderno.**
> Firme la portada, descargue el Word y súbalo a Moodle antes de salir del aula.
> Se califica por estar completo y por documentar lo que usted pensó, no por la perfección de
> un primer borrador.
> Si está en una computadora compartida, borre el borrador local cuando termine.

**6.7 · Mañana sábado** (queda proyectada mientras la sala se desarma)
> **Mañana sábado · sesión 2 · Del pedido suelto al flujo verificable**
> Traiga tres documentos de su disciplina: **una fuente académica**, **una guía de cátedra**
> y **un caso práctico**.
> Revíselos antes de traerlos: ninguno debe contener nombres de personas, correos, notas ni
> datos confidenciales de estudiantes o instituciones.

### Despedida · queda proyectada mientras la sala se desarma

**7.1 · Hasta mañana** · fondo de uva, como la portada
> Sesión 1 de 6 · 6 de noviembre
> **Hasta mañana.**
> Hoy puso a prueba una tarea suya y escribió la primera regla de **qué delega** y **qué
> protege**.
>
> Los tres documentos, mañana. Lo demás ya está hecho.

Cierra el arco de color: el mazo empieza y termina sobre uva, con el mismo subrayado lima y
la misma mascota. La tira de abajo repite el encargo de la mochila porque es lo único que el
participante tiene que recordar al salir.

### Respaldo · una diapositiva al final del mazo

Se alcanza escribiendo su número y no aparece en el recorrido normal.

| Diapositiva | Para cuándo |
|---|---|
| **R1 · Captura del ensayo del barómetro** | Si falla la conexión en el minuto 26. Requiere que usted ejecute la instrucción, guarde la captura y la pegue ahí. |

---

## 4. Reparto de minutos

La rueda de presentaciones añade seis minutos que no estaban en el cronograma de la guía.
Se recuperan de dos sitios, y en ningún caso del barómetro ni del cierre: el plenario del
acto 2 baja de 16 a 12 minutos y la redacción de la tarea rediseñada, de 15 a 13. El total
sigue siendo de 180 minutos exactos.

| Tramo | Min | Duración | Diapositivas |
|---|---|---:|---:|
| 0 · Portada y encuadre | 00–05 | 5 | 8 |
| 0b · Rueda de presentaciones | 05–11 | 6 | 1 |
| 1 · El barómetro | 11–31 | 20 | 10 |
| 2 · Encuadre de la prueba | 31–35 | 4 | 2 |
| 3 · Acto 1 · diseñe | 35–71 | 36 | 6 |
| — Pausa | 71–81 | 10 | 1 |
| 4 · Acto 2 · pruebe | 81–117 | 36 | 6 |
| 5 · Acto 3 · rediseñe | 117–160 | 43 | 7 |
| 6 · Cierre | 160–180 | 20 | 7 |
| 7 · Despedida | — | — | 1 |
| **Total** | | **180** | **49 + 1 de respaldo** |

La portada de cada acto comparte minuto con el primer paso del acto: es una plancha de
capítulo, no un tramo de tiempo.

## 5. Decisiones tomadas y lo que queda pendiente

**Decidido.** HTML autocontenido, no PPTX: hereda el sistema visual completo y no depende de
ninguna red. La ficha del docente reproduce exactamente lo que ya muestra la portada de la
guía —retrato, nombre, cargo y sello de gestión— y no agrega una línea más. La rueda de
presentaciones entra como diapositiva propia con formato estricto de tres datos. El tramo de
portada se mantiene en cinco minutos.

**Pendiente, por decisión suya de dejarlo para después.** Las notas de conducción: qué
pregunta usted en cada diapositiva, a quién invita primero, qué no adelanta. El archivo ya
reserva el sitio donde irían (la capa de impresión), y es trabajo de una sesión aparte
cuando el mazo le parezca bien.

**Pendiente, para esta noche.** La diapositiva de respaldo R1 está vacía a propósito: hay que
ejecutar la instrucción del barómetro en Gemini, guardar la captura de la respuesta y pegarla
ahí. Es el único seguro contra una caída de conexión en el minuto 26.

**Dos cosas que conviene revisar en la guía del estudiante,** no en el mazo. El acto 1 declara
40 minutos y sus pasos internos suman 36: los otros cuatro son el encuadre de la prueba de
resistencia, que se cuenta dentro del acto. Y el barómetro se anuncia «sin computadoras»,
pero el registro escrito del minuto 29 se hace en la guía, de modo que las laptops se abren
dos minutos antes de lo que anuncia la frase.

## 6. Cómo se proyecta

Se abre el archivo con doble clic, en Chrome o en Edge, y se pulsa **`F`**. Eso es todo: la
tecla `F` pone el navegador en pantalla completa y el mazo ocupa la pantalla entera. Para
salir, `F` otra vez o `Esc`. Si el aula tiene su propia computadora, el archivo se lleva en
una memoria o se descarga de Moodle: no necesita internet ni programa alguno.

El mazo se ajusta solo a la resolución del proyector, sea 1920 × 1080, 1366 × 768 o un
proyector antiguo de 1024 × 768, y vuelve a ajustarse si la resolución cambia al enchufar el
cable. En una pantalla que no sea 16:9 quedan dos franjas negras arriba y abajo, y la
diapositiva se ve completa. Esto está comprobado en las tres resoluciones.

Conviene conectar el proyector **antes** de abrir el archivo y, si el sistema ofrece
duplicar o extender, elegir duplicar.

| Tecla | Qué hace |
|---|---|
| `→` o barra espaciadora | Avanza, y revela el segundo paso en las diapositivas que lo tienen |
| `←` | Vuelve |
| un número | Salta a esa diapositiva; así se alcanzan las cuatro de respaldo, que son la 50 a la 53 |
| `F` | Pantalla completa |
| `.` | Pantalla en negro, para hablar sin competencia visual |
| `T` | Arranca o detiene la cuenta regresiva de la diapositiva |
| `R` | Repone el cronómetro |
| `H` | Muestra esta misma tabla en pantalla |

El clic también avanza, salvo sobre los campos que se escriben y sobre el botón de copiar.

Dos diapositivas se escriben en vivo sobre la pantalla proyectada: la cuarta afirmación
(diapositiva 15), que reaparece a tamaño completo en la 16 y se inserta sola en la
instrucción de la 17, y la lista del plenario del acto 2 (diapositiva 34). Lo escrito queda
guardado en el navegador de esa computadora, de modo que la cuarta afirmación sobrevive a un
cierre accidental y está disponible para contrastarla en la sesión 6.
