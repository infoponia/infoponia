# LineaTiempo

Vista de Órdenes de trabajo (Producción) que muestra el ciclo de cada lote por etapas, con sus órdenes en la fecha en que caen.

## Reglas
- Una fila por lote, agrupadas por invernadero. La cabecera de grupo dice cuántos lotes activos hay y la ocupación («148 de 240 agujeros»).
- A la izquierda, el código y la variedad del lote; debajo, las plantas y los sectores. **Sin colores delante del lote:** el lote no tiene un color propio.
- Cada tramo lleva su etapa escrita y su color: `etapa-germinacion` (celeste agua), `etapa-crecimiento` (verde hoja), `etapa-floracion` (lila), `etapa-fructificacion` (terracota) y `etapa-maduracion` (dorado). Cada etapa tiene un tono distinto (validado el 17/12/2026): el par más parecido da ΔE 16,9 (CIEDE2000) con visión normal y 7,7 con daltonismo rojo-verde. Igual, nunca va el color solo: el nombre está escrito en el tramo o en la leyenda.
- Las órdenes son círculos: en `texto` las que están a realizar y en `estado-critico` las vencidas. Cada uno tiene su nombre accesible («Cosecha vencida · 11/12») y abre la orden.
- La raya de «Hoy» atraviesa todas las filas.
- Debajo, la leyenda completa.
- Tocar un tramo abre la ficha del lote.
- **En el celular** no hay línea de tiempo: el Capataz ve la lista «Hoy» (`TareaCampo`).
- Es una vista alternativa de la lista: «Lista» y «Línea de tiempo» son `Pestanas`.

**Costo:** es rojo: es una vista nueva de Órdenes de trabajo, sin caso de uso de la lista (D-01-ui, punto 11). Antes de implementarla, verificar qué fechas de etapa guarda hoy el lote para dibujar los tramos pasados.
