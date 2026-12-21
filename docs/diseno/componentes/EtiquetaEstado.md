# EtiquetaEstado

Etiqueta en píldora con el estado de algo, en el color de su significado.

## Colores
| Clase | Significa | Ejemplos |
|---|---|---|
| `status-danger` | Está mal ahora | Vencida, fuera de rango, rechazada con problema |
| `status-warn` | Tiene un plazo o un atraso | 1 día de atraso, vence mañana |
| `status-neutral` | Espera una acción, sin plazo inmediato | Por aprobar, Parcialmente recibida, Rechazada |
| `status-ok` | Terminado o dentro de lo esperado | Recibida, Pagada, En línea |

## Reglas
- `alto-etiqueta` (28 px), `etiqueta-estado` (14 px, negrita), sin cortar el texto.
- El texto siempre dice el estado: el color nunca va solo.
- **En una ficha, el estado va arriba de los datos, con su color** (ver `DatosFicha`), nunca dentro del bloque del título, donde no puede llevar su color ni asegurar el contraste.
- En una tabla, el estado va en la última columna, ajustada a su contenido.

En el repo: `.status-badge` con `.status-danger`, `.status-warn`, `.status-neutral`, `.status-ok` ya existen; crecen de 12 a 14 px.
