# BloqueTitulo

Bloque de color con la miga, el título de la pantalla y, a la derecha, las acciones o un solo dato útil.

## Reglas
- Fondo `org-acento`, texto blanco, esquina `radio-hoja-grande` con la inferior izquierda en `radio-hoja-grande-punta`, y la hoja de fondo al 12 %.
- Miga en 14 px negrita al 90 %; título en `titulo-pantalla` (32 px), **siempre en la letra del texto**, aunque lleve un código.
- A la derecha: la acción principal (fondo `superficie-interna`, texto `org-principal`) y «Más acciones» (borde blanco), o un dato útil («6 pendientes»), o el control de contexto (invernadero). Nunca repite lo que se ve abajo.
- **Nada de estados acá**: el estado de una ficha va en `DatosFicha`.
- En el celular: 24 px, sin acciones (van al pie del contenido).

En el repo: `.page-h` y `.crumb` existen; pasan a bloque de color.
