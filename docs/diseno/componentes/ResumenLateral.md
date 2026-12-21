# ResumenLateral

Columna a la derecha de un formulario largo que se completa mientras se carga, con la acción al pie.

## Reglas
- `ancho-resumen` (300 px), fijo al desplazar (`position: sticky`), borde izquierdo de 4 px en `org-principal`.
- Orden: título «Resumen» y «Se actualiza mientras cargás.»; los datos elegidos (cliente, entrega); cada línea con su cálculo («20 × $ 1.200,00») y su subtotal; el total en `cifra-grande`; «Qué va a pasar»; el `Aviso` si hay; la acción principal y «Cancelar», a todo el ancho.
- **Un solo tipo de resumen por pantalla:** sin «Revisar» ni ventana extra. Lo que se confirma es lo que se ve.
- Solo en formularios largos. En los cortos repetiría los mismos datos: no va (ver `QueVaAPasar`).
- En el celular, el resumen baja debajo del formulario con la acción al final.
- Los montos no se cortan: el nombre pasa de renglón y el monto queda entero a la derecha.

En el repo: `.with-aside` y `.recap` existen (Nueva compra-venta, suministro); se unifica en ellas el criterio.
