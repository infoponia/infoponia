# QA-06 · Matriz de trazabilidad: casos de uso, reglas y extensiones contra pruebas

Estado: pendiente | App: core (un comando de gestión) y docs | Rama: feature/qa-06-matriz-de-trazabilidad | Ronda: «QA 1» (D-NN-qa)

Depende de: — (ninguna). Conviene después de QA-05.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo que necesitás no está en «Leer», frená (L9).

**Aclaración de numeración.** El informe llama «QA-06» a dos cosas. Acá es **la matriz de trazabilidad (H-09)**; la prueba de carrera por servicio (H-12) es **QA-08** (D-NN-qa, punto 1).

**Qué resuelve.** Hallazgo H-09. Hoy se sabe por el nombre de las pruebas (`test_ext_<n><letra>`) que 365 de 432 extensiones (84 %) tienen prueba; 33 de las 67 restantes no aparecen en ningún lado, pero de 10 revisadas a mano, 3 estaban cubiertas con otro nombre. No se sabe cuántas faltan de verdad. Esta tarea arma una matriz que lo muestre y deja la lista corta para revisar a mano.

## Casos de uso incluidos

Ninguno: herramienta de calidad.

## Leer

- Hallazgo: `docs/informes/informe_qa_2026-11-27.md` (H-09 y criterio C1) y D-NN-qa (punto 1).
- Reglas: .claude/rules/pruebas.md («Nombres»: las pruebas llevan un docstring con la fuente exacta, caso de uso y regla o extensión).
- Código a leer: un caso de uso extendido de cada app en `docs/casos_de_uso/<app>/` para ver cómo se escriben las reglas y las extensiones; unos diez archivos de pruebas de distintas apps para ver cómo citan la fuente en el docstring; `core/management/commands/` para el estilo de los comandos.

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Dependencias nuevas: ninguna (solo biblioteca estándar: `ast`, `re`, `pathlib`).
- Archivos nuevos: `core/management/commands/matriz_trazabilidad.py` (solo lectura; no toca la base) con sus pruebas `core/tests/test_matriz_trazabilidad.py` (sobre una carpeta de ejemplo mínima dentro de la prueba, no sobre los documentos reales), y el resultado `docs/qa/matriz_trazabilidad.md` (carpeta nueva).
- Fuera de alcance: exigir la matriz en el CI; escribir las pruebas que falten (si aparecen faltas reales, son tareas nuevas que propone el estudiante); cambiar docstrings existentes.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Paso 0: los formatos.** Recorré los casos de uso (`docs/casos_de_uso/**`) y las pruebas y escribí en el informe: cómo se identifican una regla, una extensión y una postcondición en cada documento; cómo las citan los docstrings (código del caso de uso, «regla 5», «extensión 3a», «postcondición d», nombres de regla en texto); y cuántas pruebas no citan nada. Si los formatos no alcanzan para cruzarlos sin adivinar, **frená** y proponé qué agregar (L9).
2. **Pruebas primero.** `core/tests/test_matriz_trazabilidad.py`, con una carpeta de ejemplo armada en un directorio temporal (un caso de uso con 3 reglas y 2 extensiones y dos archivos de pruebas, uno con docstrings que citan y otro con el nombre `test_ext_1a_…`): el comando marca cuáles tienen prueba por docstring, cuáles solo por nombre y cuáles ninguna. Corrélas, mostrá que fallan y esperá la revisión.
3. **El comando.** `python manage.py matriz_trazabilidad` lee `docs/casos_de_uso/` y `*/tests/`, y escribe `docs/qa/matriz_trazabilidad.md` con: (a) por caso de uso, cada regla, extensión y postcondición con las pruebas que la citan (por docstring o por nombre) y cuántas son; (b) al final, la lista «Sin prueba que la cite», ordenada por app; (c) el total y el porcentaje, separando «por docstring» de «solo por nombre». Es una pista, no una prueba: lo dice en el encabezado.
4. **Corrida y revisión.** Corrélo y mostrá el resultado. Tomá las **diez** primeras de «Sin prueba que la cite» y revisalas a mano buscando en las pruebas de ese caso de uso: decí cuáles están cubiertas con otro nombre (y proponé el docstring que habría que agregar) y cuáles no. El resto de la lista queda para el estudiante.

## Hecho cuando

- El comando corre en menos de 60 s, no toca la base y es idempotente (dos corridas dan el mismo archivo).
- `docs/qa/matriz_trazabilidad.md` existe con las tres partes y la revisión de las diez.
- Comando de pruebas: `python manage.py test core.tests.test_matriz_trazabilidad --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`.

## Verificación a mano (la completa Claude Code al cerrar)

## Cierre (la completa Claude Code al cerrar)
