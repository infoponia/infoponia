# Selector

Desplegable propio (no el nativo) para elegir uno entre muchos: el lote, la causa, el invernadero, la dirección.

## Reglas
- **Cerrado muestra lo justo para elegir: código y nombre** («L-1 · Lechuga Criolla»). El resto (etapa, plantas, sectores) va debajo como ayuda (`hint`).
- **Un nombre largo pasa a un segundo renglón y el control crece; nunca se corta.** Caso extremo probado: cultivo de 40 letras y variedad de 50 (`maestros/models.py`).
- Abierto, cada opción va en dos renglones: en negrita lo que se ve cerrado, debajo el detalle en `secundario`. La elegida lleva fondo `org-principal-suave` y una marca (no solo color).
- La lista abierta usa `superficie`, borde `borde`, `sombra-desplegable` y 14 px de radio.
- Con dos o tres opciones cortas, usar `Opciones`.

## Accesibilidad
Botón con `aria-haspopup="listbox"` y `aria-expanded`; lista con `role="listbox"`; opciones con `role="option"` y `aria-selected`. Flechas para moverse, Intro para elegir, Escape para cerrar.

## Lo que provee quien lo usa
La etiqueta, las opciones (código, nombre y detalle) y la elegida.

En el repo: `.dd`, `.dd-boton`, `.dd-lista`, `.dd-opcion` ya existen como desplegable propio; se cambian medidas y colores.
