# Tipografías: instanciar, subsetear e incrustar

Referencia del skill `construir-clase`. Las cuatro familias se entregan dentro del HTML
en base64, de modo que la clase abre sin red. Las siete caras ocupan 221 KB, menos que
las cuatro caras sin subsetear del esquema anterior.

## Las siete caras

| Familia | Estilos | Eje de peso | Archivo final |
|---|---|---|---|
| Shantell Sans | normal, cursiva | 600–800 | `fin-shantell-{normal,italic}.woff2` |
| Literata | normal, cursiva | 400–700, `opsz` fijado en 14 | `fin-literata-{normal,italic}.woff2` |
| IBM Plex Sans | normal, cursiva | 400–700 | `fin-plexsans-{normal,italic}.woff2` |
| IBM Plex Mono | normal | 400 estático | `fin-plexmono-normal.woff2` |

Todas bajo SIL Open Font License 1.1. La licencia y la atribución van en un comentario
al inicio del HTML; es obligatorio y no se recorta.

## Procedimiento

Requiere `fonttools` y `brotli` (`pip3 install brotli`; sin brotli no se puede escribir
woff2).

**1. Descargar la cara latina de cada familia.** Pedir a Google Fonts el CSS con un
agente de Chrome y quedarse solo con los bloques cuyo `unicode-range` empieza en
`U+0000-00FF`.

**2. Instanciar.** Fijar todo eje que no se use en su valor por defecto y acotar `wght`
al rango necesario. En Literata, fijar además `opsz` en 14, que es el tamaño óptico de
texto. Literata pasa de 83 KB a 31 KB solo con esto.

**3. Releer desde un buffer antes de subsetear.** Tras instanciar, las tablas perezosas
(`gvar`, `HVAR`) quedan desfasadas del juego de glifos y el subsetter falla con un
`KeyError`. Guardar a `BytesIO`, reabrir con `TTFont` y recién entonces subsetear.

**4. Subsetear** al repertorio latino amplio, no solo a los caracteres del documento:
el material va a crecer y un subset ajustado al texto de hoy se rompe en silencio
mañana. Rangos: `0020–007E`, `00A0–00FF`, `0100–017F`, puntuación `2010–2027` y
`2030–205E`, más `20AC 2122 2190–2199 21B5 2212 2248 2260–2265 2713–2714 2726
25B6–25B8 2605–2606 00D7`.

Comprobar después que ningún carácter del documento quede fuera del repertorio. El
material usa hoy: raya, comillas tipográficas, puntos suspensivos, flecha arriba,
flecha nordeste y «aproximadamente».

**5. Emitir woff2 y codificar en base64** dentro de un `@font-face` por cara.

El script completo que produjo las caras actuales vive en el historial del proyecto; si
hay que rehacerlo, el orden de los cuatro pasos es lo que importa.

## Límite práctico

El visor de archivos locales deja de componer alrededor de los 500 KB. Con las siete
caras el HTML queda en 436 KB, dentro del margen. Si hubiera que sumar una familia más,
primero se instancia y subsetea, y recién después se mide.
