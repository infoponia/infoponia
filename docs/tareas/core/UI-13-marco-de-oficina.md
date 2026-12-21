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

## Verificación a mano (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code escribe los pasos para el estudiante, con mucho detalle (D-96). Tienen que incluir, en un navegador real, a 1366 px y a
360 px, con cada rol de oficina de la demo:
- el menú: los grupos y sus entradas, la activa en cada módulo, plegar un grupo, recargar y que siga plegado, y cerrar la pestaña del navegador y
  que vuelva abierto;
- el saludo según la hora, la fecha, el pie con la versión, y el menú y la barra fijos al bajar en una lista larga;
- la campana: «Ver todas las alertas»;
- Configuración → Organización: cargar colores 1, 2 y 3 desde las muestras, ver la vista previa y el sistema; probar 2 y 3 casi iguales (con
  valores concretos) y ver el aviso; borrar el 3 y ver el bloque del título más oscuro que los botones;
- todo también sin JavaScript (los grupos se pliegan y no se recuerdan).
Antes de los pasos van las tres listas: Verifiqué, Lo cubre una prueba y No pude verificar. -->

## Cierre (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code suma las pruebas actualizadas, las líneas de la red de pantallas que cambiaron y por qué, y lo que quedó distinto de lo
escrito (para docs/temas_abiertos.md). -->
