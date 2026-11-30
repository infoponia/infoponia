# QA-07 · Corridas semanales en orden aleatorio y con cobertura (informativas)

Estado: pendiente | App: CI | Rama: feature/qa-07-corridas-semanales | Ronda: «QA 1» (D-NN-qa)

Depende de: QA-02 (el workflow nuevo copia la base con el orden de Neon). Si no está en `main`, frená.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo que necesitás no está en «Leer», frená (L9).

**Qué resuelve.** Una vez por semana corre la suite en orden aleatorio (`--shuffle`) y con cobertura de ramas, y solo informa: no bloquea ningún PR. Es lo que habría detectado H-02 (contadores que pasaron de 9999) antes de que fallara en un PR.

## Casos de uso incluidos

Ninguno: infraestructura.

## Leer

- Hallazgo: `docs/informes/informe_qa_2026-11-27.md` (plan de tareas, punto 8) y D-NN-qa (punto 7).
- Código a leer: `.github/workflows/pruebas.yml` completo (tal como quedó después de QA-02) y `.claude/rules/pruebas.md`.
- Documentación a confirmar antes de escribir (no de memoria): la opción `--shuffle` de `manage.py test` de Django 5.2 (imprime la semilla y se puede repetir con `--shuffle <semilla>`) y su comportamiento con `--parallel`; la sintaxis `on.schedule.cron` y `workflow_dispatch` de GitHub Actions; `$GITHUB_STEP_SUMMARY`.

## Límites

- Crea modelos: ninguno. Migraciones: ninguna.
- Archivo nuevo: `.github/workflows/semanal.yml`. **No se toca `pruebas.yml`.**
- Dependencias: **`coverage` solo dentro de este workflow** (`pip install coverage` en un paso, con la versión fijada y verificada que exista), **no** en `requirements.txt` (permiso expreso del estudiante al aprobar D-NN-qa, punto 7).
- Fuera de alcance: umbrales de cobertura que hagan fallar; subir resultados a servicios externos; mutación.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Workflow.** Mismas variables, mismo servicio PostgreSQL (con `POSTGRES_INITDB_ARGS` de QA-02), mismas acciones y versiones que `pruebas.yml`, con `permissions: contents: read`. Disparadores: `schedule` (una vez por semana, un horario de baja actividad en UTC, con un comentario que lo traduzca a hora de Argentina) y `workflow_dispatch`.
2. **Tres tandas, como el CI normal.** (a) En paralelo, con `coverage run --branch` y `--shuffle`, excluyendo `concurrencia` y `migracion`; (b) concurrencia en serie; (c) migraciones en serie. Cada tanda imprime la semilla de `--shuffle`. Con `coverage combine`/`report` (confirmá en su documentación cómo se combina con `--parallel`) mostrá el total de líneas y de ramas en `$GITHUB_STEP_SUMMARY`.
3. **Informativo.** Que la corrida falle en rojo si falla una prueba (así GitHub avisa por correo), pero que **ningún** PR dependa de ella (no es un chequeo requerido). En el resumen, junto a la semilla, la línea para reproducir: `python manage.py test --shuffle <semilla> …`.
4. **Disparo de prueba.** Pedile al estudiante que la dispare a mano (`workflow_dispatch`, desde la pestaña «Actions») y revisá el log con él. Anotá cuánto tardó.

## Hecho cuando

- El workflow existe, se dispara a mano y por calendario, y muestra semilla y cobertura.
- `pruebas.yml` y `requirements.txt` no cambiaron.
- No hay comando de pruebas local: se comprueba con el disparo manual.

## Verificación a mano (la completa Claude Code al cerrar)

Pasos: disparar el workflow desde «Actions»; abrir el resumen; copiar la semilla y reproducir una tanda en local con `--shuffle <semilla>`.

## Cierre (la completa Claude Code al cerrar)
