---
description: Estructura obligatoria de las fichas de contenido por sesión
paths:
  - "contenido/**"
---

# Fichas de sesión — estructura obligatoria

Un archivo por sesión: `contenido/sesion-NN-<slug>.md`, más `contenido/malla.md`
con la vista global de las 6 sesiones.

## Encabezado de la ficha

Sesión, día (viernes/sábado), duración real (3 h o 4 h), posición en el arco
`usar → entender → decidir → liderar`, y **el quiebre de paradigma del día** en una
sola frase: qué creen al entrar y qué creen al salir.

## Un apartado por bloque (~50 min)

Cada bloque lleva, en este orden:

1. **Detonante** — la pregunta, el caso o la situación con que abre el bloque.
   Redactada de forma literal, tal como se enuncia ante el curso.
2. **Contenido conceptual desarrollado** — prosa explicativa real, no una lista de
   títulos. Prohibido escribir "Marco DigCompEdu" y seguir: hay que desarrollar qué
   se explica, con qué profundidad, con qué analogía y con qué ejemplo concreto.
   Mínimo 250 palabras de desarrollo por bloque. Si el bloque se puede resumir en
   bullets de tres palabras, no está escrito.
3. **Trazabilidad** — una línea: `Competencia: <fragmento literal de ESD 527> ·
   Contenido mínimo: <1|2|3|4>`. Si un bloque no traza a nada oficial, se elimina.
4. **Actividad** — qué hacen, cuánto dura, agrupamiento (individual / pares / grupo),
   herramienta concreta (Gemini, NotebookLM, papel) y **qué pieza del portafolio
   produce**. Sin pieza o evidencia escrita, la actividad no va.
5. **Andamiaje para rezagados** — qué se le da al que se traba, sin frenar al resto.
6. **Frontera** — una línea declarando qué roza de otro módulo y la frase exacta con
   que se enmarca en clase. Ver `.claude/skills/auditar-frontera/`.

## Cierre de la ficha

- **Evidencia que sale del día** (lo que queda en Moodle).
- **Material a preparar** por el docente antes de la sesión.
- **Gancho** hacia la sesión siguiente.

## Reglas de redacción

- Toda afirmación con fuente. Sin fuente verificada → `[VERIFICAR]`, nunca una cita
  inventada ni un "según estudios".
- Ejemplos de `referencia/modulo-esd527.md` (casos reales del docente) antes que
  ejemplos genéricos.
- Registro académico impersonal o de usted ("se analiza", "Lea", "Identifique").
  Prohibido el voseo y el tuteo. Ver `.claude/rules/tono-redaccion.md`: es de
  cumplimiento obligatorio y se verifica antes de entregar cualquier ficha.
