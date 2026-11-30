---
paths:
  - "**/tests/**"
---

# Pruebas

Estas reglas eran la sección «Tests» de `CLAUDE.md` (versión del 17/11/2026, PR #26) y se mudaron acá sin
cambios; `CLAUDE.md` solo remite a este archivo. Se carga sola al abrir un
archivo de `tests/`; igual leela antes de escribir o de correr pruebas (regla L3 de `CLAUDE.md`), porque al crear el
primer archivo de pruebas de una app nueva todavía no abriste ninguno.

Cada tarea trae su «Comando de pruebas» en «Hecho cuando»: usá ese.

Las pruebas se escriben en `<app>/tests/` y se acumulan: el CI corre todas en cada PR.

- Unidad: una prueba por regla de negocio, extensión y postcondición relevante del caso de uso.
  Son obligatorias, como mínimo, en reglas con dinero, stock o alcance por usuario.
- Integración: una prueba por flujo principal de cada caso de uso (vista con el cliente de
  prueba de Django). No escribas pruebas de navegador.
- Recorrido: por cada tarea, una prueba larga con el cliente de Django que hace los pasos de punta a punta como una persona, por rol y por estado
  (`<app>/tests/test_recorrido_<tema>.py`, clase `RecorridoDe<Tema>Tests`). No reemplaza la «Verificación a mano» del estudiante: la complementa (`docs/patrones/verificacion_a_mano.md`, D-96).
  Nada de pruebas de navegador (ni Playwright ni capturas): lo que solo un navegador ve va como paso de «navegador real» en la «Verificación a mano».
- Orden en servicios: primero escribí todas las pruebas de las reglas del caso de uso, corrélas y
  mostrá que fallan; esperá que el estudiante las revise; después implementá el servicio.
  En vistas y en pantallas sin reglas de negocio, las pruebas van después.
- Nunca borres ni debilites una prueba existente para que pase. Si una regla cambió, avisá y
  proponé el cambio de la prueba.
- Cada prueba arma sus propios datos y no depende de otra.
- Forma de correr las pruebas en local: solo las de los módulos que tocás, siempre con `--keepdb` y
  `--parallel` (`python manage.py test core.tests.test_usuario --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`).
  No corras la suite completa local al terminar la tarea: la corre el CI en el PR.
- Las clases de pruebas de concurrencia (dos hilos, `TransactionTestCase`) llevan `@tag("concurrencia")`
  (`from django.test import tag`). En local se excluyen con `--exclude-tag concurrencia`, salvo que la tarea
  toque servicios con bloqueos (`select_for_update`) o concurrencia: ahí se corren las del módulo tocado.
- Las pruebas de migraciones que desarman y vuelven a armar el esquema de la base de pruebas (`TransactionTestCase` con
  `MigrationExecutor`) llevan `@tag("migracion")`. En local se excluyen junto con las de concurrencia
  (`--exclude-tag concurrencia --exclude-tag migracion`), salvo que la tarea toque una migración de datos: ahí se
  corren aparte, una vez al final (`--tag migracion`, sin `--parallel`), y se muestra el resultado.
- Con `manage.py test`, `config/settings.py` usa `MD5PasswordHasher` como único algoritmo de contraseñas (se
  detecta con `sys.argv`; `runserver`, gunicorn y los demás comandos no lo cambian), porque el PBKDF2 por defecto
  hace lento cada `create_user`. Las pruebas no deben depender del algoritmo (no busques «pbkdf2»: compará con el
  prefijo del hash real). Si se cambia el algoritmo de producción, hay que probarlo a mano: las pruebas no lo ejercitan.
- Con `manage.py test`, `CORREO_CONFIGURADO` arranca en `False` (aunque el `.env` tenga `CORREO_CONSOLA=1` o
  credenciales), para que las pruebas den lo mismo en cada máquina y en el CI. Las pruebas que necesitan el correo lo
  encienden con `@override_settings(CORREO_CONFIGURADO=True)`.
- Después de una migración nueva, con `--keepdb --parallel` los clones de la base de pruebas no la reciben y falla con un
  error de columna inexistente. Si aparece, recreá la base de pruebas sin pedir permiso (es una base `test_…`, `CLAUDE.md`, D-101): corré una vez
  sin `--keepdb` y con `--noinput`
  (`python manage.py test core.tests.test_usuario --parallel --noinput --exclude-tag concurrencia --exclude-tag migracion`) y después volvé a
  `--keepdb`.
- Si tus pruebas usan datos cargados por una migración (Georef, plan de cuentas, categorías del sistema), leé
  `docs/patrones/datos_de_migracion.md`: con `--keepdb`, un `TransactionTestCase` de otra app los vacía, y sin `ANALYZE`
  las consultas se vuelven muy lentas. Las clases que los usan heredan del mixin de ese patrón.
- Nada de experimentos ni de matrices de bloqueos desactivados (correr las pruebas de concurrencia con los
  bloqueos quitados o cambiados) salvo que la tarea toque bloqueos o concurrencia, o que el estudiante lo pida.
- Para reproducir en local un fallo del CI (producción, con `DEBUG` apagado), o si el estudiante pide la
  suite completa: poné `DJANGO_DEBUG=0` y una
  `DJANGO_SECRET_KEY` inventada en la misma línea. Sin la clave, con `DEBUG` apagado la configuración queda sin
  `SECRET_KEY` y fallan casi todas las pruebas. No leas `.env` ni uses la clave real.
  En PowerShell: `$env:DJANGO_DEBUG="0"; $env:DJANGO_SECRET_KEY="clave-falsa-solo-para-pruebas"; python manage.py test`
  (después, `Remove-Item Env:DJANGO_DEBUG, Env:DJANGO_SECRET_KEY` para volver al modo normal, que necesita `DJANGO_DEBUG=1`
  en tu `.env`: desde USR-09a, D-99, sin esa variable `DEBUG` queda apagado).
  Con la herramienta Bash: `DJANGO_DEBUG=0 DJANGO_SECRET_KEY=clave-falsa-solo-para-pruebas .venv/Scripts/python.exe manage.py test`.
  Si la base `test_infoponia` quedó de una corrida interrumpida, agregá `--noinput` para recrearla (es una base de prueba: no pide permiso).

## Nombres

Los nombres concretos de esta sección son ejemplos del formato, no archivos ni pruebas que haya
que crear.

- Archivo por caso de uso: `<app>/tests/test_<codigo_cu>.py`.
  Ejemplo: `compras/tests/test_cmp_apr_odc.py`.
- Clases: `<CodigoCu>ServicioTests` (unidad) y `<CodigoCu>VistaTests` (integración).
  Ejemplo: `CmpAprOdcServicioTests`.
- Prueba: `test_<origen>_<que_espera>`, en snake_case, sin tildes ni ñ, con el resultado en presente.
  Formatos según el origen, con un ejemplo cada uno:
  - Regla del CU, `test_regla_<nombre_regla>_<que_espera>`.
    Ejemplo: `test_regla_orden_resoluble_rechaza_orden_ya_aprobada`
  - Regla del modelo, `test_regla_<seccion>_<numero>_<que_espera>`.
    Ejemplo: `test_regla_8_16_24_orden_resuelta_no_vuelve_a_resolverse`
  - Extensión, `test_ext_<id>_<que_espera>`.
    Ejemplo: `test_ext_8b_destino_inactivo_no_registra_cambios`
  - Postcondición, `test_post_<letra>_<que_espera>`.
    Ejemplo: `test_post_d_sube_cantidad_en_transito`
  - Flujo principal, `test_flujo_principal_<que_espera>`.
    Ejemplo: `test_flujo_principal_aprueba_orden`
  - Decisión sin caso de uso, `test_d<numero>_<que_espera>`. El número va solo si la decisión ya está en `main`; si es nueva en este PR, la prueba se
    nombra por su tarea o su regla (el número se asigna al final y puede cambiar).
    Ejemplo: `test_d09_un_solo_gerente_activo`
- Cada prueba tiene un docstring con la fuente exacta (caso de uso y regla, o decisión).

## Calidad de la suite (ronda «QA 1», D-NN-qa)

Reglas que salen del informe del 27/11/2026 (`docs/informes/informe_qa_2026-11-27.md`). Ninguna reemplaza a las anteriores.

- **Contadores** (desde QA-01). Una prueba no fija el ancho de un código con contador: usá `\d{4,}`, no `\d{4}`. La numeración pasa de 9999 en una base reutilizada con `--keepdb`.
- **Etiquetas** (desde QA-01). Toda clase que sea `TransactionTestCase` lleva `@tag("concurrencia")` o `@tag("migracion")`. Sin etiqueta corre en la tanda paralela del CI, donde no puede.
- **Orden de la base** (desde QA-02). El CI crea la base con el mismo orden que Neon (`C.UTF-8`): bajo ese orden, las letras con acento van después de todas las ASCII. Una prueba que ordena nombres no puede depender del orden de la base: usá el ayudante de `core/orden.py` (QA-02b) y, si agregás una lista ordenada por nombre, una prueba con un nombre con tilde y uno en mayúscula.
- **Autorización por ruta** (desde QA-03). Toda ruta nueva declara sus roles con `rol_requerido` o figura en `core/tests/datos/rutas_sin_roles.py` con su motivo; si no, `test_autorizacion_general` falla. Esa prueba ya comprueba el 403 de cada rol no permitido: no la repitas ruta por ruta, pero sí probá el alcance por invernadero y los estados.
- **Pruebas que dicen «no pasa nada»** (desde QA-05). Las llamadas `*_no_advierte`, `*_no_hace_nada`, `*_no_bloquea` y `*_sin_efecto` comprueban el resultado (que no haya advertencia, que el estado no cambie, que no haya registros nuevos); no basta con que el servicio no levante una excepción.
- **Bordes** (desde QA-05). Una regla con un valor límite (`>` contra `>=`, cero, el último día, la última unidad) tiene una prueba **justo en el límite**, una **un paso antes** y una **un paso después**; en dinero y stock, al menos dos pruebas distintas por borde.
- **Orden aleatorio** (desde QA-07). Cada semana la suite corre con `--shuffle`: una prueba no depende de que otra haya corrido antes. Si falla con una semilla, reproducila con `python manage.py test --shuffle <semilla> …`.
- **Bloqueos** (desde QA-08). Un servicio que toma `select_for_update` sobre stock o saldos tiene una prueba de carrera de dos hilos (`@tag("concurrencia")`) que falla si se quita el bloqueo. Quitar el bloqueo para comprobarlo sigue prohibido salvo en las tareas que lo piden (QA-08) o si el estudiante lo pide.
