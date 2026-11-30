# QA-05 · Bordes sin prueba, un segundo caso en dinero y stock, y aserciones que faltan

Estado: pendiente | App: contabilidad, produccion, inventario, compras, comercial, maestros (solo pruebas) | Rama: feature/qa-05-bordes-y-aserciones | Ronda: «QA 1» (D-NN-qa)

Depende de: QA-01 (para no mezclar con la etiqueta de migración). Si no está en `main`, frená.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo que necesitás no está en «Leer», frená (L9).

**Qué resuelve.** Hallazgos H-08, H-11 y H-06. Es una tarea **solo de pruebas**: si una prueba nueva encuentra un error real en el código, frená y avisá, no lo arregles acá.

- **H-08.** Dos errores introducidos a mano sobrevivieron: (1) `contabilidad/servicios/ejercicios.py` (~línea 167, función interna `necesita_apertura` de la simulación del libro): el informe cambió `hoy > abierto["cierre"]` por `>=` y ninguna prueba lo notó; la comprobación real (`_necesita_apertura`, ~línea 261) sí está probada. (2) `produccion/servicios/siembras.py` (~línea 917, `_partes_de_salida`): `cantidad >= disponibles[lote_id]` cambiado a `>` y nadie lo notó (un lote que queda exactamente en cero con faltante se descontaría de otro lote). Las líneas son del commit `ef9216d`; verificá que sigan donde dice el informe.
- **H-11.** De los 19 errores detectados, 10 los detectó una sola prueba (borde de importe negativo de −$1 en `asientos.py`, vencimiento del ejercicio en la apertura real, descuento de $1 más que el stock en `stock.py`, cantidad cero en `stock.py`, entrega ya saldada en `cobranza.py`, día límite de vencimiento en `vencimientos.py`, merma de 1 unidad de más y de cantidad cero en `mermas.py`, descuento de 1 de más en `camara.py`, máximo de sensor con igualdad en `iot/servicios/lecturas.py`).
- **H-06.** Unas 240 pruebas no tienen aserción directa; de 5 revisadas, 2 no comprueban lo que su nombre promete, por ejemplo `test_regla_4_cambiar_solo_el_nombre_no_advierte` (`maestros/tests/test_prod_mod_sct.py`).

## Casos de uso incluidos

Ninguno nuevo (se prueban reglas de casos de uso existentes: CON-ABR-EJE o el que corresponda a `ejercicios.py`, PROD-REG-… de `siembras.py`, etc.; citá el que ya figura en el docstring de las pruebas vecinas).

## Leer

- Hallazgos: `docs/informes/informe_qa_2026-11-27.md` (H-06, H-08, H-11 y la tabla «Pruebas de mutación»).
- Código a leer: los servicios nombrados y las pruebas vecinas a cada borde (para imitar nombres y fábricas).
- Reglas: .claude/rules/pruebas.md (nombres, docstring con la fuente exacta; **nunca borres ni debilites una prueba existente**).

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Dependencias nuevas: ninguna. **Código de producción: no se toca**, salvo el cambio temporal del paso 2 de cada grupo, que se revierte.
- Permitido tocar: archivos de `*/tests/` de las apps nombradas (pruebas nuevas en archivos nuevos `test_qa_bordes_<app>.py`, o agregadas al final del archivo de pruebas del caso de uso; nunca modificar una prueba existente, salvo **agregarle** una aserción en el grupo H-06).
- Fuera de alcance: los hallazgos no mencionados; reorganizar pruebas.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **H-08, una prueba por borde.** (1) El día exacto de cierre del ejercicio, en el resumen/simulación del libro: con `hoy` igual a la fecha de cierre, el ejercicio sigue abierto (no necesita apertura); con `hoy` un día después, sí. (2) El consumo exacto de un lote con faltante: el lote que queda en cero absorbe el faltante y no se descuenta de otro lote. **Demostralo:** hacé el cambio del error en el código (`>=` por `>` en el caso (2), `>` por `>=` en el (1)), corré la prueba nueva y mostrá que **falla**; revertí y mostrá con `git diff` que el código quedó igual.
2. **H-11, segundo caso.** Para los bordes de dinero y stock (asiento de −$1, descuento de $1 más que el lote, cantidad cero, entrega saldada, merma de 1 de más y cero, cámara), agregá una **segunda prueba que llegue por otro camino** (por ejemplo, por la vista en vez del servicio, o desde otro servicio que lo llama, o con otro valor límite: $0,01 de más), con nombre y docstring según `.claude/rules/pruebas.md`. Mismo método de demostración que en el paso 1, **de uno por vez y revirtiendo cada cambio**. Si un borde ya tiene dos pruebas independientes, decilo y salteálo.
3. **H-06, aserciones.** Buscá con Grep las pruebas llamadas `*no_advierte*`, `*no_hace_nada*`, `*no_bloquea*`, `*sin_efecto*` y las que no tienen ninguna aserción (un script temporal fuera del repo con `ast` que cuente `assert*` y `with self.assertRaises`; no lo subas). **Agregá** la aserción del resultado donde falte (por ejemplo, que el resultado no traiga advertencias). No cambies lo que la prueba ya comprueba. Si agregar la aserción hace fallar la prueba, frená y mostralo: puede ser un error real.
4. **Lista.** En el «Cierre», la lista de las pruebas sin aserción directa que **no** tocaste, con una línea por cada una, para que el estudiante decida.

## Hecho cuando

- Cada borde de H-08 tiene su prueba, que falla con el error introducido y pasa con el código real.
- Cada borde de dinero y stock de H-11 tiene al menos dos pruebas distintas, o está anotado por qué no.
- Las pruebas llamadas «no_advierte», «no_hace_nada», «no_bloquea» comprueban su resultado.
- El `git diff` del código de producción está vacío.
- Comando de pruebas: `python manage.py test contabilidad.tests produccion.tests inventario.tests compras.tests comercial.tests maestros.tests iot.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion` (es largo: corré primero solo los módulos tocados; esta línea la corre el CI en el PR).

## Verificación a mano (la completa Claude Code al cerrar)

## Cierre (la completa Claude Code al cerrar)
