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

## Verificación a mano (la completa Claude Code al cerrar)

## Cierre (la completa Claude Code al cerrar)

Anotá en el «Cierre» las rutas que quedaron en `RUTAS_SIN_ROLES` con su motivo, para que el estudiante confirme que cada una es a propósito.
