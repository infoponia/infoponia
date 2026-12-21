# Tabla

Tabla de datos para listas y para cargar líneas (variedades, insumos).

## Alineación
- **Texto a la izquierda, números (montos, cantidades) a la derecha**, y cada encabezado alineado con su columna. Nada centrado.
- Fechas y códigos en letra de cifras (`mono`).

## Márgenes
- La tabla va al ras de su tarjeta (`card flush`). La primera y la última columna llevan `espacio-6` (24 px) hacia el borde, igual que el relleno de la tarjeta.
- La última columna se ajusta a su contenido (`ajustar`), para que el espacio sobrante no quede a la derecha.

## Filas
- Un solo camino a la ficha: **el código es el enlace**. Sin botones «Ver» o «Revisar» que lleven al mismo lugar, y sin columna de acciones para eso.
- Los nombres largos pasan a un segundo renglón; nunca se cortan.
- Segunda línea de una celda en `sub2` (14 px, `texto-secundario`).

## Tablas con campos
- La fila se alinea arriba (`tr.con-campos`): **todos los controles van en la misma línea** y las ayudas («Disponible», «Último: …») debajo, a la misma altura entre sí. Las celdas de texto llevan `alinear-texto`; las de una sola línea, `alinear-linea`.
- Quitar una línea: botón de ícono con `aria-label` («Quitar Lechuga Criolla»).

## En el celular
Cada fila pasa a una tarjeta (ver `ListaCelular`); nunca una tabla que se desplaza de costado.

En el repo: `.data-table`, `.tablewrap`, `.right`, `.sub2` existen. Nuevos: `.ajustar`, `.con-campos`, `.alinear-texto`, `.alinear-linea`.
