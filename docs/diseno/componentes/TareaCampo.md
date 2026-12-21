# TareaCampo

Tarjeta de una orden de trabajo del día en el celular de campo, con su acción, y la grilla de registros debajo.

## Reglas
- Una tarjeta por orden, ordenadas por urgencia: primero las vencidas.
- Ícono de la tarea en una burbuja con forma de gota (`org-principal-suave`).
- Título en 20 px con el tipo y el lote («Cosecha · L-2»); debajo, en una línea, la variedad, el sector y las plantas.
- **Vencida:** borde de 2 px en `estado-critico-borde` y «Vencida ayer» con un reloj en `estado-critico`.
- Botón principal de `alto-accion-campo` (56 px) a todo el ancho, con el verbo de la tarea («Concretar cosecha»).
- **Registros:** tres accesos de 88 px de alto («Registrar aplicación», «Registrar merma», «Registrar evento»), con ícono y texto, borde `borde-control`.
- Pensado para guantes o manos mojadas: nada que se toca mide menos de 44 px, y las acciones principales miden 56.
