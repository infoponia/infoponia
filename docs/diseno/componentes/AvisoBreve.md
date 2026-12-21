# AvisoBreve

Aviso que aparece arriba a la derecha (abajo, a todo el ancho, en el celular) después de una acción, con el resultado.

## Reglas
- **Primero el resultado, con el objeto adelante y sin «nosotros»:** «Merma registrada: 12 plantas de L-1.», «Reclamo RCL-0003 emitido. Se le envió un correo al proveedor.» (`.claude/rules/interfaz.md`, «Avisos breves y confirmaciones»).
- **Correcto:** ícono de tilde y borde izquierdo en `estado-correcto`, `role="status"`. Se va solo a los 10 segundos, con una barra que muestra el tiempo; se detiene al pasar el puntero o al tomar el foco.
- **Con error:** ícono de alerta y borde en `estado-critico`, `role="alert"`. **No se va solo**: dice qué pasó, qué quedó hecho y cómo seguir.
- Botón para cerrar de `alto-toque-minimo`.
- Uno a la vez. No reemplaza a un `Aviso` de atención: lo que hay que leer antes de actuar va en la pantalla, no en un aviso que desaparece.
- Con «Reducir movimiento», entra y sale sin animación.

En el repo: `.toast`, `.toast-icono`, `.toast-texto`, `.toast-cerrar`, `.toast-barra` y `.toast-error` existen (`core/static/core/js/infoponia.js`); el botón de cerrar pasa de 28 a 44 px.
