# BarraSuperior

Barra arriba del contenido: la fecha (o el saludo en el Inicio) a la izquierda; la campana y la cuenta a la derecha.

## Reglas
- 64 px de alto, sobre `fondo-pagina`, fija al desplazar.
- Izquierda: la fecha en `titulo-zona`. En el Inicio, el saludo en dos líneas: «**Buenas tardes, Laura**» (20 px) y «**Gerente** · sábado 12 de diciembre» (16 px).
- Campana: botón redondo de `alto-toque-minimo` con `aria-label`; un punto rojo si hay alertas nuevas, con la cantidad en el nombre accesible.
- Cuenta (`acct`): avatar `org-marca` con iniciales, nombre y rol legibles, y flecha. Abre el menú de la cuenta.
