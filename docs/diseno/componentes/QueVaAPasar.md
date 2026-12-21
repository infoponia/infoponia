# QueVaAPasar

Lista de consecuencias que va antes del botón: lo que el formulario no muestra.

## Reglas
- Título «Qué va a pasar» en `titulo-zona`; lista con viñetas simples. Sin íconos: los íconos quedan para los avisos.
- Solo lo que no se ve en el formulario: lo calculado («211 → 199 plantas»), a qué afecta, qué no cambia. No repite los datos cargados.
- Si algo no se puede deshacer, va después en un `Aviso` de atención.
- Es el cierre del **formulario corto**, que no lleva resumen lateral. En el formulario largo, la misma lista va dentro del `ResumenLateral`; en una acción con consecuencias, dentro de la `Ventana`.

## Criterio de confirmación (D-01-ui, punto 7)
| Caso | Cómo se confirma |
|---|---|
| Formulario largo (líneas que se agregan o varias secciones) | `ResumenLateral` en vivo con la acción al pie |
| Formulario corto | Sin resumen: `QueVaAPasar` antes del botón |
| Acción de pocos campos con consecuencias | `Ventana` |
| Formulario corto sin consecuencias | Se guarda directo y se avisa con el aviso breve |
