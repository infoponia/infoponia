# UI-10 · Producción: «Nueva orden», «Nuevo registro» y «Bitácora» en la cabecera, y «volver» en la bitácora

Estado: pendiente | App: produccion (plantillas, una vista de lectura y una ruta) | Rama: feature/ui-10-acciones-de-produccion | Ronda: —

Depende de: UI-02 y UI-06 (mergeadas: la red de pantallas y el patrón de resumen). Si alguna no está, frená. Va **antes de UI-08d** (D-112,
punto 8). No depende de IOT-08a ni de IOT-08b.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo
que necesitás no está en «Leer», frená (L9). Rige la **regla de no romper** de D-109 (punto 2), con la única excepción que fija D-112: una
ruta nueva, `produccion:nueva_orden`.

**Qué resuelve.** La cabecera de «Producción» muestra al Agrónomo hasta siete botones en dos renglones (UX-37). Quedan tres: «Nueva orden»,
que abre un selector de las órdenes que puede planificar; «Nuevo registro», que abre el de los registros (el actual «Registrar en bitácora»,
con el lote existente sumado); y «Bitácora». Además, la bitácora gana su «volver» (UX-38).

## Hallazgos incluidos

| ID | Qué | Dónde está |
|---|---|---|
| UX-37 | Siete acciones en la cabecera de «Producción» | `docs/revision_interfaz_2026-11-27.md` (al final) y D-112 |
| UX-38 | La bitácora sin «volver» | ídem |

No hay casos de uso nuevos: las acciones llevan a las mismas pantallas de siempre (PROD-PNF-SMB, PROD-PNF-TRN, PROD-PNF-CSC, PROD-PNF-ENV,
PROD-REG-MRM, PROD-REG-APL, PROD-REG-EVT, PROD-REG-LTE, PROD-CNS-BIT), con los mismos permisos.

## Leer

- Decisiones: **D-112** (completa), D-109 (puntos 2 y 3), D-64 (punto 11, las entradas de `comercial`), D-61, D-30, D-47.
- Reglas: .claude/rules/interfaz.md (en particular «Revisión de interfaz»), .claude/rules/pruebas.md.
- Código a leer:
  - `produccion/templates/produccion/lista.html` (la cabecera), `registrar.html` (el selector `bigopt` que se copia), `bitacora.html`,
    `registrar_merma.html`, `registrar_aplicacion.html`, `registrar_evento.html` (sus «volver»), `registrar_lote_existente.html` (el
    «volver» que se copia en la bitácora);
  - `produccion/views.py` (`ordenes`: de dónde salen `entradas`, `hay_lotes_existentes` y `es_gerente`; `nueva_siembra`: cómo trata al
    Gerente y al Capataz), `produccion/views_bitacora.py` (`registrar`, `_ocultar_al_gerente`), `produccion/urls.py`,
    `produccion/extensiones.py` (`entradas_de_comercial`), `produccion/servicios/lotes_existentes.py` (`invernaderos_disponibles`);
  - las pruebas que miran la cabecera: `produccion/tests/test_transicion_vistas.py`, `test_prod_reg_lte_vistas.py`,
    `test_recorrido_lote_existente.py`, `test_eventos_vistas.py`, `test_produccion_vistas.py`, y `demo/tests/test_red_de_pantallas.py`.

## Límites

- Crea modelos: ninguno. Migraciones: ninguna.
- Permitido:
  - `produccion/urls.py`: **una** ruta nueva, `ordenes/nueva/` (`nueva_orden`). Ninguna otra ruta ni nombre cambia;
  - `produccion/views.py`: la vista `nueva_orden` (solo lectura, mismos decoradores y trato del Gerente y del Capataz que `nueva_siembra`);
    `produccion/views_bitacora.py`: en `registrar`, sumar al contexto si se ofrece el lote existente (lectura);
  - plantillas de `produccion`: `lista.html` (cabecera), `nueva_orden.html` (nueva), `registrar.html`, `bitacora.html` y los «volver» de
    `registrar_merma.html`, `registrar_aplicacion.html` y `registrar_evento.html`;
  - las pruebas que afirman los botones de la cabecera: se **actualizan** para afirmar la misma condición en la página nueva (D-109 punto 2;
    D-112 punto 7) y se listan en el «Cierre»;
  - al cerrar (M3), `docs/tareas/README.md`, `docs/estado.md`, `docs/revision_interfaz_2026-11-27.md` (columna «Tarea» con el PR) y la
    sección de la tarea en `docs/revisiones_pendientes.md`.
- Nada de `comercial`: sus entradas (`planificar_cosecha`, `envasado`) se usan como llegan. Tampoco la bandeja del Capataz (D-112, punto 4).
- Dependencias nuevas: ninguna.
- Fuera de alcance: los «volver» de Nueva siembra, Nueva transición, Planificar cosecha y Envasado (D-112, punto 6); el mantenimiento
  técnico en «Nueva orden» (D-112, alternativas); estilos nuevos en `infoponia.css` (usá `bigopt`, `page-h`, `back` y `btn` como están).

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Página «Nueva orden»** (D-112, punto 2): ruta, vista y `nueva_orden.html` con el componente de `registrar.html`. Las opciones de Cosecha
   y Envasado solo si `entradas` las trae; el subtítulo «Órdenes que ya existen» solo si hay Envasado. «Volver» a «Producción». Pruebas
   (`produccion/tests/test_ui10_acciones.py`, `NuevaOrdenVistaTests`): el Agrónomo ve Siembra y Transición siempre, y Cosecha y Envasado con
   y sin las entradas de `comercial` (registrante falso, como las pruebas de COM-04a); el Gerente obtiene lo mismo que en «Nueva siembra»
   (404) y el Capataz, 403; sin sesión, al ingreso; cada opción lleva a su URL; textos sin códigos (D-109).
2. **Cabecera de «Producción»** (D-112, punto 1): «Nueva orden» (`btn-primary`, ícono `plus`), «Nuevo registro» (`btn-ghost`, ícono
   `plus`) y «Bitácora» (como está). El Gerente, solo «Bitácora». Pruebas: las tres acciones para el Agrónomo, una para el Gerente; y las que
   hoy buscan «Nueva transición» y «Registrar lote existente» en `produccion:ordenes` pasan a buscarlas en «Nueva orden» y en «Nuevo
   registro» con la misma condición (D-112, punto 7).
3. **«Nuevo registro»** (D-112, puntos 3 y 4): título, `<title>`, los tres «volver» y la cuarta opción «Lote existente» (Agrónomo, con la
   condición de hoy; con `?invernadero=` si hay uno elegido). Pruebas (`NuevoRegistroVistaTests`): el Agrónomo con y sin invernadero
   disponible para lote existente; el Capataz ve tres opciones y su «volver» a «Mis órdenes»; corré **todas** las de
   `test_eventos_vistas.py` y `test_prod_reg_lte_vistas.py`.
4. **«Volver» en la bitácora** (D-112, punto 5). Prueba: el enlace a `produccion:ordenes` con el texto «Producción», para el Agrónomo y el
   Gerente; la pestaña «Bitácora» de la ficha del invernadero (que usa `_bitacora_listado.html`) no cambia.
5. **Recorrido** (`produccion/tests/test_recorrido_acciones_de_produccion.py`, D-96): el Agrónomo entra a «Producción», toca «Nueva orden» →
   «Siembra» y llega a «Nueva siembra»; vuelve, toca «Nuevo registro» → «Lote existente»; entra a «Bitácora» y vuelve con «Producción». El
   Gerente ve solo «Bitácora». Corré la red de pantallas (`demo/tests/test_red_de_pantallas.py`): la página nueva entra sola si la red sigue
   los enlaces; si no, sumala a su lista.

Si el tiempo apremia, lo último que se recorta es: nada (la tarea es chica).

## Hecho cuando

- En 1366 px y en 360 px, la cabecera de «Producción» entra en un renglón con tres acciones (el Agrónomo) o una (el Gerente).
- Desde «Nueva orden» y «Nuevo registro» se llega a cada pantalla de antes, con los mismos permisos y condiciones.
- La bitácora tiene «volver».
- Ninguna prueba se borra ni se debilita; las que cambian por texto están en el «Cierre».
- Pruebas: `produccion/tests/test_ui10_acciones.py` y el recorrido.
- Comando de pruebas: python manage.py test produccion.tests comercial.tests demo.tests --keepdb --parallel --exclude-tag concurrencia
  --exclude-tag migracion

## Verificación a mano (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code escribe los pasos para el estudiante, con mucho detalle (`docs/patrones/verificacion_a_mano.md`, D-96): con qué cuenta entrar (Agrónomo, Gerente, Capataz), dónde tocar y
qué tiene que ver, a 1366 px y en el celular (o con el modo de dispositivo del navegador), y qué cubre ya una prueba. Incluye el paso de «navegador real».
Antes de los pasos van tres listas: **Verifiqué**, **Lo cubre una prueba** y **No pude verificar** (y por qué). -->

## Cierre (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code suma:
### Pruebas que cambiaron por un texto (D-109, punto 2)
| Prueba | Qué afirmaba | Qué afirma ahora | Por qué |
-->
