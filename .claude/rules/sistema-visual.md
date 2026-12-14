---
description: Sistema visual de la guía del estudiante ESD 527
paths:
  - "clases-html/**"
---

# Sistema visual · guía del estudiante

La especificación completa, con el CSS canónico y las calibraciones, vive en el skill
**`construir-clase`**, en `.claude/skills/construir-clase/referencias/sistema-visual.md`.
Invocarlo antes de tocar cualquier clase. Lo que sigue es el resumen que no se puede
contradecir.

## Identidad

Papel punteado, marcos de trazo dibujado a mano con sombra desplazada, títulos
manuscritos y prosa en serif. El archivo de referencia es `clases-html/sesion-01.html`.

## Las cuatro voces tipográficas

| Voz | Familia | Cuerpo |
|---|---|---|
| Prosa | Literata 400 | 18 px / 1,68 / máx. 66ch |
| Secundario | Literata 400 | 16 px / 1,62 / máx. 62ch |
| Interfaz | IBM Plex Sans 600 | 14 px |
| Anotación | Shantell Sans 800 cursiva | según nivel |
| Instrucción a la IA | IBM Plex Mono 400 | 16 px |

Cuatro cuerpos en el rango de texto: 18, 16, 14 y 12. Las siete caras van incrustadas
en base64 bajo SIL Open Font License 1.1, con licencia y atribución en el código. Cero
peticiones a la red.

## El color tiene oficio, no decora

Ciruela y púrpura son la voz del módulo. El lima señala **solo** el producto que el
participante se lleva. El acero marca lo que pasa por la máquina, siempre acompañado
del contraste de relleno y de la palabra escrita, porque el color se pierde al
proyectar y al imprimir en gris. El cobre es marca de lápiz y alerta. Teal y menta son
apoyo; ámbar y arena, advertencia.

Agregar un color exige retirar un uso de otro.

## Reglas que se verifican, no se estiman

- Ningún renglón pasa de 66 caracteres. El tope va en `ch` y hay que declarar
  `max-width:none` en lo que no es prosa.
- La capa base de prosa va con `:where()` para no vencer a los rótulos manuscritos.
- El filtro SVG de trazo usa frecuencia baja y una sola octava. Subirlo rompe el
  relleno de las barras finas.
- La suma de los pasos de cada bloque coincide con su duración declarada, y el total
  con la malla.

La lista de comprobación completa está en
`.claude/skills/construir-clase/referencias/verificar.md`.
