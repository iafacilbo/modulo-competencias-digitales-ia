# El cuaderno del participante

Referencia del skill `construir-clase`. Es la parte más valiosa del HTML: lo que el
participante escribe ahí alimenta las piezas del portafolio.

## Cómo está armado

Tres piezas que deben corresponderse una a una. Si se agrega un campo y se olvida
alguna, el campo se guarda pero no se exporta, o aparece vacío en el Word.

**1. El campo en el HTML**, dentro de un `<details id="form-CLAVE">`:

```html
<label class="field wide" for="CLAVE-nombre">Etiqueta visible<small>Ayuda opcional</small>
<textarea id="CLAVE-nombre" data-save rows="3"></textarea></label>
```

El `id` es siempre `CLAVE-nombre`. El atributo `data-save` es lo que engancha el
guardado automático. Funciona en `input`, `textarea` y `select`.

**2. La entrada en el objeto `FORMS`** del script:

```js
"CLAVE": {"title": "Título en el Word", "filename": "ESD527-SNN-nombre-archivo",
 "fields": [["nombre", "Etiqueta en el Word", "area"]]}
```

El tercer valor es `"text"` para una línea y `"area"` para un bloque. Un `select` se
declara como `"text"`.

**3. El botón de descarga parcial**, dentro del mismo `details`:

```html
<div class="actionrow"><button class="btn sec small" data-docx="CLAVE">Descargar este registro</button></div>
```

## Reglas

- **Un `details` por bloque de la sesión**, más uno de cierre. El orden de `FORMS`
  determina el orden en el Word completo.
- **La clave de localStorage lleva versión**: `ucb-esd527-sNN-vN`. Al cambiar el juego
  de campos no hace falta subirla, porque la restauración es por `id` y los campos
  nuevos quedan vacíos. Subirla solo si se renombran campos existentes.
- **Continuidad entre sesiones.** El cuaderno debe decir qué de lo escrito hoy se
  necesita más adelante y en qué sesión. La copia `.json` es el vehículo; el botón
  «Abrir una copia» la repone. Sin ese aviso el participante pierde la pieza.
- **Nada de datos reales de estudiantes.** El compromiso de custodia va visible en la
  presentación de la actividad, no escondido en el cuaderno.

## Desplegables de nivel

Cuando un campo ofrece una escala (los niveles DigCompEdu, por ejemplo), la glosa de
cada opción va entre paréntesis, nunca con raya:

```html
<option value="A1 · Novel">A1 · Novel (uso poco lo digital y necesito orientación)</option>
```

Y el marcador inicial se escribe sin adornos: `Elija un nivel`.

## Elegir evidencia en lugar de escribirla

Donde haya que vincular una afirmación con una prueba, conviene un desplegable con los
productos que el participante ya generó ese día en lugar de un campo de texto libre.
Es más rápido, y obliga a que la afirmación se apoye en algo que existe.
