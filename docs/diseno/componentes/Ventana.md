# Ventana

Ventana de confirmación para una acción de pocos campos con consecuencias que no se ven en el formulario (anular, cancelar, dar de baja, rescindir, cerrar con faltante, aprobar).

## Estructura
- Título en `titulo-bloque` con el verbo y el objeto («Anular el cobro COB-0001»); debajo, una línea que identifica lo que se toca.
- Cuerpo en este orden: «Qué va a pasar» (viñetas); el detalle técnico plegado (`details`, por ejemplo el contraasiento); el motivo; el `Aviso` de atención; las casillas de acuerdo.
- Pie con borde superior: «Volver» (secundario) y la acción a la derecha. El botón final es **crítico** (`btn-danger`) solo si la acción es destructiva; si no, principal.
- Dos tamaños: `ancho-ventana` (640 px) con consecuencias, `modal simple` (480 px) para dar de baja, reactivar o quitar una foto.
- En el celular: pantalla entera, con los botones fijos abajo.

## Accesibilidad
`role="dialog"`, `aria-modal="true"`, `aria-labelledby` al título; el foco entra al primer control y vuelve al botón que la abrió; Escape equivale a «Volver». **La ventana va fuera del contenido que se vuelve inerte**: hoy `#ventana-confirmar` queda dentro de `main` en `comercial/contratos/cancelar.html` y `inventario/variedades/resumen.html` (bitácora, 16/12).

En el repo: `.modal` (`.acts`), `.ov` y `.scrim` existen; `.modal` toma la esquina de hoja, `sombra-ventana` y el `velo`.
