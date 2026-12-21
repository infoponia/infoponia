# Campo

Campo de carga con su etiqueta arriba, el control y, debajo, la ayuda o el error.

## Estructura
- Contenedor `campo` (columna, 6 px entre piezas). Etiqueta en `texto-fuerte` (16 px, negrita), siempre visible y unida al control con `for`/`id`. «(opcional)» en peso normal y `texto-secundario`, solo en los opcionales.
- Control `field-input`: `alto-control`, `radio-control`, borde 1,5 px `borde-control` sobre `superficie-interna`. Números con `num`: letra de cifras y alineados a la derecha.
- Ayuda `hint` en `secundario` (14 px, `texto-secundario`), unida con `aria-describedby`. En indicativo: explica qué pasa.
- Error `err` en `estado-critico`, con ícono, y el borde del control a 2 px en `estado-critico`. Dice qué pasó y cómo se arregla, sin culpar: «La cantidad supera las plantas del lote (211). Corregí la cantidad o elegí otro lote.»

## Reglas
- En una fila con varios campos, **todos los controles van en la misma línea**; las ayudas van debajo y nunca empujan un control (ver `Tabla`).
- Los totales se muestran en el lugar donde se cargan («Total 12» debajo de los sectores).
- Un formulario corto no lleva resumen lateral (ver `ResumenLateral`).

## Lo que provee quien lo usa
Etiqueta, valor, tipo, si es opcional, la ayuda y el error.

En el repo: `.field-input`, `.hint`, `.err`, `.req` ya existen; cambian medidas y colores.
