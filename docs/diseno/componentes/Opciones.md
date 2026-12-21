# Opciones

Grupo de dos o tres botones excluyentes, todos a la vista, para elegir uno («Envío» o «Retiro en invernadero»).

## Cuándo usarlo
- Con dos o tres opciones cortas que conviene ver juntas. Con cuatro o más, o con textos largos, va un `Selector`.
- Cada opción es un `<button aria-pressed>` dentro de un grupo con `role="group"` y `aria-labelledby` apuntando a la etiqueta.

## Cómo se ve
- `alto-control`, `radio-control`, borde `borde-control` sobre `superficie-interna`.
- La elegida: borde de 2 px `org-principal`, fondo `org-principal-suave` y texto en negrita. No depende solo del color: cambia el grosor del borde y del texto.
- Los textos entran en una línea; si no entran, se acortan («Envío» en vez de «Envío a domicilio»).

## Lo que provee quien lo usa
La etiqueta, las opciones y cuál está elegida.
