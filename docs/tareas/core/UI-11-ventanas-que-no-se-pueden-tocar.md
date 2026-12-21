# UI-11 · Ventanas que no se pueden tocar, y un control que las encuentre en todas las pantallas

Estado: pendiente | App: core (y una plantilla de `comercial` y otra de `inventario`) | Rama: feature/ui-11-ventanas | Ronda: «Rediseño 1» (D-01-ui)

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
- No se cambian `infoponia.js`, ningún texto visible, ningún estilo, ningún `name`, `value`, `id`, `data-*` ni `hx-*`, salvo mover el
  contenedor y la ventana de bloque.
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

## Verificación a mano (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code escribe los pasos para el estudiante, con mucho detalle (`docs/patrones/verificacion_a_mano.md`, D-96). Tienen que
incluir, en un navegador real, con el mouse y con el teclado:
- Cancelar una compra-venta desde la demo (como Vendedora): «Revisar y cancelar» abre la ventana, el foco entra en ella, Tab no sale, «Confirmar
  cancelación» se puede tocar y la venta queda cancelada; Esc cierra la ventana y devuelve el foco.
- Modificar una variedad para que choque con otra que convive (valores concretos de la demo), ver «Revise antes de guardar» y guardar desde la
  ventana; repetir con «Volver a editar».
- Las dos, también sin JavaScript (F12 → desactivar JavaScript).
Antes de los pasos van las tres listas: Verifiqué, Lo cubre una prueba y No pude verificar. -->

## Cierre (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code suma qué otras plantillas encontraron los controles nuevos y cómo se arreglaron, y las pruebas que se actualizaron. -->
