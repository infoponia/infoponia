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

- A 1366 px, la cabecera de «Producción» entra en una sola fila con las tres acciones (el Agrónomo) o con una (el Gerente); a 360 px, las tres acciones quedan en uno o dos renglones, sin desborde horizontal.
- Desde «Nueva orden» y «Nuevo registro» se llega a cada pantalla de antes, con los mismos permisos y condiciones.
- La bitácora tiene «volver».
- Ninguna prueba se borra ni se debilita; las que cambian por texto están en el «Cierre».
- Pruebas: `produccion/tests/test_ui10_acciones.py` y el recorrido.
- Comando de pruebas: python manage.py test produccion.tests comercial.tests demo.tests --keepdb --parallel --exclude-tag concurrencia
  --exclude-tag migracion

## Verificación a mano (la completa Claude Code al cerrar)

**Sin migración.** Todo se prueba con `python manage.py runserver` en `http://localhost:8000` (o el puerto que uses), con tu base de desarrollo. No hace falta ningún dato nuevo en la base: alcanza con las cuentas que ya tengas. Cuentas que necesitás:

- un **Agrónomo** con al menos un invernadero activo a su cargo, y **sin ninguna siembra concretada** en ese invernadero (así aparece «Lote existente»);
- el **Gerente**;
- un **Capataz** asignado a ese invernadero.

Si no tenés un invernadero sin siembra concretada, creá uno a mano desde «Invernaderos» (por ejemplo, «Norte UI10», con tu Agrónomo y tu Capataz) y dejalo sin siembras. No cargues datos con comandos. Nunca escribas una contraseña en un archivo del repo.

Para mirar el celular: en el navegador, `F12` → modo dispositivo (el ícono de celular) → ancho **360 px** (en «Dimensiones», escribí 360 × 740). Recargá la página después de cambiar el ancho.

Lo que **ya cubren las pruebas** (no hace falta mirarlo a mano): qué botones tiene cada rol, el orden y las clases de la cabecera, que cada opción abre con 200, los 404 y 403 por rol, los textos sin códigos internos, el enlace con y sin `?invernadero=`, el «volver» de la bitácora y el recorrido completo (`produccion.tests.test_recorrido_acciones_de_produccion`). **Lo que solo se ve a mano** es cómo se acomodan los botones (ancho) y cómo se siente.

### Como Agrónomo, a 1366 px (pantalla de computadora)

1. Entrá con el **Agrónomo** y abrí «Producción» (menú lateral). **Tiene que verse:** arriba, a la derecha del título «Producción», **tres** botones en **un solo renglón**: «Nueva orden» (verde sólido, con un «+»), «Nuevo registro» (borde verde, con un «+») y «Bitácora» (borde verde, con un reloj). No tiene que haber ningún otro botón («Nueva siembra», «Nueva transición», «Planificar cosecha», «Envasado», «Registrar lote existente» y «Registrar en bitácora» ya no están acá).
2. Tocá **«Nueva orden»**. **Tiene que verse:** la página «Nueva orden» con «‹ Producción» arriba y el texto «Elegí qué orden vas a planificar.». Opciones grandes, una por renglón, cada una con un ícono verde, un nombre y una línea: **Siembra** («Sembrar una variedad en sectores libres de un invernadero, con sus insumos reservados.»), **Transición de etapa** («Pasar las plantas de un lote a su etapa siguiente.») y **Cosecha** («Cosechar un lote que llegó a la maduración.»). Más abajo, un subtítulo **«Órdenes que ya existen»** y la opción **Envasado** («Reservar los envases de las entregas a realizar.»). Al final, en gris: «Las entregas y las cosechas de los contratos las planifica InfoPonia sola.».
3. Tocá **Siembra**: abre «Nueva siembra», como siempre (el «volver» de esa pantalla sigue yendo a «Producción»: no cambió). Volvé con «‹ Producción». Repetí con **Transición de etapa** («Planificar transición de etapa»), **Cosecha** («Planificar cosecha») y **Envasado** («Envasado»): las cuatro tienen que abrir sin error y sin una pantalla de «Prohibido».
4. De vuelta en «Producción», tocá **«Nuevo registro»**. **Tiene que verse:** el título **«Nuevo registro»** (ya no «Registrar en bitácora») y la pestaña del navegador «Nuevo registro · InfoPonia»; el selector «Invernadero (opcional)» y cuatro opciones: **Merma**, **Aplicación de insumos**, **Otro evento** y, al final, **Lote existente** («Un lote que ya estaba en cultivo antes de poner en marcha InfoPonia.»).
5. En «Nuevo registro», elegí el invernadero «Norte UI10» (o el que no tiene siembras concretadas) en el selector y tocá «Continuar». Tocá **Lote existente**: tiene que abrir «Registrar lote existente» **con ese invernadero ya elegido** en el desplegable. Volvé con «‹ Producción».
6. Con la misma pantalla «Nuevo registro», tocá **Merma**: arriba dice «‹ **Nuevo registro**» (ya no «Registrar en bitácora»); tocalo y vuelve a «Nuevo registro». Repetí con **Aplicación de insumos** y **Otro evento**.
7. De vuelta en «Producción», tocá **«Bitácora»**. **Tiene que verse:** arriba, sobre el título, el enlace **«‹ Producción»**. Elegí un invernadero (si hay más de uno) y verificá que el enlace sigue ahí. Tocalo: vuelve a «Producción».
8. Filtros vacíos: en «Producción», elegí un filtro que no devuelva órdenes (por ejemplo, Estado «Cancelada» si no tenés ninguna). **Tiene que verse:** «No hay órdenes con esos filtros» y «Probá con otros filtros o planificá una orden desde «Nueva orden».». Sin recargar la página (el filtro usa HTMX) la cabecera no cambia.

### Estado: sin «Lote existente»

9. Con el Agrónomo, concretá una siembra normal en el invernadero (o usá uno que ya la tenga). Abrí «Nuevo registro»: ahora tienen que verse **solo tres** opciones (Merma, Aplicación de insumos y Otro evento); «Lote existente» desaparece. Si el Agrónomo tiene **otro** invernadero sin siembras: elegí en el selector el invernadero que ya tiene la siembra y tocá «Continuar»; la opción «Lote existente» sigue (por el otro invernadero) y al tocarla **abre sin error** y sin ese invernadero elegido (lo elegís en el paso siguiente).

### Como Gerente

10. Entrá con el **Gerente** y abrí «Producción». **Tiene que verse:** **un solo botón**, «Bitácora» (a la derecha). Ni «Nueva orden» ni «Nuevo registro».
11. Escribí a mano en la barra del navegador `/produccion/ordenes/nueva/`: tiene que dar **404** («No existe esa página.»). Lo mismo con `/produccion/registrar/`.
12. Tocá «Bitácora»: tiene que mostrar «‹ Producción» arriba del título y llevar de vuelta a la lista.
13. Filtros vacíos (como el paso 8): el Gerente lee solo «Probá con otros filtros.», **sin** mención a «Nueva orden» (no tiene ese botón).

### Como Capataz

14. Entrá con el **Capataz**: su inicio y su bandeja («Mis órdenes») **no cambiaron**. La tarjeta «Registrar en bitácora» de la bandeja sigue con ese nombre; al tocarla se abre **«Nuevo registro»** con **tres** opciones (Merma, Aplicación de insumos y Otro evento; **no** «Lote existente») y arriba «‹ Mis órdenes».
15. Escribí a mano `/produccion/ordenes/nueva/` y `/produccion/ordenes/`: las dos tienen que dar **403** (el Capataz no ve esas páginas). La bitácora (`/produccion/bitacora/`) también da 403 (como antes).

### En el celular (360 px, modo dispositivo)

16. Con el Agrónomo, abrí «Producción». **Tiene que verse:** el título y los tres botones **bajan de renglón** (el título y «Nueva orden» arriba; «Nuevo registro» y «Bitácora» abajo, o una distribución parecida). **Ningún botón queda cortado** y **no hay barra de desplazamiento horizontal** en la página (probá arrastrar de costado). Esto es lo que importa: a 360 px los tres botones miden unos 380 px y el ancho útil son unos 328 px, así que bajan a dos renglones (ver «Cierre»).
17. Repetí los pasos 2, 4 y 7 (Nueva orden, Nuevo registro y Bitácora) a 360 px: las opciones grandes ocupan el ancho, el texto se lee entero y nada se desborda. Con el Gerente, el botón «Bitácora» entra en el primer renglón.

### Navegador real (obligatorio: hay pantallas nuevas y formularios)

18. **Navegador real.** Abrí una **ventana privada** y entrá con el Agrónomo. Hacé el camino completo: «Producción» → «Nueva orden» → «Siembra» → llená y enviá «Nueva siembra» hasta el final (resumen y «Confirmar planificación»); después «Nuevo registro» → «Otro evento» → escribí un evento y enviálo hasta el final; abrí «Bitácora» y verificá que el evento aparece. Después volvé a abrir «Producción» y «Nueva orden». Tienen que mostrar el resultado esperado. Si aparece «Prohibido (403)», «Verificación CSRF fallida» o un error en la consola del navegador (`F12`), avisá. Probá también **sin JavaScript** (en `F12` → Configuración → «Desactivar JavaScript», o desde la configuración del navegador): «Nueva orden», «Nuevo registro» y «Bitácora» son enlaces comunes y tienen que seguir funcionando.

## Cierre (la completa Claude Code al cerrar)

**Hecho.** Sin modelos, sin migraciones, sin servicios ni permisos nuevos. Una ruta nueva, `produccion:nueva_orden` (`ordenes/nueva/`), autorizada por D-112.

- **«Nueva orden»** (`views.nueva_orden`, `nueva_orden.html`): Siembra y Transición siempre; Cosecha y Envasado solo si `extensiones.entradas_de_comercial` los trae; subtítulo «Órdenes que ya existen» solo con Envasado. Gerente 404 (`_ocultar_al_gerente`, igual que «Nueva siembra»), Capataz 403 (decorador `rol_requerido`), sin sesión al ingreso, solo GET/HEAD.
- **Cabecera de «Producción»** (`lista.html`): «Nueva orden» (`btn-primary`), «Nuevo registro» (`btn-ghost`) y «Bitácora»; el Gerente, solo «Bitácora».
- **«Nuevo registro»** (`registrar.html`, `views_bitacora.registrar`): título, `<title>`, los tres «volver» y la cuarta opción «Lote existente» (`lote_existente_url`: la misma condición de antes, `lotes_existentes.invernaderos_disponibles` no vacío).
- **Bitácora** (`bitacora.html`): `a.back` a «Producción» arriba del título; `_bitacora_listado.html` y la pestaña de la ficha no cambian.
- **Estado vacío de la lista** (`_tabla_de_ordenes.html`): «Probá con otros filtros o planificá una orden desde «Nueva orden».»; para el Gerente (que no tiene ese botón), «Probá con otros filtros.». Antes decía «planificá una siembra nueva»; ninguna prueba afirmaba el texto.
- **Línea de base de la red de pantallas:** 10 filas nuevas de `/produccion/ordenes/nueva/` (Agrónomos 200, Gerente 404, el resto 403); ninguna otra pantalla cambió (la diferencia que mostró la red fueron exactamente esas 10).

**Pruebas.** `python manage.py test produccion.tests comercial.tests demo.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`: **4386 pruebas, OK** (549 s). Nuevas: `produccion/tests/test_ui10_acciones.py` (`NuevaOrdenVistaTests`, `CabeceraDeProduccionTests`, `NuevoRegistroVistaTests`, `VolverDeLaBitacoraTests`) y `produccion/tests/test_recorrido_acciones_de_produccion.py`.

### Verifiqué
- El recorrido (`RecorridoDeAccionesDeProduccionTests`): el Agrónomo sigue los enlaces de «Producción» → «Nueva orden» → «Siembra», → «Nuevo registro» → «Lote existente», → «Bitácora» → «Producción»; con una siembra concretada «Lote existente» desaparece; el Gerente ve solo «Bitácora» (404 en las demás); el Capataz, 403 en «Producción» y «Nueva orden» y tres opciones en «Nuevo registro».
- La red de pantallas (`demo.tests.test_red_de_pantallas`): sin 500, sin códigos internos, con la línea de base actualizada.
- Que `hay_lotes_existentes` no la lee nadie más (Grep en plantillas, vistas y pruebas) y que `test_ordenes_lectura.py` cuenta consultas de los servicios (`ordenes.*`), no de la vista; `test_no_hace_consultas_por_fila` compara dos corridas entre sí. Ninguna cambia de resultado al quitar la consulta.
- Que `.page-h` envuelve (`flex-wrap:wrap`), `.btn` no parte el texto (`white-space:nowrap`) y el marco usa `minmax(0,1fr)` (leyendo `infoponia.css`, líneas 51, 223, 270).

### Lo cubre una prueba
Qué botones tiene cada rol, su orden y sus clases (`CabeceraDeProduccionTests`); que las cuatro opciones abren con 200 con el registrante real; Cosecha/Envasado con y sin las entradas de `comercial`; 404/403/302 por rol; `?invernadero=` con el elegido disponible y no disponible (y que el destino abre sin errores); el «volver» de la bitácora (y que la pestaña y la respuesta HTMX no lo llevan); los textos sin códigos internos; el estado vacío por rol.

### No pude verificar
- **El ancho de la cabecera a 1366 px y a 360 px.** No abro un navegador (D-96): lo deduje de la hoja de estilos. Estimación (Inter 13,5 px, relleno de 15 px, ícono de 15 px): «Nueva orden» ≈ 128 px, «Nuevo registro» ≈ 147 px, «Bitácora» ≈ 108 px, más 12 px de separación. A 1366 px el título y los tres botones suman ≈ 530 px y el contenido tiene más de 1000 px: **un renglón**. A 360 px el ancho útil son 328 px (360 menos 16 + 16 de relleno): entran el título y «Nueva orden» (≈ 257 px) y los otros dos pasan al renglón siguiente (≈ 267 px): **dos renglones, sin desborde** porque el contenedor envuelve y ningún botón pasa de 328 px. Es una estimación: lo confirman los pasos 1 y 16 de la «Verificación a mano».
- **Lo que solo ve un navegador:** el CSRF, el encabezado `Origin` y el JavaScript (paso 18, «navegador real»).
- **Tamaño exacto de los botones con la fuente real** (los números de arriba son una estimación, no una medición).

### Pruebas que cambiaron por un texto o por un botón que se mudó (D-109 punto 2; D-112 punto 7)

| Prueba | Qué afirmaba | Qué afirma ahora | Por qué |
|---|---|---|---|
| `produccion/tests/test_transicion_vistas.py` · `test_pre_el_detalle_y_la_lista_muestran_solo_los_botones_que_la_cuenta_puede_usar` | Agrónomo: «Nueva transición» en `produccion:ordenes`; Gerente: no | Agrónomo: la lista ya no lo tiene y `nueva_orden` lleva a `nueva_transicion`; Gerente: la lista no lo tiene y `nueva_orden` da 404 | El botón se mudó de la cabecera a «Nueva orden» (misma condición) |
| `produccion/tests/test_prod_reg_lte_vistas.py` · `test_regla_la_accion_se_ve_solo_si_hay_un_invernadero_disponible` | «Registrar lote existente» en `ordenes`: sí para el Agrónomo con invernadero disponible; no para el Gerente ni con siembra normal concretada | El enlace a `registrar_lote_existente` en `registrar` con esas mismas condiciones; la lista ya no tiene el texto; el Gerente recibe 404 en `registrar` | El botón se mudó a «Nuevo registro» (misma condición) |
| `produccion/tests/test_recorrido_lote_existente.py` · `test_recorrido_del_agronomo_con_un_invernadero_sin_siembras` (paso 1 y el final) | Lo mismo, buscando «Registrar lote existente» en `ordenes` | Lo mismo, buscando el enlace en `registrar` (y que la lista ya no lo tiene) | Ídem |
| `comercial/tests/test_cosechas_vistas.py` · `test_regla_la_lista_filtrada_por_cosecha_muestra_origen_contrato_y_los_botones_del_agronomo` | Agrónomo: «Planificar cosecha» en la lista filtrada por Cosecha; Gerente: no | Agrónomo: el enlace a `comercial:cosecha_planificar` en `nueva_orden` (y no en la lista; los demás textos siguen en la lista); sin entradas de `comercial`: no aparece; Gerente: 404; Capataz: 403 | El botón se mudó a «Nueva orden». Autorizado por el estudiante (29/11/2026); el código de `comercial` no cambió |
| `comercial/tests/test_recorrido_cosechas.py` · `test_recorrido_de_las_cosechas_por_rol_y_por_estado` (paso 2) | «Planificar cosecha» entre los textos de la lista del Agrónomo | El enlace a `comercial:cosecha_planificar` en `nueva_orden` y «Planificar cosecha» ausente de la lista | Ídem |
| `demo/tests/datos/pantallas_esperadas.json` (línea de base) | Sin `/produccion/ordenes/nueva/` | Con sus 10 filas | Ruta nueva (D-109 punto 3) |

No se borró ni se debilitó ninguna prueba.

### Fuera de lo que la tarea permitía de forma explícita (autorizado por el estudiante)
- Quité la clave `hay_lotes_existentes` y su cálculo (`lotes_existentes.invernaderos_disponibles`) de la vista `lista` en `produccion/views.py`: quedó sin consumidor y sumaba una consulta por carga. Es solo lectura y solo quita código muerto.
- `comercial/tests/test_cosechas_vistas.py` y `test_recorrido_cosechas.py` (arriba).

### Pantallas: lo que se corrigió del prototipo (D-61)
No hay prototipo de estas pantallas; las armé con `bigopt`, `page-h`, `back`, `btn`, `hint` y `h2` como están, sin estilos nuevos.

| Qué | Qué se hizo | Por qué |
|---|---|---|
| «Nueva orden» (pantalla nueva) | Opciones grandes con ícono, nombre y una línea, como «Nuevo registro»; Envasado aparte bajo «Órdenes que ya existen»; ayuda al final | D-112 punto 2 |
| Estado vacío de la lista | Menciona «Nueva orden» solo si la cuenta tiene ese botón | D-30: no apuntar a un botón que la cuenta no ve; el Gerente no tiene «Nueva orden» |
| Cabecera del Gerente | El `spacer` queda delante de «Bitácora» para que siga a la derecha, como antes en las demás cuentas | Consistencia con la cabecera del Agrónomo |

### Afina D-112 (aplicado en M3)
- **Punto 3, «Lote existente» con `?invernadero=`.** D-112 dice «con `?invernadero=` si se eligió uno». Se implementó, por decisión del estudiante del 29/11/2026, así: el parámetro va **solo si el invernadero elegido está entre los disponibles para un lote existente** (`invernaderos_disponibles`); si el elegido ya tiene una siembra normal concretada, el enlace va sin parámetro y se elige en el paso siguiente, porque con `?invernadero=` de ese invernadero la pantalla abriría con un error. Propuesta de frase para D-112 punto 3: «…→ `produccion:registrar_lote_existente` (con `?invernadero=` solo si el invernadero elegido está entre los disponibles para un lote existente)…».
- **«Hecho cuando» de UI-10.** Hoy dice «en 1366 px y en 360 px, la cabecera de “Producción” entra en un renglón con tres acciones (el Agrónomo) o una (el Gerente)». Propuesta: «**A 1366 px**, una sola fila con las tres acciones (el Agrónomo) o con una (el Gerente); **a 360 px**, las tres acciones en uno o dos renglones, **sin desborde horizontal**». Ni D-112 (punto 1) ni UX-37 piden «un renglón» en el celular: D-112 fija las tres acciones y UX-37 describe el problema de los siete botones («dos renglones» a 1366 px). El «un renglón» a 360 px sale solo del «Hecho cuando» de la tarea. No hace falta tocar D-112 por esto.
- **UI-08d.** Línea propuesta para `docs/tareas/core/UI-08-sistema-de-diseno.md`, en UI-08d (`produccion`): «Revisar en el celular (360 px) la cabecera de «Producción» (tres botones que hoy bajan a dos renglones) y las páginas nuevas «Nueva orden» y «Nuevo registro» (D-112, UI-10); si hace falta, un ajuste de la cabecera con las reglas comunes.»

### Para los temas abiertos (`docs/temas_abiertos.md`)
- **Tarjeta del Capataz.** En la bandeja del Capataz la tarjeta dice «Registrar en bitácora» (D-112, punto 4: no se toca) y lleva a una pantalla que ahora se titula «Nuevo registro». El pulido de textos lo revisa UI-08d.
- **Notificación de `comercial`.** El texto de la notificación al Agrónomo dice «Está en Producción › Envasado.» (`comercial/servicios/entregas.py:484`, afirmado por `test_com_pnf_ent.py:471,517,520`); desde UI-10 el camino es Producción › Nueva orden › Envasado. Es de `comercial` (fuera de los límites de UI-10): corregirlo en una tarea de `comercial` o en UI-08f, actualizando esas pruebas.
- **D-112, `?invernadero=`** (afinado arriba).
