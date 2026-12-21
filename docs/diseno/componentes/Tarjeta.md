# Tarjeta

Superficie que agrupa un bloque de contenido, con la esquina inferior izquierda de hoja.

## Cómo se ve
- `superficie`, borde 1 px `borde`, radio `radio-hoja` en tres esquinas y `radio-hoja-punta` en la inferior izquierda. Sin sombra.
- Relleno `espacio-5` arriba y abajo, `espacio-6` a los costados; `espacio-4` entre bloques internos.
- Título del bloque (`card-title`) en `titulo-bloque` (24 px).
- Con una tabla adentro, usar `card flush`: la tabla va al ras y sus celdas extremas llevan el mismo `espacio-6` que la tarjeta.

## Reglas
- Nada decorativo adentro: la hoja vive solo en el borde del marco y del bloque del título.
- Un estado vacío dice qué falta y qué hacer: «Todavía no hay pagos. Se paga por lo recibido.»

En el repo: `.card`, `.card-title` existen; cambian el radio, el relleno y el tamaño del título.
