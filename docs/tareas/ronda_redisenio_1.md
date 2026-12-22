# Ronda «Rediseño 1» — plan completo

Plan aprobado por el estudiante el 17/12/2026. Implementa el rediseño UX/UI que sale con la versión **0.5.0**. Reemplaza a UI-08, que estaba congelada desde el 10/12/2026: su trabajo, sacar los estilos sueltos y pasar a variables, se reparte en UI-12 y en las tareas por app (UI-17a a UI-17h). Decisión: **D-01-ui** (rediseño de la interfaz; `docs/decisiones/D-01-ui.md`, con el mismo formato de nombre que D-01-qa y D-01-demo). Criterio de documentación y tamaño de las tareas: **D-44**. Este archivo lo lee la persona que planifica; Claude Code lo abre solo para completar la fila de su tarea al cerrar (M3).

Los documentos del rediseño que se citan acá (`ux_*.md`, la bitácora, el lienzo) están fuera del repo, en el proyecto de claude.ai; cada
archivo de tarea copia lo que necesita de ellos (D-44). El semáforo es el de la bitácora del rediseño (10/12/2026):
- **verde:** plantillas, CSS, JS de interfaz y textos;
- **amarillo:** cambios chicos en vistas, template tags, settings y context processors;
- **rojo:** modelos, servicios, reglas, URL y dependencias. Lo rojo de esta ronda ya está aprobado por el representante y queda escrito en D-01-ui.

## 0. Antes de programar: lote 0 de documentación (lo escribe Claude en claude.ai; lo aprueba el estudiante, M6)

Claude Code no lee Drive ni claude.ai, y tampoco abre navegadores ni mira capturas (D-96). Por eso todo lo del rediseño tiene que estar escrito en el repo antes de la primera tarea (D-44).

| Pieza | Dónde va | Qué lleva |
|---|---|---|
| Decisión del rediseño | `docs/decisiones/D-01-ui.md` | Qué decisiones enmienda: D-24 (Inter pasa a Atkinson Hyperlegible Next y, para cifras e identificadores, IBM Plex Mono), D-29 (el aviso breve de error queda hasta que se cierra), D-47 (el estilo «Diseño v2» pasa al sistema «InfoPonia»), D-110 (el color 2 pinta el menú, el color 3 el bloque del título, y el contraste se mide contra los fondos nuevos) y las partes de D-109 que se reabren. Qué permite: la dependencia `xhtml2pdf`, las dos fuentes con licencia OFL y el logo. Versionado semántico: 0.1.0 a 0.5.0. |
| Reglas de interfaz | `.claude/rules/interfaz.md` (se reescribe) | Las reglas del sistema de diseño y la guía de redacción (trato, verbos, títulos, «Órdenes» nunca sola), más la lista de control antes de entregar una pantalla (`ux_principios_visuales.md`, sección 12) |
| Sistema de diseño | `docs/diseno/` (carpeta nueva) | `tokens.css`, `bundle.css`, el README de reglas y el de cada uno de los 30 componentes (copia del artefacto «InfoPonia»), los criterios de `ux_patrones_pantalla.md` (3.1 a 3.6) y el logo (`08_logo/` del paquete) |
| Casos de uso | `docs/casos_de_uso/` | Lo que ya está en `pendientes_CU` de Drive: «Menú y navegación del rediseño UX»; CMP-REG-RCP (proponer lo que falta recibir); CON-CRR-EJE (el resumen dice cuándo se cierra solo); PROD-REG-MRM (las alertas de merma se resuelven solas). Y del modelo: MD-114 (`pendientes_MD`) |
| Cita equivocada | `docs/casos_de_uso/produccion/cancelar_orden.md`, línea 534, y `docs/api/produccion.md`, línea 28 | PROD-PNF-FDS pasa a PROD-PNR-FDS. La bitácora del 12/12 nombraba solo la primera; en el repo hay dos |
| Índice | `docs/tareas/README.md` | La ronda nueva, y UI-08 marcada como reemplazada |

**Estado:** los lotes 0, 1 (UI-11 a UI-14) 2 (UI-15, UI-16 y UI-17) y 3 (UI-18 a UI-22, CMP-08 y PRD-06) están escritos desde el 17/12/2026 y se aprueban juntos (M6). UI-22 queda bloqueada hasta que el equipo escriba el contenido. Los archivos de tarea se escriben por lotes, como en las otras rondas: el lote 1 trae
UI-11 a UI-14; el lote 2, UI-15 a UI-17; el lote 3, el resto. PRD-06 suma a su lote la reevaluación de la alerta en los casos de uso
de cosecha, faltante, transición y cancelación de orden.

## 1. Tareas

| ID | Tarea | Semáforo | Depende de | Tamaño |
|---|---|---|---|---|
| UI-11 | Ventanas que no se pueden tocar, y un control que las encuentre en todas las pantallas — **hecha el 21/12/2026** (a la espera de la revisión a mano) | verde | — | chica |
| UI-12 | Valores base, letras, logo y hoja de estilos nueva — **hecha el 21/12/2026** (a la espera de la revisión a mano) | verde | UI-11, lote 0 | mediana |
| UI-13 | Marco de oficina: menú, barra superior, bloque del título, pie y colores de la organización — **hecha el 21/12/2026** (a la espera de la revisión a mano) | verde, amarillo y rojo (validación de colores) | UI-12 | grande |
| UI-14 | Marco de campo, pantallas sin sesión y portales — **hecha el 21/12/2026** (a la espera de la revisión a mano) | verde y amarillo (punto de extensión del invernadero de la cuenta) | UI-13 | mediana |
| UI-15 | Componentes comunes (parciales y JS) — **hecha el 22/12/2026** (a la espera de la revisión a mano) | verde | UI-12 | mediana |
| UI-16 | Inicio de cada rol | verde, amarillo y rojo (producción del Gerente) | UI-13, UI-14, UI-15 | mediana |
| UI-17a a UI-17h | Pantallas de cada app según los patrones: una subtarea y un PR por app | verde y amarillo | UI-15 (y UI-16 para `core`) | 8 × mediana |
| UI-18 | Monitoreo IoT | verde y amarillo | UI-17h | mediana |
| UI-19 | Línea de tiempo de lotes en Órdenes de trabajo | rojo (vista nueva) | UI-17d | mediana |
| CMP-08 | Cantidades legibles en correos, mensajes y auditoría (hallazgo 13) | rojo (servicios) | — (mejor antes de UI-20) | chica |
| UI-20 | Correos en HTML, con versión de texto | amarillo | UI-12, CMP-08 | grande |
| UI-21 | Comprobantes en PDF adjuntos al correo | rojo (dependencia nueva; el PDF es un formato de las rutas que ya existen) | UI-20 | mediana |
| PRD-06 | Alertas de merma que se resuelven solas (hallazgo 17) | rojo (servicios) | lote 0 (PROD-REG-MRM y MD-114) | mediana |
| UI-22 | Ayuda y Política de privacidad | rojo (URL nuevas) | UI-13. **Bloqueada:** falta escribir el contenido | chica |

Las subtareas de UI-17, en este orden (el mismo de la UI-08 que reemplazan):

| Subtarea | App |
|---|---|
| UI-17a | `core` (usuarios, perfil, auditoría) |
| UI-17b | `maestros` |
| UI-17c | `inventario` |
| UI-17d | `produccion` |
| UI-17e | `compras` |
| UI-17f | `comercial` |
| UI-17g | `contabilidad` y `estadisticas` |
| UI-17h | `iot` (sin el Monitoreo) |

## 2. Por qué este orden

1. **UI-11 va primera y sola.** Es un defecto que existe hoy: «Confirmar cancelación» de COM-CNL-CVT no hace nada (bitácora del rediseño, 16/12). Además, UI-15 y UI-17 pasan a ventana unos 55 flujos de confirmación (`ux_patrones_pantalla.md`, 3.1 y 3.2). Si la prueba de ventanas no existe antes, el mismo defecto se puede repetir en cualquiera de esas pantallas.
2. **UI-12 a UI-15 son la base.** Después de UI-12, todo el sistema se ve con los valores nuevos, aunque cada pantalla conserve su estructura vieja. Como `bundle.css` usa los nombres de clase que ya tiene `infoponia.css`, ese cambio es casi todo de la hoja de estilos (bitácora, 17/12, sistema de diseño).
3. **Las subtareas de UI-17 van de a una:** todas tocan reglas comunes y pruebas que buscan textos. Es la regla de UI-08; para trabajar de a dos, ver `docs/patrones/trabajo_en_paralelo.md`.
4. **CMP-08 y PRD-06 no dependen de la interfaz.** Cualquiera de los dos puede hacerlas en paralelo, siempre que no toque la misma app al mismo tiempo que una subtarea de UI-17.
5. **UI-22 espera el contenido.** La pantalla es chica; lo que falta es el texto de Ayuda y de la Política de privacidad, que tienen que escribir ustedes. Hasta que exista, el pie no muestra esos enlaces.

## 3. Qué lleva cada tarea

- **UI-11:**
  - en `comercial/contratos/cancelar.html` (línea 18), `#ventana-confirmar` pasa al bloque `ventanas`;
  - en `inventario/variedades/resumen.html` (línea 43), la ventana sale del formulario y el botón usa el atributo `form`;
  - una prueba que recorra las plantillas y falle si una ventana queda dentro de `main`.

  Fuente: bitácora del rediseño, 16/12, «Defecto encontrado».
- **UI-12:**
  - tokens en `:root`;
  - `infoponia.css` reescrita desde `bundle.css`;
  - las fuentes en `core/static/core/fuentes/`, con su licencia. Se sacan las de Inter y se sirve solo el subconjunto latino, para bajar el peso de la primera visita a los portales (hallazgo 15);
  - el logo y el favicon;
  - azul pizarra `#3B5B7A` como color principal por defecto;
  - botones de 48 px, 44 como mínimo de toque y 56 en el campo;
  - los estilos sueltos de `core`.

  Fuentes: `docs/diseno/` y `ux_principios_visuales.md`, secciones 4 a 6.
- **UI-13:**
  - **Menú:** el de cada rol, según `ux_menu_navegacion.md` (secciones 3, 4 y 7), con los grupos «Operación», «Análisis» y «Administración». La entrada activa se marca por módulo (amarillo). «Panel de control» pasa a «Inicio»; ojo con `despues_de="Panel de control"` en `maestros/apps.py` y `contabilidad/apps.py`. «Usuarios y seguridad» pasa a «Usuarios». Bitácora pasa a pestaña de Producción, Pagos a pestaña de Compras y Alertas sale del menú. El Vendedor suma «Estadísticas».
  - **Barra superior y título:** fecha, saludo solo en el Inicio, campana y cuenta. El bloque del título va en el color 3.
  - **Fijos:** el menú y la barra superior no se desplazan.
  - **Pie:** a todo el ancho, con el isotipo y la versión (`INFOPONIA_VERSION` en settings, pasada por un context processor: amarillo).
  - **Colores de la organización (rojo):** papeles nuevos y validación del contraste en `core/colores.py` contra los fondos nuevos, con texto blanco sobre los colores 2 y 3. Cambia la regla 5 bis de ADM-MOD-ORG.
- **UI-14:**
  - cabecera y tarjetas del celular de campo (componentes CabeceraCampo y TareaCampo) para Capataz, Técnico y Transportista;
  - pantallas de acceso con el color 4 y el logo;
  - marco de los portales, con una sola acción principal y la explicación de qué pasa después (`ux_patrones_pantalla.md`, 3.6).
- **UI-15:** parciales comunes de los componentes:
  - ventana de confirmación (simple y de anulación), «Qué va a pasar» y aviso de atención;
  - aviso breve (cambia D-29) y estado vacío;
  - barra de filtros con «Más filtros», paginación (reemplaza a `_paginacion.html`) y pestañas;
  - selector propio de dos renglones (`desplegable.js`) y resumen lateral;
  - datos de ficha y etiqueta de estado.

  Se prueban solos y se aplican de una vez solo donde ya son comunes: la paginación (12 listas) y el aviso breve. Cada pantalla los toma
  en su subtarea de UI-17, y el Inicio en UI-16. Corrige también el recuadro de foco de lo que se lleva a la vista.
- **UI-16:**
  - las tres zonas de los roles de oficina y la lista «Hoy» de los de campo (`ux_inicio_por_rol.md`, sección 3);
  - hallazgos 1, 2 y 3 de `ux_linea_base_recorridos.md` (sección 4);
  - **rojo:** el Inicio del Gerente muestra la producción de todos los invernaderos. Hay que ampliar `indicadores_del_agronomo` (`produccion/servicios/inicio.py`, línea 26) o sumarle una función hermana (bitácora, 12/12).
- **UI-17a a UI-17h:** cada pantalla de la app pasa a su tipo (`ux_patrones_pantalla.md`, sección 2):
  - **Formularios:** se elige entre resumen lateral, «Qué va a pasar» o ventana con el criterio de 3.1. Las vistas tienen que responder con la parte que pide HTMX (amarillo), y la página completa queda como respaldo sin JavaScript.
  - **Listas:** filtros en lugar de pestañas, y tarjetas en el celular.
  - **Fichas:** el estado va arriba de los datos y las acciones irreversibles van en «Más acciones».
  - **Textos:** los de la guía de redacción; los «Nuevo X» pasan a verbo.
  - **Estilos sueltos:** se sacan los `style="…"` de la app.
  - **Hallazgos de la línea de base:** el 4 (ficha de la alerta), el 7, el 8, el 10, el 11 y el 12, cada uno en su app; el 5 en `comercial` y el 6 en `contabilidad`.
  - **UI-17e** suma el hallazgo 9: la recepción propone lo que falta recibir (CMP-REG-RCP).
  - **UI-17g** suma Cerrar ejercicio en ventana, con «Si no lo cerrás, se cierra solo el …» (CON-CRR-EJE, regla 4).
- **UI-18:**
  - tarjetas de sensor agrupadas por variable, con grupos plegables que se recuerdan mientras dura la sesión;
  - el identificador del equipo solo si hay dos sensores iguales en el mismo lugar (opción A, amarillo);
  - «Configuración» como una pestaña más.

  Fuente: `ux_direcciones_visuales.md`, 9.1.
- **UI-19:** una vista nueva de Órdenes de trabajo, con las etapas en colores y las órdenes vencidas en rojo. Los colores de las cinco etapas (`TipoEtapa`) se validaron el 17/12/2026, con un tono distinto para cada una; reemplazan a los de D-47. No tiene caso de uso propio (la lista de órdenes tampoco lo tiene). Fuentes: componente LineaTiempo y bitácora, 13/12.
- **CMP-08:** una función nueva, `cantidad_legible` (y `cantidad_con_unidad`), con el formato del filtro `num`, reemplaza a `texto_cantidad` en la lista exacta de archivos y líneas de la bitácora (17/12, repaso, punto 4), y se actualizan las pruebas que esperan «12.500». Los registros de auditoría viejos no se tocan.
- **UI-20:**
  - **Formato:** los 31 correos pasan a `multipart/alternative`, con una versión HTML y la versión de texto que ya existe. Se sigue el componente Correo y la ronda 5 del lienzo.
  - **Remitente:** `reply_to` con la vendedora (amarillo, `core/correo.py`).
  - **Alerta interna:** suma el botón «Ver la alerta».
  - **Pruebas:** las que leen `mail.outbox` se actualizan.
- **UI-21:**
  - los cinco comprobantes (compra-venta, suministro, entrega, cobro y solicitud) se generan en PDF con `xhtml2pdf`, con el membrete del componente Documento, armados solo con tablas y bloques;
  - el PDF sale de las mismas rutas del comprobante con `?formato=pdf` (sin rutas nuevas);
  - el PDF se adjunta al correo.
- **PRD-06:**
  - **Plantas comprometidas:** pasa a ser una alerta de estado, con el lote como clave, que se reevalúa después de cada operación que cambia reservas o plantas.
  - **Umbral de merma:** se resuelve cuando el lote pasa a «finalizado».

  Fuentes: `pendientes_CU`, PROD-REG-MRM, y MD-114.

## 4. Cómo se verifica (D-96)

Claude Code verifica con pruebas y con la red de pantallas (`demo/tests/test_red_de_pantallas.py`), que tiene que pasar en cada PR. Lo que necesita mirar la pantalla se hace por fuera:

- **Después de cada PR:** Claude, en claude.ai, levanta la demo con los scripts del paquete de traspaso (`06_demo_y_scripts/`), captura las pantallas tocadas a 1366 y a 360 px y las compara con el sistema de diseño y con la lista de control. Ustedes hacen la «Verificación a mano».
- **Al cerrar la ronda:**
  - se repite la medición de la línea de base (`ux_linea_base_recorridos.md`, sección 6; objetivo 5);
  - revisión automática de accesibilidad (objetivo 4) y comprobación a 360 px (objetivo 3);
  - evaluación heurística y SUS con 5 personas (objetivo 6);
  - ustedes crean las etiquetas `v0.1.0` a `v0.4.0` sobre los commits de la bitácora (16/12) y `v0.5.0` al mergear la última tarea. Claude Code no hace operaciones de Git.

Los scripts de captura usan Playwright fuera del repo, así que no chocan con D-96 ni con «sin dependencias nuevas».

## 5. Lo que queda fuera

| Qué | Dónde |
|---|---|
| Unificar 144 contra 146 casos de uso | Para más adelante (`ESTADO_Y_AGENDA.md`, sección 6) |
| Trabajo sin conexión (aplicación web progresiva) | Mejora futura (bitácora, 12/12); el rediseño solo tolera cortes |
| Período de carencia de los fitosanitarios | Mejora futura, de baja prioridad (bitácora, 12/12) |
| Caso de uso de «Consultar alertas» (XXX-CNS-ALR, por definir: `docs/casos_de_uso/maestros/alertas.md`, línea 21) | Su lista y su ficha se rediseñan igual en UI-17b, sin cambiar lo que hacen |
