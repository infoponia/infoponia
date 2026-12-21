# Boton

Botón de acción en píldora: principal (`btn btn-primary`), secundario (`btn btn-ghost`) y crítico (`btn btn-danger`), en tres alturas.

## Cuándo usarlo
- **Principal:** la acción que completa la pantalla o la ventana. Uno solo por zona. Fondo `org-principal`, texto blanco.
- **Secundario:** «Cancelar», «Volver» y las acciones que acompañan. Borde de 1,5 px en `org-principal` sobre `superficie-interna`. Nunca con aspecto de enlace.
- **Crítico:** solo el botón final de una acción destructiva (anular, dar de baja, rescindir), dentro de la ventana de confirmación. Fondo `estado-critico`.
- **De ícono** (`icon-btn`): acción repetida en cada fila (quitar). Lleva `aria-label` con el verbo y el objeto: «Quitar Lechuga Criolla».

## Medidas
- `alto-control` (48 px) en formularios y ventanas; `btn-sm` = `alto-toque-minimo` (44 px) para acciones dentro de una tarjeta («Cambiar»); `btn-campo` = `alto-accion-campo` (56 px) para la acción principal del celular de campo.
- Nada que se toca mide menos de 44 px.

## Texto
- Verbo en infinitivo + objeto: «Registrar merma», «Anular cobro». Sin punto final, mayúscula solo en la primera palabra.
- Mientras se envía: el mismo verbo en gerundio con puntos suspensivos («Registrando…») y el botón desactivado.
- «Cancelar» y «Volver» van solos cuando está claro qué se cancela o adónde se vuelve.

## Orden
- En una fila de acciones, la principal primero (izquierda) en los formularios; en las ventanas, a la derecha y la secundaria a su izquierda.
- Dentro del bloque del título (`page-h`), el principal va con fondo `superficie-interna` y texto `org-principal`; el secundario, con borde blanco.

## Lo que provee quien lo usa
El texto, el tipo (principal, secundario o crítico), el tamaño y, si es de ícono, el `aria-label`.

En el repo: `.btn`, `.btn-primary`, `.btn-ghost`, `.btn-danger`, `.btn-sm`, `.btn-block` ya existen en `core/static/core/css/infoponia.css`; `.btn-danger` pasa de borde rojo a fondo rojo. `.btn-campo` e `.icon-btn` con estas medidas son nuevos.
