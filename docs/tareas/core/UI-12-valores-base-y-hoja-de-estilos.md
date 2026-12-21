# UI-12 · Valores base, letras, logo y hoja de estilos nueva

Estado: pendiente | App: core (estáticos y plantillas del marco) | Rama: feature/ui-12-valores-base | Ronda: «Rediseño 1» (D-01-ui)

Depende de: UI-11 (mergeada). Si no está, frená.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo
que necesitás no está en «Leer», frená (L9). Rige la regla de no romper con las excepciones de D-01-ui (punto 10). En esta tarea **cambia
cómo se ve todo el sistema, pero no la estructura de ninguna pantalla**: ninguna plantilla de las apps se toca.

**Qué resuelve.** Pasa el sistema a los valores del sistema de diseño «InfoPonia» (`docs/diseno/`):
- la letra Atkinson Hyperlegible Next, con IBM Plex Mono para las cifras;
- los neutros cálidos y los colores de estado nuevos;
- la forma de hoja, las medidas de toque y el foco;
- el azul pizarra como color por defecto;
- el logo de InfoPonia y el favicon.

Como `docs/diseno/bundle.css` usa los nombres de clase de `infoponia.css`, casi todo el cambio está en la hoja de estilos. Las variables
viejas quedan como alias de los tokens, así los 11 CSS de las apps (1.263 líneas) siguen andando sin tocarlos (D-01-ui, punto 1). Es
también el paso cero que estaba en UI-08a: la hoja queda ordenada, sin reglas repetidas y sin valores escritos a mano.

## Casos de uso incluidos

Ninguno: es la hoja de estilos y el marco común.

## Leer

- Decisiones: **D-01-ui** (puntos 1 a 5, 10 y 14), D-110 (puntos 2 y 6: qué escribe el marco con los colores de la organización), D-29 (avisos
  breves y foco; la parte nueva del aviso de error es de UI-15), D-109 (puntos 2, 4, 5 y 11), D-99 (`static_v`), D-96.
- Diseño: `docs/diseno/README.md` (entero), `docs/diseno/tokens.css`, `docs/diseno/bundle.css`, `docs/diseno/fuentes/LEEME.md`,
  `docs/diseno/logo/` y las fichas de `docs/diseno/componentes/` de Boton, Campo, Selector, Opciones, EtiquetaEstado, Aviso, Tarjeta,
  Seccion, Tabla, BarraFiltros, DatosFicha, Indicador, Ventana y Pie.
- Reglas: `.claude/rules/interfaz.md`, `.claude/rules/pruebas.md`.
- Código a leer:
  - `core/static/core/css/infoponia.css` (entera);
  - `core/templates/core/base.html`, `base_con_sesion.html`, `base_sin_sesion.html`, `_logo.html` y `_colores_de_la_organizacion.html`;
  - `core/static/core/vendor/LEEME.md`;
  - los CSS de las apps, solo para buscar con Grep qué variables usan (`*/static/*/css/*.css`);
  - las pruebas que leen la hoja o los colores: `core/tests/test_interfaz.py`, `test_colores_en_el_marco.py`, `test_identidad.py`,
    `test_notificaciones.py`, `test_usr_ini_ses.py`, `maestros/tests/test_recorrido_colores.py`, `test_configuracion_vistas.py` y
    `contabilidad/tests/test_contabilidad_no_iniciada.py`;
  - `demo/tests/test_red_de_pantallas.py`.

## Límites

- Crea modelos: ninguno. Migraciones: ninguna.
- Permitido:
  - `core/static/core/css/infoponia.css` (se reescribe);
  - `core/static/core/fuentes/`: se suman las cinco fuentes de `docs/diseno/fuentes/` con sus dos licencias y se borran las cuatro de
    Inter y `OFL-inter.txt`;
  - `core/static/core/vendor/LEEME.md`: la sección de fuentes, con la tabla de `docs/diseno/fuentes/LEEME.md`;
  - `core/static/core/marca/` (carpeta nueva): una copia de `docs/diseno/logo/`, sin `muestra.png` ni la licencia de Figtree, que se
    queda en `docs/`;
  - `core/templates/core/base.html`: los `<link>` del favicon y del ícono de app;
  - `core/templates/core/_colores_de_la_organizacion.html`: solo los nombres de las variables que escribe (paso 4);
  - las pruebas que afirman valores de la hoja o nombres de variables: se **actualizan** para afirmar lo mismo con los tokens, y se listan
    en el «Cierre».
- No se toca ninguna plantilla de las apps, ningún CSS de app (salvo lo del paso 5), `infoponia.js` ni `desplegable.js`.
- Dependencias nuevas: ninguna. Las fuentes ya tienen el permiso de D-01-ui, punto 2.
- Fuera de alcance:
  - el menú, la barra superior, el bloque del título, el pie y los papeles nuevos de los colores (UI-13);
  - el celular de campo, el ingreso y los portales (UI-14);
  - los componentes nuevos (UI-15);
  - sacar los `style="…"` de las plantillas de las apps (UI-17).

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Fuentes.**
   - Copiá las cinco `.woff2` y las dos licencias de `docs/diseno/fuentes/` a `core/static/core/fuentes/`, y comprobá que su SHA-256 sea
     el de `docs/diseno/fuentes/LEEME.md`. Si no coincide, frená.
   - Los `@font-face` nuevos llevan `font-display: swap`: Atkinson Hyperlegible Next en 400, 700 y 800, e IBM Plex Mono en 400 y 500.
   - Borrá los de Inter y sus archivos. Antes, buscá con Grep `inter-latin` e `Inter` fuera de `docs/prototipos/`: si algo más los usa,
     frená.
   - Actualizá `vendor/LEEME.md`.
   - Prueba (`core/tests/test_ui12_valores.py`, `FuentesTests`): cada `url(...)` de un `@font-face` de la hoja existe en
     `core/static/core/fuentes/`, y no queda ninguna referencia a Inter.
2. **Tokens y alias** (D-01-ui, puntos 1, 3 y 4).
   - **Tokens:** el `:root` de la hoja trae todos los de `docs/diseno/tokens.css`, con sus mismos nombres y valores, más
     `--org-fondo: var(--fondo-pagina)`, que el sistema de diseño no tenía (color 4).
   - **Alias:** las variables viejas quedan como alias:

     | Vieja | Pasa a |
     |---|---|
     | `--background` | `var(--fondo-pagina)` |
     | `--foreground` | `var(--texto)` |
     | `--card` | `var(--superficie)` |
     | `--subtle` | `var(--superficie-interna)` |
     | `--primary` | `var(--org-principal)` |
     | `--primary-dark` | `color-mix(in srgb,var(--org-principal) 80%,#000)` |
     | `--primary-soft` | `var(--org-principal-suave)` |
     | `--primary-foreground` | `#fff` |
     | `--secondary`, `--muted` | `var(--estado-neutro-fondo)` |
     | `--muted-foreground`, `--faint` | `var(--texto-secundario)` |
     | `--border` | `var(--borde)` |
     | `--border-strong` | `var(--borde-control)` |
     | `--radius` | `var(--radio-hoja)` |
     | `--radius-sm` | `var(--radio-control)` |
     | `--status-ok`, `--status-warn`, `--status-danger`, `--status-neutral` | `var(--estado-correcto)`, `var(--estado-atencion)`, `var(--estado-critico)`, `var(--estado-neutro)` |
     | `--ok-bg`, `--warn-bg`, `--danger-bg`, `--neutral-bg` | sus fondos `--estado-…-fondo` |
     | `--marca`, `--acento`, `--fondo-marca` | `var(--org-marca)`, `var(--org-acento)`, `var(--org-fondo)` |
     | `--font-sans` | `var(--font-texto)` |

     El alias de `--primary-dark` usa la misma fórmula que hoy. `--acento-soft` y `--acento-punto` se dejan como están; los retira UI-13.

   - **Lo que no cambia todavía:**
     - los usos de los colores de las etapas de D-47 (`--e-ger`, `--e-cre`, `--e-flo`, `--e-fru`, `--e-mad`): los cinco tokens nuevos
       (`--etapa-*`, validados el 17/12/2026) entran en `:root` con el resto, pero los `--e-*` y sus usos quedan como están; los
       reemplaza UI-19;
     - las medidas del marco (`--header-height`, `--footer-height`, `--sidebar-width`): las cambia UI-13.
   - **Comentario en la hoja:** arriba de los alias, que son transitorios y se borran al cerrar la ronda.
   - **Prueba** (`TokensTests`): cada token de `docs/diseno/tokens.css` está en el `:root` de la hoja con el mismo valor (se leen los dos
     archivos). Ninguna regla fuera de `:root` usa un color en hexadecimal, salvo `#fff` y `#000` en mezclas y textos sobre color.
3. **Reglas de los componentes.** Reescribí la hoja a partir de `docs/diseno/bundle.css`:
   - **Prefijo:** las reglas de `bundle.css` van sin el prefijo `.ip`; `body` toma la letra base y el color de `.ip`.
   - **Forma de escribir:** se conserva la de `infoponia.css`, compacta y sin espacios (`a{b:c}`), porque las pruebas buscan las reglas
     así (`_regla` de `test_interfaz.py`).
   - **Marcado distinto:** cuando el marcado que espera `bundle.css` no es el que usan las plantillas de hoy (por ejemplo, `.modal` con
     relleno en sus partes y no en la caja, `.kv` de tres columnas contra dos, `.filters` sin salto de renglón), adaptá la regla al
     marcado de hoy para que nada se rompa. La estructura nueva llega en UI-15 y UI-17. Cada adaptación va al «Cierre».
   - **Clases que `bundle.css` no tiene** (`.shell`, `.side`, `.top`, `.page`, `.grid2`, `.footbar`, `.chip`, `.ibtn`, `#tip`…): se
     conservan, con sus valores pasados a tokens. **`.footbar` es la barra de botones fija de los formularios** (51 plantillas) y no el pie
     de página: conserva su papel (`docs/diseno/componentes/Pie.md`).
   - **Escala:** los tamaños de letra quedan en la escala de seis (32, 24, 20, 16, 14 y 12; D-01-ui, punto 2). `h1` es 32, `h2` 24 y `h3`
     20. Los tamaños sueltos de hoy (13, 13,5, 12,5, 17, 22) pasan al más cercano de la escala.
   - **Medidas de toque:** `.btn` y `.field-input` miden 48 px; `.btn-sm`, `.ibtn` y `.icon-btn` llegan a 44 px; `.btn-campo` mide 56.
   - **Foco:** anillo de 3 px en `--org-principal`, separado 2 px.
   - **Limpieza:** se borran las reglas repetidas (como `.grid2`, que hoy aparece dos veces) y cada sección de la hoja lleva un comentario
     con el componente de `docs/diseno/componentes/` que implementa.
   - **Pruebas:**
     - actualizá las de `core/tests/test_interfaz.py` para que afirmen lo mismo con los valores nuevos (el foco, el contraste del botón
       secundario, los colores de los avisos, el `minmax(0,1fr)` de las grillas);
     - la del contraste del botón secundario lee `--org-principal` del `:root`;
     - ninguna prueba se borra.
4. **Colores de la organización** (sin cambiar todavía sus papeles). `_colores_de_la_organizacion.html` escribe los nombres nuevos:
   - `--org-principal` en lugar de `--primary`; `--org-principal-suave` en lugar de `--primary-soft`;
   - `--org-marca` en lugar de `--marca`, `--org-acento` en lugar de `--acento`, `--org-fondo` en lugar de `--fondo-marca`.

   Las reglas para los colores que faltan son las de hoy (D-110, punto 6): sin el 2, el principal al 80 % con negro; sin el 3, el
   principal; sin el 4, el suave. El suave sigue con el 10 %, porque es lo que hoy valida `core/colores.py`; el 12 % de D-01-ui llega con
   UI-13. La regla del hover de `.btn-ghost` usa los nombres nuevos.

   **Prueba:** las que buscan `--primary:#…` en la página (`test_colores_en_el_marco.py`, `maestros/tests/test_recorrido_colores.py` y
   `test_configuracion_vistas.py`) pasan a buscar `--org-principal:#…`, con el mismo valor. Sin colores cargados, la página no trae el
   `<style>` (como hoy) y el sistema se ve con el azul pizarra `#3B5B7A`.
5. **CSS de las apps.** Con Grep, buscá en `*/static/*/css/*.css` todo color en hexadecimal, toda letra (`font-family`) y todo tamaño
   suelto que choque con lo nuevo:
   - **Bordes de 10 px:** donde un CSS de app los pone a mano, ahora tiene que verse la forma de hoja.
   - **Verde viejo:** donde un CSS de app usa `#1a6b3c` (o su versión oscura o suave) como color de acción, ese color pasa a la variable.
   - **El resto** lo ordena UI-17.

   Solo se cambia lo que se vería roto o con el verde viejo, y cada cambio va al «Cierre».
6. **Logo y favicon** (D-01-ui, punto 14).
   - Copiá `docs/diseno/logo/` a `core/static/core/marca/`.
   - `base.html` suma `<link rel="icon" href="{% static_v 'core/marca/infoponia-favicon.svg' %}" type="image/svg+xml">`,
     `<link rel="icon" href="{% static 'core/marca/favicon.ico' %}" sizes="any">` y
     `<link rel="apple-touch-icon" href="{% static 'core/marca/apple-touch-icon.png' %}">`.
   - En esta tarea el logo no se muestra en ninguna pantalla todavía: lo ponen el pie (UI-13) y el ingreso y los portales (UI-14).
   - Prueba (`MarcaTests`): los tres enlaces están en el `<head>` de una página con sesión y de una sin sesión, y los archivos existen.
7. **Recorrido** (`core/tests/test_recorrido_ui12_valores.py`, D-96): con la demo, el Gerente, el Agrónomo, la Vendedora, el Contador y el
   Capataz entran y recorren su Inicio y una lista, una ficha y un formulario de su rol. Cada respuesta es 200, trae la hoja nueva, ninguna
   página referencia Inter, y con una organización con colores el `<style>` trae `--org-principal`.
8. Red de pantallas entera, comando de pruebas y M1 a M4. La línea de base de la red **no debería cambiar**: esta tarea no cambia rutas ni
   códigos de respuesta. Si cambia, frená.

Si el tiempo apremia, lo último que se recorta es: el paso 5 (se anota para UI-17, app por app).

## Hecho cuando

- La hoja trae los tokens de `docs/diseno/tokens.css`, las fuentes nuevas, los alias de las variables viejas, las reglas de `bundle.css`
  adaptadas al marcado de hoy y ningún color en hexadecimal fuera de `:root` (salvo los permitidos en el paso 2).
- Inter salió del repo. Las cinco fuentes nuevas están con su licencia y su registro en `vendor/LEEME.md`.
- El marco escribe los colores de la organización con los nombres nuevos y, sin colores, el sistema es azul pizarra.
- El favicon y el ícono de app están enlazados en todas las páginas.
- Ninguna pantalla cambió de estructura y la red de pantallas pasa con la misma línea de base.
- Pruebas: `core/tests/test_ui12_valores.py` (`FuentesTests`, `TokensTests`, `MarcaTests`), `core/tests/test_recorrido_ui12_valores.py`
  y las actualizadas, listadas en el «Cierre».
- Comando de pruebas: `python manage.py test --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion` (la suite entera: la hoja
  la usan todas las apps).

## Verificación a mano (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code escribe los pasos para el estudiante, con mucho detalle (D-96). Tienen que incluir, en un navegador real, a 1366 px y a
360 px:
- Inicio, una lista, una ficha, un formulario largo (Nueva compra-venta), uno corto (Registrar merma) y una ventana (Dar de baja un sector),
  con cada rol de la demo. Qué mirar: la letra es Atkinson (el cero de «OC-0001» lleva una barra), los botones miden 48 px y las cifras de las
  tablas van en monoespaciada, las tarjetas tienen la esquina inferior izquierda casi recta, el fondo es beige claro, el foco con Tab es un anillo
  azul y nada se corta ni se superpone.
- La barra de botones de un formulario largo sigue fija abajo (es `.footbar`).
- Con colores de la organización cargados (Configuración → Organización, una muestra de cada papel): los botones toman el color 1.
- El favicon nuevo en la pestaña del navegador.
- Las DevTools (Red): la primera carga baja las fuentes nuevas y ninguna de Inter.
Antes de los pasos van las tres listas: Verifiqué, Lo cubre una prueba y No pude verificar. -->

## Cierre (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code suma:
- qué reglas de `bundle.css` adaptó al marcado de hoy y cómo;
- qué cambió en los CSS de las apps (paso 5);
- las pruebas actualizadas y por qué. -->
