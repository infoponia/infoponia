# DatosFicha

Primer bloque de una ficha: el estado con lo que falta, y los datos principales en tres columnas.

## Reglas
- **El estado va arriba de los datos**, con su `EtiquetaEstado` en color y una frase con lo que falta («Faltan 20 unidades por recibir.»). No va en el bloque del título.
- Datos en `kv`: **etiqueta y valor del mismo tamaño** (20 px); la etiqueta en peso normal y `texto-secundario`, el valor en negrita (`dato-ficha`). Tres columnas en escritorio, una en el celular.
- **Toda cifra derivada dice de dónde sale**, en una tercera línea en `texto-secundario` («Estimado en el pedido: $ 17.500,00»). Si no se puede explicar en una línea, no se muestra.
- Los valores largos pasan de renglón; nunca se cortan.

En el repo: `.kv` (`.k`, `.v`) existe en dos columnas y 14 px; pasa a tres columnas y 20 px. `.estado-ficha` es nuevo.
