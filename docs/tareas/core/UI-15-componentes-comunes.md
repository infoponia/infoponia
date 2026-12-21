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

## Verificación a mano (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code escribe los pasos para el estudiante, con mucho detalle (D-96). Tienen que incluir, en un navegador real, a 1366 y a 360 px:
- una lista paginada (los números, la actual marcada, los filtros que se conservan);
- un aviso de éxito que se va solo y uno de error que queda (cómo provocarlo, con valores de la demo), el botón de cerrar con el teclado;
- la ventana de vincular cuentas, con teclado (Tab atrapado, Esc) y a 360 px (pantalla entera, botones abajo);
- el selector con un nombre largo (cómo crear un cultivo y una variedad de nombre largo en la demo) cerrado y abierto;
- todo sin JavaScript.
Antes de los pasos van las tres listas: Verifiqué, Lo cubre una prueba y No pude verificar (el resumen en vivo, entre otras). -->

## Cierre (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code suma: la corrección de Opciones (radios en lugar de botones con aria-pressed), las pruebas actualizadas y lo que cada
componente no pudo cubrir. -->
