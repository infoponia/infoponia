# QA-08 · Pruebas de carrera donde ninguna prueba nota que falte un bloqueo de fila

Estado: **bloqueada** (falta la lista por archivo; ver «Paso 0») | App: produccion, iot, comercial, compras, inventario (solo pruebas) | Rama: feature/qa-08-<app>-pruebas-de-carrera | Ronda: «QA 1» (D-NN-qa)

Depende de: — (conviene tras QA-05). **Se hace una app por PR** (QA-08a produccion, QA-08b iot, QA-08c comercial, QA-08d el resto): 347 llamadas a `select_for_update` en 73 archivos no entran en una sesión.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo que necesitás no está en «Leer», frená (L9).

**Aclaración de numeración.** El informe la llama «QA-06» y «H-12» (que no figura en su tabla de hallazgos). Acá es **QA-08** (D-NN-qa, punto 1).

**Qué resuelve.** Hallazgo H-12. El informe quitó, archivo por archivo, el `select_for_update` de los 73 archivos que lo usan y corrió las pruebas de concurrencia de cada app:

| App | Archivos | Llamadas | Archivos que ninguna prueba nota | Llamadas sin vigilancia |
|---|---|---|---|---|
| comercial | 21 | 141 | 15 | 88 |
| compras | 12 | 47 | 6 | 13 |
| contabilidad | 3 | 5 | 1 | 1 |
| core | 1 | 12 | 0 | 0 |
| inventario | 7 | 29 | 1 | 2 |
| iot | 12 | 53 | 11 | 50 |
| maestros | 7 | 15 | 1 | 3 |
| produccion | 10 | 45 | 10 | 45 |
| **Total** | **73** | **347** | **45** | **202** |

No prueba que falte un bloqueo: prueba que, si alguien lo borrara por error, ninguna prueba de concurrencia lo notaría. Limitaciones del informe: solo corrió las pruebas de concurrencia de la **misma app** (una prueba de otra app podría vigilar un archivo y no se contó), y la unidad es el archivo, no cada llamada. **La lista de cuáles son esos 45 archivos no está en el informe.**

## Casos de uso incluidos

Los de los servicios que mueven stock o saldos (se fija en el Paso 0).

## Leer

- Hallazgo: `docs/informes/informe_qa_2026-11-27.md` («Bloqueos de fila») y D-NN-qa (puntos 1 y 9).
- Patrones: `docs/patrones/bloqueos.md` y `docs/patrones/stock.md`.
- Pruebas a imitar: una de concurrencia de cada app (por ejemplo `iot/tests/test_mantenimiento_manual_concurrencia.py` y las de `inventario` y `compras`): dos hilos, `TransactionTestCase`, `@tag("concurrencia")`.
- Reglas: .claude/rules/pruebas.md (etiquetas; **excepción para esta tarea:** podés quitar `select_for_update` en el árbol de trabajo para demostrar que la prueba falla, con el permiso expreso del estudiante en D-NN-qa punto 9).

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Dependencias nuevas: ninguna. **Código de producción: no se toca** (el bloqueo se quita temporalmente y se devuelve).
- Permitido tocar: archivos nuevos `<app>/tests/test_<tema>_concurrencia.py` con `@tag("concurrencia")`.
- Fuera de alcance: agregar bloqueos que falten (si una prueba demuestra una carrera real, frená y avisá); las llamadas ya vigiladas.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

0. **Paso 0: la lista.** Pedile al estudiante (`PASOS_manuales.md`, E) el detalle por archivo que Agustín tiene del experimento. Si no lo tiene, repetí el experimento **solo para la app de este PR**: para cada archivo con `select_for_update`, quitá las llamadas del archivo (en el árbol de trabajo), corré las pruebas de concurrencia de esa app y anotá si alguna falla; **devolvé el archivo** y confirmalo con `git diff` vacío. Armá la tabla «archivo, llamadas, ¿alguna prueba lo nota?» y mostrásela al estudiante, **con prioridad** para los servicios que mueven stock o saldos de dinero.
1. **Elección.** Con el estudiante, elegí los archivos de este PR: los de stock y saldos primero. Una prueba de carrera por servicio que hoy figura sin vigilancia, no por cada llamada.
2. **Pruebas primero.** Por servicio elegido, una prueba de carrera de dos hilos: el segundo hilo intenta la misma operación mientras el primero la tiene abierta; el resultado correcto es que no se pierde ni se duplica nada (stock, saldo, numeración). Corrélas con el bloqueo puesto: tienen que pasar. Esperá la revisión.
3. **Demostrar que vigilan.** Por cada prueba nueva, quitá el bloqueo del servicio (en el árbol de trabajo), corré solo esa prueba, mostrá que **falla**, y devolvelo. Al final mostrá `git diff` sin cambios de código de producción. Si una prueba pasa sin el bloqueo, no sirve: rehacela o decí por qué no puede probarse.

## Hecho cuando

- Cada servicio elegido tiene su prueba de carrera, que falla sin el bloqueo y pasa con él.
- El `git diff` de código de producción está vacío.
- Comando de pruebas: `python manage.py test <app>.tests --tag concurrencia` (sin `--parallel`).

## Verificación a mano (la completa Claude Code al cerrar)

## Cierre (la completa Claude Code al cerrar)
