# Seccion

Tarjeta numerada para dividir un formulario largo en pasos que se ven todos juntos (Cliente, Entrega, Variedades).

## Reglas
- Número en un círculo de 32 px `org-principal` con texto blanco, y el título en `titulo-bloque`.
- Las secciones se apilan con `espacio-4` entre sí; todas a la vista, sin pasos ocultos ni «Siguiente».
- Va siempre con `ResumenLateral` a la derecha: es el patrón del formulario largo.
- Dentro, los campos siguen `Campo`; los que entran juntos, en una fila.

En el repo: `.sec`, `.sec-num`, `.sec-h` existen en «formularios por secciones»; verificar su marcado antes de cambiar estilos.
