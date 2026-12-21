# UI-11 · Ventanas que no se pueden tocar, y un control que las encuentre en todas las pantallas

Estado: hecha (pendiente de la revisión a mano) | App: core (y una plantilla de `comercial` y otra de `inventario`) | Rama: feature/ui-11-ventanas | Ronda: «Rediseño 1» (D-01-ui)

Depende de: el lote 0 de la ronda «Rediseño 1» en `main` (D-01-ui, `.claude/rules/interfaz.md` nuevo). Si no está, frená.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo
que necesitás no está en «Leer», frená (L9). Rige la regla de no romper de D-109 (punto 2): esta tarea **no cambia ningún texto ni ningún
estilo**; solo mueve dos ventanas al lugar donde funcionan y suma un control.

**Qué resuelve.** Hay dos ventanas que no se pueden tocar. Se comprobó con el mouse el 16/12/2026, en la demo: en «Cancelar compra-venta»
(COM-CNL-CVT), «Confirmar cancelación» no hace nada y la venta sigue abierta.

**Por qué pasa:**
- **Lo que hace `abrirVentana`** (`core/static/core/js/infoponia.js`, líneas 179 a 233): al abrir una ventana vuelve inertes
  (`inert`) a `.shell > header`, `.shell > aside`, `.shell > main` y `.shell > footer`, para que el teclado y el mouse no lleguen al fondo.
  Si la ventana está **dentro** de `main`, queda inerte junto con el fondo.
- **Las otras 23 plantillas** con ventana la ponen en el bloque `{% block ventanas %}` del marco, que está fuera de `main`
  (`core/templates/core/base_con_sesion.html`).
- **Las dos que fallan:**
  1. `comercial/templates/comercial/contratos/cancelar.html`, línea 18: el contenedor `<div id="ventana-confirmar"></div>`, donde HTMX
     inserta la ventana del resumen, está en el bloque `contenido`.
  2. `inventario/templates/inventario/variedades/resumen.html`, línea 43: la ventana «Revise antes de guardar»
     (`<div class="ov" data-ventana>`) está dentro del bloque `contenido` y, además, **dentro del `<form>`**, porque sus botones envían
     ese formulario.

Lo encontró el rediseño UX (bitácora del 16/12/2026, «Defecto encontrado»). Va primero en la ronda porque UI-15 y UI-17 van a pasar unas
55 confirmaciones a ventana (D-01-ui, punto 7), y sin un control el mismo defecto puede repetirse en cualquiera de ellas.

## Casos de uso incluidos

No cambia ningún caso de uso: arregla dos pantallas que ya existen.

| Código | Caso de uso | Extracto | Pantalla |
|---|---|---|---|
| COM-CNL-CVT | Cancelar Compra-Venta | docs/casos_de_uso/comercial/compra_venta.md | `comercial/contratos/cancelar.html` |
| PROD-MOD-VAR | Modificar Variedad (regla 5: el aviso de incompatibilidades) | docs/casos_de_uso/inventario/variedades.md | `inventario/variedades/resumen.html` (la arma `inventario/views_variedades.py`, `_pagina_de_resumen`) |

## Leer

- Decisiones: D-01-ui (puntos 7 y 10), D-109 (puntos 2 y 3), D-29 (envíos en curso), D-96.
- Reglas: `.claude/rules/interfaz.md` («Pantallas: el patrón de cada tipo», párrafo «Ventanas»), `.claude/rules/pruebas.md`.
- Código a leer:
  - `core/static/core/js/infoponia.js`, líneas 170 a 250 (`abrirVentana`, la ventana en la página y la que inserta HTMX);
  - `core/templates/core/base_con_sesion.html` (dónde está `{% block ventanas %}`);
  - `comercial/templates/comercial/contratos/cancelar.html` y la vista `views_contratos.compra_venta_cancelar` y `_revisar` (qué
    plantilla devuelve con HTMX y cuál sin JavaScript);
  - `inventario/templates/inventario/variedades/resumen.html` y `inventario/views_variedades.py` (`_pagina_de_resumen` y quien la llama);
  - una plantilla que ya lo hace bien, como modelo: busca con Grep `{% block ventanas %}` y `hx-target="#ventana-confirmar"`;
  - `demo/tests/test_red_de_pantallas.py` (el lector `_LectorDeAccesibilidad` y el escaneo de fuentes del final).

## Límites

- Crea modelos: ninguno. Migraciones: ninguna.
- Permitido fuera de `core`: las dos plantillas de arriba; sus pruebas, si alguna afirma la estructura que cambia (se actualizan, nunca se
  borran); `demo/tests/test_red_de_pantallas.py`.
- No se cambian `infoponia.js` (salvo la excepción de abajo), ningún texto visible, ningún estilo, ningún `name`, `value`, `id`, `data-*` ni `hx-*`, salvo mover el
  contenedor y la ventana de bloque.
- **Excepción permitida por el estudiante el 21/12/2026, ya con la tarea hecha:** `infoponia.js` busca los botones de envío con `form.elements` y no con `form.querySelectorAll`, para que los botones de una ventana que envían el formulario con `form=` también se deshabiliten durante el envío (D-29, «Envíos en curso»). Nada más de `infoponia.js` cambia.
- Dependencias nuevas: ninguna.
- Fuera de alcance: el aspecto de las ventanas (UI-12 y UI-15) y pasar otras confirmaciones a ventana (UI-17).

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Cancelar compra-venta.** El contenedor `#ventana-confirmar` pasa del bloque `contenido` a `{% block ventanas %}`, como en las demás
   plantillas. El `hx-target` del botón no cambia, porque apunta al `id`. Sin JavaScript, la página del resumen sigue funcionando igual.
   - Prueba (`comercial/tests/test_ui11_ventanas.py`, `CancelarCompraVentaVentanaTests`): la página de cancelar, como Vendedor y con una
     venta cancelable, tiene `#ventana-confirmar` **fuera** de `<main>`. El pedido `revisar/` con `HX-Request` devuelve la ventana
     (`data-ventana`) y el formulario de confirmación con el mismo `action` de hoy.
   - Corré todas las pruebas de COM-CNL-CVT (las de COM-05b).
2. **Revise antes de guardar** (variedades). La ventana sale del `<form>` y del bloque `contenido` y pasa a `{% block ventanas %}`. Sus
   botones de envío llevan `form="<id del formulario>"`; si el formulario no tiene `id`, se le pone uno nuevo, que no choque con ningún
   otro. Los `name` y `value` de los botones, y el campo oculto que confirma la advertencia si existe, quedan iguales. Si un campo oculto
   vivía dentro de la ventana, se queda en el formulario o lleva también `form=`.
   - Prueba (`inventario/tests/test_ui11_ventanas.py`): con incompatibilidades, la respuesta tiene la ventana fuera de `<main>` y fuera
     del `<form>`, y cada botón de la ventana lleva el `form` del formulario.
   - Enviar con el botón de la ventana guarda igual que hoy: se usa el mismo POST que hoy arma el botón, con su `name` y su `value`.
   - Corré todas las pruebas de variedades (INV-03).
3. **Control en la red de pantallas.** Se suma a `_LectorDeAccesibilidad` (o a un lector hermano, en el mismo archivo) un quinto control:
   - **qué marca:** ningún elemento con `data-ventana`, ni con `id` que empiece con `ventana-`, puede estar dentro de `<main>`;
   - **mensaje:** el control falla nombrando la pantalla y el elemento;
   - **comentario:** se documenta en la cabecera del archivo, como los otros cuatro.
4. **Control en las fuentes.** El escaneo de fuentes del final del archivo suma un control para las plantillas de pantalla, las que tienen
   `{% block contenido %}`. Cubre lo que la red no ve con GET, como la ventana de variedades, que aparece después de un POST:
   - **qué marca:** dentro del bloque `contenido` no puede haber `data-ventana`, `id="ventana-…"` ni un `{% include %}` de una plantilla
     cuyo nombre empiece con `_ventana`;
   - **cómo se lee el bloque:** con el analizador de plantillas de Django (los `BlockNode` y sus nodos), no con expresiones regulares
     sobre el texto, porque hay bloques anidados;
   - **qué no mira:** las plantillas parciales que devuelve HTMX (las que no tienen bloque `contenido`). Esas se insertan en un contenedor
     que el mismo control ya obliga a estar fuera.
   - **Si otra plantilla falla**, además de las dos de esta tarea, se arregla igual en esta tarea y se lista en el «Cierre». Si el arreglo
     necesita algo más que mover la ventana, frená (L7).
5. **Recorrido** (`comercial/tests/test_recorrido_ui11_ventanas.py`, D-96):
   - el Vendedor abre una compra-venta cancelable, «Cancelar», completa el motivo, pide el resumen con `HX-Request`, confirma con el POST
     del formulario de la ventana y la venta queda cancelada;
   - lo mismo sin `HX-Request` (la página del resumen);
   - el Agrónomo modifica una variedad con rangos incompatibles, ve la advertencia y guarda desde el botón de la ventana (el POST que arma
     `form=`).
6. Red de pantallas entera, comando de pruebas y M1 a M4.

Si el tiempo apremia, lo último que se recorta es: el paso 4 (se anota como disparador: «antes de UI-15»).

## Hecho cuando

- En las dos pantallas, la ventana está fuera de `<main>` (y, en variedades, fuera del `<form>`). Sus botones hacen lo mismo que hoy, con
  JavaScript y sin él.
- La red de pantallas falla si una pantalla tiene una ventana dentro de `<main>`, y el escaneo de fuentes falla si una plantilla la tiene
  dentro del bloque `contenido`. Cada control tiene una prueba que lo hace fallar con una plantilla de ejemplo mal armada.
- Ningún texto ni estilo cambió. La línea de base de la red no cambia.
- Pruebas: `comercial/tests/test_ui11_ventanas.py`, `inventario/tests/test_ui11_ventanas.py`, `comercial/tests/test_recorrido_ui11_ventanas.py`
  y los dos controles nuevos de `demo/tests/test_red_de_pantallas.py`.
- Comando de pruebas: `python manage.py test core.tests comercial.tests inventario.tests demo.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`

## Verificación a mano

**Informe de verificación** (D-96):

- **Verifiqué (con el cliente de Django):**
  - el recorrido `comercial/tests/test_recorrido_ui11_ventanas.py` (4 pruebas): el Vendedor cancela una compra-venta con `HX-Request` (ventana) y sin él (página del resumen, con «Volver» y «Confirmar cancelación»); el Agrónomo modifica una variedad con rangos incompatibles, ve «Revise antes de guardar», sale por «Volver a revisar» (no guarda) y por «Guardar igual» (guarda), con el POST que arma un botón con `form=`;
  - la suite completa de la tarea: 5537 pruebas, OK (comando de «Hecho cuando», con la red de pantallas entera);
  - sin migración: no hay `sqlmigrate`.
- **Lo cubre una prueba:**
  - la ventana de cancelar fuera de `<main>`, el `hx-target` intacto y el `action` del formulario de la ventana: `comercial/tests/test_ui11_ventanas.py`;
  - la ventana de variedades fuera de `<main>` y del `<form>`, los botones con `form=` y el POST de «Guardar igual» y de «Volver a revisar»: `inventario/tests/test_ui11_ventanas.py`;
  - cualquier ventana dentro de `<main>` en las pantallas de las diez cuentas: `test_ui11_ninguna_ventana_esta_dentro_de_main` (red de pantallas); y en las fuentes: `test_ui11_ninguna_plantilla_tiene_una_ventana_en_el_bloque_contenido`. Cada control tiene su prueba con plantillas de ejemplo mal armadas (`ControlDeVentanasTests`).
- **No pude verificar (hace falta un navegador real, D-96):** que `abrirVentana` ahora deje la ventana tocable, el foco, Tab, Esc, el mouse y el aspecto. Tampoco que, con `form=`, el botón tocado muestre «Guardando…»/«Volviendo…» y el otro se vea deshabilitado (el paso 15 lo mira; solo está probado que el código esté).

**Antes de empezar.** Base `infoponia_demo` con los datos de la demo cargados, `python manage.py runserver` y `http://localhost:8000/`. Las cuentas son las de la demo (la contraseña la sabés vos): Sofía Acosta (Vendedora) para cancelar y Martín Sosa (Agrónomo de Norte) para la variedad. Usá Chrome o Edge. No hay compra-ventas cargadas en la demo: creás dos a mano (paso 0).

**Navegador real.** Los pasos de abajo se hacen con el mouse y con el teclado en una ventana normal. El cliente de Django no ve el `inert`, el foco, Esc ni el JavaScript: son justo lo que cambió.

### A. Cancelar compra-venta (Sofía Acosta, Vendedora)

0. **Crear dos compra-ventas** (una para el camino con JavaScript y otra para el de sin JavaScript): «Comercial» → «Contratos» → «Nueva compra-venta». Cliente: cualquiera de la demo. Modalidad: retiro, con fecha pactada dentro de 7 días. Un detalle: Lechuga Criolla, 20 plantas, de Norte. «Revisar y registrar» → «Confirmar». Anotá los dos códigos (CV-…). *Lo que no cubre una prueba: es solo preparación.*
1. Abrí la ficha de la primera → «Cancelar compra-venta». **Tiene que verse** la pantalla «Cancelar CV-…» con «1 · Qué se cancela», «2 · Qué pasa con el producto» y «3 · Motivo», y el resumen a la derecha.
2. **Sin motivo:** tocá «Revisar y cancelar» sin elegir nada. **Tiene que verse** «Elegí el motivo de la cancelación.» junto a los botones de opción, y ninguna ventana. *(Lo cubre el recorrido de COM-05b.)*
3. Elegí «El cliente desistió», en «Descripción» escribí «Ya no lo necesita» y tocá «Revisar y cancelar». **Tiene que abrirse** la ventana «Resumen de la cancelación» sobre la pantalla, con el fondo apagado, y el foco ya está en «Confirmar cancelación» (anillo de foco visible).
4. **El fondo no responde (mouse):** con la ventana abierta, hacé clic en el menú lateral, en el nombre de tu cuenta y en «Volver a la compra-venta» de la pantalla de atrás. No tiene que pasar nada.
5. **El foco queda adentro (teclado):** con Tab recorré la ventana: «Volver» → «Confirmar cancelación» → vuelve a «Volver». Con Shift+Tab, al revés. El foco no sale a la pantalla de atrás.
6. **Esc:** tocá Esc. **Tiene que cerrarse** la ventana y el foco volver al botón «Revisar y cancelar». Volvé a abrirla y cerrala con «Volver»: igual.
7. **El defecto de antes:** abrila otra vez y tocá «Confirmar cancelación» **con el mouse**. **Tiene que** cancelarse: aviso «CV-… cancelada.…» y la ficha con «Cancelada el dd/mm/aaaa. Motivo: el cliente desistió.». *(Antes de la tarea, el botón no hacía nada.)*
8. **Con el teclado:** con la segunda compra-venta, repetí 1 a 3 y confirmá con Enter sobre «Confirmar cancelación». Tiene que cancelarse igual.
9. **Sin JavaScript:** con la tercera pantalla abierta, F12 → Ctrl+Shift+P → «Disable JavaScript» (o `chrome://settings/content/javascript`). Creá una tercera compra-venta como en el paso 0, andá a «Cancelar compra-venta», elegí un motivo y tocá «Revisar y cancelar». **Tiene que verse** la página «Resumen de la cancelación» (no una ventana). «Volver» deja la pantalla de cancelar con el motivo marcado. «Confirmar cancelación» cancela. *(Lo cubre el recorrido, sin `HX-Request`.)*
10. **Rol sin permiso** *(lo cubre `test_autorizacion_general`)*: entrar como Agrónomo por la dirección escrita a mano `/comercial/contratos/<id>/cancelar/` tiene que dar «No tenés acceso».

### B. Modificar variedad: «Revise antes de guardar» (Martín Sosa, Agrónomo de Norte)

Norte tiene dos lotes activos: LN-1 de Lechuga Criolla (temperatura 16 a 27 °C) y LN-2 de Lechuga Morada (15 a 28 °C). Cambiando la temperatura de la Criolla a un rango que no se cruza con el de la Morada aparece la advertencia.

11. «Cultivos» (en Maestros) → Lechuga → variedad **Criolla** → «Modificar variedad». En «Temperatura ambiente» poné mínimo **29** y máximo **30**; no toques nada más. «Revisar resumen». **Tiene que verse** el resumen con «antes 16» y «antes 27» y, **sin** ventana todavía.
12. Tocá «Guardar cambios». **Tiene que abrirse** la ventana «Revise antes de guardar» con el aviso ámbar: «Con estos rangos, Lechuga Criolla deja de ser compatible con otras variedades…» y la línea «Norte: temperatura ambiente, con Lechuga Morada». El foco está en «Volver a revisar». *(La aparición la cubre `test_regla_5_la_advertencia_de_rangos_ofrece_volver_o_guardar_igual`.)*
13. **El fondo no responde:** clic en el menú lateral y en «Cancelar» del resumen: no pasa nada. Tab y Shift+Tab giran solo entre «Volver a revisar» y «Guardar igual».
14. **«Volver a revisar»:** tocalo (mouse). **Tiene que volver** al formulario «Modificar variedad» con 29 y 30 escritos, y **nada guardado**: abrí «Cultivos» en otra pestaña y la Criolla sigue en 16 a 27 °C. *(Lo cubre el recorrido; lo que cambia con el mouse es que el botón se pueda tocar.)*
15. **«Guardar igual»:** «Revisar resumen» → «Guardar cambios» → «Guardar igual» (mouse). **Tiene que** volver a «Cultivos» con el aviso «Se guardaron los cambios de Lechuga Criolla.» y la Criolla con 29 a 30 °C. Repetí con el teclado (Tab hasta «Guardar igual» y Enter) cambiando el rango a 31 y 32, para ver que también guarda. **Los dos botones durante el envío:** el envío es tan rápido que no se ve; para verlo, F12 → «Network» → velocidad «Slow 3G», abrí la ventana de nuevo y tocá «Guardar igual»: ese botón tiene que mostrar el indicador y «Guardando…», y «Volver a revisar» tiene que verse deshabilitado (apagado, sin responder al mouse) hasta que llegue la respuesta.
16. **Esc:** abrí la ventana otra vez y tocá Esc. Se cierra y el foco vuelve a «Guardar cambios». El resumen sigue ahí (nada se guardó).
17. **Sin JavaScript:** con JavaScript desactivado, repetí 11 y 12. Sin JavaScript no hay `abrirVentana`, así que la ventana aparece abierta sobre el resumen; sus dos botones tienen que funcionar igual que en 14 y 15.
18. **Dejá la demo como estaba:** volvé la temperatura de la Criolla a 16 y 27. Ese rango se cruza con el de la Morada (15 a 28), así que ya no aparece la ventana y se guarda con «Guardar cambios».

### C. Mi perfil: editor de foto (cualquier cuenta)

La ventana del editor de foto estaba dentro de `<main>` y se movió al bloque de ventanas; no cambia nada visible.

19. «Mi perfil» → «Elegir foto» → una imagen JPG de más de 64 px. **Tiene que abrirse** la ventana «Encuadrá tu foto» y el foco está en el recuadro. Mové la foto con las flechas, probá «+» y «−», y tocá «Guardar foto» con el mouse: la foto queda cambiada. Repetí y cerrala con «Cancelar» y con Esc.
20. **A 360 px:** en el modo celular de las herramientas de desarrollo (F12), repetí 11, 12 y 19: las ventanas se ven completas y se pueden tocar. *(Opcional.)*

## Cierre

**Qué se hizo.**

- `comercial/templates/comercial/contratos/cancelar.html`: `#ventana-confirmar` pasó del bloque `contenido` a `{% block ventanas %}`, con la misma condición de antes (sin ella cuando la venta no se puede cancelar). El `hx-target` no cambia.
- `inventario/templates/inventario/variedades/resumen.html`: la ventana «Revise antes de guardar» salió del `<form>` y del bloque `contenido` y pasó a `{% block ventanas %}`. El formulario lleva el `id` nuevo `form-resumen-variedad` y los dos botones de la ventana, `form="form-resumen-variedad"`. No cambió ningún `name`, `value` ni `data-*`; los campos ocultos siguen en el formulario.
- **Otra plantilla que encontró el control: `core/templates/core/mi_perfil.html`.** El `<template data-encuadre>` del editor de foto (USR-07) estaba en `contenido`. Se movió, sin tocar su contenido, al bloque `ventanas`. `encuadre_foto.js` lo busca en todo el documento (`document.querySelector("template[data-encuadre]")`), así que no se tocó. La prueba que lo nombra (`core/tests/test_usr_gst_prf.py`, línea 639) solo afirma que existe, no dónde está.
- `demo/tests/test_red_de_pantallas.py`: el control de la red (`VENTANA_EN_MAIN`, en `_LectorDeAccesibilidad`) y el de las fuentes (`ventanas_en_el_bloque_contenido`, con el analizador de plantillas de Django), documentados en la cabecera. Con la clase `ControlDeVentanasTests` (plantillas y HTML de ejemplo mal armados que los hacen fallar). Comprobé además que el control de fuentes habría marcado las tres plantillas originales (la de `HEAD`).
- Pruebas nuevas: `comercial/tests/test_ui11_ventanas.py`, `inventario/tests/test_ui11_ventanas.py`, `comercial/tests/test_recorrido_ui11_ventanas.py`.
- `core/static/core/js/infoponia.js` (con permiso del estudiante, 21/12/2026): la función nueva `botonesDeEnvio(form)` busca los botones de envío con `form.elements` y la usan `empezar` y `deshabilitar`. Antes usaban `form.querySelector(All)`, que no ve los botones que están fuera del `<form>` y lo apuntan con `form=`: el otro botón de la ventana de variedades no se deshabilitaba durante el envío. Prueba: `test_ui11_infoponia_js_deshabilita_tambien_los_botones_que_apuntan_al_formulario_con_form` en `core/tests/test_interfaz.py` (que el código esté; el comportamiento se mira en el paso 15).
- No se tocó ningún texto visible ni estilo, ningún modelo, servicio, vista ni migración, y no hay dependencias nuevas.

**Pruebas.** Comando de «Hecho cuando»: `core.tests comercial.tests inventario.tests demo.tests` con `--parallel --noinput --exclude-tag concurrencia --exclude-tag migracion` (bases de prueba recreadas): 5537 pruebas, OK. Una segunda corrida seguida con `--keepdb` falló en 5 clases de `demo.tests` por `KeyError: 'Ventilador'` (los datos de migración quedaron vaciados en los clones por la corrida anterior, `docs/patrones/datos_de_migracion.md`); con las bases recreadas pasó. La línea de base de la red (`pantallas_esperadas.json`) no cambió.

**Pruebas que se actualizaron:** ninguna. Ninguna afirmaba la estructura que se movió.

**Decisiones:** ninguna nueva.

**Pantallas: lo que se corrigió del prototipo (D-61):** nada; la tarea no cambia pantallas, solo dónde viven las ventanas.

**Lo que difiere de lo escrito en la tarea o la deja corta:**

- Eran **tres** plantillas, no dos (`mi_perfil.html`); el paso 4 manda arreglarla igual en esta tarea.
- El control de la red es el **sexto** de `CONTROLES_DE_ACCESIBILIDAD` (la tarea decía «quinto»: UI-05 ya había sumado el de `data-rotulo`). Lo recorre también `test_recorrido_accesibilidad.py`, que recorre toda la tupla.
- `infoponia.js` quedó dentro de la tarea, por permiso del estudiante, para que el otro botón de la ventana de variedades se deshabilite durante el envío (ver «Qué se hizo»).
- El control de fuentes no puede leer un `{% include %}` con nombre variable (`plantilla_de_ventana` en el Monitoreo de IoT): lo cubre la red.
