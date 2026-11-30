# QA-03 · Pruebas generales de autorización por ruta

Estado: pendiente | App: core (pruebas) | Rama: feature/qa-03-autorizacion-general | Ronda: «QA 1» (D-NN-qa)

Depende de: — (ninguna). Es la de mayor valor por el riesgo que cubre.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo que necesitás no está en «Leer», frená (L9).

**Qué resuelve.** Hallazgo H-05: 224 de 253 rutas (al `ef9216d`; hoy son más) declaran sus roles con `rol_requerido`, y hay un chequeo global de sesión (`LoginRequiredMiddleware`), pero nada comprueba por ruta que un rol no permitido reciba 403, ni que una ruta nueva declare sus roles. Dos pruebas generales, que cubren las vistas nuevas sin escribir nada más.

## Casos de uso incluidos

Ninguno: pruebas transversales de SEG-13 (acceso según el rol).

## Leer

- Hallazgo: `docs/informes/informe_qa_2026-11-27.md` (H-05) y D-NN-qa (punto 6).
- Código a leer: `core/acceso.py` (`rol_requerido`, que deja `envoltura.roles_permitidos`, y `pantalla_accesible_para`, que ya recorre rutas), `config/urls.py`, `compras/views_proveedor.py` y `comercial/urls_cliente.py` (rutas públicas), `iot/api/urls.py` (API con token), `produccion/views.py` (`sectores/fuera-de-servicio/`, que verifica el rol a mano).
- Pruebas a imitar: `core/tests/test_usr_ini_ses.py` (cómo se entra con un rol), `core/tests/fabricas.py`, y `demo/tests/test_red_de_pantallas.py` (recorre rutas con las cuentas de la demo y comprueba el código esperado de cada pantalla GET; **no** comprueba el 403 de cada rol ni exige que cada ruta declare roles: por eso esta tarea no lo duplica).
- Reglas: .claude/rules/pruebas.md.

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Dependencias nuevas: ninguna. **Código de producción: no se toca.**
- Archivos nuevos: `core/tests/test_autorizacion_general.py` y `core/tests/datos/rutas_sin_roles.py` (si la carpeta `datos` no existe en `core/tests`, creala con `__init__.py` solo si las demás carpetas de datos lo tienen).
- Fuera de alcance: cambiar los roles de una ruta (si una prueba descubre una ruta mal protegida, **frená y avisá**: es un hallazgo de seguridad, no se corrige en silencio); pruebas de alcance por invernadero.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Paso 0: la tabla.** Recorré `get_resolver()` y armá una tabla: cada ruta (nombre, patrón, vista), si declara `roles_permitidos`, si es `login_not_required`, y las que no tienen ninguna de las dos. Contá cuántas hay en cada grupo y mostralas al estudiante antes de escribir las pruebas. Las vistas basadas en clases y las decoradas por otros decoradores pueden ocultar `roles_permitidos`: tratalo en la tabla, no lo supongas.
2. **Prueba (a): cada ruta declara.** Toda ruta con vista debe (i) declarar `roles_permitidos`, o (ii) ser `login_not_required` y figurar en `RUTAS_PUBLICAS`, o (iii) figurar en `RUTAS_SIN_ROLES` con su motivo («cualquier cuenta con sesión», «controla adentro con …»). Las dos listas viven en `core/tests/datos/rutas_sin_roles.py` como `{nombre_de_ruta: "motivo"}`. Además la prueba falla si una lista nombra una ruta que ya no existe o que sí declara roles (listas sin sobrantes). Excluí `/admin/`, `/static/` y `/media/`.
3. **Prueba (b): el rol no permitido recibe 403.** Por cada ruta con roles, y por cada uno de los siete roles de `Usuario.Rol` que no está permitido, entrá con una cuenta activa de ese rol (una cuenta por rol, creadas una vez en `setUpTestData`) y pedí la ruta con valores ficticios en los parámetros (`1` para enteros, un `uuid` para `uuid`, `x` para slugs y textos). Esperá **403**; si da 405, repetí con POST. Sin sesión, esperá 302 al login. El decorador rechaza antes de buscar el objeto, así que los ids ficticios no deben dar 404; si alguna ruta da 404 o 500, anotala en el informe, no la ocultes. Rutas que controlan adentro (`sectores/fuera-de-servicio/`): agregalas con sus roles permitidos en `ROLES_DE_RUTAS_MANUALES` (mismo archivo de datos) para que la prueba (b) también las recorra.
4. **Mostrar que detecta.** Para demostrar que las pruebas sirven (sin dejar nada cambiado): (a) comentá temporalmente `@rol_requerido` de una vista cualquiera, corré la prueba (a) y (b) y mostrá que fallan; (b) sacá una ruta de `RUTAS_PUBLICAS` y mostrá que falla; **revertí los dos cambios** y mostralo con `git diff`.
5. **Tiempo.** Medí cuánto tardan las dos juntas; deberían ser segundos. Si pasan de 60 s, avisá antes de seguir.

## Hecho cuando

- Cada ruta del proyecto está en uno de los tres grupos, y el archivo de datos no tiene sobrantes.
- Cada rol no permitido de cada ruta con roles recibe 403.
- Los pasos 4 y 5 informados con su resultado.
- Comando de pruebas: `python manage.py test core.tests.test_autorizacion_general --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`.

## Verificación a mano

Esta tarea no tiene pantallas ni formularios nuevos (solo pruebas), así que **no lleva paso de «navegador real»** y no hace falta cargar datos. Lo que te toca es confirmar las listas y repetir una demostración para ver que las pruebas detectan.

Precondición: estar en la rama `feature/qa-03-autorizacion-general`, con el entorno virtual activo (`.venv\Scripts\Activate.ps1`) y la base de pruebas ya creada (la crea `manage.py test`).

1. **Que pasen.** Corré `python manage.py test core.tests.test_autorizacion_general --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`. Tienen que salir 9 pruebas, `OK`, en unos 30 segundos. (El aviso `No directory at: …\staticfiles\` es de WhiteNoise y no tiene que ver con esta tarea.)
2. **Confirmar `RUTAS_SIN_ROLES`.** Abrí `core/tests/datos/rutas_sin_roles.py` y mirá la lista: son 8 rutas, la tabla de este «Cierre». Para cada una confirmá que es a propósito que no declare roles. Si alguna debería tener rol, avisame: se corrige en otra tarea, no acá.
3. **Confirmar `RUTAS_PUBLICAS`.** En el mismo archivo, las 21 rutas públicas: sesión y recuperación (8), portal del cliente (4), portal del proveedor (2) y API de IoT (7). Confirmá que ninguna debería exigir sesión.
4. **Ver que detecta una ruta sin roles.** En `core/views.py`, en la vista `usuarios` (la línea `@rol_requerido(Usuario.Rol.GERENTE, ADMINISTRADOR)`), poné un `#` delante. Corré el comando del paso 1: tiene que fallar `test_qa03_cada_ruta_declara_sus_roles_o_figura_en_una_lista` y nombrar `core:usuarios (/usuarios/)`. **Sacá el `#`** y volvé a correr: pasa. Comprobá con `git status` que no quedó nada modificado fuera de los archivos de la tarea. Ojo: guardá el archivo con el mismo fin de línea (CRLF) que tenía; si tu editor lo cambia, `git status` lo va a marcar como modificado.
5. **Ver que una ruta nueva obliga a decidir.** Quitá `"cliente:decision"` de `RUTAS_PUBLICAS`, corré el comando: falla nombrando `cliente:decision (/cliente/enlace/)`. Devolvela y vuelve a pasar.
6. **Leer la lista de 403 de servicio** del «Cierre» (21 pares) y confirmar que cada uno es un rechazo del servicio y no un hueco del decorador (ver «No pude verificar»).

Lo cubre una prueba: los pasos 1, 4 y 5 son las pruebas mismas; los pasos 2, 3 y 6 son criterio tuyo y ninguna prueba los reemplaza.

## Cierre

**Qué se hizo.** Dos archivos nuevos y ningún cambio en código de producción, modelos, migraciones ni dependencias:
- `core/tests/test_autorizacion_general.py`, con 9 pruebas en dos clases:
  - `AutorizacionDeCadaRutaTests` (5 pruebas, sin base de datos): (a) toda ruta declara `roles_permitidos`, o es `login_not_required` y figura en `RUTAS_PUBLICAS`, o figura en `RUTAS_SIN_ROLES`; las listas no tienen sobrantes; las públicas son exactamente las `login_not_required`; hay un motivo en cada entrada.
  - `RolesPorRutaTests` (4 pruebas): (b) por cada ruta con roles (230) más la de fuera de servicio, cada uno de los siete roles y el Administrador que no está permitido recibe 403 con el mensaje del decorador (404 en fuera de servicio, D-30): 1.433 pares; el rol permitido no recibe el 403 del decorador (407 pares); sin sesión, las 230 + las 8 de `RUTAS_SIN_ROLES` redirigen al login.
- `core/tests/datos/rutas_sin_roles.py`: `RUTAS_PUBLICAS` (21), `RUTAS_SIN_ROLES` (8) y `ROLES_DE_RUTAS_MANUALES` (1). La carpeta `datos` no lleva `__init__.py`, igual que `demo/tests/datos/`.

**Cifras al 30/11/2026.** 259 rutas (sin `/admin/`, `/static/` ni `/media/`): 230 con roles, 21 públicas y 8 sin roles. No hay rutas sin nombre ni nombres repetidos.

**Rutas que quedaron en `RUTAS_SIN_ROLES` (confirmá que cada una es a propósito):**

| Ruta | Motivo |
|---|---|
| `core:inicio` | cualquier cuenta con sesión; muestra el panel del rol y el Administrador pasa a «Cuentas» |
| `core:elegir_contrasena` | cualquier cuenta con sesión; opera siempre sobre `request.user` y sin contraseña temporal vuelve al inicio |
| `core:mi_perfil` | cualquier cuenta con sesión; muestra siempre los datos de `request.user` |
| `core:cambiar_mi_contrasena` | cualquier cuenta con sesión; cambia solo la contraseña de `request.user` |
| `core:cambiar_mi_foto` | cualquier cuenta con sesión; cambia solo la foto de `request.user` |
| `core:quitar_mi_foto` | cualquier cuenta con sesión; quita solo la foto de `request.user` |
| `inventario:inicio` | redirige a `inventario:existencias`, que sí declara sus roles |
| `produccion:fuera_de_servicio` | controla adentro con `rol_de` (solo Agrónomo, 404 al resto, D-30); la prueba (b) la recorre por `ROLES_DE_RUTAS_MANUALES` |

**Lo que se hizo distinto de la tarea (lo decidiste vos o salió de leer el código):**
1. `produccion:fuera_de_servicio` rechaza con **404** y no con 403 (D-30, «no se les revela la ruta»). La prueba (b) exige 404 en esa ruta y 403 con el mensaje del decorador en el resto. Decidido por el estudiante.
2. La vista está en `produccion/views_fuera_de_servicio.py`, no en `produccion/views.py` como decía «Leer».
3. Se agregó la comprobación de que el rol permitido no recibe el 403 del decorador, y la octava cuenta (Administrador). Pedido del estudiante.
4. La prueba del rol no permitido afirma que su 403 trae el fragmento «no tiene acceso a esta pantalla», definido una sola vez como `FRAGMENTO_DEL_DECORADOR`, para que no pase en vacío si cambia el texto. Decidido por el estudiante.
5. Cada pedido de la prueba (b) va dentro de un `transaction.atomic()` con rollback: una vista que falla con la base por un id ficticio (con un rol permitido) no aborta la transacción de la prueba y no deja datos.

**Rutas que permiten al Administrador (10)**, para temas abiertos: `core:usuarios`, `usuario_nuevo`, `usuario`, `usuario_modificar`, `usuario_restablecer`, `usuario_reactivar`, `usuario_baja`, `usuario_quitar_foto`, `auditoria` y `auditoria_registro`. En las otras 220 rutas con roles el Administrador recibe 403.

**403 que lanza el servicio a un rol permitido (21 pares, 8 rutas; informativo, no está en ningún archivo de datos y puede crecer).** Ninguno trae el mensaje del decorador:

| Ruta | Roles permitidos que lo reciben | Mensaje | Dónde se origina |
|---|---|---|---|
| `core:desvincular_cuenta` | los 7 | «Esa cuenta no está en tu grupo de cuentas vinculadas.» | `core/servicios.py:62`: el id ficticio `1` no es de su grupo |
| `core:cambiar_de_cuenta` | los 7 | el mismo | el mismo |
| `comercial:compra_venta_reenviar_comprobante` | Gerente, Vendedor | «Tu cuenta no tiene acceso a esta acción.» | `comercial/servicios/comprobantes.py:98`: el contrato `1` no existe o está fuera del alcance |
| `comercial:suministro_reenviar_comprobante` | Gerente, Vendedor | el mismo | el mismo servicio |
| `compras:pago_nuevo` | Gerente | «Lo registra el Contador.» | `compras/servicios/pagos.py:113`: con un Contador activo, el Gerente no registra pagos |
| `contabilidad:iniciar` | Gerente | «Lo inicia el Contador: mientras haya un Contador activo, el Gerente no inicia la contabilidad.» | `contabilidad/servicios/ejercicios.py:393` |
| `contabilidad:cierre` | Gerente | «Solo el Contador, o el Gerente si no hay un Contador activo, cierra un ejercicio.» | `contabilidad/servicios/ejercicios.py:487` |

**Pruebas.** Comando de «Hecho cuando»: `python manage.py test core.tests.test_autorizacion_general --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`. Resultado: `Ran 9 tests in 29.750s — OK` (33 s de reloj con el arranque).

**Paso 4 (la prueba detecta).** Cada cambio fue temporal y se revirtió; el contenido de los tres archivos de producción volvió a ser idéntico al de `HEAD` y `git status` quedó con solo los dos archivos nuevos:
1. Se comentó `@rol_requerido` de `core.views.usuarios`: falla la prueba (a), nombrando `core:usuarios (/usuarios/)`. La (b) no la ve, porque sin decorador la ruta ya no figura entre las que declaran roles: esa falta la detecta la (a).
2. Se sacó `cliente:decision` de `RUTAS_PUBLICAS`: falla la (a), nombrando `cliente:decision (/cliente/enlace/)`.
3. Se neutralizó el `raise Http404` de `produccion/views_fuera_de_servicio.py`: falla la (b) para los 7 roles no permitidos (daban 403 del servicio y se esperaba 404).
4. Extra, para ver la (b) sobre el decorador: se desactivó el control de rol en `core/acceso.py` (`if False and …`): falla la (b) con 1.433 pares.

**Paso 5 (tiempo).** Las 9 pruebas juntas, 29,8 s en paralelo; en serie, unos 30 s. Menos que los 60 s del límite.

**Un tropiezo para que lo sepas.** Al revertir el paso 4 con `sed -i`, la terminal les cambió el fin de línea a `core/acceso.py`, `core/views.py` y `produccion/views_fuera_de_servicio.py` (de CRLF a LF), y `git status` los marcaba modificados aunque su contenido era idéntico. Los devolví a CRLF con Python y verifiqué con `git ls-files --eol`, `git diff` y `git status`.

**Verifiqué:**
- Las 9 pruebas pasan con el comando de «Hecho cuando» (29,8 s).
- Las cuatro demostraciones del paso 4 hacen fallar la prueba esperada y se revirtieron (`git diff` vacío; solo quedan los dos archivos nuevos).
- No hubo migraciones ni recorrido: la tarea no tiene pantallas ni flujos, así que no corresponde un `test_recorrido_*` ni `sqlmigrate`.

**Lo cubre una prueba:** que cada ruta declara roles o figura con motivo, las listas sin sobrantes, el 403 de cada rol no permitido (incluido el Administrador), que el rol permitido no recibe el 403 del decorador y la redirección al login sin sesión.

**No pude verificar:**
- Que cada uno de los 21 rechazos del servicio sea el correcto en sus condiciones reales. La prueba usa ids ficticios y un Contador activo, así que solo muestra que el 403 viene del servicio y no del decorador; el alcance de cada uno lo prueban los casos de uso de su tarea.
- Qué rutas de `RUTAS_PUBLICAS` y `RUTAS_SIN_ROLES` deberían ser distintas: lo decidís vos al revisar (pasos 2 y 3).
- La prueba corre con `--keepdb --parallel`; no corrí la suite completa (la corre el CI en el PR).

**Para el CI.** `core/tests/datos/` no lleva `__init__.py` y el módulo se importa como paquete de espacio de nombres, igual que ya funciona `demo/tests/datos/`. Si el CI lo quejara, la salida es agregar el archivo vacío.
