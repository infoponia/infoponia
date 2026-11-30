# QA-01 · Higiene de pruebas (etiqueta de migración y contadores de cinco dígitos)

Estado: pendiente | App: core, comercial (solo pruebas) | Rama: feature/qa-01-higiene-de-pruebas | Ronda: «QA 1» (D-NN-qa)

Depende de: — (ninguna).

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo que necesitás no está en «Leer», frená (L9).

**Qué resuelve.** Hallazgos H-07 y H-02 del informe (`docs/informes/informe_qa_2026-11-27.md`). Cambios de minutos, **sin código de producción**.

- **H-07 (abierto).** `MigracionEmailTests` (`core/tests/test_usr_ini_ses.py`, clase `TransactionTestCase` que vuelve el esquema atrás y adelante) no lleva `@tag("migracion")`, como pide `.claude/rules/pruebas.md`. Hoy corre en la tanda paralela del CI y sus dos pruebas tardan unos 42 s cada una.
- **H-02 (resuelto en parte).** Las tres pruebas que exigían códigos de cuatro dígitos (`OT-\d{4}` en `comercial/tests/test_prod_asg_stk.py`, `COB-\d{4}` en `test_com_reg_cbr.py` y `test_modelos_cobranza.py`) ya aceptan `\d{4,5}` (cambio posterior al informe). Falta cambiarlas a `\d{4,}`: con `{4,5}` fallarían igual al llegar a 100000, y el código de producción ya admite más dígitos (formatea con `:04d`).

## Casos de uso incluidos

Ninguno: es mantenimiento de pruebas.

## Leer

- Hallazgos: `docs/informes/informe_qa_2026-11-27.md` (H-02 y H-07) y D-NN-qa (punto 1).
- Reglas: .claude/rules/pruebas.md (en particular las etiquetas `migracion` y `concurrencia`).
- Código a leer: la clase `MigracionEmailTests` y sus importaciones; las tres líneas con `assertRegex(... \d{4,5} ...)`.

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Dependencias nuevas: ninguna.
- Permitido tocar: `core/tests/test_usr_ini_ses.py` (importar `tag` de `django.test` y decorar la clase), `comercial/tests/test_prod_asg_stk.py`, `comercial/tests/test_com_reg_cbr.py`, `comercial/tests/test_modelos_cobranza.py`.
- Fuera de alcance: cambiar lo que prueban; tocar código de producción; debilitar o borrar ninguna prueba.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Etiqueta.** Agregá `@tag("migracion")` a `MigracionEmailTests` (y el `import` de `tag`, sin sacar los que ya hay). — pruebas: `python manage.py test core.tests.test_usr_ini_ses --keepdb --parallel --exclude-tag migracion` ya no la corre, y `python manage.py test core.tests.test_usr_ini_ses --tag migracion` (sin `--parallel`) la corre y pasa.
2. **Contadores.** Cambiá las tres expresiones `\d{4,5}` por `\d{4,}` y actualizá el comentario de cada una a «cuatro dígitos o más (la numeración pasa de 9999 en una base reutilizada con `--keepdb`)». — pruebas: los tres archivos.
3. **Búsqueda de lo mismo en otros lados (solo informar).** Buscá con Grep en `*/tests/` otras expresiones que fijen el ancho de un contador (`\d{4}`, `\d{3}`, `:04d` dentro de un `assertRegex` o de un `assertEqual` sobre un código) y otras clases `TransactionTestCase` sin `@tag`. No las cambies: anotá la lista en el «Cierre» para que el estudiante decida.

## Hecho cuando

- `MigracionEmailTests` lleva `@tag("migracion")` y pasa con `--tag migracion`.
- Las tres expresiones aceptan `\d{4,}` y sus pruebas pasan.
- Ninguna otra prueba cambió.
- Comando de pruebas: `python manage.py test core.tests.test_usr_ini_ses comercial.tests.test_prod_asg_stk comercial.tests.test_com_reg_cbr comercial.tests.test_modelos_cobranza --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion` y, aparte y sin `--parallel`, `python manage.py test core.tests.test_usr_ini_ses --tag migracion`.

## Verificación a mano (la completa Claude Code al cerrar)

## Cierre (la completa Claude Code al cerrar)
