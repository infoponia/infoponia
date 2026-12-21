# BarraFiltros

Fila única para reducir una lista, y la paginación debajo de la tabla.

## Reglas
- **Todo lo que reduce una lista es un filtro, también el estado.** Sin pestañas ni chips que hagan de filtro: las pestañas cambian de vista, no filtran.
- En una sola fila: la búsqueda (ocupa el resto), **hasta dos filtros** a la vista («Estado: Todos», «Invernadero: Todos») y el resto en «Más filtros», con la cantidad de filtros activos en un círculo `org-principal`.
- Cada filtro dice su nombre y su valor actual. Nunca pasa a dos renglones; si no entra, el filtro va a «Más filtros».
- Paginación siempre visible: «Mostrando 1 a 8 de 23 órdenes» a la izquierda y las páginas a la derecha; la actual en `org-principal`. Botones de `alto-toque-minimo`.
- En el celular: «Buscar» y un botón «Filtros» con la cantidad activa; las páginas como «Anterior», «Página 1 de 3», «Siguiente».

En el repo: `.filters` y `.pager` existen; `.filtro` es nuevo.
