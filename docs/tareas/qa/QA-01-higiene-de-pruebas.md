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

La tarea solo toca pruebas: no hay pantallas, roles ni estados, así que **no tiene paso de «navegador real»** ni datos que crear a mano. Lo único que hay que mirar son los dos comandos y el CI. Todo se corre en PowerShell, con el entorno virtual activo (`.venv\Scripts\Activate.ps1`).

**Precondición.** Estar en la rama `feature/qa-01-higiene-de-pruebas` con los cambios de esta tarea.

1. **La clase ya no corre en la tanda paralela.**
   - Corré: `python manage.py test core.tests.test_usr_ini_ses --keepdb --parallel --exclude-tag migracion`
   - Tenés que ver: `Found 47 test(s)`, `Ran 47 tests` y `OK`. Antes de la tarea eran 49: las 2 que faltan son las de `MigracionEmailTests`.
   - Si ves 49, la etiqueta no está puesta (revisá que la línea `@tag("migracion")` esté justo encima de `class MigracionEmailTests`).
2. **La clase corre sola, con la etiqueta.**
   - Corré: `python manage.py test core.tests.test_usr_ini_ses --tag migracion --noinput` (sin `--parallel`).
   - `--noinput` es porque el paso 1 dejó la base `test_infoponia` (con `--keepdb`) y Django pregunta si la recrea. Es una base de prueba: se puede recrear sin problema. Si preferís que te pregunte, sacá `--noinput` y contestá `yes`.
   - Tenés que ver: `Found 2 test(s)`, `Ran 2 tests` y `OK`. Tarda unos 3 a 4 minutos (es lo normal: vuelve el esquema atrás y adelante).
   - Después de este paso, la base de pruebas queda destruida. Para volver a usar `--keepdb` en lo que sigue, la primera corrida la va a crear de nuevo.
3. **Los tres contadores.**
   - Corré: `python manage.py test comercial.tests.test_prod_asg_stk comercial.tests.test_com_reg_cbr comercial.tests.test_modelos_cobranza --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`
   - Tenés que ver `OK`. (Con los cuatro módulos juntos, como pide el «Comando de pruebas», son 257 pruebas.)
4. **Que ninguna otra prueba cambió.** Corré `git diff --stat`: tienen que figurar los cuatro archivos de pruebas de «Permitido», con 5 líneas agregadas y 4 borradas en total entre los cuatro (el archivo de esta tarea, `docs/tareas/qa/QA-01-higiene-de-pruebas.md`, aparece aparte).
5. **En el CI, al abrir la PR** (en GitHub, pestaña «Checks»):
   - El paso de la tanda paralela (`--parallel --exclude-tag concurrencia --exclude-tag migracion`) ya no debe nombrar a `MigracionEmailTests`.
   - El paso `--tag migracion` ahora corre 2 pruebas más que antes (las de `MigracionEmailTests`) y tiene que quedar en verde.
   - La suma de la tanda paralela baja en 2 pruebas y su duración baja unos 84 s respecto de una corrida anterior.

**Qué cubre ya una prueba.** Los pasos 1 a 3 son las mismas pruebas que corrí yo (resultados en «Cierre»); los repetís para confirmarlo en tu máquina. Lo que **no** cubre ninguna prueba y solo se ve en el CI es el paso 5.

## Cierre (la completa Claude Code al cerrar)

**Qué se hizo.** Solo pruebas, sin código de producción, modelos, migraciones ni dependencias.

- **H-07.** `MigracionEmailTests` (`core/tests/test_usr_ini_ses.py`) lleva `@tag("migracion")` y el import de `tag` se sumó a `from django.test import …` sin sacar nada. La clase no deja de correr: el CI ya tiene un paso `--tag migracion` (`.github/workflows/pruebas.yml`, línea 83) y ahí cae ahora.
- **H-02.** Las tres expresiones `\d{4,5}` pasaron a `\d{4,}` y su comentario dice ahora «cuatro dígitos o más (la numeración pasa de 9999 en una base reutilizada con `--keepdb`)»: `comercial/tests/test_prod_asg_stk.py:367` (`OT-`), `comercial/tests/test_com_reg_cbr.py:88` y `comercial/tests/test_modelos_cobranza.py:179` (`COB-`).
- Lo que prueban no cambió y no se borró ni se debilitó ninguna prueba: el diff son 5 líneas agregadas y 4 borradas.

**Pruebas (M1).**

- `python manage.py test core.tests.test_usr_ini_ses comercial.tests.test_prod_asg_stk comercial.tests.test_com_reg_cbr comercial.tests.test_modelos_cobranza --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`: `Ran 257 tests in 29.395s`, `OK`.
- `python manage.py test core.tests.test_usr_ini_ses --tag migracion --noinput` (sin `--parallel`): `Ran 2 tests in 194.282s`, `OK`.
- Paso 1, aparte: `core.tests.test_usr_ini_ses --keepdb --parallel --exclude-tag migracion` corre 47 pruebas, `OK` (con la clase sin etiquetar serían 49).

**Diferencias con lo escrito en la tarea.** El segundo comando de «Hecho cuando» no trae `--noinput` y, si queda una base `test_infoponia` de una corrida con `--keepdb`, Django pregunta si la recrea y en una terminal sin teclado falla con `EOFError`. Lo corrí con `--noinput` (es una base `test_…`, D-101). Conviene agregar `--noinput` en el comando de la tarea o avisarlo (para `docs/temas_abiertos.md`).

**Paso 3: búsqueda de lo mismo en otros lados (solo informar; no cambié nada).**

*A. Anchos fijos de contador en `*/tests/` (`\d{4}`, `\d{3}`, `:04d` y `:03d`).* No hay ninguna otra expresión que fije el ancho de un código con contador:
- `\d{4}` aparece una sola vez, y es el año de una fecha (`maestros/tests/test_adm_mod_cfg_iot.py:439`, `\d\d/\d\d/\d{4}`), no un contador.
- `\d{3}` aparece una vez, dentro de `CODIGOS_INTERNOS` (`iot/tests/test_iot_cns_mnt.py:705`: `\bR\d{3}\b` y `\bD-\d{2,3}\b`), que detecta referencias de documentación en una pantalla, no contadores.
- `:04d` se usa en unas 30 aserciones del estilo `assertEqual(x.codigo, f"OT-{x.numero:04d}")`, más `assertIn` y `assertContains` (comercial, compras, iot, produccion; por ejemplo `comercial/tests/test_com_pct_sum.py:154`, `compras/tests/test_modelos.py:232`, `produccion/tests/test_prod_pnf_trn.py:490`). **No se rompen al pasar de 9999**: arman el esperado con el mismo formato que usa producción (`:04d` admite más dígitos), así que comparan igual con 4 o 5 dígitos. No las toqué.
- `:03d` / `:04d` en otros usos que no son contadores: `comercial/tests/fabricas.py:89` (patente de ejemplo `AB{n:03d}CD`), `iot/tests/test_iot_pnf_mnt.py:204` y `produccion/tests/test_prod_cns_bit.py:138` (textos de relleno).
- Las de `compras` (`f"PAG-{pago.pk:04d}"` y similares) usan el `pk` y no un campo `numero`; con ellas pasa lo mismo: arman el esperado con el formato de producción y valen con más de 4 dígitos.

*B. `TransactionTestCase` sin `@tag("concurrencia")` ni `@tag("migracion")`* (buscadas con un script que lee el árbol sintáctico, incluye las que heredan de una base compartida): **una sola**, `core/tests/test_usr_alt_usr.py:1326`, `UsrAltUsrInvitacionEnvioTests`. Prueba D-35 y D-14 (la invitación se envía después de confirmar la transacción del alta). Es `TransactionTestCase` porque `TestCase` envuelve todo en una transacción y no deja ver la diferencia. **No toca el esquema ni usa hilos**, así que ninguna de las dos etiquetas le cuadra tal como las define `.claude/rules/pruebas.md`: la regla «Etiquetas» (de QA-01) dice que toda `TransactionTestCase` lleva una de las dos. Para que decidas vos: (a) etiquetarla igual, (b) dejarla en la tanda paralela y precisar la regla («salvo las que no mueven el esquema ni usan hilos»), o (c) pasarla a `TestCase` con `transaction.on_commit` capturado (cambia lo que prueba: fuera de alcance acá).

**Verificación (CLAUDE.md, «Verificación»).**
- *Recorrido (`test_recorrido_<tema>.py`)*: no corresponde. «Permitido» solo deja tocar los cuatro archivos listados, la tarea no tiene pantallas, roles ni estados, y un archivo nuevo de pruebas sale de «Límites».
- *Migración*: la tarea no tiene; no hay `sqlmigrate`. La clase etiquetada, que mueve las migraciones de `core` 0003 y 0004, la corrí con `--tag migracion` y pasó.
- *Navegador real*: no corresponde (sin pantallas ni formularios).
- *Datos de la base de desarrollo*: no toqué ni borré nada. Solo se recreó la base de pruebas `test_infoponia` (con `--noinput`, D-101).

**Verifiqué:** que `MigracionEmailTests` ya no corre con `--exclude-tag migracion` (47 pruebas en el módulo, no 49) y sí con `--tag migracion` (2 pruebas, `OK`); que las tres pruebas de contadores pasan con `\d{4,}`; y que el diff son solo los cuatro archivos de «Permitido» (más este).

**Lo cubre una prueba:** las dos pruebas de `MigracionEmailTests` (el esquema vuelve atrás y adelante) y las tres aserciones de código con contador.

**No pude verificar:** (1) el paso `--tag migracion` y la tanda paralela **en el CI de GitHub** (se ve al abrir la PR; paso 5 de la verificación a mano); (2) que las tres pruebas **pasen con un contador real de cinco dígitos**: en mi base de pruebas la numeración no pasó de 9999, así que probé que la expresión acepta `\d{4,}` y que sigue aceptando 4 dígitos, no un código como `OT-100000`; (3) la ejecución con `--shuffle` (todavía no existe: es QA-07).

**Decisión.** No hay decisión nueva: aplica D-NN-qa, punto 1 (`docs/decisiones/D-01-qa.md`, a validar). El número se asigna al final (CLAUDE.md, «Números de decisión»).
