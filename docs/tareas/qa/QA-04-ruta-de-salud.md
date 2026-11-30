# QA-04 · Ruta de salud para Render (`/salud/`)

Estado: pendiente | App: core | Rama: feature/qa-04-ruta-de-salud | Ronda: «QA 1» (D-NN-qa)

Depende de: QA-02 (para que `check --deploy` y el arranque ya estén en el CI). Si no está en `main`, frená.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo que necesitás no está en «Leer», frená (L9).

**Qué resuelve.** Hallazgo H-04. Hoy Render hace `HEAD /` y recibe un 301: la redirección a https que responde `SecurityMiddleware` antes de llegar a ninguna vista. Funciona, pero no prueba que la aplicación responda. Se agrega una ruta propia.

**Diseño (D-NN-qa, punto 5; se aparta del informe a propósito).** El informe pedía que la ruta consulte la base. Pero Render consulta «cada pocos segundos» y Neon gratuito suspende el cómputo a los 5 minutos de inactividad y da 100 horas de cómputo por mes: una consulta cada pocos segundos lo dejaría despierto todo el mes. Por eso son **dos rutas**:

- `/salud/`: responde `200` con el texto `ok`, **sin tocar la base**. Es la que se carga en Render.
- `/salud/base/`: hace `SELECT 1` y responde `200` o `503` (texto fijo, sin detalles del error). **No se carga en Render**: se usa a mano o con un monitor de intervalo largo (el estudiante decide; recordale que uno cada 5 minutos o menos mantiene a Neon despierto).

## Casos de uso incluidos

Ninguno: infraestructura.

## Leer

- Hallazgo: `docs/informes/informe_qa_2026-11-27.md` (H-04) y D-NN-qa (punto 5).
- Código a leer: `config/settings.py` (`MIDDLEWARE`, `SECURE_SSL_REDIRECT`, `ALLOWED_HOSTS`, `_AJUSTES_HTTPS`), `core/urls.py`, un ejemplo de vista pública con `login_not_required` (`compras/views_proveedor.py`), `core/tests/test_seguridad_despliegue.py` y `docs/tareas/usuarios/USR-09a-endurecimiento-del-despliegue.md` (lo que se sabe de las comprobaciones de Render y de `ALLOWED_HOSTS`).
- Reglas: .claude/rules/pruebas.md.

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Dependencias nuevas: ninguna.
- Permitido tocar: `core/views_salud.py` (nuevo), `core/urls.py` (dos rutas), `config/settings.py` (**solo** agregar `SECURE_REDIRECT_EXEMPT = [r"^salud/"]` dentro del bloque de HTTPS, con comentario; si ya existe la variable, sumá sin pisar), pruebas nuevas `core/tests/test_salud.py`, y `core/tests/datos/rutas_sin_roles.py` si QA-03 ya existe (agregar las dos rutas con su motivo). Al cerrar, M3.
- Las vistas llevan `@login_not_required`, `@never_cache` y `@require_safe` (GET y HEAD). Nada de datos de la organización, de versión ni de configuración en la respuesta.
- Fuera de alcance: configurar Render (lo hace el estudiante, `PASOS_manuales.md`, D); alertas externas; revisión de IoT.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Pruebas primero.** `core/tests/test_salud.py`: `/salud/` da 200 `ok` sin sesión, con GET y con HEAD; **no hace ninguna consulta** (`assertNumQueries(0)`); no redirige con `DEBUG` apagado y `SECURE_SSL_REDIRECT=True` (`override_settings`; tomá el patrón de `test_seguridad_despliegue.py`) y sin encabezado `X-Forwarded-Proto`; `/salud/base/` da 200 con la base sana y **503** cuando la consulta falla (`mock.patch` de `connection.cursor` levantando `OperationalError`) sin mostrar el texto del error; ambas rechazan POST con 405; el `Host` permitido es el de `ALLOWED_HOSTS` (no cambiar esa regla). Corrélas, mostrá que fallan y esperá la revisión del estudiante.
2. **Vistas, rutas y exención.** `core/views_salud.py`, las dos rutas en `core/urls.py` (nombres `core:salud` y `core:salud_base`) y la exención de la redirección en `settings`. — pruebas: las del paso 1.
3. **Que no rompa lo demás.** Corré `core.tests.test_seguridad_despliegue` y, si ya existe, `core.tests.test_autorizacion_general`; ninguna cambia. Si la red de pantallas (`demo/tests/test_red_de_pantallas.py`) no se cuelga de rutas nuevas, no la toques.

## Hecho cuando

- `/salud/` da 200 sin sesión, sin consulta y sin redirección; `/salud/base/` da 200 o 503.
- Las pruebas pasan y las existentes no cambiaron.
- Comando de pruebas: `python manage.py test core.tests.test_salud core.tests.test_seguridad_despliegue --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`.

## Verificación a mano (la completa Claude Code al cerrar)

Pasos para el estudiante, **después del despliegue**: abrir `https://<tu-dominio>/salud/` en una ventana privada (debe decir `ok`) y `/salud/base/`; cargar `/salud/` en Render → Settings → «Health Check Path»; mirar que el despliegue figure «Live» (si queda «Failed», volver a dejar el campo vacío, que vuelve a la prueba de puerto). Cuidá que `DJANGO_ALLOWED_HOSTS` incluya el dominio que usa Render para la comprobación (USR-09a).

## Cierre (la completa Claude Code al cerrar)
