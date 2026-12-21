# Pestanas

Pestañas para cambiar entre vistas de una misma sección (IoT: Monitoreo, Comandos, Mantenimiento).

## Reglas
- **Las pestañas cambian de vista; nunca filtran.** Lo que reduce una lista es un filtro (`BarraFiltros`).
- Alto `alto-control`. La activa va en negrita, en `texto`, con una raya inferior de 3 px en `org-principal`; las otras, en `estado-neutro`.
- Un grupo que abre un menú («Configuración ▾») va separado por una raya vertical y tiene el mismo aspecto que sus hermanas.
- Si no entran, la fila se desplaza de costado; nunca pasa a dos renglones.
- `role="tablist"`, cada pestaña con `role="tab"` y `aria-selected`.

## Selector de período
El período de una consulta (1 h, 6 h, 24 h, 7 días, 30 días) usa `Opciones` compactas (`opciones compactas`), junto a lo que afecta (el título «Sensores»), no en una fila suelta.

En el repo: `.tabs` y `.tab` existen; la activa pasa de texto de color a raya inferior.
