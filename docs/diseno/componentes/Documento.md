# Documento

Hoja imprimible y PDF de los comprobantes (compra-venta, suministro, entrega, cobro, solicitud). Boceto completo en el lienzo del rediseño (claude.ai, fuera del repo), tablero R5ComprobantePDF.

## Reglas
- **La identidad va dentro de la hoja, como membrete, no en franjas de color a sangre** (corrección del representante, 17/12):
  - a la izquierda, el logo con borde fino, el nombre y los datos de la organización (dirección, CUIT, teléfono y correo);
  - a la derecha, el tipo de comprobante, el código grande y la fecha;
  - debajo, una sola línea de 2 px en `org-marca`.
- Después: los datos de las partes en dos columnas; la tabla, con texto a la izquierda y números a la derecha; el total.
- Al pie: «Comprobante interno, sin validez fiscal.», la firma de InfoPonia y el número de página.
- A4 con márgenes de 15 mm; letra del cuerpo de 13 px (unos 10 pt) como mínimo.
- **Se arma solo con tablas y bloques:** xhtml2pdf no soporta flex ni grid (D-01-ui, punto 11).
- La versión en pantalla del comprobante usa la misma hoja, con «Imprimir» y «Volver a la ficha» fuera de la hoja.

En el repo: hoy son páginas HTML con `window.print()` y la franja `core/_franja_de_marca.html`, que pasa a ser este membrete.
