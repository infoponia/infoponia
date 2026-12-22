# UI-13 · Marco de oficina: menú, barra superior, bloque del título, pie y colores de la organización

Estado: pendiente | App: core (y el registro del menú de cada app, las pestañas de Compras y Comercial y los colores en maestros) | Rama: feature/ui-13-marco | Ronda: «Rediseño 1» (D-01-ui)

Depende de: UI-12 (mergeada). Si no está, frená.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo
que necesitás no está en «Leer», frená (L9). Rige la regla de no romper con las excepciones de D-01-ui (punto 10). Tiene **un cambio rojo
aprobado**: los papeles y la validación de los colores de la organización (D-01-ui, puntos 4 y 11). Los pasos de servicios (paso 6) siguen
el «Orden en servicios» de `.claude/rules/pruebas.md`: frená para que el estudiante revise las pruebas que fallan.

**Qué resuelve.** El marco de los roles de oficina (Gerente, Agrónomo, Vendedor, Contador y Administrador) pasa al del rediseño:
- **menú lateral** en el color 2, con el logo de la organización y tres grupos, una entrada por módulo en el orden del negocio y la entrada
  activa marcada por módulo;
- **barra superior** con la fecha (y el saludo en el Inicio), la campana y la cuenta;
- **bloque del título** en el color 3;
- **pie a todo el ancho**, con la versión;
- **menú y barra fijos** al desplazar.

Con esto, los colores de la organización toman sus papeles nuevos y la validación los mide contra los fondos nuevos.

## Casos de uso incluidos

No hay casos de uso nuevos. Cambian textos de extractos que ya están en `main` desde el lote 0:

| Código | Caso de uso | Extracto | Qué cambió |
|---|---|---|---|
| ADM-MOD-ORG | Modificar Perfil de la Organización | docs/casos_de_uso/maestros/configuracion.md | Regla 5 bis: papeles y fondos nuevos, aviso de 2 y 3 casi iguales |
| EST-CNS-CNS | Consultar Estadísticas Consolidadas | docs/casos_de_uso/estadisticas/estadisticas.md | Regla 1: el Vendedor tiene su entrada «Estadísticas» |
| COM-CNS-EST | Consultar Estadísticas Comerciales | docs/casos_de_uso/comercial/estadisticas.md | «Menú»: entrada propia; deja de ser pestaña de Comercial |
| CMP-REG-PAG | Registrar Pago a Proveedor | docs/casos_de_uso/compras/pagos.md | Paso 1 y «Bandeja y panel»: pestaña «Pagos» de Compras |
| XXX-CNS-ALR | Consultar Alerta | docs/casos_de_uso/maestros/alertas.md | Sin entrada en el menú; enlace «Ver todas las alertas» en la campana |

## Leer

- Decisiones: **D-01-ui** (puntos 4, 6, 10, 11, 13 y 14), D-110 (completa), D-48, D-25, D-30, D-85 (punto 6), D-87 (punto 6), D-109 (puntos 4, 6 y 8),
  D-112.
- Diseño: `docs/diseno/README.md` («Identidad en dos capas» y «Menú y navegación») y las fichas Menu, BarraSuperior, BloqueTitulo, Pie, Pestanas
  y Boton de `docs/diseno/componentes/` (con su `.html` de ejemplo).
- Reglas: `.claude/rules/interfaz.md` (en particular «Redacción»: el saludo, «Inicio», «Usuarios» y «Órdenes» nunca sola), `.claude/rules/pruebas.md`.
- Casos de uso: los extractos de la tabla de arriba, solo las partes nombradas.
- Código a leer:
  - `core/menu.py`, `core/context_processors.py`, `core/templates/core/base_con_sesion.html`, `_menu_entradas.html`, `_logo.html`, `_avatar.html`,
    `_campana_contenido.html`, `_colores_de_la_organizacion.html`, `inicio.html`, `usuarios/lista.html` (línea 9);
  - el `registrar_entrada` de cada `apps.py`: `maestros`, `compras` (líneas 24 a 27 y 86), `contabilidad`, `estadisticas`, `inventario`, `iot`,
    `comercial` (líneas 39 y 217) y `produccion` (línea 79);
  - `compras/templates/compras/proveedores/_pestanas.html` y la plantilla de la lista de pagos (`compras/views_pagos.py`, `pagos`);
    `comercial/templates/comercial/_pestanas.html` y `comercial/templates/comercial/estadisticas/lista.html`;
  - `core/colores.py`, `core/identidad.py`, `maestros/servicios/perfil.py` (líneas 80 a 95) y la pestaña «Organización» de Configuración
    (la vista previa `data-previa`);
  - `config/settings.py` (`TEMPLATES`, `TIME_ZONE`) y `core/static/core/js/infoponia.js` (el menú del celular);
  - las pruebas: `core/tests/test_menu.py`, `test_interfaz.py`, `test_colores.py`, `test_colores_en_el_marco.py`, `test_identidad.py`,
    `test_usr_cns_usr.py`, `test_usr_ini_ses.py`, `test_rol_contador_vistas.py`, `test_recorrido_rol_contador.py`,
    `maestros/tests/test_adm_mod_org.py`, `test_configuracion_vistas.py`, `test_recorrido_colores.py`, `test_cns_alr.py`,
    `compras/tests/test_pagos_vistas.py` y las demás que Grep encuentre buscando «Panel de control», «Usuarios y seguridad», «Pagos a
    proveedores», `registrar_entrada` y `nav-item`.

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Rutas: ninguna nueva y ninguna cambia.
- Permitido:
  - `core`: `menu.py`, `context_processors.py`, `colores.py`, `identidad.py` (solo si hace falta para los papeles), las plantillas del marco
    y de la campana, `inicio.html` (solo el título), `usuarios/lista.html` (el título), `infoponia.css` (las reglas del marco) e
    `infoponia.js` (los grupos del menú);
  - `config/settings.py`: `INFOPONIA_VERSION` y el context processor que la pasa (amarillo);
  - el `apps.py` de `maestros`, `compras`, `contabilidad`, `estadisticas`, `inventario`, `iot`, `comercial` y `produccion`: solo la llamada a
    `registrar_entrada`;
  - `compras/templates/compras/proveedores/_pestanas.html` y la plantilla de la lista de pagos (la pestaña);
    `comercial/templates/comercial/_pestanas.html` y `comercial/templates/comercial/estadisticas/lista.html`;
  - `maestros/servicios/perfil.py` (el aviso nuevo) y la plantilla de la pestaña «Organización» (la vista previa);
  - el texto de `maestros/templates/maestros/invernaderos/_ventana_quitar_transportista.html` y de
    `comercial/templates/comercial/rutas/_seccion_de_inicio.html` que nombran «Panel de control»;
  - las pruebas que afirman lo que cambia: se actualizan, nunca se borran, y se listan en el «Cierre».
- Dependencias nuevas: ninguna.
- Fuera de alcance:
  - el contenido del Inicio: pendientes, accesos y panorama (UI-16);
  - el marco de campo, el ingreso y los portales (UI-14);
  - las pestañas de los demás módulos y su separador entre lo del día y la configuración (UI-17, app por app);
  - las páginas de Ayuda y de Política de privacidad (UI-22): hasta entonces el pie no muestra esos enlaces;
  - la miga de cada pantalla (el módulo arriba del título, UI-17).

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **El menú de cada rol** (`docs/diseno/README.md`, «Menú y navegación»; amarillo).
   - **Orden y grupos en `core/menu.py`:**
     - **Orden fijo:** Inicio, Producción, IoT, Inventario, Compras, Comercial, Contabilidad, Estadísticas, Usuarios, Auditoría y Configuración,
       más «Cuentas» del Administrador y «Mi ruta» del Transportista.
     - **Grupos:** «Operación» (Inicio a Contabilidad), «Análisis» (Estadísticas) y «Administración» (Usuarios, Cuentas, Auditoría y
       Configuración).
     - **`menu_de(rol)`:** devuelve las entradas en ese orden, agrupadas. Un grupo sin entradas no se devuelve.
     - **`registrar_entrada(entrada, roles)`:** pierde `despues_de` (el lugar lo da el orden) y se actualizan todas sus llamadas. Si una
       app registra un texto que no está en el orden, va al final de «Operación» y una prueba lo avisa.
   - **Textos:** «Panel de control» pasa a «Inicio» y «Usuarios y seguridad» a «Usuarios», también en el título de
     `usuarios/lista.html`. El Administrador sigue viendo «Cuentas».
   - **Entradas que salen:**
     - «Alertas» (`maestros/apps.py`): la pantalla `/alertas/` sigue, con los mismos permisos;
     - «Bitácora» del Gerente (`produccion/apps.py`): se llega por el botón «Bitácora» de Producción (D-112) hasta que sea pestaña en
       UI-17d;
     - «Pagos a proveedores» (`compras/apps.py`, línea 86).
   - **Entradas que cambian o se suman:**
     - el Contador: «Compras» abre `compras:pagos`;
     - el Vendedor: «Estadísticas», a `comercial:estadisticas`, registrada por `comercial`.
   - **Resultado por rol:**
     - el Gerente queda con 10 entradas;
     - el Agrónomo, con 6;
     - el Vendedor, con 3;
     - el Contador, con 3;
     - el Administrador, con «Cuentas» y «Auditoría», en «Administración».
   - **Pruebas** (`core/tests/test_menu.py`, actualizada): una por rol con la lista exacta de textos y grupos. Comprobá también que una
     entrada registrada dos veces no se repite.
2. **Entrada activa por módulo** (`core/context_processors.py`; amarillo).
   - **Cómo se calcula:** la entrada activa deja de calcularse por prefijo de la URL de la entrada y pasa a una tabla de prefijos de ruta
     por módulo. Gana el prefijo más largo, y solo cuenta si la entrada está en el menú del rol.

     | Prefijo | Entrada |
     |---|---|
     | `/produccion/` | Producción |
     | `/iot/` | IoT |
     | `/inventario/` | Inventario |
     | `/compras/` | Compras |
     | `/comercial/estadisticas/` | Estadísticas |
     | `/comercial/cosechas/` y `/comercial/envasado/` | Producción, para el Agrónomo; Comercial, para los demás |
     | `/comercial/` | Comercial |
     | `/contabilidad/` | Contabilidad |
     | `/estadisticas/` | Estadísticas |
     | `/usuarios/` | Usuarios (Cuentas, para el Administrador) |
     | `/auditoria/` | Auditoría |
     | `/configuracion/` | Configuración |
     | `/` (solo exacto) | Inicio |

   - **Sin entrada activa:** `/alertas/`, `/mi-perfil/` y `/campana/`.
   - **Otras salidas:** el procesador también entrega `modulo_activo` (el texto de la entrada) y el título de la pestaña del navegador
     sigue el orden «Pantalla · Módulo · Organización». Este último cambio, solo en `base_con_sesion.html`, si el bloque `titulo` lo
     permite sin tocar cada pantalla; si no, va a UI-17.
   - **Pruebas:** una por fila de la tabla, con su rol. La ficha de un pago (`/compras/pagos/…`) marca Compras para el Contador; Envasado
     marca Producción para el Agrónomo; `/alertas/` no marca nada. Siempre una sola entrada activa, con `aria-current="page"`.
3. **Menú lateral** (ficha Menu; verde).
   - **Estructura:** el `aside` pasa a la estructura del componente:
     - arriba, el logo de la organización en un recuadro blanco grande (`_logo.html`) con su nombre debajo. El conjunto es un enlace al
       Inicio con nombre accesible «Inicio · {organización}»;
     - sin logo, el recuadro muestra las iniciales de la organización en el color 2 (D-01-ui, punto 4, validado el 17/12/2026): primera letra de las dos
       primeras palabras del nombre, o las dos primeras letras si es una sola. Se cambia en `_logo.html`, que hoy muestra el ícono
       `leafmark`, así que vale para todos sus usos (el ingreso y el celular de campo lo toman en UI-14);
     - cada grupo con su título.
   - **Grupos plegables:** son `<details open>` y funcionan sin JavaScript. `infoponia.js` recuerda los plegados en `sessionStorage`
     (clave `infoponia.menu.plegados`), así duran mientras dura la sesión del navegador. El grupo que tiene la entrada activa nunca se
     pliega solo.
   - **Menú del celular:** el botón «Menú» (`_menu_entradas.html`) muestra la misma lista agrupada.
   - **Estilo:** fondo `--org-marca`, entrada activa en píldora blanca con el texto en el color 2 (`docs/diseno/bundle.css`, `.menu` y
     `.nav-item`, adaptado a `.side`), y la hoja de fondo al 10 %, decorativa (`aria-hidden`).
   - **Pruebas:** el marco tiene un `nav` con nombre accesible «Menú», un `<details>` por grupo con su título, el enlace del logo al Inicio y,
     sin logo, las iniciales. «Vivero Los Álamos» da «VL» y «Hidroponia» da «HI».
4. **Barra superior** (ficha BarraSuperior; verde y amarillo).
   - **Izquierda:** la fecha en 20 px («sábado 12 de diciembre», con la fecha local de `TIME_ZONE`).
   - **Saludo:** solo en el Inicio (`core:inicio`), en lugar de la fecha y en dos líneas: «**Buenas tardes, Laura**» (20 px) y
     «**Gerente** · sábado 12 de diciembre» (16 px). Va con el nombre de pila y el rol visible. «Buenos días» hasta las 12:59, «Buenas
     tardes» hasta las 19:59 y «Buenas noches» desde las 20:00, con la hora local.
   - **Cálculo:** el saludo y la fecha los arma el context processor (amarillo) con `timezone.localtime`.
   - **Derecha:** la campana y el botón de cuenta, como hoy. El avatar va en `--org-marca` con las iniciales (D-109, punto 12), con el
     nombre y el rol legibles y la flecha.
   - **El nombre de la organización** sale de la barra: ahora está en el menú.
   - **Campana:** la pestaña «Alertas» suma al pie el enlace «Ver todas las alertas» a `alertas:lista`, solo para el Gerente y el Agrónomo
     (los que tienen permiso).
   - **Pruebas** (`core/tests/test_ui13_marco.py`):
     - el saludo a las 12:59, a las 13:00, a las 19:59 y a las 20:00, y la fecha en otra pantalla, con `timezone.now` simulado;
     - el saludo solo en `core:inicio`;
     - «Ver todas las alertas» para el Gerente y el Agrónomo y no para el Vendedor.
5. **Bloque del título, pie y marco fijo** (fichas BloqueTitulo y Pie; verde y amarillo).
   - **Inicio:** `inicio.html` lleva el bloque del título con «Inicio». Las demás pantallas ya tienen `.page-h`, que UI-12 dejó con el
     color 3; su miga es de UI-17.
   - **Pie** (`<footer class="bot">`): a todo el ancho, debajo del menú y del contenido, con:
     - el isotipo de InfoPonia de 24 px (`core/marca/infoponia-isotipo.svg`, con `alt=""` porque el nombre va escrito al lado);
     - «InfoPonia · versión {{ INFOPONIA_VERSION }}»;
     - «© 2026 Lautaro Fernández y Fabrizio Piloni · Todos los derechos reservados».

     Sale «En línea» del pie de oficina, porque el estado de conexión es del celular de campo (UI-14). En el modo campo, el pie de hoy no
     cambia hasta UI-14.
   - **Versión:** `INFOPONIA_VERSION = "0.5.0-dev"` en `config/settings.py` mientras dura la ronda. Pasa a `"0.5.0"` en la última tarea de
     la ronda (D-01-ui, punto 13). Llega a las plantillas por un context processor nuevo, `core.context_processors.version`.
   - **Marco fijo:** el menú lateral y la barra superior quedan fijos al desplazar; solo se mueve el contenido. Hay que seguir cumpliendo
     `minmax(0,1fr)` (D-109, punto 4) y los avisos breves tienen que seguir apareciendo debajo de la barra.
   - **Pruebas:**
     - el pie trae la versión de `settings` (con `override_settings`), el © y el isotipo;
     - la prueba de «En línea» del pie (`test_ui02_el_pie_dice_en_linea…`) se actualiza: en la oficina ya no está y en el modo campo sigue.
6. **Colores de la organización** (D-01-ui, punto 4; **rojo**; «Orden en servicios»: primero las pruebas, que fallan, y frená para que el
   estudiante las revise).
   - **`core/colores.py`:**
     - **Fondos:** `_FONDOS_DE_PAGINA` pasa a `("#F4F2EA", "#FFFDF8")`, `_FOREGROUND` a `#1E2620` y `_MUTED_FOREGROUND` a `#55604F`.
     - **Versión suave:** `PROPORCION_SUAVE` pasa a `0.12`.
     - **Papeles:** «marca» y «acento» piden 4,5:1 con texto blanco encima, y «acento» deja de medirse contra su versión suave. El
       comentario de la tabla de muestras se actualiza.
     - **Muestras:** comprobá con la prueba que todas siguen cumpliendo.
   - **`maestros/servicios/perfil.py`:** suma el aviso «Los colores 2 y 3 casi no se distinguen: el menú y el bloque del título se van a ver
     iguales.» con `colores.casi_iguales(marca, acento)`, el mismo mecanismo que el de los colores 1 y 3.
   - **`_colores_de_la_organizacion.html`:** la regla de los colores que faltan pasa a:
     - sin el 2: `color-mix(in srgb,var(--org-principal) 60%,#000)`;
     - sin el 3: `color-mix(in srgb,var(--org-principal) 80%,#000)`;
     - sin el 4: el suave;
     - suave: el 12 %.

     Se retiran `--acento-soft` y `--acento-punto` y sus usos (`.sec-num` pasa a `--org-principal`; el punto de `.kpi .k` sale). Se borra
     el alias `--primary-dark` si nada más lo usa.
   - **Vista previa** de la pestaña «Organización»: muestra el menú en el color 2, el bloque del título en el color 3 con un botón, un
     enlace y un botón principal en el color 1, y el fondo de ingreso en el color 4. Las etiquetas dicen dónde va cada color: «Menú», «Bloque
     del título», «Botones y enlaces», «Ingreso y portales».
   - **Pruebas:**
     - unidad: `core/tests/test_colores.py`, con los requisitos nuevos y un color justo en el límite, uno un paso antes y otro un paso
       después (QA-05);
     - unidad: `maestros/tests/test_adm_mod_org.py`, con el aviso nuevo (2 y 3 iguales avisan y guardan; distintos no avisan);
     - integración: `test_configuracion_vistas.py` y `test_colores_en_el_marco.py`, con la derivación nueva.
7. **Pestañas de Compras y Comercial** (por las entradas que salen del menú; verde). Toman el estilo del componente Pestanas.
   - **Compras** (`_pestanas.html`):
     - «Órdenes» pasa a «Órdenes de compra»;
     - se suma «Pagos» (Gerente y Contador), que lleva a `compras:pagos`;
     - el Contador ve solo «Pagos» y «Órdenes de compra», en ese orden;
     - la lista de pagos incluye las pestañas con «Pagos» activa.
   - **Comercial** (`_pestanas.html`): sale la pestaña «Estadísticas». La página `comercial:estadisticas` deja de incluir las pestañas de
     Comercial y su título es «Estadísticas». No cambian sus permisos: el Gerente sigue llegando desde el indicador comercial de las
     consolidadas (regla 4 de EST-CNS-CNS).
   - **Pruebas:** las de `compras/tests/test_pagos_vistas.py`, las de las estadísticas comerciales y las que afirman «Órdenes» en las
     pestañas.
8. **Recorrido** (`core/tests/test_recorrido_ui13_marco.py`, D-96), con la demo, por rol:
   - el Gerente entra (saludo y fecha), recorre sus 10 entradas y en cada una hay una sola activa, abre la campana y «Ver todas las
     alertas»;
   - el Contador entra a «Compras», que abre «Pagos»;
   - el Vendedor entra a «Estadísticas»;
   - el Agrónomo abre Envasado y está activa «Producción»;
   - el Administrador ve «Cuentas» y «Auditoría»;
   - con una organización con colores 1 y 2 cargados (sin el 3), el `<style>` trae la derivación nueva.
9. Red de pantallas entera, comando de pruebas y M1 a M4. La línea de base puede cambiar solo por los enlaces del menú que salen o entran:
   cada línea que cambia va al «Cierre» con su motivo.

Si el tiempo apremia, lo último que se recorta es: los grupos plegables del paso 3 (quedan siempre abiertos y se anota para UI-16).

## Hecho cuando

- Cada rol ve su menú en el orden y los grupos de `docs/diseno/README.md`, con una sola entrada activa, la de su módulo.
- Ninguna pantalla quedó sin camino:
  - Alertas, por la campana y «Pendientes»;
  - Bitácora, por el botón de Producción;
  - Pagos, por la pestaña de Compras;
  - las estadísticas del Vendedor, por su entrada.
- Hay barra superior con la fecha o el saludo, pie con la versión y el ©, y menú y barra fijos.
- Los colores de la organización tienen sus papeles nuevos: validación, derivación, aviso de 2 y 3, y vista previa.
- Pruebas: `core/tests/test_menu.py`, `test_ui13_marco.py`, `test_recorrido_ui13_marco.py`, `test_colores.py`,
  `maestros/tests/test_adm_mod_org.py` y las actualizadas, listadas en el «Cierre».
- Comando de pruebas: `python manage.py test --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion` (la suite entera: el marco
  lo usan todas las pantallas).

## Verificación a mano

### Informe

**Verifiqué** (con el cliente de Django y la base de pruebas; no abrí un navegador, D-96):
- `core/tests/test_recorrido_ui13_marco.py` (6 pruebas, con la demo): el Gerente entra y ve el saludo («Buenas tardes, Laura», «Gerente · sábado 12 de diciembre») y el pie con la versión; recorre sus 10 entradas en los grupos Operación, Análisis y Administración y en cada una hay una sola activa, la suya; la campana trae «Ver todas las alertas» y abre. El Contador entra por «Compras» a «Pagos» (pestañas «Pagos» y «Órdenes de compra»). El Vendedor entra por «Estadísticas» (sin pestañas de Comercial). El Agrónomo abre Envasado y queda activa «Producción». El Administrador ve «Cuentas» y «Auditoría». Con los colores 1 y 2 y sin el 3, el `<style>` trae la derivación nueva (60 %/80 % con negro, suave al 12 %) y las iniciales «VL» en el logo.
- Sin migraciones: `makemigrations --check --dry-run` dice «No changes detected». No hay `sqlmigrate` que leer.
- La red de pantallas (`demo.tests.test_red_de_pantallas`) pasa **sin tocar** `pantallas_esperadas.json`: ninguna línea cambió.

**Lo cubre una prueba:**
- El orden y los grupos del menú de cada rol, sin repetidos y sin las entradas que salieron: `core/tests/test_menu.py`.
- La entrada activa por módulo (una prueba por fila de la tabla de prefijos), el menú lateral, las iniciales («VL», «HI»), el saludo a las 12:59/13:00/19:59/20:00 con `timezone.now` simulado, «Ver todas las alertas» por rol, el pie (versión, ©, isotipo, sin «En línea» en la oficina y con «En línea» en campo) y el CSS del marco fijo (`scroll-padding-top` de `html`, barra fija, menú con su propio desplazamiento, `.footbar` fija, una sola variable `--ancho-menu`): `core/tests/test_ui13_marco.py`.
- Los requisitos de color nuevos con los bordes de QA-05 y el aviso de 2 y 3: `core/tests/test_colores.py` y `maestros/tests/test_adm_mod_org.py`.
- La derivación de los colores que faltan, la vista previa y los textos de los papeles: `core/tests/test_colores_en_el_marco.py`, `maestros/tests/test_configuracion_vistas.py`, `maestros/tests/test_recorrido_colores.py`.
- Las pestañas de Compras y de Comercial: `compras/tests/test_pagos_vistas.py`, `compras/tests/test_ordenes_vistas.py`, `comercial/tests/test_estadisticas_vistas.py`.

**No pude verificar:**
- Cómo se ve todo: colores, el bloque del título en el color 3, la hoja decorativa, el menú, la barra y el pie fijos, el ancho a 1366 px y a 360 px, el contraste de lo que va dentro del bloque del título (hay que mirarlo).
- El JavaScript de los grupos plegables (`sessionStorage`: «pliega, recargá, sigue plegado; cerrá la pestaña y vuelve abierto»), la vista previa de colores que cambia al escribir (`colores.js`), el desplazamiento del menú si es más alto que la pantalla y que `.footbar` quede fija: el cliente de Django no ve JavaScript ni CSS.
- Que un ancla, el foco en un campo con error o `scrollIntoView` no queden tapados por la barra fija (`scroll-padding-top`): se comprueba que la regla esté, no cómo se comporta.

### Pasos para el estudiante (con mucho detalle)

**Antes de empezar**
1. En PowerShell, con el entorno activo: `.venv\Scripts\Activate.ps1`, `python manage.py migrate` (no hay migraciones nuevas, pero por costumbre) y `python manage.py runserver`. Abrí `http://localhost:8000/`.
2. Usá una **base de datos con la demo** (`infoponia_demo`, `cargar_demo`) o tu base de desarrollo con cuentas de cada rol. Las cuentas de la demo son `ejemplo+gerente1@gmail.com`, `ejemplo+agronomo1@gmail.com`, `ejemplo+vendedor1@gmail.com`, `ejemplo+contador1@gmail.com` y `ejemplo+capataz1@gmail.com`, con la contraseña que usaste al cargarla. Para el Administrador usá la cuenta administradora de tu base. Nunca escribas una contraseña en un archivo del repo.
3. Usá un navegador de escritorio con la consola abierta (F12) y probá a **1366 px de ancho** y a **360 px** (herramientas de desarrollador, modo celular). Cada paso de «menú», «barra» y «pie» se hace con cada rol de oficina: Gerente, Agrónomo, Vendedor, Contador y Administrador. Capataz, Técnico y Transportista siguen en su marco de campo (no cambia hasta UI-14).

**A. El menú (cada rol de oficina)**
4. Entrá con el **Gerente**. A la izquierda tiene que haber un menú del color 2 (con la hoja decorativa muy suave de fondo), arriba el logo de la organización en un recuadro blanco (con las **iniciales** si no hay logo: por ejemplo «JB» para «Jardín Botánico») y debajo el nombre. Después, tres grupos con título: **Operación** (Inicio, Producción, IoT, Inventario, Compras, Comercial, Contabilidad), **Análisis** (Estadísticas) y **Administración** (Usuarios, Configuración). Son 10 entradas en total. Tienen que faltar «Alertas», «Bitácora» y «Pagos a proveedores».
5. Tocá cada entrada. En cada pantalla tiene que haber **una sola entrada activa** (pastilla blanca) y ser la de ese módulo. Casos para mirar: «Compras» abre «Pedidos» y queda activa en todas las pestañas de Compras; en «Comercial» → «Contratos» queda activa «Comercial»; en una ficha de invernadero queda activa «Producción»; en `/alertas/` (entrá por la campana) no hay ninguna activa.
6. **Plegar un grupo.** Tocá el título «Análisis»: el grupo se pliega. Recargá la página (F5): sigue plegado. Cerrá la pestaña del navegador, abrí otra y entrá de nuevo: **vuelve a estar abierto** (se recuerda solo mientras dura la pestaña). El grupo que contiene la entrada activa no se pliega solo: tocá su título estando en esa pantalla y comprobá que no se oculta lo activo (queda abierto).
7. Entrá con el **Agrónomo** (6 entradas), el **Vendedor** (Inicio, Comercial, Estadísticas), el **Contador** (Inicio, Compras, Contabilidad) y el **Administrador** («Cuentas» y «Auditoría», grupo «Administración»). En el Contador, «Compras» abre **«Pagos»** con dos pestañas: «Pagos» (activa) y «Órdenes de compra». En el Vendedor, «Estadísticas» abre las estadísticas comerciales sin las pestañas de Comercial. Como Agrónomo abrí Envasado (`/comercial/envasado/`): tiene que quedar activa «Producción».
8. A **360 px** el menú lateral se reemplaza por el botón «Menú» de la barra: tiene que traer los mismos grupos y entradas, con la activa marcada.

**B. La barra superior, el pie y el marco fijo**
9. En el **Inicio** de cualquier rol de oficina, a la izquierda de la barra tiene que haber el saludo en dos líneas: «Buenos días/Buenas tardes/Buenas noches, *nombre de pila*» (20 px) y «**Rol** · fecha» (por ejemplo «**Gerente** · sábado 12 de diciembre»). «Buenos días» hasta las 12:59, «Buenas tardes» hasta las 19:59 y «Buenas noches» desde las 20:00. Para probar otra hora, cambiá la hora del sistema o confiá en la prueba (cubre los cuatro bordes). En cualquier **otra** pantalla la barra muestra solo la fecha en 20 px. El nombre de la organización ya no está en la barra: está en el menú.
10. A la derecha: la campana y el botón de cuenta (avatar en el color 2 con las iniciales, nombre, rol y la flecha). Abrí la campana → pestaña «Alertas»: al pie tiene que estar **«Ver todas las alertas»** para el Gerente y el Agrónomo (abre la lista) y **no** para el Vendedor ni el Contador.
11. **Pie.** Bajá hasta el final: tiene que ir a todo el ancho, debajo del menú y del contenido, con el isotipo de InfoPonia, «InfoPonia · versión 0.5.0-dev» y «© 2026 Lautaro Fernández y Fabrizio Piloni · Todos los derechos reservados». No tiene que decir «En línea» (eso es del celular de campo).
12. **Marco fijo.** Abrí una lista larga (por ejemplo «Contabilidad → Libro» o «Usuarios» con muchas filas) y bajá: la **barra superior y el menú tienen que quedar quietos** y solo se mueve el contenido.
13. **(Punto 1 que pediste) Un ancla o un campo con error no queda tapado por la barra.** Abrí un formulario largo (por ejemplo «Configuración → Organización») y enviá el formulario con un error (nombre vacío): el foco tiene que ir al campo con error y **verse completo debajo de la barra**, no tapado por ella. Probá también un enlace con ancla (`#…`), por ejemplo desde la ficha de una orden de producción a una de sus secciones, si hay.
14. **(Punto 2) `.footbar` fija abajo en un formulario largo.** En un formulario con barra de acciones al pie (por ejemplo «Contabilidad → Nuevo asiento» o «Producción → Registrar merma»), bajá y subí con la rueda: los botones de la barra del pie tienen que seguir **fijos en el borde inferior** de la pantalla, sin pasar por detrás del pie, y los avisos breves de confirmación tienen que aparecer **debajo** de la barra superior.
15. **(Punto 3) El menú tiene su propio desplazamiento si es más alto que la pantalla.** Achicá la ventana a unos 500 px de alto (o poné el zoom del navegador al 200 %): el menú lateral tiene que seguir fijo y poder **desplazarse por dentro** hasta la última entrada (Configuración), sin mover la página ni quedar cortado.
16. **Ancho del menú.** A 1366 px, el menú y el borde izquierdo de la barra y del contenido tienen que alinearse sin hueco ni solapamiento (los tres salen de `--ancho-menu`).

**C. El bloque del título (color 3)**
17. Mirá el bloque del título de las pantallas (en el Inicio y en cada lista): fondo del color 3, texto blanco, esquina grande redondeada y, en el Inicio, la hoja decorativa. El título, el subtítulo, los enlaces y los números tienen que leerse bien (blanco sobre el color 3).
18. Mirá **una ficha con una etiqueta de estado en el encabezado** (por ejemplo la ficha de un invernadero o de un contrato con su estado «Activo»): la etiqueta mantiene su propio fondo claro y se lee; y **una ficha con «Dar de baja» en el encabezado** (por ejemplo una cuenta de usuario o un proveedor): el botón rojo tiene que verse con borde blanco y legible sobre el color 3. Si algo no se lee, anotá la pantalla.
19. En una pantalla con botón principal en el encabezado (por ejemplo «Nueva orden» o «Nuevo cliente»), el botón es blanco con texto del color 1; el secundario, transparente con borde blanco.

**D. Colores de la organización** (Configuración → Organización; Gerente)
20. En «Identidad visual» cargá desde las **muestras**: color 1 «Azul real» (`#1F5FBF`), color 2 «Verde bosque» (`#1A6B3C`) y color 3 «Ciruela» (`#8A2F7A`). Mirá la **vista previa**: tiene cuatro zonas con las etiquetas «Menú» (color 2), «Bloque del título» (color 3, con un botón claro y el título), «Botones y enlaces» (color 1) e «Ingreso y portales» (color 4, o el suave del 1 si no hay). Guardá y comprobá que el sistema se ve igual que la vista previa: menú verde, bloque del título ciruela, botones azules.
21. **2 y 3 casi iguales.** Escribí como color 1 `#112233`, como color 2 `#1F5FBF` y como color 3 `#1F60C0` y guardá. Tiene que guardar y mostrar el aviso: «Los colores 2 y 3 casi no se distinguen: el menú y el bloque del título se van a ver iguales.» Mirá el menú y el bloque del título: se ven del mismo azul. (Con el color 1 en `#1A6B3C` y el 3 en `#1F60C0` aparece el aviso de 1 y 3 en vez de este, porque el contraste mide luminancia; es lo esperado.) Con `#445566` y `#112233` no aparece ningún aviso.
22. **Borrar el 3.** Dejá solo el color 1 `#1A6B3C` y el 2 `#1F5FBF`, y vaciá el 3 («Sin color»). Guardá. El bloque del título tiene que verse **más oscuro que los botones** (el color 1 al 80 % con negro) y el menú, el color 2 que cargaste.
23. **Solo el color 1.** Dejá solo el 1 (`#1A6B3C`): menú (60 % con negro) y bloque del título (80 % con negro) tienen que verse **parecidos** (queda anotado en `temas_abiertos.md`: lo avala D-01-ui, punto 4; es una limitación conocida).
24. **Un color que no se lee.** Escribí como color 3 `#F1C40F` (amarillo): no se guarda; el error sale junto al campo con la propuesta más oscura y el botón «Usar este color». Como color 1, `#2E7D32` ahora tampoco se guarda (su versión suave al 12 % da 4,36) y se propone `#2D7A31`. Como color 3, `#2E7D32` **sí** se guarda (el acento ahora solo se mide contra blanco).
25. Los textos de ayuda de cada color: Principal «Botones, enlaces, foco del teclado, pestaña activa, números de los pasos y gráficos.»; Marca «Menú lateral, avatar sin foto y franja de los comprobantes impresos.»; Acento «Bloque del título de cada pantalla.»; Fondo «Fondo de la pantalla de ingreso y de los portales…». La frase de «Datos» dice «aparecen en el menú y en los comprobantes».
26. Cerrá sesión y mirá la pantalla de ingreso con el color 4: tiene ese fondo.

**E. Pestañas de Compras y de Comercial**
27. Gerente → Compras: pestañas «Pedidos», «Órdenes de compra», «Por recibir», «Reclamos», «Pagos» y «Proveedores»; «Pagos» abre la lista de pagos con esa pestaña activa. Contador: solo «Pagos» y «Órdenes de compra», en ese orden. Agrónomo: sin «Pagos».
28. Vendedor → Comercial: las pestañas ya no traen «Estadísticas» (está en el menú). El Gerente llega a las estadísticas comerciales desde el indicador comercial de las estadísticas consolidadas.

**F. Navegador real**
29. Abrí la pantalla de ingreso en una **ventana privada** (sin sesión), ingresá con un rol de oficina y **enviá el formulario hasta el final**; después guardá un cambio en «Configuración → Organización» y volvé a abrir la pantalla. Tiene que mostrar el resultado esperado. Si aparece «Prohibido (403)», «Verificación CSRF fallida» o un error en la consola (F12), avisá: lo más probable es un encabezado que el cliente de Django no ve.

**G. Sin JavaScript (opcional)**
30. Desactivá JavaScript en el navegador y recargá: los grupos del menú se pliegan igual (son `<details>`) pero **no se recuerdan** al recargar; los campos de color quedan como cajas de texto con el código; el resto funciona.

**H. Celular (opcional)**
31. A 360 px: el botón «Menú» trae los mismos grupos; la barra, el pie y el bloque del título no se desbordan; el bloque del título pasa a 24 px.

## Cierre

**Qué se hizo**
- **Menú** (`core/menu.py`, los `apps.py`): orden fijo (Inicio, Producción, IoT, Inventario, Compras, Comercial, Contabilidad, Estadísticas, Usuarios, Cuentas, Auditoría, Configuración, Mi ruta) y tres grupos; `registrar_entrada` pierde `despues_de`. «Panel de control» → «Inicio»; «Usuarios y seguridad» → «Usuarios». Salen «Alertas», «Bitácora» y «Pagos a proveedores» del menú; el Contador entra por «Compras» (que abre «Pagos») y el Vendedor suma «Estadísticas». «Mi ruta» va al final de «Operación».
- **Entrada activa por módulo** (`core/context_processors.py`): tabla de prefijos; gana el más largo y solo cuenta si la entrada está en el menú del rol. Contexto nuevo: `menu` (lista plana, ver «Distinto de lo escrito»), `menu_agrupado`, `modulo_activo`, `fecha_larga`, `saludo`, `iniciales_organizacion` y `version`.
- **Marco de oficina** (`base_con_sesion.html`, `_menu_entradas.html`, `_logo.html`, `_campana_contenido.html`, `inicio.html`, `infoponia.css`, `infoponia.js`): menú lateral en el color 2 con grupos plegables (se recuerdan en `sessionStorage`), logo con iniciales, barra superior con fecha o saludo, «Ver todas las alertas» en la campana, bloque del título en el color 3 (solo en el marco de oficina; `.field .page-h` queda igual), pie a todo el ancho con versión y © (`INFOPONIA_VERSION = "0.5.0-dev"` en `config/settings.py`) y marco fijo (la página se desplaza, la barra y el menú quedan fijos).
- **Colores** (`core/colores.py`, `maestros/servicios/perfil.py`, `_colores_de_la_organizacion.html`, vista previa): fondos y textos nuevos, suave al 12 %, «marca» y «acento» piden solo 4,5:1 con blanco, aviso de 2 y 3, derivación de los colores que faltan (60 %/80 % con negro, suave), se retiran `--acento-soft` y `--acento-punto` (`.sec-num` pasa al color 1; sale el punto del acento de `.kpi .k`, quedan los de estado).
- **Pestañas:** Compras suma «Pagos» y renombra «Órdenes de compra»; Comercial pierde «Estadísticas» (pantalla propia).

**Marco fijo y ancho del menú (lo que pediste en el paso 3 y el 5).** `html` lleva `scroll-padding-top: calc(var(--alto-barra) + var(--espacio-4))`. El menú es `sticky` con `max-height` y su propio `overflow-y:auto`; la barra, `fixed`. La **columna de la grilla de `.shell` y el ancho de `.side` salen de la misma variable, `--ancho-menu`** (252 px; `--sidebar-width` se retiró): lo comprueba `test_ui13_el_ancho_del_menu_sale_de_una_sola_variable`.

**Fuera de «Permitido», con tu permiso (lo contestaste antes de empezar):**
- `maestros/static/maestros/css/colores.css` (la vista previa).
- `maestros/forms.py`: `TEXTOS_DE_LOS_PAPELES` con lo que el código hace al terminar la tarea (D-109 punto 7): «Marca» sin «cabecera del celular de campo» (llega con UI-14) y con «franja de los comprobantes impresos» (hasta UI-21); «Principal» conserva «gráficos» (los gráficos siguen en el color 1).
- `maestros/templates/maestros/configuracion/_organizacion.html`: la vista previa nueva y la frase «aparecen en el menú».
- `maestros/views.py`: una línea en `_advertencias_de_los_colores_escritos`, para pasar el color 2 al aviso.
- Texto «Panel de control» → «Inicio» en `maestros/templates/.../_ventana_quitar_transportista.html` y comentarios en `comercial/apps.py`, `maestros/apps.py` y `comercial/templates/.../rutas/_seccion_de_inicio.html`.

**Pantallas: lo que se corrigió del prototipo (D-61).** Nada: las fichas del rediseño mandan en esta ronda.

**Adaptaciones al color 3 de lo que `bundle.css` no cubre** (todas dentro de `.shell:not(.field) .page-h`, en `infoponia.css`; el texto blanco sobre el color 3 tiene 4,5:1 porque el color 3 se valida contra blanco):
- `.sub`, `.muted` y `.mono`: texto blanco (en el resto de la hoja son gris).
- Enlaces sueltos del bloque: blancos y subrayados (el enlace normal es del color 1, que no se lee sobre el color 3).
- Foco del teclado: contorno blanco.
- `.btn-primary`: fondo `--superficie-interna` y texto `--org-principal` (el de `bundle.css`); su hover, `--org-principal-suave`.
- `.btn-ghost`: transparente, borde y texto blancos; hover con un velo blanco al 16 %.
- `.btn-danger`: se le suma borde blanco para separarlo del color 3.
- `.status-badge`: no necesita adaptación: trae su propio fondo claro y su texto de estado, medidos entre sí.

**Pruebas nuevas:** `core/tests/test_ui13_marco.py` (43), `core/tests/test_recorrido_ui13_marco.py` (6), y pruebas nuevas en `test_menu.py`, `test_colores.py`, `maestros/tests/test_adm_mod_org.py` (7), `maestros/tests/test_configuracion_vistas.py` (4) y `compras/tests/test_pagos_vistas.py` (4).

**Pruebas existentes que edité** (ninguna se borró ni se debilitó; cada una dice en su docstring qué era antes):
- **Muestra Turquesa:** `#117B67` → `#0F7262` en `core/colores.py`. Con la suave al 12 % `#117B67` da 4,39:1 y ya no cumple como principal. La propuesta fue `#0F7260`, pero queda a 38,3 de «Verde bosque» y la prueba de muestras pide 40 de distancia; `#0F7262` es el valor más cercano que cumple las dos. No bajé el umbral.
- `core/tests/test_colores.py`: los bordes de principal (109/110 → 107/108), acento (109/110 → 118/119) y fondo (234/233 → 213/212); el caso `#2E7D32` (4,49 → 4,36; propuesta `#2E7C32` → `#2D7A31`); los tres valores de control de la propuesta (`#2668D9` → `#2566D5`, `#846B08` → `#826908`, `#117B67` → `#117965`); «acento ya no mira su suave» reemplaza a «acento no mira los fondos grises».
- `core/tests/test_colores_en_el_marco.py`, `maestros/tests/test_adm_mod_org.py` (4 pruebas: `#2E7D32`, «cada papel mide lo suyo», 1 y 3 casi iguales con marca `#112233`, corregir el color viejo con `#826908`), `maestros/tests/test_configuracion_vistas.py` (`#2d7a31`), `core/tests/test_identidad.py` (`#2D7A31`; logo con iniciales), `maestros/tests/test_identidad_organizacion.py` y `maestros/tests/test_recorrido_foto_y_logo.py` (logo con iniciales), `maestros/tests/test_recorrido_colores.py` (sin `--acento-soft` ni `--acento-punto`).
- Menú: `core/tests/test_menu.py` (reescrita), `test_usr_ini_ses.py`, `test_usr_cns_usr.py`, `test_rol_contador_vistas.py`, `test_recorrido_rol_contador.py`, `test_interfaz.py` (pie sin «En línea» en oficina; columnas de `.shell`), `test_ui12_valores.py` (`--alto-barra`, sin `--sidebar-width`); y `menu_de` → `entradas_de` más los textos nuevos en `comercial/tests/test_clientes_vistas.py`, `test_rutas_vistas.py`, `compras/tests/test_pagos_vistas.py`, `iot/tests/test_tipos_actuador_vistas.py`, `maestros/tests/test_cns_alr.py`, `produccion/tests/test_eventos_vistas.py`, `estadisticas/tests/test_est_cns_cns_vistas.py` y `test_est_cns_prd_vistas.py`, `core/tests/test_rol_contador_vistas.py`.
- Pestañas e iot: `compras/tests/test_ordenes_vistas.py` (el Contador ve dos pestañas), `comercial/tests/test_estadisticas_vistas.py` (entrada del menú, no pestaña), `iot/tests/test_monitoreo_vistas.py` (dos pruebas: los `<details>` del menú no cuentan).
- `demo/tests/test_recorrido_celular.py` (el menú lateral se lee desde su `<nav class="side-menu">`, porque el `<aside>` ahora arranca con el enlace del logo) y `demo/tests/test_recorrido_textos_y_detalles.py` («Pagos a proveedores» ya no es una entrada del menú).

**Red de pantallas:** pasa sin cambios; no se tocó `pantallas_esperadas.json` (ninguna línea cambió).

**Comando de pruebas (M1):** `python manage.py test --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion` → `Ran 12454 tests`, 4 errores, todos `KeyError: 'Ventilador'` en `demo.tests` (temas_abiertos §12, con `--keepdb`). Repetí `demo` sin `--keepdb` y con `--noinput` → `Ran 174 tests … OK` (incluye la red de pantallas y los recorridos de la demo). No quedan fallas.

**Distinto de lo escrito (para `docs/temas_abiertos.md`):**
- `menu` en el contexto sigue siendo la lista plana de entradas (la usan pruebas y plantillas viejas); los grupos van en `menu_agrupado`.
- Íconos del menú: quedan los de hoy; la ficha Menu pide otros y cambiarlos exige tocar `core/iconos.py`, que no está en «Permitido».
- Título de la pestaña del navegador «Pantalla · Módulo · Organización»: cada pantalla redefine entero `{% block titulo %}`; se hace con UI-17.
- La fecha va en minúsculas («sábado 12 de diciembre») como dice la tarea; la ficha BarraSuperior la muestra con mayúscula inicial.
- `.cv-resumen` (de `comercial.css`) se sobrescribe desde `infoponia.css` para quedar debajo de la barra fija; lo correcto sería editar `comercial.css`.
- Los enlaces «Ayuda» y «Política» del pie no están hasta UI-22.
- `core/views.py` (docstring de la lista de usuarios) todavía dice «Usuarios y seguridad».
- `TEXTOS_DE_LOS_PAPELES`: UI-14 (cabecera del celular de campo, color 2) y UI-21 (franja de los comprobantes) tienen que actualizar los textos de «Marca».
- Con solo el color 1 cargado, el menú (60 % con negro) y el bloque del título (80 % con negro) quedan con un contraste cercano a 1,3 entre sí (1,31 con el azul pizarra, 1,29 con Violeta, 1,07 con `#112233`), y el aviso de 2 y 3 no lo detecta porque solo mira colores escritos. Es lo validado en D-01-ui, punto 4: no se cambió.
- El punto de color de `.kpi .k` salió, pero las variantes de estado (atención, crítico, información) conservan su punto.
- Si el contraste es por luminancia, un verde y un azul parecidos en luminancia (`#1A6B3C` y `#1F60C0`) disparan el aviso aunque el tono sea distinto (es el criterio de D-110, punto 4).
