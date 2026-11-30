# QA-02 · El CI se parece a producción (orden de la base, `collectstatic` y `check --deploy`)

Estado: pendiente | App: CI (`.github/workflows/pruebas.yml`) y `config/settings.py` | Rama: feature/qa-02-ci-parecido-a-produccion | Ronda: «QA 1» (D-NN-qa)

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

Pasos para el estudiante: abrir el log de la corrida del PR en GitHub Actions y ver las líneas del paso 2; comparar con el `SHOW lc_collate` de Neon.

## Cierre (la completa Claude Code al cerrar)
