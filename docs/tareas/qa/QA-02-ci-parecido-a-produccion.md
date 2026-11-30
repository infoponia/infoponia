# QA-02 · El CI se parece a producción (orden de la base, `collectstatic` y `check --deploy`)

Estado: hecha, falta PR y la corrida del CI | App: CI (`.github/workflows/pruebas.yml`) y `config/settings.py` | Rama: feature/qa-02-ci-parecido-a-produccion | Ronda: «QA 1» (D-NN-qa)

Depende de: **QA-02b** (si no está en `main`, frená: sin ella, cambiar el orden de la base del CI deja en rojo dos pruebas de transportistas).

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo que necesitás no está en «Leer», frená (L9).

**Qué resuelve.** Hallazgos H-01 (parte del CI) y H-03.

- **H-01.** Neon usa orden `C.UTF-8` (confirmado por el estudiante el 27/11/2026). El CI usa el contenedor `postgres:17` sin fijar el orden (el informe cree que es `en_US.utf8`, pero no lo verificó). Se fija el mismo orden en el CI, se imprime en el log y se exige.
- **H-03.** El CI corre `check` y `makemigrations --check`, pero no `collectstatic`, `check --deploy` ni arranca la aplicación con la configuración de producción.

## Casos de uso incluidos

Ninguno: es infraestructura de pruebas.

## Leer

- Hallazgos: `docs/informes/informe_qa_2026-11-27.md` (H-01, H-03) y D-NN-qa (puntos 3 y 8).
- Código a leer: `.github/workflows/pruebas.yml` completo (comentarios incluidos), `config/settings.py` (`SECURE_*`, `ALLOWED_HOSTS`, `STORAGES`/estáticos, `SILENCED_SYSTEM_CHECKS` si existe) y `core/tests/test_seguridad_despliegue.py`.
- `docs/tareas/usuarios/USR-09a-endurecimiento-del-despliegue.md` y D-99 (HTTPS y HSTS; dejan a propósito los avisos W005 y W021).

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Dependencias nuevas: ninguna.
- **Regla de este archivo: solo se agregan líneas.** No borres ni reescribas ningún paso, comentario ni variable existente del workflow, salvo la clave falsa de `DJANGO_SECRET_KEY` (paso 3). Mostrá el `git diff` al estudiante: todo lo que aparezca con `-` es un error.
- Permitido tocar: `.github/workflows/pruebas.yml` y `config/settings.py` (**solo** agregar `SILENCED_SYSTEM_CHECKS`, con un comentario por cada aviso).
- Fuera de alcance: ordenar nombres (QA-02b); la ruta de salud (QA-04); el workflow semanal (QA-07); cambiar el HSTS (decisión del estudiante, USR-09a).

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Orden de la base.** En `services.postgres.env` agregá `POSTGRES_INITDB_ARGS: "--locale=C.UTF-8"` con un comentario («mismo orden de la base de Neon, H-01»). Si el contenedor no arranca con ese valor, probá `--locale-provider=libc --locale=C.UTF-8` y avisá cuál usaste.
2. **Mostrar y exigir el orden.** Un paso nuevo, después de «Instalar dependencias» y antes de «Chequear proyecto», que con `python` y `psycopg` (ya instalado, sin `psql`) imprima `version()` y `datname, datcollate, datctype` de `pg_database`, y falle si `datcollate` de la base de la conexión no es `C.UTF-8`. Así el log responde la duda del informe («¿qué orden usa `postgres:17`?»).
3. **Clave falsa más larga.** `check --deploy` avisa de la clave corta (W009) por la del CI, no por la de producción. Reemplazá el valor de `DJANGO_SECRET_KEY` del workflow por otro, también falso, de 60 caracteres o más y con más de 5 distintos, con el comentario «falsa; solo para que `check --deploy` no avise de clave corta».
4. **`collectstatic`.** Paso nuevo `python manage.py collectstatic --noinput`, después de «Verificar migraciones faltantes». Si el Build Command de Render hace algo distinto, el estudiante te lo pasa (`PASOS_manuales.md`, C): no lo inventes.
5. **`check --deploy`.** Paso nuevo `python manage.py check --deploy --fail-level WARNING`. En `config/settings.py` agregá `SILENCED_SYSTEM_CHECKS = ["security.W005", "security.W021"]` con un comentario por cada uno (W005: no se activa `SECURE_HSTS_INCLUDE_SUBDOMAINS` porque con un día de HSTS y un dominio `onrender.com` compartido no corresponde obligar a https a subdominios ajenos; W021: no se activa `SECURE_HSTS_PRELOAD` porque la lista de precarga exige un año como mínimo y es difícil de revertir; ambas ya están decididas en D-99 y explicadas en USR-09a). Si aparece otro aviso, frená y mostralo: no lo silencies por tu cuenta.
6. **Arranque con la configuración de producción.** Paso nuevo: `python -c "import config.wsgi; from django.db import connection; connection.ensure_connection(); print('La aplicación arranca y llega a la base')"` con `DJANGO_SETTINGS_MODULE=config.settings` (las variables de producción simuladas ya están en `env`).
7. **Probar el workflow.** Mostrá el log de la primera corrida del PR (el estudiante te lo pega o ve el resultado) y verificá: (a) el paso 2 imprime `C.UTF-8`; (b) toda la suite pasa. **Si algo más falla bajo `C.UTF-8`** (el informe encontró solo las dos pruebas de QA-02b), no lo arregles acá: anotalo en el «Cierre» y frená.

## Hecho cuando

- El log del CI muestra `C.UTF-8` y la versión de PostgreSQL.
- El CI corre `collectstatic`, `check --deploy` y el arranque, y la suite completa pasa.
- El `git diff` de `pruebas.yml` solo tiene líneas agregadas, salvo la clave falsa.
- Comando de pruebas: `python manage.py test core.tests.test_seguridad_despliegue --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion` (local); el resto se comprueba en el CI del PR.

## Verificación a mano (la completa Claude Code al cerrar)

**Precondiciones.** El PR de la rama `feature/qa-02-ci-parecido-a-produccion` abierto contra `main` y la corrida «Pruebas» de GitHub Actions terminada. No hace falta tocar la base de desarrollo ni Render. **No hay pantallas ni formularios: no lleva «navegador real».**

**Paso 1 · Abrir el log.** En el PR, pestaña «Checks» (o «Actions» → «Pruebas» → la corrida del PR) → el trabajo `pruebas`. Tienen que estar en verde todos los pasos.
**Paso 2 · El orden de la base (el que importa).** Abrí «Mostrar y exigir el orden de la base». Tiene que verse, en este orden: (a) la versión, por ejemplo `PostgreSQL 17.x … on x86_64-pc-linux-gnu`; (b) una línea por base, y en la de `infoponia_ci` tiene que decir `datcollate=C.UTF-8 datctype=C.UTF-8`; (c) la última línea: `Orden de la base: C.UTF-8 (igual al de Neon)`. **Si este paso falla, es el primer lugar a mirar:** el contenedor no creó la base con `--locale=C.UTF-8`. El mensaje dice qué orden usa en cambio. El plan B es cambiar `POSTGRES_INITDB_ARGS` por `"--locale-provider=libc --locale=C.UTF-8"`; avisame cuál usaste.
**Paso 3 · Compararlo con Neon (solo lectura).** En la consola SQL de Neon corré `SELECT datname, datcollate, datctype FROM pg_database WHERE datname = current_database();` (la misma consulta del 27/11/2026). Tiene que dar `C.UTF-8` y `C.UTF-8`, igual que la línea del paso 2. Con eso queda respondida la duda del informe: qué orden usaba el CI.
**Paso 4 · Los tres pasos nuevos.** «Juntar los archivos estáticos» termina con `N static files copied to '…/staticfiles'`; «Chequear el despliegue» dice `System check identified no issues (2 silenced).`; «Arrancar la aplicación con la configuración de producción» imprime `La aplicación arranca y llega a la base`.
**Paso 5 · La suite completa bajo `C.UTF-8`.** Los tres pasos de pruebas (en paralelo, concurrencia y migraciones) pasan. **Si falla alguna prueba**, no la arregles en este PR: copiame su nombre y su error (el informe esperaba que no fallara ninguna, porque QA-02b ya arregló las dos de transportistas). Las ordenaciones de otras listas con acentos están en la propuesta de `temas_abiertos.md` de QA-02b.
**Paso 6 · El diff del workflow.** «Files changed» → `.github/workflows/pruebas.yml`: solo líneas verdes, salvo la de `DJANGO_SECRET_KEY` (la roja es la clave corta, la verde es la nueva).
**Paso 7 · Render.** En Render → tu servicio → Settings → Build Command tiene que seguir diciendo `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`: es el que copia el CI. No se cambia nada en Render con esta tarea.

Qué cubre ya una prueba: que `settings.py` aplica la redirección a https, las cookies seguras y el HSTS de un día, y que no activa subdominios ni preload (`core/tests/test_seguridad_despliegue.py`). Lo demás (el orden de la base, `collectstatic`, `check --deploy` y el arranque) **solo lo comprueba la corrida del CI**: no hay prueba local de esto.

Después de mergear: queda el paso pendiente de QA-02b, repetir en la demo de Render el orden de los transportistas con un apellido con tilde.

## Cierre

**Qué se hizo.**
- `.github/workflows/pruebas.yml` (solo líneas agregadas, salvo la clave): `POSTGRES_INITDB_ARGS: "--locale=C.UTF-8"` en el contenedor; el paso «Mostrar y exigir el orden de la base» (imprime `version()` y `datname, datcollate, datctype` de `pg_database`, y falla si el `datcollate` de la base de la conexión no es `C.UTF-8`); `DJANGO_SECRET_KEY` falsa de 73 caracteres; y los pasos «Juntar los archivos estáticos» (`collectstatic --noinput`), «Chequear el despliegue» (`check --deploy --fail-level WARNING`) y «Arrancar la aplicación con la configuración de producción» (`import config.wsgi` y `ensure_connection()`), los tres antes de la suite.
- `config/settings.py`: solo `SILENCED_SYSTEM_CHECKS = ["security.W005", "security.W021"]`, con un comentario por aviso (D-99, USR-09a).
- Sin modelos, migraciones, dependencias ni pruebas nuevas.
- **El Build Command de Render** (`pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`, confirmado por el estudiante) **coincide con el `collectstatic --noinput` del CI**. El `migrate` lo hace la suite al crear su base de pruebas.
- **Si el paso 2 falla en el PR, ese es el primer lugar a mirar** (el comentario del propio workflow lo dice).

**Pruebas.** `python manage.py test core.tests.test_seguridad_despliegue --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`: 7 pruebas, OK, con el entorno normal y con `DJANGO_DEBUG=0` más una clave falsa y las cuatro variables de R2 falsas. No corrí la suite completa (la corre el CI).

**Desviaciones respecto de lo escrito (para `docs/temas_abiertos.md`).**
1. **La rama no existía.** El estudiante dijo que estaba en `feature/qa-02-ci-parecido-a-produccion`, pero el árbol estaba en `main` y la rama no figuraba; la creé desde `main` (`git switch -c`), sin tocar el historial.
2. **Sin recorrido `test_recorrido_*` ni `sqlmigrate`.** «Límites» solo permite tocar `pruebas.yml` y `settings.py`; no hay pantallas ni migración. Lo que hace de recorrido es la corrida del CI.
3. **Comentarios extra en el workflow** (uno por cada paso nuevo y para la clave y el orden de la base), además del que pedía la tarea.
4. **La tarea no dice cómo imprimir las bases.** El paso 2 imprime todas las filas de `pg_database` (ordenadas por nombre) y no solo la de la conexión, para que el log muestre también las bases de plantilla.

**Verifiqué.**
- **Paso 2, corrida 1:** el script extraído tal cual del YAML, contra `test_infoponia` local (`Spanish_Argentina.1252`): imprime `PostgreSQL 17.11 …`, las bases y su orden, y sale en **1** con «La base del CI usa el orden 'Spanish_Argentina.1252' y no C.UTF-8».
- **Paso 2, corrida 2:** con el valor esperado cambiado temporalmente en el YAML al de la base local, imprime lo mismo, escribe «Orden de la base: C.UTF-8 (igual al de Neon)» y sale en **0**. El cambio se revirtió y el `git diff` final no lo tiene.
- **Paso 4:** `collectstatic --noinput --dry-run`: 156 archivos, sale en 0, no escribe nada.
- **Paso 5:** `check --deploy --fail-level WARNING` con las variables del CI y la clave nueva: «no issues (2 silenced)», sin otro aviso (antes de `SILENCED_SYSTEM_CHECKS` daba solo W005 y W021).
- **Paso 6:** el mismo `python -c` del paso, con `DJANGO_DEBUG=0`, clave y R2 falsos y `DATABASE_URL` hacia `test_infoponia`: imprime «La aplicación arranca y llega a la base», sale en 0.
- **Regla del workflow:** el `git diff` de `pruebas.yml` tiene 40 líneas agregadas y una sola con «-»: la `DJANGO_SECRET_KEY` vieja.
- No hay migración nueva.

**Lo cubre una prueba.** Solo la parte de `settings.py` que ya estaba: HTTPS, cookies seguras, HSTS de un día, sin subdominios ni preload (`core/tests/test_seguridad_despliegue.py`).

**No pude verificar.**
- **Todo lo que solo corre en el CI:** que el contenedor `postgres:17` arranque con `--locale=C.UTF-8` (si no, el plan B de `--locale-provider=libc`), que el log imprima `C.UTF-8` y que los pasos nuevos pasen en Linux.
- **La suite completa bajo `C.UTF-8`.** QA-02b dejó anotado que unas pruebas con nombres con tilde (`inventario`, `core`, `maestros`) podrían comparar un orden que cambia; no las revisé. Si alguna falla en el PR, no se arregla acá (paso 7 de la tarea).
- **Un efecto de `collectstatic` antes de la suite:** con `staticfiles/` presente, WhiteNoise sirve los estáticos durante las pruebas. No esperaría un cambio, pero solo lo ve el CI.
- Que Render y Neon sigan como se anotó: no trabajo contra ellos.
- **Decisiones:** ninguna nueva; rige D-NN-qa (puntos 3 y 8).
