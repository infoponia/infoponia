# UI-15 · Componentes comunes: ventana, «Qué va a pasar», avisos, filtros, paginación, pestañas, selector, resumen lateral y ficha

Estado: pendiente | App: core (plantillas parciales, `infoponia.js`, `desplegable.js` e `infoponia.css`) | Rama: feature/ui-15-componentes | Ronda: «Rediseño 1» (D-01-ui)

Depende de: UI-12 (mergeada). Puede ir en paralelo con UI-13 y UI-14 solo si no tocan `infoponia.css` al mismo tiempo
(`docs/patrones/trabajo_en_paralelo.md`). Si UI-12 no está, frená.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo
que necesitás no está en «Leer», frená (L9). Rige la regla de no romper con las excepciones de D-01-ui (punto 10). No hay cambios rojos.

**Qué resuelve.** Hoy cada app arma a mano sus ventanas, avisos, filtros y estados vacíos. Las 23 ventanas repiten el mismo marcado
(`.ov` y `.modal`) con variaciones sin razón, y hay dos clases de estado vacío (`.empty` y `.vacio`). Esta tarea deja **una pieza por
componente** del sistema de diseño (`docs/diseno/componentes/`): un parcial o una plantilla base, sus reglas de CSS y, donde hace falta,
su comportamiento en JavaScript. Todas tienen pruebas que las dibujan solas.

Se aplican de una vez solo donde el componente ya es común: la paginación (12 listas usan `core/_paginacion.html`) y el aviso breve
(`infoponia.js`). Cada pantalla pasa a usar las demás piezas en su subtarea de UI-17, app por app, y el Inicio en UI-16.

## Casos de uso incluidos

Ninguno: son piezas de interfaz.

## Leer

- Decisiones: **D-01-ui** (puntos 7, 8, 9 y 10), D-29 (completa: avisos breves, envíos en curso y errores de HTMX), D-24 (desplegable
  propio), D-109 (puntos 8, 9 y 10), D-30.
- Diseño: `docs/diseno/README.md` («Patrones de pantalla» y «Tablas y formularios») y las fichas, con su `.html`, de Ventana, QueVaAPasar,
  Aviso, AvisoBreve, EstadoVacio, BarraFiltros, Pestanas, Selector, Opciones, ResumenLateral, Seccion, DatosFicha, EtiquetaEstado, Tabla,
  ListaCelular, Pendiente, Indicador y Tarjeta.
- Reglas: `.claude/rules/interfaz.md` (entera: es la que más usa esta tarea), `.claude/rules/pruebas.md`.
- Código a leer:
  - `core/static/core/js/infoponia.js` (`mostrarAviso`, `abrirVentana`, `data-llevar-vista`, envíos en curso) y
    `core/static/core/js/desplegable.js`;
  - `core/templates/core/_paginacion.html` y sus 12 usos (Grep);
  - tres ventanas de hoy, como muestra de las variantes: `maestros/templates/maestros/sectores/_ventana_baja.html`,
    `compras/templates/compras/proveedores/_ventana_baja.html` y `comercial/templates/comercial/contratos/cancelar.html` (la de UI-11);
  - un formulario con resumen lateral de hoy: `comercial/templates/comercial/contratos/_cuerpo.html` (`.cv-resumen`) y
    `comercial/static/comercial/css/comercial.css`;
  - las pruebas: `core/tests/test_interfaz.py` (avisos, foco y paginación) y `demo/tests/test_red_de_pantallas.py`.

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Rutas: ninguna.
- Permitido:
  - `core/templates/core/componentes/` (carpeta nueva) para los parciales y las plantillas base de los componentes;
  - `core/templates/core/_paginacion.html` (se reescribe por dentro sin cambiar lo que recibe);
  - `core/static/core/js/infoponia.js`, `core/static/core/js/desplegable.js` y un archivo nuevo `core/static/core/js/resumen.js` (el
    resumen lateral), cargado desde `base.html` con `{% static_v %}` y `defer`;
  - `core/static/core/css/infoponia.css`;
  - un template tag de presentación si hace falta para un componente (por ejemplo, el plural de los pendientes), en `core/templatetags/`
    (amarillo);
  - las pruebas que afirman el aviso breve o la paginación: se actualizan y se listan en el «Cierre».
- Ninguna pantalla de las apps cambia, salvo por lo que cambia el parcial común de la paginación y el aviso breve.
- Dependencias nuevas: ninguna.
- Fuera de alcance: usar los componentes en las pantallas (UI-16 y UI-17).

## Los componentes

Cada uno se usa igual en todas las apps. El nombre del parcial va entre paréntesis.

| Componente | Pieza | Qué recibe | Notas |
|---|---|---|---|
| Ventana | Plantilla base `core/componentes/ventana.html`, que cada ventana extiende (bloques `titulo`, `subtitulo`, `cuerpo`, `acciones`) | `tamano` («simple», 480 px; «consecuencias», 640 px), `id_titulo` | Marcado de hoy (`.ov[data-ventana] > .modal[role=dialog][aria-modal][aria-labelledby]`), así `abrirVentana` no cambia. Pie con «Volver» (secundario, `data-cerrar-ventana`) a la izquierda y la acción a la derecha. En menos de 760 px, a pantalla entera con los botones fijos abajo |
| Qué va a pasar (`_que_va_a_pasar.html`) | Parcial | `items` (lista de textos) | Título «Qué va a pasar» y viñetas, sin íconos |
| Aviso (`_aviso.html`) | Parcial | `tipo` («atencion», «critico», «info», «correcto»), `titulo` (la primera frase, en negrita), `texto` | Con ícono. `role="alert"` solo si se pide con `anunciar=True` |
| Estado vacío (`_estado_vacio.html`) | Parcial | `titulo`, `texto`, opcionales `accion_texto` y `accion_url`, y `con_filtros` (con `quitar_filtros_url`) | Unifica `.empty` y `.vacio` en `.empty` (los dos estilos quedan hasta UI-17, que cambia cada uso) |
| Barra de filtros | Reglas de CSS y un parcial `_mas_filtros.html` (`<details>` con la cantidad activa) | `cantidad_activa` y el contenido | La fila no pasa a dos renglones. En el celular, «Buscar» y el botón «Filtros». Cada lista arma sus campos; esto da la forma |
| Paginación (`_paginacion.html`) | El parcial de hoy, reescrito | Lo mismo que hoy (`numero`, `paginas`, `cantidad`, `sustantivo`, `base`, `ruta`, `hx_*`, `siempre`, `singular`, `etiqueta`) | «Mostrando 1 a 8 de 23 órdenes» a la izquierda; Anterior, números y Siguiente a la derecha, la actual con `aria-current="page"`. En el celular, «Anterior · Página 1 de 3 · Siguiente». Necesita `por_pagina` (opcional, si falta solo dice «23 órdenes») |
| Pestañas (`_pestanas.html`) | Parcial | `etiqueta` (nombre del `tablist`), `pestanas` (lista de texto, URL, activa y grupo «dia» o «config»), `separar` | Separador entre lo del día y la configuración; en el celular se desplazan de costado dentro de su franja y la activa queda a la vista (`scrollIntoView` sin animación) |
| Opciones (`_opciones.html`) | Parcial | `nombre` del campo, `etiqueta`, `opciones` (valor y texto), `elegida`, `errores` | **Se hace con `<input type="radio">` dentro de un `fieldset` con `legend`**, con el aspecto del componente. Así funciona sin JavaScript y se envía con el formulario. La ficha dice `<button aria-pressed>`: se corrige acá, y va al «Cierre» |
| Selector | `desplegable.js` y sus reglas | `<select data-desplegable>` con `data-detalle` en cada `<option>` (la segunda línea) | Cerrado: código y nombre, en dos renglones si no entra (crece, nunca corta). Abierto: cada opción en dos renglones. El detalle de la elegida va debajo del control como ayuda |
| Resumen lateral | Reglas de CSS y `resumen.js` | Atributos en el formulario: `data-resumen` (el `aside`), `data-resumen-valor="<name>"`, `data-resumen-linea`, `data-resumen-total` | Ver el paso 6 |
| Sección | Reglas de CSS (`.sec`, `.sec-num`, `.sec-h`) | — | Número en el color 1 (D-01-ui, punto 4) |
| Datos de ficha (`_datos_ficha.html`) | Parcial | `estado` (texto y clase), `frase` (lo que falta), `datos` (lista de etiqueta, valor y origen opcional) | Tres columnas en escritorio, una en el celular; el origen en una tercera línea |
| Etiqueta de estado | Reglas de `.status-badge` | — | 14 px y 28 px de alto (UI-12 ya las tomó; se verifica) |
| Lista del celular (`_lista_celular.html`) | Parcial | `filas` (código, estado, nombre, lugar y fecha, monto, URL) | La tarjeta entera es el enlace |
| Pendiente (`_pendiente.html`) | Parcial | `cantidad`, `singular`, `plural`, `detalle`, `gravedad` («critico», «plazo», «espera»), `url`, `nombre_accesible` | El botón dice «Revisar» y su nombre accesible, «Revisar: …» |
| Indicador (`_indicador.html`) | Parcial | `que_mide`, `cifra`, `contexto`, `tono` («atencion», «mejora», «neutro»), `url` opcional | Sin el punto de color |

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Ventana.**
   - `core/componentes/ventana.html` con los bloques de la tabla.
   - **Migrar como muestra** tres ventanas de `core` a que la extiendan, sin cambiar sus textos, `name`, `value` ni `hx-*`:
     `core/_ventana_vincular.html`, `core/_ventana_desvincular.html` y `core/usuarios/_ventana_confirmar.html` (restablecer, reactivar y
     baja). Las demás de `core` (`_ventana_temporal.html`, `_ventana_invitacion.html`), en UI-17a; las de las demás apps, en su subtarea.
   - **Prueba** (`core/tests/test_ui15_componentes.py`, `VentanaTests`):
     - se dibuja con los dos tamaños;
     - tiene `role="dialog"`, `aria-modal` y `aria-labelledby` que apunta al título;
     - «Volver» es un botón secundario con `data-cerrar-ventana`;
     - la acción destructiva usa `btn-danger` solo si se pide;
     - las tres ventanas migradas siguen pasando sus pruebas.
2. **Aviso breve** (D-29, enmendado por D-01-ui, punto 9).
   - `mostrarAviso` deja el de éxito como hoy (10 s, barra, pausa al pasar el puntero y al tomar el foco: si hoy no pausa, se suma).
   - El de error **no se va solo**: no lleva barra ni temporizador y su región es `role="alert"`.
   - El botón para cerrar mide 44 × 44.
   - Uno a la vez: uno nuevo reemplaza al anterior.
   - **Pruebas:** se actualizan las de `test_interfaz.py` que afirman la barra o la duración del de error. Se suma una que comprueba, en la
     hoja y en `infoponia.js`, que el error no tiene temporizador. Leé el JS como texto, como las pruebas de hoy.
3. **Aviso, Qué va a pasar y Estado vacío.**
   - Los tres parciales y sus reglas.
   - El aviso de atención lleva borde izquierdo de 5 px en `--estado-atencion`, ícono y la primera frase en negrita del color del aviso.
   - **Foco de lo que se lleva a la vista** (`data-llevar-vista` y `{% llevar_vista_una_vez %}`, D-109 punto 9): el elemento recibe el
     foco por programa (`tabindex="-1"`) y hoy dibuja un recuadro negro alrededor del texto (visto en Cerrar ejercicio, el 17/12/2026). Esos
     elementos no muestran anillo de foco, porque no son controles; los controles conservan el suyo. Va en `infoponia.css`, con una prueba
     que lee la regla.
   - **Pruebas** (`AvisoTests`, `QueVaAPasarTests`, `EstadoVacioTests`):
     - cada tipo de aviso con su clase y su ícono;
     - `role="alert"` solo con `anunciar`;
     - «Qué va a pasar» sin íconos;
     - estado vacío con y sin acción, y con filtros («No hay resultados para estos filtros.» y «Quitar filtros»).
4. **Barra de filtros, paginación, pestañas y lista del celular.**
   - Los parciales y sus reglas.
   - La paginación cambia por dentro, sin cambiar sus parámetros: las 12 listas que la usan quedan con la paginación nueva sin tocarlas.
   - **Pruebas:**
     - la paginación con 1, 2 y 30 páginas (los números se acortan con «…» alrededor de la actual), conservando los filtros de `base` y
       el `hx-*`;
     - las pestañas con y sin separador, con `aria-selected` en la activa;
     - «Más filtros» con la cantidad;
     - la lista del celular con un nombre de 100 caracteres, que no se corta;
     - las pruebas de paginación de cada lista (Grep `test_paginacion`), corridas sin cambios.
5. **Opciones y Selector.**
   - **Opciones:** el parcial con radios y su aspecto.
   - **Selector:** `desplegable.js` suma la segunda línea (`data-detalle`), el texto que crece en dos renglones y la ayuda debajo del
     control con el detalle de la elegida. El teclado y el respaldo sin JavaScript (el `<select>` nativo) no cambian.
   - **Pruebas:**
     - Opciones: una opción elegida queda `checked` y el `fieldset` tiene su `legend`; sin elegir y con error, el error se asocia con
       `aria-describedby`;
     - Selector: `desplegable.js` copia `data-detalle` (prueba de lectura del JS, como las de hoy, y una de la plantilla de una opción
       con detalle).
6. **Resumen lateral en vivo** (D-01-ui, punto 8). `resumen.js`, sin pedidos al servidor y sin validar:
   - **Valores elegidos:** copia el texto visible de cada campo marcado con `data-resumen-valor` (el texto de la opción elegida, no su
     valor) a su lugar en el `aside`.
   - **Líneas:** cuenta las filas `data-resumen-linea` y, en cada una, multiplica `data-cantidad` por `data-precio` si los dos son números
     válidos (con coma decimal, como se escribe en Argentina). Muestra «20 × $ 1.200,00» y el subtotal.
   - **Total:** suma los subtotales y lo pone en `data-resumen-total`. Si una línea no es válida, el total muestra «—».
   - **Lo que no sabe** (lo que solo calcula el servidor): queda en «—», con la ayuda «Se calcula al confirmar».
   - **Cuándo se actualiza:** escucha `input` y `change` del formulario, sin `hx-*` ni pedidos. Es la regla de INV-02, que sigue para el
     servidor.
   - **Moneda:** usa el mismo formato que el filtro `pesos` del servidor («$ 1.200,00»). Una prueba compara las dos salidas con los mismos
     números.
   - **Aspecto:** columna de 300 px, fija al desplazar, con la acción al pie. En el celular baja debajo del formulario.
   - **Pruebas** (`ResumenTests`):
     - lectura de `resumen.js`: no llama a `fetch`, `XMLHttpRequest` ni `htmx`;
     - las funciones de formato y de cálculo se prueban con casos dados, en `core/tests/datos/resumen_casos.json`, con una prueba que
       corre el mismo cálculo en Python y compara: 0, decimales con coma, miles con punto, vacío e inválido;
     - una plantilla de prueba con dos líneas se dibuja con los atributos correctos.

     No se agrega ningún motor de JavaScript a las pruebas (no hay dependencias nuevas). Lo que no se pueda probar así va a «No pude
     verificar» y a la «Verificación a mano».
7. **Sección, Datos de ficha, Etiqueta de estado, Pendiente e Indicador.**
   - Los parciales y sus reglas.
   - Plural en los pendientes: «1 alerta crítica» y «2 alertas críticas» salen de `singular` y `plural`, sin reglas automáticas.
   - **Pruebas:**
     - datos de ficha con el origen y con un valor largo;
     - el pendiente en singular y en plural, con su nombre accesible;
     - el indicador sin punto de color.
8. **Recorrido** (`core/tests/test_recorrido_ui15_componentes.py`, D-96):
   - el Gerente abre una lista paginada (Clientes con 51) y pasa de página con los filtros puestos;
   - abre «Mi perfil» y la ventana de vincular (una de las migradas) y la cierra;
   - un error de un formulario de `core` deja el aviso de error sin temporizador en el HTML (`data-tipo="error"`).
9. Red de pantallas entera, comando de pruebas y M1 a M4. La línea de base no debería cambiar. Si cambia, cada línea va al «Cierre».

Si el tiempo apremia, lo último que se recorta es: la lista del celular, el pendiente y el indicador (los parciales pasan a UI-16 y UI-17).

## Hecho cuando

- Cada componente de la tabla tiene su pieza en `core`, con sus pruebas.
- La paginación nueva se ve en las 12 listas que ya la usaban, con sus filtros.
- El aviso breve de error no se va solo y el de éxito sí.
- El resumen lateral se completa en el navegador sin pedir nada al servidor.
- Pruebas: `core/tests/test_ui15_componentes.py`, `core/tests/test_recorrido_ui15_componentes.py` y las actualizadas.
- Comando de pruebas: `python manage.py test core.tests demo.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`, y las de
  paginación de cada app (Grep).

## Verificación a mano

Escrita el 22/12/2026. Qué ya cubre una prueba va marcado como «(prueba)»: si tenés poco tiempo, concentrate en lo que se ve y se siente.

**Antes de empezar**

- Rama `feature/ui-15-componentes`, con el entorno activo: `python manage.py migrate` (no hay migraciones nuevas) y `python manage.py runserver`; abrí `http://localhost:8000/`.
- Entrá con la cuenta de **Gerente** de tu base de desarrollo (la contraseña es la tuya; no está en ningún archivo del repo).
- Para tener **más de 50 clientes** (la lista pagina de a 50): usá la base `infoponia_demo` con `cargar_demo` si ya la tenés, o creá clientes a mano en tu base de desarrollo (Comercial → Clientes → «Nuevo cliente» (el botón de la lista; hoy conserva su nombre de antes de UI-16/UI-17)) hasta pasar de 50. Con 51 la segunda página trae un solo cliente. Podés darlos de baja o dejarlos: son datos de prueba.
- Para la ventana de vincular necesitás **una segunda cuenta** con otra dirección (Usuarios → «Nuevo usuario», rol Vendedor, por ejemplo `vendedor.prueba@example.com`, y una contraseña que elijas vos).
- Probá cada paso a **1366 px de ancho** y a **360 px** (F12 → modo dispositivo, ancho 360). Al final, sin JavaScript.

### A. Lista paginada (12 listas; probá Comercial → Clientes)

1. Abrí **Comercial → Clientes** con más de 50 clientes. **Tenés que ver:** abajo de la tabla, a la izquierda, «NN clientes» (sin «Mostrando X a Y»: ver «Cierre»), a la derecha «Anterior» atenuado (no es un enlace: no se puede enfocar con Tab), los números `1 2`, el `1` marcado como actual (fondo y negrita, no solo color) y «Siguiente». (prueba: `PaginacionTests`, `RecorridoDeUi15ComponentesTests`)
2. Tocá «Siguiente» (o el `2`). **Tenés que ver:** la segunda página; la actual pasa a ser el `2`; ahora «Siguiente» está atenuado y «Anterior» es un enlace. La dirección termina en `?pagina=2`.
3. Volvé a la página 1, elegí el filtro «Activos» y escribí en la búsqueda parte de un nombre; tocá «Filtrar». Pasá de página. **Tenés que ver:** en la dirección siguen `q=…` y `estado=activo` junto a `pagina=`; los resultados siguen siendo los filtrados. (prueba: `test_el_gerente_pasa_de_pagina_en_clientes_con_los_filtros_puestos`)
4. Con el teclado: Tab hasta los números y «Siguiente». **Tenés que ver:** el anillo de foco de 3 px en cada enlace; ningún elemento atenuado recibe foco.
5. A **360 px**: **tenés que ver** «Anterior · Página 1 de 2 · Siguiente» en una sola fila (sin los números) y los botones de al menos 44 px de alto; la página no se desplaza de costado.
6. Repetí el paso 1 en **Auditoría**, **Libro diario** (o la lista contable que tengas con más de una página) y **Comandos** si tenés datos: cada una muestra su total con su sustantivo y los mismos controles. (prueba: `demo.tests.test_paginacion_comun`)

### B. Aviso breve

7. **Éxito que se va solo.** Menú de la cuenta → **Mi perfil** → el botón de la foto («Elegir foto», o «Cambiar foto» si ya tenés una) → elegí una imagen cualquiera (JPG o PNG de menos de 5 MB). **Tenés que ver:** arriba a la derecha (abajo y a todo el ancho a 360 px) la tarjeta «Foto de perfil actualizada.» con ícono, franja de color a la izquierda, una barra de tiempo que se achica y una cruz de 44 px. Se va sola a los **10 segundos**.
8. Repetí el paso 7 y **pasá el puntero por encima** de la tarjeta: la barra se detiene y la tarjeta no se va. Sacá el puntero: sigue con el tiempo que le quedaba. Repetí tomando el foco con Tab (la cruz): también se detiene.
9. **Error que queda.** Con el mismo botón de la foto, elegí un archivo que no sea una imagen (un `.txt` al que le cambiaste el nombre a `.jpg`). **Tenés que ver:** el aviso de error con el motivo, **sin barra de tiempo**, que **no se va solo** aunque esperes más de 10 segundos. Con Tab llegás a la cruz («Cerrar el aviso») y lo cerrás con Enter o con Espacio.
10. Provocá un aviso de éxito y enseguida uno de error: **tenés que ver** un solo aviso a la vez (el nuevo reemplaza al anterior).
11. Con «Reducir movimiento» activado en el sistema operativo, el aviso aparece sin deslizarse.

### C. Ventana de vincular cuentas (ventana común)

12. **Mi perfil → «Vincular cuenta».** **Tenés que ver:** la ventana centrada sobre un velo, con el título, el texto «Ingresá el email y la contraseña de la otra cuenta…», el formulario y, abajo, «Cancelar» (secundario, con borde) a la izquierda y «Vincular cuenta» (principal) a la derecha. (prueba: `VentanaTests`)
13. **Teclado:** el foco entra a la ventana; Tab y Mayús+Tab quedan **dentro** de ella (no llegan al menú ni a la página de atrás); **Esc** la cierra y el foco vuelve al botón «Vincular cuenta» de la página.
14. Dejá el email y la contraseña vacíos y tocá «Vincular cuenta». **Tenés que ver:** el error junto a cada campo y la ventana abierta. Con la contraseña equivocada de la cuenta de prueba: «No pudimos vincular la cuenta. Revisá el email y la contraseña, y volvé a intentarlo.»
15. Con los datos correctos de la segunda cuenta: **tenés que ver** «Cuenta vinculada: …» como aviso de éxito (paso 7) y la cuenta en la lista de Mi perfil. Abrí «Desvincular» (o «Salir del grupo») y la ventana de confirmación: «Cancelar» es secundario y la acción del pie funciona (baja/quitar foto en rojo, «Reactivar» y «Restablecer» en principal; en **Usuarios** probalo con una cuenta de prueba).
16. A **360 px**: la ventana ocupa la **pantalla entera** y los botones quedan **fijos abajo**, aunque el contenido sea largo (agrandá el texto del navegador al 200 % para probar).

### D. Selector con nombre largo

17. Creá un cultivo (Maestros → Cultivos → «Nuevo cultivo») con un nombre largo, por ejemplo `Lechuga criolla de hoja morada de invierno, variedad de cosecha tardía` y una variedad de nombre igual de largo. Abrí un formulario que los elija (por ejemplo «Nueva siembra», en Producción). **Tenés que ver:** con el selector **cerrado**, el nombre pasa a un segundo renglón y el control crece (no hay «…»); con el selector **abierto**, cada opción larga también pasa de renglón; las flechas, Enter y Esc funcionan. (prueba: `SelectorTests`; el aspecto lo tenés que ver vos)
18. Nota: el detalle en un segundo renglón (`data-detalle`) todavía no lo manda ninguna pantalla: aparece cuando UI-16 y UI-17 pasen las pantallas a los componentes.

### E. Número de las secciones

19. En un formulario por secciones (por ejemplo «Nueva compra-venta», en Comercial → Contratos): **tenés que ver** cada número en un círculo de 32 px del color principal de la organización con el número en blanco. Cambiá el color en la organización si querés (D-110): el número lo sigue. (prueba: `test_ui15_el_numero_de_la_seccion_es_blanco_sobre_el_color_1`)

### F. Sin JavaScript (opcional)

20. Desactivá JavaScript (F12 → ⋮ → Run command → «Disable JavaScript») y recargá. **Tenés que ver:** la lista paginada con sus enlaces (los números llevan a `?pagina=N`), «Vincular cuenta» abre Mi perfil con la ventana a la vista y funciona como formulario; el aviso de éxito de Django aparece fijo (sin temporizador); los selectores muestran el `<select>` nativo.

### G. Navegador real (obligatorio)

21. Abrí `http://localhost:8000/` en una **ventana privada**, entrá, y **enviá hasta el final** estos formularios: elegir foto (pasos 7 y 9), vincular cuenta (paso 15) y el filtro de Clientes (paso 3). Si aparece «Prohibido (403)», «Verificación CSRF fallida» o un error en la consola (F12), avisá: el cliente de Django no ve el CSRF, el encabezado `Origin` ni el JavaScript. Mirá también la consola (F12) en cada pantalla: no tiene que haber errores de `resumen.js`, `infoponia.js` ni `desplegable.js`.

## Cierre

**Qué se hizo.** Una pieza por componente del sistema de diseño en `core`, con sus reglas en `infoponia.css` y sus pruebas, sin modelos, migraciones, rutas ni dependencias nuevas. Se aplican de una vez solo la **paginación** (12 listas) y el **aviso breve**; las pantallas pasan a las demás piezas en UI-16 y UI-17.

| Paso | Qué quedó |
|---|---|
| 1. Ventana | `core/componentes/ventana.html` (bloques `tamano`, `titulo`, `subtitulo`, `cuerpo`, `volver`, `acciones`; `id_titulo` de contexto). Migradas `_ventana_vincular`, `_ventana_desvincular` y `usuarios/_ventana_confirmar`: el `<form>` va en el cuerpo con su `id` y el botón del pie lo apunta con `form=`. «Cancelar» y «Cerrar» pasan a secundarios; «Restablecer» y «Reactivar», a principales. |
| 2. Aviso breve | `mostrarAviso` (éxito 10 s con barra y pausa al puntero o al foco; error sin barra ni temporizador, `role="alert"`; uno a la vez) y `.toast` con radio `--radio-control`, franja de 5 px, 16 px y cruz de 44 × 44. |
| 3. Aviso, Qué va a pasar, Estado vacío | `_aviso.html`, `_que_va_a_pasar.html`, `_estado_vacio.html` y la regla de foco de `[data-llevar-vista]`. |
| 4. Paginación y familia | `_paginacion.html` reescrita; `core/templatetags/componentes.py` (`paginas_visibles`, `rango_de_pagina`, `url_de_pagina`, `{% mas_filtros %}`); `_mas_filtros.html`, `_pestanas.html`, `_lista_celular.html`; la pestaña activa a la vista en el celular. |
| 5. Opciones y Selector | `_opciones.html`; `desplegable.js` copia `data-detalle` (dos renglones y ayuda debajo del control); el texto cerrado crece. |
| 6. Resumen lateral | `resumen.js` (sin pedidos; dinero con `BigInt`; `ROUND_HALF_UP` también en negativos; «−» U+2212), su CSS (`aside.recap` en `.with-aside`, columna de 300 px, mismo `top` de UI-13), línea en `base.html`, `resumen_casos.json` (15 casos, el medio justo 0,5 × 0,05 y un negativo). |
| 7. Sección, Datos de ficha, Etiqueta, Pendiente, Indicador | `.sec-num` blanco sobre el color 1; `_datos_ficha.html`, `_pendiente.html`, `_indicador.html` (sin punto de color) y sus reglas; `.status-badge` ya medía 14 px y 28 px. |
| 8. Recorrido | `core/tests/test_recorrido_ui15_componentes.py`. |

**Pruebas.**

- Nuevas: `core/tests/test_ui15_componentes.py` (clases `VentanaTests`, `AvisoBreveTests`, `AvisoTests`, `QueVaAPasarTests`, `EstadoVacioTests`, `FocoDeLoQueSeLlevaALaVistaTests`, `PaginacionTests`, `BarraDeFiltrosTests`, `PestanasTests`, `ListaCelularTests`, `OpcionesTests`, `SelectorTests`, `ResumenTests`, `DatosDeFichaTests`, `PendienteTests`, `IndicadorTests`), `core/tests/test_recorrido_ui15_componentes.py` y `core/tests/datos/resumen_casos.json`. Las de la paginación cubren con y sin `por_pagina`.
- **Actualizadas** (se cambió solo el texto o la forma que afirman; lo que prueban —filtros, `pagina=`, `hx-*`— se conserva):
  - `core/tests/test_interfaz.py`: reglas de `.toast` (franja 5 px, radio `--radio-control`, cruz en `--estado-neutro`) y el ayudante de «envíos en curso», que ahora cuenta también los botones con `form="<id>"` fuera del `<form>`.
  - `core/tests/test_colores_en_el_marco.py`: `.sec-num` pasa de `--org-principal` sobre su versión suave a blanco sobre `--org-principal` (UI-15, ficha Seccion).
  - `demo/tests/test_paginacion_comun.py`, `core/tests/test_aud_cns_reg.py`, `produccion/tests/test_eventos_vistas.py`, `contabilidad/tests/test_libro_vistas.py`: texto nuevo de la paginación («N registros», «Página N de M», «Anterior»/«Siguiente»). En los extremos, «Anterior» en la primera página y «Siguiente» en la última son un `span` atenuado con `aria-hidden="true"`; las afirmaciones pasan de «el texto no aparece» a «no hay enlace a Anterior/Siguiente» (decisión del estudiante).
- **Corridas sin cambios** del paso 4: las pruebas de paginación que solo buscaban «Página N de M» pasan sin tocarlas (`comercial.tests.test_entregas_vistas`, `comercial.tests.test_suministros_vistas`, `iot.tests.test_comandos_vistas`, `iot.tests.test_iot_cns_mnt`).

**Resultado de los comandos de «Hecho cuando» (M1).**

- `python manage.py test core.tests demo.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`: con `--keepdb` falló en 7 clases de `core` y `demo` con `KeyError: 'Ventilador'` (la base de pruebas reutilizada; no es de este cambio). Sin `--keepdb` y con `--noinput`: **1427 pruebas, OK** (incluida la red de pantallas, sin cambios en su línea de base).
- Paginación de cada app (`comercial.tests.test_entregas_vistas`, `comercial.tests.test_suministros_vistas`, `contabilidad.tests.test_libro_vistas`, `iot.tests.test_comandos_vistas`, `iot.tests.test_iot_cns_mnt`, `produccion.tests.test_eventos_vistas`, `core.tests.test_aud_cns_reg`) más las de ventanas de UI-11 de `comercial` e `inventario`: **433 pruebas, OK**.

**Decisiones.** Ninguna nueva. Se aplicaron D-01-ui (puntos 7 a 10), D-29, D-24, D-109 y D-30. El número de decisión, si hiciera falta, se propone abajo (M3).

**Pantallas: lo que se corrigió del prototipo (D-61).** Esta tarea no toca pantallas más que la paginación, el aviso breve y las tres ventanas; lo que corrigió de las fichas:

- **Opciones:** la ficha dice «`<button aria-pressed>`»; `interfaz.md` prohíbe `aria-pressed` fuera de las pestañas y pide `aria-selected` o `aria-current` para la vista activa, y para elegir una opción entre varias el control correcto es un radio. `_opciones.html` es `fieldset` + `legend` + radios dentro de `label` (sin JavaScript se envía con el formulario).
- **Lista del celular:** la ficha pide el código a 18 px; `test_ui12_valores` exige la escala de 12/14/16/20/24/32 px de D-01-ui, así que va a 16 px.
- **Ventanas:** «Cancelar»/«Cerrar» eran botones sin forma de secundario; ahora son `btn-ghost` con borde.

**Diferencias con lo escrito (para `docs/temas_abiertos.md`).**

1. **Las 12 listas no pasan `por_pagina`.** Esta tarea no las toca, así que todas muestran solo «N registros», sin «Mostrando X a Y de N». Cada subtarea de UI-17 tiene que pasarle `por_pagina` a su lista. El parcial ya lo soporta.
2. **«Más filtros» sin JavaScript que mueva filtros al panel** (`data-filtro-a-la-vista`, descrito en el paso 4): el `<details>` funciona solo, con la cantidad aplicada. Pasar los filtros al panel en el celular (lo que preveía el plan) lo hace la **primera subtarea de UI-17 que use la barra de filtros nueva**.
3. **Selector:** no se agregó una marca extra a la opción elegida (ya va en negrita y con fondo, no solo color).
4. **Aviso breve:** los mensajes de Django que llegan juntos se unen en un solo aviso (uno a la vez, D-01-ui punto 9); si alguno es de error, el aviso combinado es de error (`role="alert"`, sin barra ni temporizador), aunque los demás sean de éxito. Lo afirma `test_ui15_los_mensajes_juntos_dan_un_solo_aviso_y_es_de_error_si_alguno_lo_es`, que lee `infoponia.js`.
5. **Atributos agregados al resumen lateral** que la tabla no traía: `data-resumen-lineas`, `data-resumen-cuenta` y `data-resumen-nombre`.
6. **`nivel` opcional** en el título de `_que_va_a_pasar` y `_estado_vacio` (2 por defecto) para no saltar niveles.
7. **`.alert-info`** se coloreó (el componente Aviso la usa; antes no tenía regla).
8. **`.sec-num`:** UI-13 ya lo había pasado al color 1 pero con fondo suave; la ficha y esta tarea piden blanco sobre el color 1: se actualizó la regla y su prueba.
9. **Redondeo de los filtros `pesos`:** el filtro de `comercial` (`texto_de_pesos`) redondea con el modo por defecto de Decimal (`ROUND_HALF_EVEN`) y escribe el negativo con «-»; los de `contabilidad` e `inventario` usan `ROUND_HALF_UP` y «−». Los servicios de `comercial` redondean con `ROUND_HALF_UP` (D-92 punto 5), por lo que en pantalla no hay diferencia en valores ya redondeados. `texto_de_pesos` (`comercial/servicios/compra_ventas.py`) se usa también en correos, mensajes y auditoría. `resumen.js` sigue a `contabilidad` e `inventario`; la prueba del filtro de `comercial` compara salvo el signo. **No se tocó `comercial`**: unificarlo con `ROUND_HALF_UP` y «−» le corresponde a **CMP-08** (servicios, con su parada de pruebas).
10. **No se tocó:** `.cv-resumen` de `comercial`, `comercial.css` y las reglas viejas `.kpi.warn/.danger .k::before` (decisión del estudiante: las sacan UI-16 y UI-17).

**Verifiqué (recorrido y migraciones).**

- Recorrido `core.tests.test_recorrido_ui15_componentes` (5 pruebas, OK): el Gerente abre Clientes con 55 (51 activos, 4 inactivos), pasa de página con y sin filtro y llega a la última; abre «Vincular cuenta» de Mi perfil con y sin HTMX; un error de `core` llega con `data-aviso data-tipo="error"`; el Capataz recibe 403 en Clientes y el marco no le ofrece el enlace.
- Migraciones: la tarea no tiene; `makemigrations --check` no corresponde.
- Red de pantallas (`demo.tests.test_red_de_pantallas`): sin cambios en su línea de base.
- Con Node, a mano: `resumen.js` da los 15 casos de `resumen_casos.json` (script temporal fuera del repo; el proyecto no tiene motor de pruebas de JavaScript).

**Lo cubre una prueba.** Marcado en cada paso de la «Verificación a mano»; el resumen en Python del cálculo de `resumen.js` está en `ResumenTests` y los textos y clases de cada parcial en su clase de `test_ui15_componentes.py`.

**No pude verificar.**

- Cómo se ve cada pieza en un navegador (no abro ninguno, D-96): el temporizador y la pausa del aviso, la barra que se achica, el selector abierto y su crecimiento, la pantalla entera del celular con los botones fijos, el aspecto del resumen lateral fijo al desplazar, la tarjeta del celular, los tres anchos de la paginación.
- El resumen lateral en vivo: ninguna pantalla lo usa todavía; solo está el cálculo (en Python y, con Node, en JavaScript) y las pruebas de lectura del script.
- La lista del celular, «Más filtros», las pestañas, el estado vacío, el pendiente y el indicador dibujados dentro de una pantalla real: llegan con UI-16 y UI-17.
- Contraste de los colores de la organización con el número de sección en blanco: el papel «principal» ya exige el contraste del texto blanco (D-110), pero no lo medí con colores reales.
