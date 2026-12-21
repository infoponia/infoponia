# EstadoVacio

Lo que se muestra en lugar de una lista, una tabla o un bloque que no tiene datos.

## Reglas
- **Dice qué falta y qué hacer** (`.claude/rules/interfaz.md`, «Oraciones y mensajes»): «No hay entregas por cobrar. Cuando se concrete una entrega de suministro, aparece acá.»
- Título en `titulo-zona` y explicación en `texto-secundario`, centrados, dentro de la tarjeta donde iría el contenido.
- La forma de gota con el ícono, en `org-principal-suave`, es la única decoración permitida dentro del contenido.
- Un botón solo si hay algo útil para hacer (por ejemplo, «Planificar siembra»), y como secundario.
- **Con filtros activos**, dice que no hay resultados para esos filtros y ofrece «Quitar filtros», sin decir que no hay datos.
- Casos con texto propio: un invernadero sin Sistema IoT, una contabilidad no iniciada, una cuenta sin invernaderos asignados.

En el repo: `.empty` y `.vacio` existen; se unifican en `.empty`.
