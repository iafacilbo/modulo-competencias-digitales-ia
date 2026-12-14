# Mazo de proyección · sesión 2

Documento de trabajo del docente, no entregable del estudiante. Describe qué se construyó,
cómo, y qué dice exactamente cada diapositiva. Fuente de contenido:
`clases-html/modulo-esd527.html` (pantalla `s2`), con la ficha
`contenido/sesion-02-flujo-verificable.md` como autoridad sobre el cronograma. No se
introduce ningún contenido que no exista ya en una de las dos.

**Construido.** `proyectar/sesion-02-proyeccion.html` · 64 diapositivas (60 en el recorrido
y 4 de respaldo) · 672 KB · se abre con doble clic. Se genera con
`python3 proyectar/construir-slides-s02.py`, que extrae de la guía las tipografías en
base64, el sistema de estilos, los filtros de trazo, el logotipo de la UCB, cinco diagramas
grandes, cuarenta y ocho iconos de trazo, los nueve Bernardos de la sesión y las siete
instrucciones literales. El contenido vive en `proyectar/slides_s02.py`: para cambiar una
diapositiva se edita ahí y se vuelve a generar.

**Lo que cambió en la máquina.** La maquinaria que antes vivía dentro del constructor de la
sesión 1 pasó a `proyectar/mazo.py`, que es ahora la máquina común de las seis sesiones:
extracción de activos, hoja de estilo del mazo, teclas y armado del archivo. Los dos
constructores declaran únicamente qué activos usa su sesión. El mazo de la sesión 1 se
regeneró sobre esa máquina y sus cuarenta y nueve diapositivas salieron idénticas, byte por
byte; lo escrito en vivo el 6 de noviembre sigue en su sitio, porque el cajón de
almacenamiento sigue llamándose `s1p`. Se agregó además `proyectar/verificar.py`, que
comprueba el mazo antes de llevarlo al aula.

---

## 1. Lo que hereda de la sesión 1, sin rediscutirlo

Las tres reglas de construcción del mazo anterior siguen siendo el criterio con el que se
aceptó o descartó cada diapositiva de esta lista.

**Una diapositiva, una operación.** Cada una corresponde a algo que la sala hace: elegir la
unidad, escribir una orden, pasársela al colega en silencio, pegar una instrucción, escribir
la lista antes de abrir la pantalla. Si una diapositiva no corresponde a ninguna operación,
no entra.

**El texto proyectado es el de la guía, recortado.** Con una salvedad que la sesión 1 no
tuvo, y que se explica en la sección 2.

**Lo que el docente revela, nunca lo revela la pantalla.** En esta sesión la regla cae sobre
el cierre: el mazo formula la pregunta de la jornada y se calla. La contesta la sesión 3.

Lo que **no** va al mazo: los andamiajes plegados de la guía, las fuentes, los campos del
cuaderno y las glosas de ayuda de cada formulario. Eso vive en la guía, cada participante la
tiene abierta en su laptop y proyectarlo sería leerles lo que ya pueden leer.

También se heredan el papel punteado, el trazo tembloroso, los oficios del color —ciruela
para la voz del módulo, lima para el producto que se llevan, acero para lo que pasa por la
máquina, cobre para la marca de lápiz y la alerta— y la escala de proyección: titulares
manuscritos de 70 a 110 px, prosa de 28 a 36 px, rótulos de interfaz de 20 px.

---

## 2. Las cuatro decisiones propias de esta sesión

### 2.1 El registro se traduce, y no se consulta

La pantalla `s2` de la guía está escrita en parte por el docente, con signos de admiración
y adjetivación de folleto: «un fenómeno fascinante», «¡y reciben respuestas totalmente
distintas!», «una seguridad deslumbrante», «la magia de la precisión», «retroalimentación
despiadada», «el mito de la máquina sabelotodo». La regla 7.5 de `tono-redaccion.md` es
explícita sobre qué hacer con eso: se toma la idea entera, se conserva su energía y se
entrega en el registro del módulo. El contenido no se toca; la persona gramatical y la
adjetivación, siempre.

Así, «Hoy vamos a comprobar un fenómeno fascinante: dos personas le entregan exactamente la
misma orden a la inteligencia artificial, ¡y reciben respuestas totalmente distintas!» se
proyecta como **«Dos personas entregan la misma orden y reciben respuestas distintas. En
este bloque se escriben los seis componentes que corrigen eso.»** Misma idea, veintidós
palabras, sin un solo signo de admiración.

Las siete instrucciones son la excepción absoluta: no se tocan ni en una coma. El
constructor las extrae del `<pre class="prompt">` de la guía y las monta tal cual, de modo
que lo proyectado y lo que el participante tiene en pantalla no pueden separarse nunca.

### 2.2 Las siete instrucciones se proyectan enteras

Es la diferencia de carácter con el mazo anterior, que proyectaba una sola. Aquí las
instrucciones son el artefacto de la jornada, y la operación de la sala en siete momentos
distintos es exactamente «pegue esta instrucción». La pantalla las muestra completas, con
su número —el mismo con que viven en la guía—, el rótulo de qué clase de instrucción es, y
una línea en cursiva que dice qué exige.

El cuerpo tipográfico se gradúa según el largo: 17,5 px para las de cuarenta a noventa
palabras, 15 px para las tres de ciento cincuenta a ciento ochenta y cinco. Proyectadas a
1920 eso son 26 y 22 px efectivos. Una instrucción de ciento ochenta palabras en la pared
**se reconoce, no se lee en voz alta**: la sala la tiene delante en su guía con su propio
botón de copiar, y lo que la pantalla sostiene es cuál de las siete es y qué le exige a la
máquina. El botón de copiar del mazo sirve a la máquina del docente, que es la que proyecta.

### 2.3 El cierre, y la palabra que esta sesión no dice

La ficha y la guía discrepaban sobre el cierre, y se resolvió por el de la guía: veinte
minutos, con la autoubicación DigCompEdu de las tres competencias de hoy y el quiebre de la
jornada. La razón es práctica: esos tres campos están en la guía que el participante tiene
abierta y alimentan su portafolio; un cierre de cinco minutos dejaría veinte minutos de la
guía sin pantalla.

**La palabra «agente» no se dice, y eso no era negociable.** `linea-tecnica.md` registra que
el docente trasladó la función agéntica a la sesión 3 el 3 de noviembre, y fija que «la
sesión 2 no nombra la palabra *agente*». El cierre de la guía, montado después, está
construido sobre «sistema agéntico», «arquitectura agéntica» y «gobernar agentes
autónomos». El mazo conserva entero el contenido de ese cierre —lo que costó la jornada, lo
que rinde, y el límite operativo— y retira la respuesta: donde la guía anuncia el sistema de
agentes, la pantalla pregunta **«¿lo puede ejecutar otro?»** y se calla. Es la misma pregunta
con que abrió la mañana, aplicada ahora al procedimiento completo, y es textualmente lo que
la ficha pide para este minuto. La sección 5 anota qué conviene corregir en la guía.

### 2.4 Tres campos que se escriben en vivo, y solo tres

Las tres consolidaciones de bloque, que en la guía son plenarias con el docente anotando en
el pizarrón: el componente decisivo del bloque 1, la frase «el suelo documental garantiza…
y no garantiza…» del bloque 2, y el mapa colectivo de conexiones del bloque 3. Se escriben
sobre la pantalla proyectada y quedan guardadas en el navegador de esa computadora, bajo el
cajón `s2p`, separado del de la sesión 1. Ningún otro control: el resto de la interacción
vive en la guía de cada participante.

---

## 3. El mazo, diapositiva por diapositiva

Sesenta diapositivas en el recorrido, más cuatro de respaldo. Cada ficha indica el **texto
literal que se proyecta** y, cuando corresponde, la **nota de conducción**, que no está en el
archivo y nunca va a la pantalla.

### Tramo 0 · Portada y apertura · 5 min · min 00–05

**1 · Portada** (proyectada desde quince minutos antes)
> Universidad Católica Boliviana «San Pablo» · Santa Cruz de la Sierra
> Maestría en Educación Superior
> **Funcionó una vez. Ahora hágalo verificable.**
> ESD 527 · sesión 2 de 6 · Del enunciado aislado al flujo verificable
>
> Mientras se acomoda: abra la guía de hoy y tenga a mano las tres fuentes de ayer.

El titular del héroe de la guía, sin retocar, sobre el mismo fondo de uva de la portada del
módulo, con el subrayado lima bajo «verificable.». La ficha del docente no se repite: la
sala lo conoce desde ayer.

**2 · Una unidad, todo el día**
> Apertura · la unidad del día
> **Una unidad, todo el día.**
> Hoy se trabaja sobre una sola unidad de su materia; basta con que sea una que de verdad
> vaya a enseñar.
> Tenga a mano las tres fuentes que seleccionó ayer.

**3 · El escenario de partida** (sobre uva, sin pie ni cronómetro)
> «El lunes hay clase: para ese día necesita el texto que leerán sus estudiantes y la
> consigna que resolverán después.»

El detonante del día, solo en la pantalla. Se proyecta y se deja respirar.

**4 · Defina su punto de partida** · 3 min
> **¿En qué materia, y con cuántos estudiantes?** Disciplina, semestre o nivel.
> **¿Qué unidad preparará hoy?** El nombre como figura en su programa.
> Se escribe en la guía y se guarda solo. No se vuelve a elegir nada el resto del día.

La última línea es la regla que sostiene las cuatro horas: lo que se elige aquí no se vuelve
a tocar.

**5 · Cuatro capas, una sola tarea**
> Lo que produce en un bloque alimenta al siguiente.
> [figura de las cuatro capas]
> La IA redacta borradores; el criterio final y la verificación los pone siempre usted.

Fondo lavanda, la figura dentro de una tarjeta blanca. El párrafo se queda con lo único que
el dibujo no puede decir —la dependencia entre los bloques— y el pie, con la frase que la
guía ya pone debajo de esa misma figura.

**6 · Cómo se reparten las cuatro horas**
> 5′ Apertura · 50′ Bloque 1 Orden · 10′ Pausa · 50′ Bloque 2 Suelo · 15′ Pausa café ·
> 50′ Bloque 3 Freno · 10′ Pausa · 30′ Bloque 4 Forma · 20′ Cierre
> Doscientos cuarenta minutos, pausas incluidas. Los cuatro bloques operan con IA.

El ancho de cada tramo es su duración, de modo que la pausa central se ve larga porque lo
es. Los cuatro bloques van en bruma y acero, que es la familia de lo que pasa por la
máquina; apertura y cierre en lavanda, que es la voz del módulo. El reparto es el de la
sección 4 de este documento, no el que hoy imprime la guía.

### Tramo 1 · Bloque 1 · Orden · 50 min · min 05–55

**7 · Portada del bloque**
> **1 · Primera capa · Orden** · ¿Lo puede ejecutar otro? · 50 minutos · Con IA
> Una orden que solo funciona en sus manos no es un procedimiento. Aquí se escribe la que
> sobrevive en las de cualquier colega.

Plancha de capítulo en ciruela con el numeral manuscrito, el distintivo «Con IA» en acero
sólido y el Bernardo del bloque 1, con su acento de acero.

**8 · El desafío del bloque**
> **¿Qué pasa cuando la máquina no puede leernos la mente?**
> Dos personas entregan la misma orden y reciben respuestas distintas. En este bloque se
> escriben los seis componentes que corrigen eso.

**9 · Su primera versión: un pedido al colega** · 3 min
> **Busque a un colega al lado** · No hace falta que sea de su área (de otra disciplina
> funciona mejor).
> **Escriba la orden** · Tal como se la pediría hoy a la máquina para armar esa unidad.
> **Pásesela en silencio** · Sin explicar con gestos ni palabras lo que quiso decir.
> Se va a medir enseguida; alcanza con dejarla tal cual. Si alguien queda sin pareja se
> arma una tríada.

Los tres pasos en tres tarjetas, con los iconos de la guía. La tercera va en cobre: es la
regla que hace funcionar el experimento.

**10 · Las dos manos: la misma orden a prueba** · 11 min
> [figura del relevo]
> **Cada uno ejecuta las dos órdenes.** Una sola vez cada una, sin tocarlas.
> **Si responde raro, no aclare nada**; esa diferencia es el dato del día.
> **Las dos pantallas lado a lado.**

Fondo de bruma y acero: entra la máquina. La figura va arriba y a lo ancho, porque a media
columna sus rótulos internos se pisaban (sección 5).

*Nota de conducción:* no responda a quien pregunte si puede aclararle algo a su colega. La
pregunta misma es el contenido del bloque.

**11 · La pregunta del relevo** (sobre uva, sin pie)
> **Dos personas ejecutaron exactamente el mismo texto. ¿Llegaron al mismo lugar?**

**12 · Lo que anotan los dos colegas**
> **¿Las dos salidas permiten tomar la misma decisión docente?** Sí, o no.
> **¿En qué se diferencian?** Una sola cosa concreta. Basta con decir qué decisión
> pedagógica cambiaba.

**13 · Los seis componentes de una instrucción** · 12 min
> [figura de los seis componentes]
> Mire el componente 6: es lo que separa esperar suerte de **tener certeza**.

La diapositiva es, sobre todo, la figura, en una tarjeta blanca sobre fondo lavanda que
ocupa casi toda la pantalla: a media columna sus rótulos internos no se leerían desde el
fondo del aula. Permanece proyectada los doce minutos del desarrollo.

**14 · La regla de oro** (plancha de ciruela, sin pie)
> «Si para aplicar su criterio hay que llamarlo a usted por teléfono a preguntarle qué quiso
> decir, el criterio todavía no existe.»

**15 · La misma exigencia, escrita de dos maneras**
> **Vago** · «Que el resultado esté bien hecho.» Hay que preguntarle al autor qué significa
> «bien».
> **Auditable** · «Que cada fuente citada exista y se pueda encontrar con enlace.»
> Cualquiera comprueba el resultado y llega al mismo veredicto.
> No se arregla escribiendo párrafos más largos; se arregla definiendo la regla con la que
> se audita.

Cobre contra lima: la marca de lápiz frente a lo que el participante se lleva.

**16 · Reescriba su instrucción con los seis componentes** · 11 min
> Sobre la misma unidad de la apertura, en su pantalla y cada uno por su cuenta.
> 1 · Rol «Actúe como…» · 2 · Contexto «La materia es…» · 3 · Tarea «Diseñe / Revise…» ·
> 4 · Restricciones «No agregue…» · 5 · Formato «Entregue en tabla…» ·
> 6 · Verificación «Comprobaré que…»
> El **criterio de verificación** se copia además aparte: es la pieza que audita todo lo que
> la máquina produzca hoy.

Las seis fórmulas quedan proyectadas los once minutos completos. La sexta va en lima: es la
que se lleva.

**17 · Otra vez, las dos manos** · 8 min
> **Con la versión nueva, ¿las dos salidas permiten tomar la misma decisión?**
> Repitan el relevo del paso 2: se pasan las instrucciones en silencio y se ejecutan sin
> cambiar una coma.
> Lo único que cambió fue ordenar las ideas en los seis componentes.

**18 · Una frase de cada pareja** · 5 min
> **¿Cuál fue el componente decisivo?** Lo dice quien desee de los dos.
> [campo de escritura: lo que anota la sala]

El primero de los tres campos en vivo. Lo que se escriba aquí es el mapa que el docente
construye en el pizarrón.

**19 · Lo que se lleva del bloque 1**
> Su primera instrucción docente con los seis componentes, y el **criterio de verificación**
> guardado aparte para auditar todo lo que produzca la máquina.

**20 · Pausa · 10 minutos**
> Al volver, la máquina deja de responder de memoria: entra el **cuaderno de fuentes**.

Sobre uva, con la cuenta regresiva en lima a 150 px, legible desde el pasillo. Bernardo toma
el acento del bloque que viene.

### Tramo 2 · Bloque 2 · Suelo · 50 min · min 65–115

**21 · Portada del bloque**
> **2 · Segunda capa · Suelo** · ¿De dónde sale cada frase? · 50 minutos · Con IA
> La máquina responde con la misma seguridad cuando inventa. Aquí cada afirmación queda
> colgada de un autor real de su disciplina.

**22 · Pregúntele sin nada: el testigo de control** · 3 min
> Conversación nueva, sin adjuntar ningún archivo ni dar pistas. Una pregunta técnica real
> de su disciplina, de las que un estudiante curioso haría en clase.
> Guarde la respuesta **tal cual**, sin juzgarla todavía: es el testigo con el que se
> compara dentro de media hora.

La segunda frase dice para qué sirve el testigo, que es lo que la guía no alcanza a decir
hasta media hora después.

**23 · Arme el cuaderno de la tríada** · 14 min
> En equipo, sumando dos clases de material: los documentos que cada uno preparó, y dos
> fuentes que buscan juntos ahora.
> [figura de la frase sin suelo frente a la frase con suelo]
> Mire de dónde cuelga cada frase: a la izquierda se cree, a la derecha se comprueba.

**24 · Las tres preguntas de admisión de una fuente**
> **1 · Autoría** · ¿Quién la firma? Una persona o institución con trayectoria y filiación
> académica verificable.
> **2 · Vigencia** · ¿De qué año es? Si su disciplina avanzó desde entonces, el dato quedó
> viejo.
> **3 · Evidencia** · ¿En qué se apoya? Si el documento no cita nada, nosotros tampoco
> podemos confiar en él.
> Es un filtro de aduana mínimo: separa el material con respaldo de la opinión sin firma.

Permanece proyectada mientras la tríada arma el cuaderno.

**25 · Tres preguntas, a propósito distintas** · 18 min
> No las elijan por el tema; elíjanlas por la trampa que le tienden al modelo.
> **1 · La que sí está** · La respuesta vive en uno de los documentos. Se comprueba si cita
> la página y si reproduce la idea sin torcerla.
> **2 · La que los enfrenta** · Dos autores del cuaderno sostienen posturas distintas. Se
> comprueba si advierte la discrepancia o si la disimula.
> **3 · La que no está** · Ningún documento la responde. Es la prueba de oro: o declara que
> no figura en sus fuentes, o la inventa.

La diapositiva que más trabajo hace del bloque: queda proyectada los dieciocho minutos
completos y nadie tiene que recordar las tres formas.

**26 · Lo que anota la tríada**
> **¿Qué citó en cada una de las tres?** Tres líneas breves; el nombre del documento o la
> página alcanza.
> **La primera, frente al testigo del paso 1** · ¿Qué cambió? Mire los números exactos y la
> ausencia de vaguedad.

**27 · Qué queda comprobado, y qué no**
> **Sí garantiza** · Decir de qué documento y de qué página proviene cada frase.
> **No garantiza** · Que ese documento tenga razón, ni que su postura sea la única válida.

**28 · Una fuente se queda, la otra sale** · 10 min
> **¿Cuál retiran del cuaderno, y con qué razón?**
> La segunda pregunta destapó dos autores que discrepan en sus datos. Debatan en la tríada y
> tomen postura.
> La razón debe poder auditarla cualquier colega. **«Me parece más seria» no es un criterio
> académico.**

*Nota de conducción:* si alguna tríada no encontró desacuerdo, se proyecta el respaldo R3.

**29 · Una frase de cada tríada** · 5 min
> «El suelo documental garantiza ___ y no garantiza ___.»
> [campo de escritura: lo que anota la sala]

**30 · Lo que se lleva del bloque 2**
> Un cuaderno de fuentes verificadas, y **un criterio de descarte documentado** que protege
> a sus estudiantes de las afirmaciones sin respaldo.

**31 · Pausa central · 15 minutos**
> Al volver, el cuaderno ya no se amplía: se **poda**.

### Tramo 3 · Bloque 3 · Freno · 50 min · min 130–180

**32 · Portada del bloque**
> **3 · Tercera capa · Freno** · ¿Qué vale la pena mostrar? · 50 minutos · Con IA
> El cuaderno devuelve todo lo que hay en sus fuentes; el estudiante solo puede asimilar
> unas pocas conexiones. Aquí no se resume: se poda.

**33 · Paso 1 · las ideas base que sostienen el tema** · 6 min
> 1 · Prompt de conexión · *no resume ni define: conecta*
> [la instrucción ESTABLECIMIENTO DE CONEXIONES, literal]
> [botón: copiar la instrucción] · Anote en la guía cuántas conexiones sólidas identificó el
> cuaderno.

**34 · Paso 2 · entendimiento para poder enseñar** · 7 min
> 2 · Prompt pedagógico · *lo que se confunde, el ejemplo, la señal de alerta*
> [la instrucción ENTENDIMIENTO PARA ENSEÑAR, literal]
> [botón] · Al pie de la respuesta, **«Guardar en nota»**: queda en el panel Studio y el
> bloque 4 la usa.

**35 · Dos descartes que no se parecen**
> **El filtro del bloque 2** · «Esta fuente no entra al cuaderno porque no tiene evidencia
> ni rigor.» Quedó fuera de la raíz.
> **La selección de hoy** · «Esta conexión es verdadera, pero mi estudiante no la necesita
> este lunes.» Se queda en el cuaderno; no entra a la clase.

La diapositiva conceptual del bloque, y la única que lo distingue del anterior: en el
bloque 2 se descarta por falta de rigor, y aquí por exceso de carga. Acero contra cobre.

**36 · Lo que escribe en la guía**
> **Mis tres conexiones maestras** · Las tres ideas conectadas que ningún estudiante puede
> salir del aula sin comprender.
> **La que dejo fuera, y por qué** · La razón pedagógica por la que queda para otra ocasión.

**37 · Paso 3 · las preguntas que desenmascaran la memoria** · 6 min
> 3 · Prompt de evaluación · *razonamiento cruzado, no memoria*
> [la instrucción PREGUNTAS, literal]
> [botón] · Elija la que ponga a prueba su conexión número 1, y ajústela con su voz.

**38 · Paso 4 · la calibración de sus propias respuestas** · 5 min
> 4 · Prompt de calibración · *qué es superficial, qué fuente repasar*
> [la instrucción RESPUESTAS, literal]
> [botón] · Cita la fuente concreta en que funda la crítica: un clic abre el pasaje.

**39 · Paso 5 · artefacto A · el guión de la clase**
> 5 · Artefacto A · guión docente · *cuatro momentos, 90 minutos*
> [la instrucción DISEÑO DE SESIÓN DE APRENDIZAJE, literal]

**40 · Paso 5 · artefacto B · el kit del estudiante**
> 6 · Artefacto B · kit del estudiante · *la hoja que recibe el alumno*
> [la instrucción KIT DE ESTUDIO Y ANDAMIAJE, literal]
> [botón] · **«Guardar en nota»** en las dos: el bloque 4 las fusiona con su criterio de
> verificación.

Las dos comparten los seis minutos del paso 5, tres cada una.

**41 · Cosecha en el pizarrón** · 5 min
> **Una conexión elegida, y la que dejó fuera.** Con su razón pedagógica.
> [campo de escritura: el mapa colectivo]

**42 · Lo que se lleva del bloque 3**
> Sus **tres conexiones maestras** ordenadas, la que descartó con su argumento, la pregunta
> que detecta la memoria superficial, y sus dos artefactos guardados en Studio.

**43 · Pausa · 10 minutos**
> Al volver se genera el material, y se juzga **a ciegas**.

### Tramo 4 · Bloque 4 · Forma · 30 min · min 190–220

**44 · Portada del bloque**
> **4 · Cuarta capa · Forma** · ¿Con qué se lo entrega? · 30 minutos · Con IA
> La máquina redacta con elocuencia, y la elocuencia no prueba nada. Aquí se escribe la
> lista de aceptación antes de abrir la pantalla.

**45 · Paso 1 · la trampa del acabado** · 2 min
> **¿Una buena redacción garantiza que sirva en el aula?**
> Un material elocuente puede sonar perfecto y estar pedagógicamente vacío.
> La validez no se ve en la pantalla: se comprueba contra su intención docente.

**46 · Paso 2 · pida la guía desde la conversación viva** · 8 min
> 7 · Prompt definitivo · *el guión, el kit y las tres conexiones, fundidos*
> [la instrucción GENERACIÓN DE LA GUÍA DIDÁCTICA FINAL, literal]
> [botón] · Escríbalo **en el chat de su cuaderno**, donde viven sus notas de Studio; un
> botón del panel olvida sus conexiones.

**47 · Paso 3 · la lista de control, antes de abrir** · 5 min
> **Mientras el material se genera, no mire la pantalla.**
> **La trampa** · Leer primero y acomodar la vara a lo que la máquina devolvió.
> **El rigor** · Fijar la vara antes. Si no cumple los tres puntos, no se aprueba.
> Tres renglones: su criterio de verificación, sus tres conexiones en orden, y las fuentes
> citadas con la conexión descartada ausente.

La diapositiva del bloque: los cinco minutos de generación son tiempo real, y es ahí donde
entra la lista.

**48 · Paso 4 · veredicto y corrección a mano** · 8 min
> Abra el resultado y coteje su lista renglón por renglón.
> **¿Cumplió cada uno de sus tres puntos?** Y dónde se demuestra.
> **Lo que corrijo a mano** · Antes de que lo vea un estudiante. Ningún material sale de la
> máquina directo al alumno.

**49 · Paso 5 · prueba limpia con un colega** · 6 min
> «Después de leer esta guía, ¿qué tres cosas sabrá hacer o resolver un estudiante?»
> Quien lee contesta sin que el autor intervenga. Después se compara con sus tres
> conexiones.

**50 · Lo que se lleva del bloque 4**
> Su **Guía de Aprendizaje terminada**, anclada a fuentes primarias, juzgada a ciegas contra
> una lista escrita antes de abrirla, y validada por un colega.

### Tramo 5 · Cierre · 20 min · min 220–240

**51 · Apertura del cierre** (sobre uva)
> Cierre de la jornada · 20 minutos
> **¿Dónde se para hoy?**
> Primero sitúe lo de hoy en el marco europeo; después mire el procedimiento completo.
> **No se califica.**

**52 · Su mapa DigCompEdu** · 10 min
> **Tres competencias más**
> En morado, las dos de ayer. En cobre, las tres que suma hoy.
> Ninguna de las cinco trata de herramientas.
> [figura de las seis áreas, con las cinco marcadas]

**53 · Las tres de hoy**
> **2.1 · Búsqueda y selección** · Hoy armó una tríada de fuentes confiables y descartó
> material dudoso.
> **2.2 · Creación y modificación** · Hoy produjo una guía anclada a fuentes primarias, con
> veredicto a ciegas.
> **3.1 · Enseñanza y diseño** · Hoy diseñó una sesión de noventa minutos con andamiaje y
> preguntas socráticas.
> Elija un nivel de A1 a C2 en cada una, y el producto de hoy que lo sostiene.

**54 · Y la última pregunta del marco**
> **Para subir un nivel, ¿qué tendría que haber producido?**
> Una sola cosa concreta y que se pueda mostrar: un cuaderno de fuentes, una guía auditada,
> una rúbrica verificada.
> En la sesión 6 esto es su plan a doce meses.

**55 · El quiebre de la jornada** · 5 min
> **Lo que costó, y lo que rinde**
> **Cuatro capas** · Orden, suelo documental, poda, y auditoría a ciegas.
> **Cuatro horas** · Para una sola unidad de una sola materia.
> **Una unidad** · Y el lunes siguiente hay otra.
> Si cada clase exige convencer otra vez a la máquina, la tecnología no libera tiempo
> docente.

**56 · El procedimiento, mirado con la pregunta de esta mañana** · revelado en dos pasos

Primer paso:
> **Lo que queda hecho** · El material de su unidad, anclado y auditado.
> **Lo que no queda** · El orden en que preguntó, la conexión que dejó fuera y la lista con
> que lo juzgó.

Segundo paso, con la tecla de avance:
> Eso vivió en una conversación. **¿Lo puede ejecutar otro?**

*Nota de conducción:* la pregunta no se contesta, aunque se lo pidan. Que quede sin
contestar es el efecto buscado, y es lo que recoge la sesión 3. Deje el silencio y pase a la
entrega.

**57 · La frase final** (sobre uva, sin pie)
> El material está hecho.
> **Lo que lo produjo no se puede volver a correr.**

La oposición está en el color: la primera mitad en lila apagado, la segunda en blanco con el
subrayado lima. Bernardo abajo, pequeño.

**58 · Antes de salir** · 3 min
> **Descargue su cuaderno**
> Escriba su nombre, descargue el Word y súbalo a Moodle antes de salir del aula.
> Se califica por estar completo, no por la calidad de lo que escribió. Eso se evalúa en las
> piezas del portafolio.
> Si está en una computadora compartida, borre el borrador local cuando termine.

**59 · El próximo viernes · sesión 3**
> **Los marcos de competencia digital docente**
> Allí se recoge la pregunta que queda abierta hoy: qué hace falta para que un procedimiento
> de varios pasos se repita sin volver a caminarlo a mano.
> No hace falta traer nada.

El título es el de la malla. La última línea existe porque la sesión 1 sí pedía una mochila
y conviene decir que esta vez no.

**60 · Hasta el viernes** (queda proyectada mientras la sala se desarma)
> Sesión 2 de 6 · 7 de noviembre
> **Hasta el viernes.**
> Hoy convirtió una unidad real en un procedimiento de cuatro capas, con su **criterio de
> verificación** escrito.
>
> La pregunta queda abierta hasta la sesión 3.

Cierra el arco de color: el mazo empieza y termina sobre uva, con el mismo subrayado lima y
la misma mascota.

### Respaldo · cuatro diapositivas al final del mazo

Se alcanzan escribiendo su número y no aparecen en el recorrido normal. Son las cuatro
contingencias que la ficha encarga preparar antes de entrar al aula.

| Diapositiva | Para cuándo | Qué hay que preparar |
|---|---|---|
| **61 · El ejemplo resuelto del bloque 1** | Si la sala se traba al reescribir | Nada: el ejemplo de Nutrición comunitaria ya está montado |
| **62 · Las dos salidas del relevo** | Si falla la conexión en el minuto 8 | Dos respuestas de una misma instrucción, generadas antes |
| **63 · El caso de discrepancia** | Si ninguna tríada halla desacuerdo | Un cuaderno con dos fuentes que se contradicen |
| **64 · Las dos salidas largas** | Si falla la conexión en el bloque 3 o en el 4 | La salida del paso 1 sobre un cuaderno propio, y un material terminado sobre un cuaderno que la sala no conoce |

Las tres últimas están vacías a propósito: hay que generar el material, guardarlo y pegarlo
ahí. La ficha pide además que las dos del respaldo 64 vayan impresas.

---

## 4. Reparto de minutos

El cronograma es de 240 minutos exactos y no tiene holgura; esto es lo que lo hace
ejecutable. Dos tramos se apartan de lo que hoy imprime la guía, y conviene saber por qué.

**El bloque 4 dura treinta minutos, no cuarenta y cinco.** Sus cinco pasos declaran 2, 8, 5,
8 y 6 minutos: veintinueve. La ficha lo explica —al llegar a B4 el procedimiento ya está
escrito y lo único nuevo es el veredicto— y nada se recorta para llegar a treinta.

**El cierre dura veinte minutos, no cinco.** Sus dos partes declaran diez y diez. Los quince
minutos que le faltaban son exactamente los que el bloque 4 no usaba. Ninguna actividad
pierde un minuto en el traslado.

| Tramo | Min | Duración | Diapositivas |
|---|---|---:|---:|
| 0 · Portada y apertura | 00–05 | 5 | 6 |
| 1 · Bloque 1 · Orden | 05–55 | 50 | 13 |
| — Pausa | 55–65 | 10 | 1 |
| 2 · Bloque 2 · Suelo | 65–115 | 50 | 10 |
| — Pausa central | 115–130 | 15 | 1 |
| 3 · Bloque 3 · Freno | 130–180 | 50 | 11 |
| — Pausa | 180–190 | 10 | 1 |
| 4 · Bloque 4 · Forma | 190–220 | 30 | 7 |
| 5 · Cierre | 220–240 | 20 | 10 |
| **Total** | | **240** | **60 + 4 de respaldo** |

La portada de cada bloque comparte minuto con su primer paso: es una plancha de capítulo, no
un tramo de tiempo.

---

## 5. Lo que conviene corregir en la guía del estudiante

Siete cosas, halladas al construir el mazo. Ninguna se tocó en `clases-html`: son decisión
del docente y están aquí para que la tome.

**1 · El cierre de la guía nombra «agente» y la regla técnica lo prohíbe en esta sesión.**
`linea-tecnica.md` fija que la función agéntica se trasladó a la sesión 3 y que «la sesión 2
no nombra la palabra *agente*». El cierre de la guía, montado después, lleva «sistema
agéntico», «arquitectura agéntica», «gobernar agentes autónomos» y «Horizonte S3: de la
conversación al sistema de agentes». El mazo conserva el contenido y retira la respuesta
(sección 2.3), pero la guía sigue anunciándola por escrito. Es la corrección de más peso de
esta lista: anunciar el sistema de agentes el sábado le quita a la sesión 3 su propio
quiebre.

**2 · El cierre declara veinte minutos y la línea de tiempo le da cinco.** La jornada suma
255 en lugar de 240. El mazo lo resolvió como dice la sección 4; en la guía hay que corregir
dos rótulos: el bloque 4 pasa a 30′ y el cierre a 20′ en la línea de tiempo, y la portada del
bloque 4 pasa a «30 minutos».

**3 · El bloque 3 declara cincuenta minutos y su propio rótulo dice treinta y cinco.** El
encabezado del desafío lleva «Desafío del bloque · 35 min», que es la suma de sus seis
pasos. Los otros quince son la exposición y la lectura de las instrucciones, y conviene que
el rótulo lo diga o que desaparezca.

**4 · La sesión 2 tiene tres títulos distintos en el mismo archivo.** «Del enunciado suelto
al flujo verificable» en la malla de la portada, «Del pedido suelto al flujo verificable» en
la última diapositiva de la sesión 1, y «Del enunciado aislado al flujo verificable» en la
descarga en Word. El mazo usa el tercero, que es el de la ficha.

**5 · El diagrama del relevo tiene dos rótulos encimados.** En la tercera escena de «Cómo se
hace el relevo», «la ejecutó usted» y «la ejecutó el colega» están centrados a 13,5 px en
x=556 y x=660: el segundo pisa al primero y se sale por la derecha del lienzo. Se ve igual
en la guía impresa. El constructor del mazo lo corrige al vuelo —11,5 px, en x=552 y
x=664— y deja dicho en el código que conviene arreglarlo en el origen.

**6 · El bloque 3 y el bloque 4 de la guía no son los de la ficha.** La ficha describe para
B3 cuatro pasos de actividad (preguntar por la estructura, elegir tres conexiones, reparar
la pregunta, y que la lea alguien de otra tríada) y para B4 siete pasos con un detonante de
lectura. La guía montó en su lugar la cadena de siete instrucciones de Gemini Notebook. El
mazo sigue a la guía, que es lo que el participante tiene abierto, pero la ficha quedó sin
actualizar y conviene cerrarla.

**7 · La autoubicación DigCompEdu está en la sesión 2 y la malla la sitúa en la 3.** La
malla asigna la pieza P1 —el autodiagnóstico DigCompEdu con evidencias— a la sesión 3, y el
cierre de la guía de la sesión 2 ya pide nivel y evidencia de tres competencias. No es un
error, pero conviene decidir si la sesión 3 recoge esto o lo repite.

---

## 6. Cómo se proyecta

Se abre el archivo con doble clic, en Chrome o en Edge, y se pulsa **`F`**. Eso es todo.
Para salir, `F` otra vez o `Esc`. Si el aula tiene su propia computadora, el archivo se
lleva en una memoria o se descarga de Moodle: no necesita internet ni programa alguno.

El mazo se ajusta solo a la resolución del proyector y vuelve a ajustarse si la resolución
cambia al enchufar el cable. Comprobado en 1920 × 1080, 1366 × 768, 1280 × 800 y 1024 × 768:
en las cuatro entra entero y sin barra de desplazamiento. Conviene conectar el proyector
**antes** de abrir el archivo y, si el sistema ofrece duplicar o extender, elegir duplicar.

| Tecla | Qué hace |
|---|---|
| `→` o barra espaciadora | Avanza, y revela el segundo paso en la diapositiva que lo tiene |
| `←` | Vuelve |
| un número | Salta a esa diapositiva; así se alcanzan las de respaldo, que son la 61 a la 64 |
| `F` | Pantalla completa |
| `.` | Pantalla en negro, para hablar sin competencia visual |
| `T` | Arranca o detiene la cuenta regresiva de la diapositiva |
| `R` | Repone el cronómetro |
| `H` | Muestra esta misma tabla en pantalla |

El clic también avanza, salvo sobre los campos que se escriben y sobre los botones de
copiar. Treinta diapositivas llevan cuenta regresiva, por 220 minutos en total.

Tres diapositivas se escriben en vivo sobre la pantalla proyectada: las consolidaciones de
los bloques 1, 2 y 3 (diapositivas 18, 29 y 41). Lo escrito queda guardado en el navegador de
esa computadora, bajo el cajón `s2p`, de modo que sobrevive a un cierre accidental y no pisa
nada de la sesión 1.

Antes de salir de casa:

```bash
python3 proyectar/verificar.py sesion-02-proyeccion.html 240
```

Comprueba que los siete botones de copiar apunten a algo, que los tres campos en vivo se
guarden y se sincronicen, que ninguna diapositiva esté vacía y que el reloj del pie recorra
el minuto 0 al 240 sin saltar hacia atrás ni dejar huecos.

---

## 7. Lo que queda pendiente

**Las tres diapositivas de respaldo vacías.** Hay que ejecutar las instrucciones, guardar las
salidas y pegarlas en las diapositivas 62, 63 y 64. Es el único seguro contra una caída de
conexión, y la ficha pide además que las dos del respaldo 64 vayan impresas.

**Las notas de conducción,** que siguen pendientes desde la sesión 1 por decisión suya. Las
cuatro que esta sesión no puede perder están escritas en la sección 3 de este documento, en
cursiva. Su sitio, cuando entren, es la capa de impresión del mismo archivo: una hoja de ruta
en A4, una fila por diapositiva.

**Las siete correcciones de la sección 5,** que son decisión del docente y no se tocaron.
