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

Pasos para el estudiante, **todos después del despliegue en Render** (no hay nada que mirar antes: no hay pantallas ni datos, y el cliente de Django ya recorrió las dos rutas). Sin migración, sin cuentas ni datos que crear.

**Aviso sobre Neon:** `/salud/base/` consulta la base. No la cargues en Render ni en un monitor externo que la pida cada 5 minutos o menos: Neon gratuito se suspende a los 5 minutos sin uso, y un pedido más seguido lo deja despierto todo el mes (100 horas de cómputo por proyecto y mes, D-NN-qa punto 5). Abrirla a mano de vez en cuando no gasta nada que importe, pero **si Neon estaba dormido, el primer pedido tarda varios segundos** (lo despierta) y gasta unos minutos de cómputo.

Antes de empezar, en Render → tu servicio → Environment, comprobá que `DJANGO_ALLOWED_HOSTS` incluye el dominio que usa Render (`<servicio>.onrender.com` y el dominio propio, si lo hay). Si falta, Django contesta 400 y la comprobación falla (USR-09a, (d)).

1. **Despliegue.** En el panel de Render, esperá que el despliegue de esta rama (ya mergeada) figure como **Live**. Todavía no cambies nada en «Health Check Path».
2. **`/salud/` en una ventana privada.** Abrí una ventana privada (sin sesión) y escribí `https://<tu-dominio>/salud/`. Tenés que ver una página en blanco con el texto `ok`, sin pedir inicio de sesión y sin que te lleve a otra dirección: la barra tiene que seguir en `/salud/`.
3. **Sin datos de más.** En esa misma página, nada más que `ok`: ni versión, ni nombre de la organización, ni mensajes. (F12 → Network → el pedido a `salud/` → «Response Headers»: tiene que figurar `Cache-Control` con `no-store`.)
4. **`/salud/base/` en la ventana privada.** Abrí `https://<tu-dominio>/salud/base/`. Tenés que ver `ok`. Si Neon estaba dormido, tarda unos segundos y después responde. Si ves `base no disponible`, la base no contestó: esperá un minuto y recargá; si sigue, revisá `DATABASE_URL` en Render y el estado de Neon.
5. **`http` y `/salud/`.** Escribí a mano `http://<tu-dominio>/` (con `http://`, sin la `s`): termina en `https://…/iniciar-sesion/…`, como en USR-09a. Ahora `http://<tu-dominio>/salud/`: la redirección a https la hace el balanceador de Render antes de llegar a Django, así que también va a terminar en `https://<tu-dominio>/salud/` con `ok`. Es lo esperado. La exención de Django solo evita que el **proceso** conteste 301 si una comprobación le llega por http dentro de Render.
6. **Cargarla en Render.** Render → tu servicio → Settings → «Health Check Path»: escribí `/salud/` y guardá. Render redespliega. **No** escribas `/salud/base/`.
7. **Que quede Live.** Mirá que ese despliegue termine en **Live** y que en el log las comprobaciones aparezcan como `GET /salud/ 200` (o `HEAD /salud/ 200`), ya no `HEAD / 301`. Si queda en **Failed**: dejá el campo «Health Check Path» vacío y guardá (vuelve a la prueba de puerto) y avisame con el mensaje del log. Las causas probables son un dominio que falta en `DJANGO_ALLOWED_HOSTS` (400 en el log) o un `Host` distinto del esperado.

**Lo cubre una prueba (no hace falta repetirlo):** 200 `ok` sin sesión con GET y con HEAD y sin ninguna consulta; sin redirección con `DEBUG` apagado y `SECURE_SSL_REDIRECT` encendido (y el control de que `/iniciar-sesion/` sí redirige); `/salud/base/` con la base sana (200) y caída (503, sin el texto del error); 405 con POST; `Cache-Control: no-store`; el `Host` de `ALLOWED_HOSTS`; las rutas en `RUTAS_PUBLICAS`; `check --deploy` sin avisos nuevos. Lo que el cliente de Django no ve es lo de arriba: el balanceador y el `Host` reales de Render.

Sin paso de «navegador real» aparte: no hay formularios, ni CSRF, ni JavaScript. El paso 2 en una ventana privada ya es el navegador real de la tarea.

## Cierre (la completa Claude Code al cerrar)

**Qué se hizo.** Dos rutas nuevas, sin modelos, migraciones ni dependencias:
- `core/views_salud.py` (nuevo): `salud` (200 `ok`, sin tocar la base) y `salud_base` (`SELECT 1`; 200 `ok` o 503 `base no disponible`, texto fijo, sin el detalle del error). Las dos con `@login_not_required`, `@never_cache` y `@require_safe`.
- `core/urls.py`: `salud/` (`core:salud`) y `salud/base/` (`core:salud_base`).
- `config/settings.py`: solo `SECURE_REDIRECT_EXEMPT = [r"^salud/"]`, con su comentario, debajo de los ajustes de HTTPS (la variable no existía).
- `core/tests/datos/rutas_sin_roles.py`: las dos rutas en `RUTAS_PUBLICAS`, con su motivo.
- Pruebas nuevas: `core/tests/test_salud.py` (15 pruebas `test_qa04_…`, en cuatro clases) y `core/tests/test_recorrido_salud.py` (`RecorridoDeSaludTests`, 1 prueba de punta a punta).
- `demo/tests/datos/pantallas_esperadas.json`: 20 filas nuevas (ver «Lo que se hizo distinto»).

**Lo que se hizo distinto de la tarea (lo decidiste vos o salió de leer el código):**
1. **Red de pantallas regenerada.** La tarea decía «si no se cuelga de rutas nuevas, no la toques», pero sí se cuelga: `demo/tests/test_red_de_pantallas.py` pide toda ruta sin parámetros con las 10 cuentas. Se regeneró `pantallas_esperadas.json` con `RED_PANTALLAS_ESCRIBIR=1`; el diff son exactamente 20 filas (`/salud/` y `/salud/base/`, código 200, una por cuenta) y nada más. La prueba no se tocó. Decidido por el estudiante.
2. **Textos de `/salud/base/`.** La tarea solo decía «texto fijo»: 200 → `ok`, 503 → `base no disponible`. Decidido por el estudiante.
3. **El recorrido va en un archivo aparte** (`core/tests/test_recorrido_salud.py`, como pide `pruebas.md`), que «Permitido tocar» no nombraba. Decidido por el estudiante.
4. **El archivo de la decisión se llama `docs/decisiones/D-01-qa.md`**, no `D-NN-qa.md` como dicen la cabecera del informe y la tarea.
5. Las pruebas se nombran `test_qa04_…` porque D-NN-qa no tiene número en `main`.

**`assertNumQueries(0)` de `/salud/`:** pasa. Ningún middleware consulta la base en esa ruta (con una sesión abierta, `AuthenticationMiddleware` sí cargaría al usuario, pero Render no manda cookie).

**Observaciones, sin cambio de código:**
- Una cuenta **con sesión abierta y contraseña temporal** recibe 302 a «elegir contraseña» al pedir `/salud/` (`ContrasenaTemporalMiddleware`, SEG-04). A Render no le afecta (no tiene sesión). Se podría marcar la vista con `@permitido_con_contrasena_temporal` si importara; no se hizo para no ampliar la tarea.
- `/salud/base/` es **pública y consulta la base**: cualquiera que conozca la URL puede despertar a Neon o gastar horas de cómputo. D-NN-qa punto 5 lo acepta; va a `docs/temas_abiertos.md` (propuesto, M3) por si algún día hace falta limitarla.

**Pruebas (M1).**
- Comando de «Hecho cuando»: `python manage.py test core.tests.test_salud core.tests.test_seguridad_despliegue --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion` → `Found 22 test(s)`, OK.
- `core.tests.test_recorrido_salud` y `core.tests.test_autorizacion_general` (con `--parallel`) → `Ran 10 tests — OK`; la autorización general no cambió.
- `demo.tests.test_red_de_pantallas`, sin la variable → `Ran 19 tests — OK`.
- `check --deploy --fail-level WARNING` (`DJANGO_DEBUG=0`, clave falsa, `DJANGO_ALLOWED_HOSTS=infoponia.onrender.com`, valores falsos de R2): `no issues (2 silenced)`, las dos de siempre (W005 y W021).
- Antes de implementar (paso 1), 13 de las 15 pruebas fallaban; las dos que pasaban son el control (`/iniciar-sesion/` redirige) y el `Host` no permitido (400).

**Verifiqué:**
- El recorrido, con los ajustes de producción: sin sesión, `HEAD` y `GET /salud/` dan 200 `ok`; `/` da 301; `/salud/base/` da 200 con la base sana y 503 `base no disponible` con la base caída, con `/salud/` siguiendo en 200; con una cuenta con sesión, las dos rutas dan 200 `ok`.
- `check --deploy` (arriba). No hay migración: no corresponde `sqlmigrate`.
- Que `SECURE_REDIRECT_EXEMPT` surte efecto: la prueba de redirección usa el valor real de `settings` y su control demuestra que sin la exención se obtiene el 301.

**Lo cubre una prueba:** las dos rutas, la ausencia de consultas, la exención de la redirección, el 503 sin detalle, el 405, `no-store`, el `Host` y la lista de rutas públicas (`test_autorizacion_general`).

**No pude verificar:**
- Que Render acepte `/salud/` como «Health Check Path», que el despliegue quede **Live** y qué `Host` manda la comprobación (pasos 6 y 7).
- Que `/salud/base/` despierte a Neon como se supone y cuánto tarda.
- El dominio real en `DJANGO_ALLOWED_HOSTS`: no leo `.env` ni las variables de Render.
- No corrí la suite completa (la corre el CI en el PR).
