# UI-12 · Valores base, letras, logo y hoja de estilos nueva

Estado: hecha, a la espera de la revisión a mano | App: core (estáticos y plantillas del marco) | Rama: feature/ui-12-valores-base | Ronda: «Rediseño 1» (D-01-ui)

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

Qué cambió para quien mira: **todo el sistema se ve con los valores nuevos** (letra, neutros cálidos, forma de hoja, medidas de toque, foco, azul pizarra), pero **ninguna pantalla cambió de estructura**. Por eso la revisión es
sobre todo visual: tiene que verse parejo y nada se corta ni se superpone. Las pantallas nuevas (menú, barra, pie, ingreso, Inicio) llegan en UI-13 a UI-16 y todavía no existen.

### Informe

**Verifiqué** (con pruebas que corre el CI; yo no abrí un navegador, D-96):
- El recorrido `core/tests/test_recorrido_ui12_valores.py` (`RecorridoDeUi12ValoresTests`, 4 pruebas), con la demo cargada: el Gerente, el Agrónomo, la Vendedora, el Contador y el Capataz abren su Inicio, una lista, una ficha (los que
  tienen) y un formulario de su rol. Todo da 200, con la hoja con `?v=`, los tres íconos y sin ninguna referencia a Inter. Con colores de la organización, el `<style>` trae los `--org-*`; sin colores, no hay `<style>`.
- La red de pantallas (`demo.tests.test_red_de_pantallas`, 24 pruebas): **la línea de base no cambió** (0 líneas de diferencia en `pantallas_esperadas.json`).
- La suite entera con el comando de la tarea (resultado abajo, en «Pruebas»).
- Migraciones: la tarea no tiene (ni modelos, ni dependencias nuevas).

**Lo cubre una prueba** (nombres en `core/tests/test_ui12_valores.py`): las 5 `.woff2` existen, coinciden con las del sistema de diseño y cada `url(...)` de un `@font-face` apunta a un archivo que existe (`FuentesTests`); los 56 tokens
de `docs/diseno/tokens.css` están en el `:root` con el mismo valor, los alias, ningún hexadecimal fuera de `:root` (salvo `#fff` y `#000`), la escala de tamaños (32, 24, 20, 16, 14, 12) y los pesos (400, 700, 800 y el 500 solo de
las cifras) (`TokensTests`); los tres `<link>` del `<head>` con y sin sesión y los archivos de `marca/` (`MarcaTests`). El contraste del botón secundario, de los avisos y del texto tenue, el foco, el `minmax(0,1fr)` de las grillas y los
colores de la organización están en `core/tests/test_interfaz.py` y `core/tests/test_colores_en_el_marco.py` (actualizadas: ver «Cierre»).

**No pude verificar** (necesita un navegador y ojos): cómo se ve cada pantalla (la letra, la forma de hoja, el foco, el contraste real en tu monitor), que nada se corte a 360 px, el favicon en la pestaña, la descarga de las
fuentes en la red y el envío real de los formularios (CSRF, `Origin`, JavaScript). Eso es lo que hacen los pasos de abajo.

### Antes de empezar

1. Actualizá la base y levantá el servidor: `python manage.py migrate` (no hay migraciones nuevas) y `python manage.py runserver`. Abrí `http://localhost:8000`.
2. **Mejor con la demo cargada** (`infoponia_demo`, con las cuentas `gerente1`, `agronomo1`, `vendedor1`, `contador1` y `capataz1`; las pantallas de abajo existen ahí con datos). Si no la tenés, con tu base de desarrollo alcanza:
   entrá con el Gerente y creá a mano (Maestros) **un invernadero** («Norte» o el que quieras) con **un sector**, un **cliente** («Súper Del Parque», CUIT de ejemplo válido) y **un proveedor**; con eso hay una lista, una
   ficha y un formulario por cada rol que corresponda. El Agrónomo, el Capataz, la Vendedora y el Contador se crean desde Usuarios, con la contraseña de prueba que ya usás (nunca la escribas en un archivo del repo).
3. Abrí el navegador con las **DevTools (F12)**. Probá cada pantalla a **1366 px** de ancho y a **360 px** (modo dispositivo de las DevTools, «iPhone SE» o 360 × 740).

### A) Letra, medidas y forma (Gerente; 1366 px y 360 px)

4. **Inicio** (`/`). Tiene que verse: letra Atkinson Hyperlegible (más abierta y de formas más marcadas que la Inter de antes; el cero, la `l` y la `I` se distinguen bien), fondo beige claro (no gris azulado ni blanco), títulos en negrita sin cortes.
5. **Una lista** (Maestros → Invernaderos o Comercial → Clientes). Las cifras y los códigos de las tablas van en **monoespaciada** (IBM Plex Mono). Las tarjetas tienen la **esquina inferior izquierda casi recta** y las otras tres
   redondeadas; sin sombra. A 360 px la tabla pasa a tarjetas apiladas (como antes) y nada se corta.
6. **Una ficha** (Comercial → Clientes → «Súper Del Parque»). Los pares «dato / valor» van en dos columnas; las cifras en monoespaciada; las etiquetas de estado (Activo, Inactivo) miden unos 28 px de alto.
7. **Un código con cero.** Abrí una orden de compra (Compras → Órdenes, «OC-0001») o cualquier código con 0: el cero lleva una **barra cruzada** (es el Plex Mono). Si el cero va liso, la fuente no cargó.
8. **Un formulario largo:** Comercial → Contratos → «Nueva compra-venta». Los campos y los botones miden **48 px** de alto (probalo con la regla de las DevTools). La **barra de botones sigue fija abajo** mientras bajás con la rueda
   (es `.footbar`). Los botones principales son **píldoras** (extremos redondos) en azul pizarra.
9. **Un formulario corto:** Producción → Registrar → «Merma». Lo mismo: campos y botones de 48 px. Mandalo vacío: el error aparece junto al campo, en rojo, con borde izquierdo grueso en el aviso de arriba.
10. **Una ventana:** Maestros → Invernaderos → un invernadero → un sector → «Dar de baja». La ventana tiene esquinas de hoja grandes, un velo oscuro detrás y **el botón «Dar de baja» en rojo lleno con letra blanca** (decisión tomada con vos al
    planificar). «Cancelar» y la tecla Escape la cierran; el foco vuelve al botón que la abrió.
11. **El «Dar de baja» de una cabecera de ficha** (por ejemplo la ficha de un cliente o de un proveedor, **fuera** de una ventana). Acá el botón es **de borde y texto rojos sobre fondo claro**, no relleno. Es temporal: ver «Cierre»
    (cuántos hay así y por qué).
12. **Foco con el teclado:** en cualquier pantalla apretá **Tab** varias veces. Cada elemento enfocado (enlace, botón, campo, pestaña) muestra un **anillo azul de 3 px** separado 2 px. En las pestañas de una ficha, el anillo va hacia
    adentro y no se recorta.
13. **Avisos:** Registrá algo (por ejemplo, un cliente) y mirá el aviso verde de «Guardado» (arriba, con borde izquierdo grueso) y el aviso breve de abajo (el `toast`: fondo oscuro y letra clara, igual que antes). Provocá un error
    (formulario vacío) y mirá el aviso rojo.

### B) Por rol (cada uno entra y mira su Inicio y una lista de su rol; 1366 px)

14. **Agrónomo** (`agronomo1`): Inicio y Inventario → Existencias. **Capataz** (`capataz1`): Inicio y Producción → Bandeja. **Vendedora** (`vendedor1`): Inicio y Comercial → Clientes. **Contador** (`contador1`): Inicio y Contabilidad →
    Ejercicios. En todas: la misma letra, los mismos botones de 48 px, el mismo fondo; ninguna pantalla se ve «a medias» (un título viejo con letra nueva, por ejemplo, o un recuadro con la esquina de 10 px por todos lados).
    El rol que no tiene acceso a una dirección sigue viendo la página de «sin permiso» de siempre (no cambió).

### C) Colores de la organización

15. Entrá con el Gerente → **Configuración → Organización**. **Sin colores cargados**, los botones principales, los enlaces y el foco son **azul pizarra** (`#3B5B7A`), no verde.
16. Cargá una muestra de cada papel (por ejemplo principal `#1A6B3C`, marca `#445566`, acento `#B45309`, fondo `#F5EFE0`; si alguno no se guarda, la pantalla dice por qué: la validación de colores sigue siendo la de antes y se renueva en UI-13)
    y guardá. Tiene que verse: los **botones, enlaces y foco toman el color principal** (verde), el logo y el avatar con la marca, el número de paso de los formularios con el acento. Borrá los colores y todo vuelve al azul pizarra.

### D) Favicon y fuentes (navegador real, F12)

17. **Favicon:** mirá la pestaña del navegador: tiene que ser el ícono nuevo de InfoPonia (no el de Django ni el anterior). Si ves el viejo, recargá sin caché (Ctrl + F5).
18. **DevTools → Red** (filtro «Fuente»/«Font»), con Ctrl + F5: la primera carga baja **Atkinson Hyperlegible Next** (400, 700 y 800) e **IBM Plex Mono** (400 y 500) y **ninguna de Inter** ni de DM Mono. Todas con estado 200 desde `/static/core/fuentes/`.
19. **Consola (F12 → Consola):** sin errores rojos al abrir Inicio, una lista y un formulario.

### E) Navegador real (obligatorio: hay formularios que se envían)

20. **Navegador real.** Abrí una **ventana privada**, entrá con una cuenta y **enviá un formulario hasta el final** (por ejemplo «Nuevo cliente» o «Registrar merma» con datos válidos), y después volvé a abrir la lista: tiene que mostrar el
    registro nuevo. También el ingreso (`/iniciar-sesion/`, sin sesión): se ve con el fondo beige y la tarjeta con esquina de hoja y deja entrar. Si aparece «Prohibido (403)», «Verificación CSRF fallida» o un error en la consola, avisá: lo
    más probable es un encabezado que el cliente de Django no ve.
21. **Sin JavaScript** (opcional): desactivá JavaScript en las DevTools y recargá una lista y un formulario: se ven igual (el estilo es solo CSS); lo que cambia es que las ventanas y los avisos del `toast` dejan de funcionar, como antes.
22. **Celular real** (opcional): abrí la demo en un celular: los botones se tocan sin errar (≥ 44 px) y el formulario largo no se corta.

Lo que **ya cubre una prueba** y no hace falta repasar a mano: los nombres de los tokens y de las fuentes (los pasos de arriba se concentran en lo que **se ve**), los tres `<link>` del `<head>` y que los archivos de `marca/` existan
(`MarcaTests`), y que cada rol abre sin error sus pantallas (el recorrido).

## Cierre (la completa Claude Code al cerrar)

### Qué se hizo

1. **Fuentes.** Las 5 `.woff2` (Atkinson Hyperlegible Next 400, 700 y 800; IBM Plex Mono 400 y 500) y sus 2 licencias (OFL) se copiaron de `docs/diseno/fuentes/` a `core/static/core/fuentes/`; el SHA-256 de cada copia coincide con el de
   `docs/diseno/fuentes/LEEME.md`. Se borraron las 4 `inter-latin-*.woff2` y `OFL-inter.txt`; antes, un Grep confirmó que Inter solo estaba en `infoponia.css` y en `vendor/LEEME.md`. `vendor/LEEME.md` trae la tabla de las 5 fuentes con su
   SHA-256, origen y licencia, y una sección nueva sobre `core/static/core/marca/`. Los `@font-face` llevan `font-display:swap`.
2. **Tokens y alias.** El `:root` de `core/static/core/css/infoponia.css` trae los 56 tokens de `docs/diseno/tokens.css` con los mismos valores, más `--org-fondo:var(--fondo-pagina)`, los alias de la tabla de la tarea (con un comentario
   arriba que dice que son transitorios) y, sin tocar, `--e-*`, `--header-height`, `--footer-height`, `--sidebar-width`, `--acento-soft` y `--acento-punto`. `--primary-dark` no tiene token nuevo: sigue como `color-mix(in srgb,var(--org-principal) 80%,#000)`.
3. **Hoja.** `infoponia.css` se reescribió entera (818 líneas, en el formato compacto de hoy), a partir de `docs/diseno/bundle.css` y con un comentario por sección que nombra la ficha de `docs/diseno/componentes/` que implementa. Salieron las
   reglas repetidas (`.grid2` quedaba dos veces, el doble `.btn:focus-visible` y las de `.data-table tr.grp` y `.chk`), el `@import` de Google Fonts, los `font-feature-settings` de Inter y las variables `--shadow` y `--shadow-pop` (solo las usaba la hoja).
4. **Colores de la organización.** `_colores_de_la_organizacion.html` escribe `--org-principal`, `--org-principal-suave`, `--org-marca`, `--org-acento` y `--org-fondo` (más `--primary-dark`, `--acento-soft` y `--acento-punto`, calculados con los
   nombres nuevos). Las reglas de hoy no cambian (80 % oscuro, 10 % suave, sin el 3 el 1, sin el 4 el suave). `core/colores.py` no se tocó.
5. **CSS de las apps (paso 5).** Solo las tarjetas pasan a la forma de hoja, con los tokens: `border-radius:var(--radio-hoja) var(--radio-hoja) var(--radio-hoja) var(--radio-hoja-punta)`:
   - `comercial/static/comercial/css/comercial.css`: `.dir-bloque` (línea 12), `.detcard` (62) y `.rline` (112);
   - `compras/static/compras/css/compras.css`: `.rline` (28) y, además, `.prv-categoria:has(input:checked)` (12): `background:#f3f8f4` pasó a `var(--primary-soft)` (era el verde suave viejo);
   - `iot/static/iot/css/iot.css`: `.tac-fila` (15) y `.sgrupo` (41);
   - `maestros/static/maestros/css/colores.css`: `.color-previa` (20).
   Quedaron con el alias, a propósito: los chips, los bloques internos y `.sel-tipo`. Los `.alert-ok` verdes de comercial y compras (`#f4faf5/#c6e3cb/#1f5a2b`) son de estado y no de acción: quedan para UI-17.
6. **Logo y favicon.** `docs/diseno/logo/` se copió a `core/static/core/marca/` (13 archivos, sin `muestra.png` ni la licencia de Figtree). `base.html` suma los tres `<link>` (`static_v` en el SVG). El logo no se muestra todavía en ninguna pantalla (UI-13 y UI-14).
7. **Recorrido** (`core/tests/test_recorrido_ui12_valores.py`) y red de pantallas sin cambios (ver «Informe»).

### Reglas de `bundle.css` adaptadas al marcado de hoy, y cómo

- **Prefijo `.ip` fuera:** `body` toma `--font-texto`, 16 px, `--texto` y `--fondo-pagina`.
- **`.card`:** sigue como bloque (sin `flex` ni `gap`), con la esquina de hoja, sin sombra y relleno 20/24 px. **`.modal`:** conserva el relleno en la caja y toma la hoja grande, `--sombra-ventana` y `--velo`. **`.kv`:** sigue en dos columnas
  (la de tres es de UI-15), a 20 px. **`.filters`:** sigue pasando de renglón. **`.with-aside`:** conserva los 380 px (el resumen lateral es de UI-15).
- **No se aplicaron** las reglas de `.menu` (en el repo es el menú «Más»), `.page-h`, `.barra` ni `footer.bot` de `bundle.css`, ni las clases nuevas de UI-13 a UI-16 (menú, barra superior, pie, bloque del título, ventana nueva, resumen
  lateral, estado vacío nuevo, lista del celular, pendientes, sensores, línea de tiempo, cabecera de campo, `.filtro`, `.pager .pag`, `.estado-ficha`, `.ajustar`, `.con-campos`). La barra superior, el menú lateral, `.nav-item`, `.acct`,
  `.avatar` y `footer.bot` conservan su forma y solo pasaron a tokens.
- **Alturas:** `.btn` y `.field-input` usan `min-height:48px` (no `height`), para no cortar `textarea` ni textos largos; `.btn-sm`, `.ibtn`, `.icon-btn`, `.back`, `.chip`, `.kb-btn`, `.rowlink`, `.nav-item` y `.dd-opcion` llegan a ≥ 44 px;
  `.btn-campo` mide 56. Se sacaron los `min-height` de `.field .btn` y `.field .btn-sm`. Los botones van en píldora.
- **Foco:** anillo de 3 px en `--org-principal`, separado 2 px. Donde hoy el foco va hacia adentro (`a.tab`, `.ptabs a`, `.pop-act`) se conservó `outline-offset:-3px`, porque con un borde hacia afuera el `overflow` del contenedor lo recortaría.
- **`.btn-danger` (decisión con el estudiante):** dentro de una ventana (`.modal .btn-danger`), fondo `--estado-critico` y texto blanco (ficha Boton); fuera de una ventana, borde y texto `--estado-critico` sobre `--superficie-interna`. **Quedan 27
  `btn-danger` fuera de ventanas** (de 49 en total; 22 están dentro de una ventana): la lista está en `docs/temas_abiertos.md` (propuesta de abajo) para ordenarlos app por app. **No di por hecho que UI-17 los reubique**: la ficha Boton no lo dice.
  Cuando no quede ninguno afuera, la regla queda solo con el fondo rojo.
- **Avisos (`.alert`):** fondo y borde del estado, borde izquierdo de 5 px y negrita en el color del aviso. `.alert-ok` y `.alert-info` usan `--estado-correcto-fondo` y `--borde`. `.status-info` y `.sev-informativa` pasan a **neutro**, porque no hay
  un token informativo. El aviso breve (`.toast`): solo los colores pasan a tokens; el radio de 6 px, la franja de 4 px y la cruz de 28 px quedan para UI-15 (decisión con el estudiante).
- **Cifras:** `.mono` pasa a IBM Plex Mono 500; pero `h1`–`h3` con un `.mono` adentro heredan la letra del título (hay plantillas con `<h1>Cobro <span class="mono">…`) y no se tocan plantillas. **`.kpi .v` va en 24 px porque así lo dice
  `bundle.css`, no por cercanía a la escala** (28 está a la misma distancia de 24 que de 32).
- **Pesos** (decisión con el estudiante): 600 y 650 pasan a 700, 550 a 700 (como lo haría el navegador) y 500 pasa a 400, salvo `.mono`, que va en IBM Plex Mono 500. Es lo mismo que hace el navegador con las **26 reglas de 500 y 600 de los CSS de las
  apps, que no se tocan**, así queda parejo. Solo se sirven 400, 700 y 800 de Atkinson y 400 y 500 de Plex Mono.
- **Escala:** `h1` 32, `h2` 24, `h3` 20; los títulos de tarjeta y de sección (`.card-title`, `.card-h h2/h3`, `.sec-h`, `.modal h2`) van en 24; `.panel h2/h3` y `.vacio h2`, en 20. Los tamaños sueltos de hoy pasan al más cercano, **hacia arriba en
  los empates** (decisión con el estudiante): 12,5 y 13 → 14; 15 → 16; 18 → 20; 22 → 24.
- **Tablas:** el relleno de 24 px a los bordes va solo en `.tablewrap` y `.card-b.flush` y no en `tr.sub`. `.insrow` con la columna de 44 px. Las grillas pasaron a `minmax(0,1fr)`. `.tab` con borde inferior de 3 px. `.sec-num` con `--acento-soft` y
  `--org-acento`; `.logo` y `.avatar` con `--org-marca`; `.auth` y `.fondo-marca` con `--org-fondo`; `.franja-marca` con `--org-marca`.
- **Pantallas: lo que se corrigió del prototipo (D-61):** nada, esta tarea no toca pantallas.

### Pruebas

- **Nuevas:** `core/tests/test_ui12_valores.py` (`FuentesTests` 5, `TokensTests` 6, `MarcaTests` 3) y `core/tests/test_recorrido_ui12_valores.py` (`RecorridoDeUi12ValoresTests`, 4). Nombres `test_ui12_…` (la tarea no tiene número de decisión).
- **Actualizadas (no se borró ninguna ni se debilitó una; afirman lo mismo con los valores o nombres nuevos):**
  - `core/tests/test_interfaz.py`: el contraste del botón secundario resuelve las variables del `:root` (con `_mezcla`); el contraste del aviso breve y de los avisos usa `--superficie`, `--texto`, `--texto-secundario` y `--estado-*`; el foco es
    `outline:3px solid var(--org-principal)` (la prueba pasó a llamarse `…con_el_color_principal`) y `a.tab:focus-visible` de 3 px; el enlace base es `color:var(--org-principal)`; la tabla apilable usa `border:1px solid var(--borde)`; el contraste de
    `--faint` se mide contra los cuatro fondos nuevos; `_bloque_ui05` termina en el comentario `/* ---- fin del bloque de UI-05 ---- */`.
  - `core/tests/test_colores_en_el_marco.py`, `core/tests/test_identidad.py`, `maestros/tests/test_recorrido_colores.py`, `maestros/tests/test_configuracion_vistas.py`, `maestros/tests/test_identidad_organizacion.py`,
    `comercial/tests/test_compra_ventas_vistas.py` y `comercial/tests/test_suministros_vistas.py`: buscan `--org-principal`, `--org-marca`, `--org-acento`, `--org-fondo` y `--org-principal-suave` donde buscaban `--primary`, `--marca`, `--acento`, `--fondo-marca` y
    `--primary-soft`, con **los mismos valores**. Las tres últimas (`test_identidad_organizacion.py` y las dos de comercial) no estaban en la lista de la tarea: aparecieron recién con la suite entera y se actualizaron del mismo modo (anotalo para la documentación de UI-13).
- **Comando de pruebas (M1):** `python manage.py test --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion` → **Ran 12387 tests, OK** (607 s). La primera corrida con `--keepdb` dio 4 fallos (las cuatro pruebas con nombres viejos, ya actualizadas) y la segunda, 3 errores de `setUpClass` en `demo.tests` con `KeyError: 'Ventilador'` (punto 12 de `temas_abiertos.md`); sin `--keepdb` y con `--noinput` pasó entera

### Notas y cosas que quedan

- `core/colores.py` valida los colores contra los fondos viejos (`#F5F6F8`, `#F9FAFB`); el 12 % suave y los fondos nuevos llegan en UI-13.
- `--status-info` y `--status-ok-fg` (que usan `iot.css` y una plantilla) siguen sin definirse, como antes: no es de esta tarea.
- **Datos que borré de la base de desarrollo:** ninguno (no la toqué; las pruebas corren en `test_…`).
