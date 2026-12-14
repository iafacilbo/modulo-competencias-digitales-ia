# Verificación final de una clase

Referencia del skill `construir-clase`. Nada se da por terminado sin pasar esta lista.
Casi todos estos puntos se comprueban con un script, no a ojo: a ojo no se detecta que
un aviso compone a 137 caracteres por línea.

## Tiempos

- [ ] La suma de los `step-time` de cada bloque coincide con su `block-dur`.
- [ ] La línea de tiempo suma la duración total de la sesión, ni un minuto más.
- [ ] La malla declara exactamente el mismo reparto, tramo por tramo.

```python
# suma de pasos contra duración declarada, por bloque
for bid in ["bloque-1","bloque-2","bloque-3","cierre"]:
    b=re.search(r'id="%s"(.*?)</section>'%bid,cuerpo,re.S).group(1)
    pasos=[int(x) for x in re.findall(r'class="step-time">(\d+) min',b)]
    dur=int(re.search(r'block-dur">(\d+) minutos',b).group(1))
    assert sum(pasos)==dur, bid
```

## Medida y tipografía

- [ ] Ningún párrafo pasa de 72 caracteres por línea a 1400 px de ancho.
- [ ] El texto secundario, avisos incluidos, no pasa de 62.
- [ ] Cuatro cuerpos en el rango de texto: 18, 16, 14, 12.
- [ ] Los rótulos manuscritos siguen siendo manuscritos (si se volvieron serif, falta
      el `:where()` en la capa base de prosa).

## Voz

- [ ] Ninguna raya larga en prosa. Paréntesis.
- [ ] Sin «es importante destacar», «cabe mencionar», «en este sentido», «en resumen»,
      «en conclusión», «hoy en día», «en la era digital».
- [ ] Sin adjetivación de folleto: «poderoso», «increíble», «revolucionario»,
      «transformador», «sorprendentemente».
- [ ] Sin la fórmula «no es X, es Y» como recurso estructural.
- [ ] Sin voseo y sin tuteo en el texto escrito. **Excepción declarada:** en las sesiones
      de taller con roles y reloj, el docente autorizó *ustedes* para la tarea de equipo y
      los emojis de los avisos. Ver `registro-operativo.md`. Fuera de ese género, siguen prohibidos.
- [ ] Las órdenes dirigidas a la IA van en tú («Califica», «detente y dime»), nunca en voseo.
- [ ] Ningún encabezado ni pie entrega la conclusión que la actividad debía producir.
- [ ] El párrafo no repite lo que otro elemento de la página ya dice.
- [ ] Ninguna frase exige contexto que el participante todavía no tiene.
- [ ] La coreografía de cada dinámica está escrita: dónde se pone, con quién habla,
      quién habla a nombre de quién, si es obligatorio, qué pasa si cambia de opinión.
- [ ] Ningún bloque de prosa plana pasa de unas sesenta palabras sin preguntarse si era
      un contraste, una secuencia o un objeto.
- [ ] Todo artefacto que el participante produce dice qué hace con él, dónde queda y
      cuándo vuelve a necesitarlo.

## Interacción

- [ ] Ningún control revela algo que el docente debe revelar en el aula.
- [ ] Los campos `data-save`, el objeto `FORMS` y los botones `data-docx` se
      corresponden uno a uno.
- [ ] La consola no arroja errores al abrir.
- [ ] El cuaderno dice qué se necesita en sesiones posteriores.

## Figuras

- [ ] Ningún `<line>` recto dentro de un SVG filtrado: caja delimitadora nula, el
      elemento desaparece sin error. Tramos rectos con `rect`.
- [ ] Toda figura ancha tiene variante `diagram-narrow`, y la impresión usa la ancha.
- [ ] Los pies de figura llevan tope de medida propio. Un `figcaption` a 13 px sin tope
      llega a 137 caracteres por renglón, y a ojo no se nota. Lo mismo con `label.field`,
      que sin tope llega a 111.
- [ ] Ninguna figura representa como ocurrido un resultado que la clase todavía no
      produjo, ni inventa cantidades. Si los elementos son esquemáticos, el pie lo dice
      o el dibujo no admite lectura cuantitativa.

## Integridad

- [ ] Etiquetas balanceadas: `section`, `details`, `figure`, `style`, `script`.
- [ ] Si subió la versión del cuaderno: la clave de almacenamiento, `fresh()`, la
      comprobación de compatibilidad, la migración desde la anterior **y la lista de
      versiones que acepta «Abrir una copia»** se movieron todas juntas.
- [ ] Las tipografías van incrustadas; cero peticiones a la red.
- [ ] Si se plantó un error a propósito (una cita falsa, un dato sin fuente), el
      material lo desmiente de forma inequívoca después de que el participante lo busque.
- [ ] Ninguna cita inventada sin declarar. Sin fuente verificable, `[VERIFICAR]`.

## Impresión

- [ ] En vista de impresión no quedan fondos oscuros, sombras ni filtros SVG.
- [ ] Los topes de medida se liberan.
