---
paths:
  - "**/templates/**"
  - "**/static/**"
---

# Interfaz

Resumen de lo vigente de D-01-ui (rediseño, versión 0.5.0), D-25, D-29, D-30, D-61, D-109 y la regla de INV-02, más la guía de
redacción del rediseño. Se carga solo al abrir una plantilla o un estático; igual leelo antes de tocar plantillas o estilos (regla L3 de
`CLAUDE.md`). Si algo de acá contradice una decisión, manda la decisión: avisá.

## Base

- **Stack:** plantillas de Django con HTMX. HTMX y las fuentes están en el repo, en `core/static/core/`. No se agregan archivos de
  terceros sin permiso; las fuentes Atkinson Hyperlegible Next e IBM Plex Mono tienen el de D-01-ui (punto 2).
- **Estilo (D-01-ui): el sistema de diseño «InfoPonia», en `docs/diseno/`.** Reemplaza al «Diseño v2» de D-47.
  - Leé `docs/diseno/README.md` y solo las fichas de `docs/diseno/componentes/` que nombra la tarea.
  - Los valores salen de `docs/diseno/tokens.css`. Un color, un tamaño o un radio que no está en los tokens no se usa.
  - Ninguna pantalla define su propia paleta.
  - Las clases conservan los nombres de `infoponia.css` donde ya existen.
- **Sesión:** toda pantalla exige sesión (`LoginRequiredMiddleware`); la que no, se exime con `@login_not_required` (D-25).
- **Menú:** muestra solo lo que existe. Cada rol ve sus entradas y su orden, según `docs/diseno/README.md`, «Menú y navegación».
- **Roles de campo:** Capataz, Técnico y Transportista usan el marco angosto, sin menú lateral y con la cabecera de campo (D-25,
  D-01-ui).
- **Sin 403 a la vista:** ningún botón ni enlace lleva a un 403. Si la cuenta no puede hacer algo, la acción no se muestra (D-30).

## Pantallas: el patrón de cada tipo (D-01-ui, punto 7)

Cada pantalla es de un tipo: formulario de tarea, confirmación o anulación, lista, ficha, consulta o tablero, documento, portal o
acceso. Se arma con las piezas de su tipo (`docs/diseno/README.md`, «Patrones de pantalla»).

- **Confirmar:** un solo tipo de resumen por pantalla, y solo si hace falta.

  | Caso | Cómo se confirma |
  |---|---|
  | Formulario largo (líneas que se agregan o varias secciones) | `ResumenLateral` a la derecha, con la acción al pie. Sin paso «Ver resumen» |
  | Formulario corto | Sin resumen. `QueVaAPasar` antes del botón, con lo que el formulario no muestra |
  | Acción de pocos campos con consecuencias | `Ventana` con todo adentro (a pantalla entera en el celular, con los botones fijos abajo) |
  | Formulario corto sin consecuencias | Se guarda directo y se avisa con el `AvisoBreve` |

- **Respaldo sin JavaScript:** la página completa del resumen se conserva y lleva «Ver resumen». Con JavaScript, la vista responde
  con la parte que pide HTMX (`request.headers.get("HX-Request")`).
- **Ventanas:** van siempre en el bloque `{% block ventanas %}` del marco, nunca dentro de `main` ni dentro del `<form>`.
  `abrirVentana` vuelve inertes a `header`, `aside`, `main` y `footer`: una ventana adentro de ellos no se puede tocar. Si el botón de
  la ventana envía un formulario de la página, usa el atributo `form`.
- **Aviso de atención:** lo que no se puede deshacer o tiene un riesgo va siempre en el `Aviso` de atención (ámbar, ícono y la primera
  frase en negrita), nunca en letra chica gris. El rojo es para lo que está mal ahora y para el botón final de una acción
  destructiva.
- **Listas:**
  - `BarraFiltros` en una sola fila: búsqueda y hasta dos filtros a la vista, el resto en «Más filtros», con la cantidad aplicada.
    El estado es un filtro, no una pestaña.
  - Paginación visible.
  - El código es el único enlace a la ficha: sin columna de acciones ni botón «Ver» que lleve al mismo lugar.
  - En el celular, `ListaCelular`.
- **Fichas:**
  - **Bloque del título:** el nombre y las acciones. Lo que no se puede deshacer va dentro de «Más acciones».
  - **Estado:** va arriba de los datos (`DatosFicha`), con su color y una frase con lo que falta. Nunca en el bloque del título.
- **Tablas:**
  - **Alineación:** texto a la izquierda y números a la derecha, cada encabezado alineado con su columna. Nada centrado.
  - **Márgenes:** la primera y la última celda, a 24 px del borde; la última columna se ajusta a su contenido.
  - **Filas con campos:** los controles en la misma línea; las ayudas, debajo, sin correr el control.
- **Selectores:** propios y accesibles con teclado, nunca el `<select>` nativo (sin JavaScript queda el nativo como respaldo).
  - Muestran solo código y nombre («L-1 · Lechuga Criolla»); el resto va debajo como ayuda.
  - Un valor largo pasa a un segundo renglón y el control crece: nunca se corta.
- **Caso extremo:** se prueba con el largo máximo del modelo. Los nombres largos pasan de renglón; el «…» es solo una red de
  seguridad y nunca se come el dato.
- **Cifras:** toda cifra calculada dice de dónde sale.
- **Botones:** la acción principal, con relleno. «Cancelar» y «Volver», como botón secundario con borde, nunca con aspecto de enlace.
  Medidas: 48 px en formularios y ventanas, 44 px como mínimo para todo lo que se toca y 56 px para la acción principal del celular de
  campo.

## Componentes de comportamiento

- **Avisos breves (D-29, enmendada por D-01-ui, punto 9):**
  - Tarjeta arriba a la derecha (abajo, a todo el ancho, en pantallas de menos de 760 px), con ícono, texto, botón para cerrar de
    44 px y barra de tiempo.
  - El de un resultado correcto (`role="status"`) se va solo a los 10 segundos; se detiene al pasar el puntero o al tomar el foco.
  - El de error (`role="alert"`) **queda hasta que se cierra**.
  - Uno a la vez. Sin movimiento con `prefers-reduced-motion`; sin JavaScript queda el aviso fijo.
  - Los errores debajo de un campo no son avisos.
- **Envíos en curso (D-29):** `infoponia.js` deshabilita el botón de todo formulario POST y muestra el verbo de la acción, que va en
  `data-enviando` («Guardando…» por defecto). Un pedido de HTMX que solo vuelve a dibujar el formulario sin guardarlo lleva
  `data-sin-envio-en-curso` y no deshabilita el botón de guardar.
- **Errores de HTMX (D-29):** ya los resuelve `base.html` (límite de 30 s y dos avisos de error). No se agregan manejadores propios.
- **Foco:** todos los controles muestran el foco con Tab (`:focus-visible`), con un anillo de 3 px en el color principal.
- **Enlaces con forma de botón:** no se subrayan (D-29).

## Estáticos

- Los archivos estáticos propios se piden con `{% static_v %}`, no con `{% static %}`, porque `runserver` los sirve sin
  `Cache-Control` y el navegador guarda la versión vieja (D-29, D-99).

## Validaciones e interacción HTMX (desde INV-02)

- **Mientras se escribe:** prohibido disparar validaciones o recálculos en el servidor. Nada de `hx-trigger="input delay:..."` ni de
  `change` que valide campos numéricos, de texto o de fecha.
- **Cuándo se valida:** las validaciones y los resúmenes del servidor corren solo al presionar un botón de acción.
- **Selectores que redibujan campos** dependientes por HTMX: lo hacen sin validar, con `hx-swap="innerHTML show:none"`, para no mover
  la vista ni robar el foco, y siempre con respaldo sin JavaScript.
- **Resumen lateral en vivo (D-01-ui, punto 8):**
  - Se completa **en el navegador**, con lo que ya está en la página: cuenta filas, multiplica cantidad por precio, suma y copia los
    valores elegidos.
  - No hace pedidos al servidor ni valida.
  - Lo que el navegador no sabe (el stock libre, un precio que calcula el servidor) muestra «—».
  - Lo que vale lo calcula y lo valida el servidor al tocar la acción.
  - Sin JavaScript queda «Actualizar».
- **Montos que se calculan al tocar un botón:** mientras no se calcularon, «—» con la ayuda «Se calcula al tocar «Actualizar»»
  (D-109, punto 10).

## Qué se puede tocar (D-109, punto 2, enmendado por D-01-ui, punto 10)

- **Lo que no se toca:** modelos, migraciones, servicios, permisos, alcances, rutas y nombres de URL, nombres de campos (`name`) y
  valores de botones. Solo se tocan si la tarea trae un cambio rojo aprobado (D-01-ui, punto 11). Cualquier otro caso frena la tarea
  (L7).
- **Lo que cambia a propósito en la ronda «Rediseño 1»:** los textos visibles y la estructura de las plantillas. Un `id`, `data-*`,
  `hx-*` o clase que usa un script o una prueba se cambia solo si la tarea lo dice, y en ese caso se actualiza cada uso.
- **Antes de cambiar algo compartido** (el marco, `infoponia.css`, `_avatar.html`, `infoponia.js`, filtros, parciales incluidos en
  varias pantallas): buscá con Grep cada uso en todo el repo, revisá cada uno y poné la lista en el plan.
- **Pruebas:** una prueba que afirma un texto o un estilo que cambiás a propósito se actualiza en el mismo PR, nunca se borra, y se
  lista en el «Cierre».
- **Red de pantallas:** `demo/tests/test_red_de_pantallas.py` (UI-02) recorre las pantallas de las diez cuentas de la demo. Ninguna
  puede dar 500, cada una tiene que dar el código de su línea de base (`demo/tests/datos/pantallas_esperadas.json`) y ninguna puede
  mostrar códigos internos. Corrala en toda tarea que toque plantillas o estilos.
- **Grillas:** la columna del contenido y la del encabezado usan `minmax(0,1fr)`, nunca `1fr` solo.
- **`style="…"`:** solo para valores calculados en el momento (un ancho en porcentaje, un color de etapa). En lo que toques, usá
  clases y los tokens.

## Color

- **Ningún color es decorativo:** cada uno dice algo y va con texto, ícono o número al lado.
  - Crítico: lo que está mal ahora.
  - Atención (ámbar): plazos y lo que no se puede deshacer.
  - Neutro: espera una acción.
  - Correcto: terminado o dentro de lo esperado.
- **Colores de la organización** (D-110, enmendada por D-01-ui, punto 4):
  - 1: acciones, enlaces, foco y pestaña activa;
  - 2: menú, avatar y cabecera de campo;
  - 3: bloque del título;
  - 4: ingreso y portales.

  Nunca tiñen los estados, las etapas ni el texto.
- **El verde del logo de InfoPonia** (`marca-infoponia`) es solo para el logo.
- **Contraste:** todo texto llega a 4,5:1 sobre su fondo (3:1 desde 24 px). Los bordes de los controles y el foco llegan a 3:1. No va
  texto blanco chico sobre un color de etapa.

## Accesibilidad

- **Columnas de acciones:** el encabezado dice «Acciones», visible solo para lectores de pantalla.
- **Vista activa:** se marca con `aria-current="page"` (o `aria-selected` si son pestañas con `role="tab"`), nunca con `aria-pressed`
  en un enlace.
- **Etiquetas y títulos:** todo campo tiene una etiqueta asociada y los títulos no saltan niveles.
- **Botones que son solo un ícono:** llevan `aria-label` con el verbo y el objeto («Quitar Lechuga Criolla»).
- **Resumen y errores a la vista:** el resumen, o el primer error, lleva `data-llevar-vista` y `tabindex="-1"`; `infoponia.js` le
  lleva la vista y el foco. Los selectores que solo redibujan campos siguen sin mover la vista (regla de INV-02).
- **Enlaces y «volver»:** los enlaces del contenido van en el color principal; las pestañas que son enlaces usan la regla común
  `a.tab`; «volver» usa el ícono `back`, nunca `chev` (D-109, punto 6).

## Redacción (guía del rediseño, aprobada el 12/12/2026)

Rige para todo texto que se ve: pantallas, botones, avisos, errores, correos y comprobantes. Los nombres salen del glosario
(`docs/modelo/`).

### Trato

- **Dentro del sistema** (lo que leen las cuentas): **voseo**. «Elegí el lote», «Tu cuenta no tiene acceso».
- **Hacia afuera** (portales del cliente y del proveedor, sus mensajes de error y los correos que reciben): **usted**. «Confirme la
  recepción», «Recibimos su cotización». Una advertencia dice qué hacer, sin explicar lo obvio: «El enlace es personal. Por
  seguridad, no lo comparta con otras personas.»

### Botones y enlaces de acción

- **Forma:** verbo en infinitivo y objeto («Registrar merma», «Aprobar orden», «Enviar cotización»), sin punto final y con mayúscula
  solo en la primera palabra.
- **Lo que no va:** un sustantivo solo o un verbo genérico sin objeto («Nuevo pedido», «Aceptar», «Continuar»). «Cancelar» y «Volver»
  pueden ir solos.
- **El nombre sale del caso de uso** que dispara el botón: Planificar Siembra → «Planificar siembra».
- **Mientras se envía:** el mismo verbo en gerundio («Registrando…»), en `data-enviando`.
- **Un verbo por acción:**

| Acción | Verbo | Ejemplo |
|---|---|---|
| Dar de alta un dato o un hecho | Registrar | Registrar cliente, Registrar merma |
| Cambiar un dato | Modificar | Modificar suministro |
| Dar de baja y reactivar | Dar de baja · Reactivar | Dar de baja vehículo |
| Crear una orden de trabajo | Planificar | Planificar cosecha |
| Cumplir una orden | Concretar | Concretar entrega |
| Anular una orden pendiente | Cancelar | Cancelar orden |
| Decidir sobre algo de otro | Aprobar · Rechazar · Decidir | Aprobar orden |
| Mandar algo afuera | Enviar · Emitir | Enviar cotización, Emitir reclamo |
| Abrir algo pendiente desde «Pendientes» del Inicio | Revisar (el mismo en todas las tarjetas; para el lector de pantalla, «Revisar: Nivel de la solución bajo») | Revisar |
| Paso previo a guardar, solo en el respaldo sin JavaScript | Ver resumen (no «Revisar», «Revisar y registrar» ni «Revisar asiento») | — |
| Último paso de un formulario o de una ventana | El verbo de la acción | Registrar cobro, Anular cobro |
| Dar conformidad (cliente) | Confirmar | Confirmar entrega |

- **Los «Nuevo X» pasan a verbo:**

| Hoy | Pasa a |
|---|---|
| Nuevo pedido | Realizar pedido |
| Nueva orden | Planificar |
| Nuevo registro | Registrar en bitácora |
| Nueva compra-venta | Registrar compra-venta |
| Nuevo invernadero, cultivo, insumo, proveedor, usuario | Registrar invernadero, cultivo, insumo, proveedor, usuario |
| Nueva categoría, regla, variedad | Registrar categoría, regla, variedad |
| Nuevo tipo | Registrar tipo de actuador |

### Títulos

- **Pantallas que son un lugar** (listas, fichas, tableros): sustantivo. «Cobranza», «Entregas», «OT-0006 · Lechuga Criolla».
- **Pantallas de tarea:** el título repite el botón que la abrió. «Planificar siembra» abre «Planificar siembra», no «Nueva siembra».
- **El título dice la sección, no el módulo:** en Cobranza, «Cobranza», no «Comercial». El módulo va chico arriba del título.
- **Títulos de sección y agrupadores:** frase nominal, sin verbos («Pendientes», «Panorama», «Mis órdenes»).
- **Letra de los títulos:** la del texto, siempre, aunque el título lleve un código («Orden de compra OC-0001»). La monoespaciada es solo
  para cifras e identificadores dentro del contenido.
- **Tamaños:**
  - 32 px: la pantalla;
  - 24 px: el bloque (tarjeta de la ficha, sección del formulario, ventana, zonas del Inicio);
  - 20 px: un título dentro de un bloque («Qué va a pasar», «Resumen»).
- **Saludo:** solo en el Inicio, en la barra superior y en dos líneas: «**Buenas tardes, Laura**» (20 px) y «**Gerente** · sábado 12
  de diciembre» (16 px). «Buenos días» hasta las 12:59, «Buenas tardes» hasta las 19:59 y «Buenas noches» desde las 20:00. En el celular
  de campo, arriba de «Hoy». En las demás pantallas, la barra muestra solo la fecha.
- **Tarjetas de «Pendientes»:**
  - una tarjeta por tipo, con la cantidad aparte y grande;
  - el texto, en singular o plural según la cantidad («alerta crítica», «órdenes de compra por aprobar»);
  - el detalle nombra solo el más urgente y nunca enumera («La más antigua: OC-0007, hace 3 días»). Entra en unos 40 caracteres y
    admite una segunda línea.
- **Una idea por línea en tarjetas chicas:** cada dato entra entero en su línea; no se arman oraciones que se partan en dos renglones.

### Oraciones y mensajes

- **Cortas y con sujeto claro,** una idea por oración. Instrucciones en imperativo («Elegí el lote y la cantidad»); ayudas en
  indicativo («La cantidad se descuenta del stock del lote»).
- **Errores:** qué pasó y cómo se arregla, sin culpar y sin códigos internos. «La cantidad supera las plantas del lote (235). Corregí la
  cantidad o elegí otro lote.»
- **Estados vacíos:** qué falta y qué hacer. «No hay entregas por cobrar. Cuando se concrete una entrega de suministro, aparece acá.»
  Con filtros activos: que no hay resultados para esos filtros.
- **«Qué va a pasar»:** lista simple con viñetas, sin íconos; dice lo que el formulario no muestra (lo calculado, a qué afecta).

### Avisos breves y confirmaciones

- **Dentro del sistema:** primero el resultado, con el objeto adelante y sin «nosotros». «Reclamo RCL-0003 emitido. Se le envió un
  correo al proveedor.» «Merma registrada: 5 plantas de L-1.»
- **En portales y correos:** «nosotros» es la organización que escribe. «Recibimos su cotización.»

### Vocabulario

- **Un nombre por concepto y un concepto por nombre,** tomado del glosario.
- **«Órdenes» nunca va sola:** «Órdenes de trabajo» u «Órdenes de compra», en pestañas, títulos, flechas de volver, encabezados de
  tarjeta, avisos y notificaciones («Orden de compra OC-0007 aprobada»). Una orden de un tipo concreto puede usar su nombre propio
  («Órdenes de mantenimiento»). Lo que se manda a los actuadores son «Comandos», no órdenes. Excepción: el encabezado de columna
  «Orden» dentro de una tabla cuyo título ya dice qué orden es.
- **Nombres del marco:** «Inicio» (no «Panel de control») y «Usuarios» (no «Usuarios y seguridad»).
- **Nada de códigos internos ni claves guardadas a la vista:**
  - los valores, con su nombre legible (`get_…_display`): «Hoja verde», no «hoja_verde»;
  - ningún texto visible nombra una tarea, un caso de uso, una decisión o una ronda (D-109, punto 7);
  - todo texto dice lo que el código hace hoy.

### Formato

- **Mayúsculas:** solo en la primera palabra y en los nombres propios. Sin punto final en botones, títulos, enlaces y casillas.
- **Dinero:** «$ 1.500,50», también en correos y PDF, con el filtro de la app o de una de nivel menor (A1).
- **Fechas:** dd/mm/aaaa.
- **Cantidades:** con su unidad y sin ceros de más («14 L», no «14.000 L»); los códigos de documento no se cortan en dos líneas.
- **Comillas latinas** «» para citar un texto de la interfaz.
- **Sin** emoji, signos de exclamación ni mayúsculas sostenidas.

## Prototipos

- **El prototipo es una referencia de estructura y contenido, no una especificación** (D-61, regla L7). Si su lógica difiere del caso
  de uso, manda el caso de uso. El estilo ya no sale del prototipo, sino de `docs/diseno/` (D-01-ui).
- **Corregí y completá la pantalla con tu criterio de diseñador**, sin frenar, cuando hace falta para que el caso de uso se pueda
  concretar o para que la pantalla funcione bien:
  - el campo, botón, columna, filtro o paso que falta;
  - los estados vacío, de error, de carga y sin permiso;
  - la ventana de confirmación;
  - un control que no sirve para el dato, o un flujo que no cierra;
  - los textos que falten, con esta guía;
  - accesibilidad, teclado, celular y respaldo sin JavaScript.
- **Frená y preguntá** (L7, L9) solo si la corrección necesita una regla de negocio, un permiso, un cálculo o una columna que no
  están en el caso de uso, el modelo o una decisión, o si contradice alguno de ellos o el código mergeado.
- **Registro:** anotá cada corrección en el «Cierre» de la tarea, en «Pantallas: lo que se corrigió del prototipo»: qué tenía, qué
  hiciste y qué paso o regla lo pide.
- **Cómo leer el prototipo:** buscá con Grep la función que nombra la tarea y leé solo esa parte. El índice está en el `README.md` de
  cada prototipo (`docs/prototipos/<carpeta>/README.md`), salvo el de cuentas, que está en `docs/casos_de_uso/usuarios.md`, sección
  «Pantallas». Los elementos «Solo prototipo» no se implementan.

## Antes de cerrar una tarea de interfaz

Repasá esta lista. Lo que no se puede ver sin un navegador (D-96) va a «No pude verificar» y a la «Verificación a mano».

- **Patrón:** ¿cada pantalla tocada sigue su patrón y tiene un solo tipo de confirmación? ¿Las ventanas están en el bloque
  `ventanas`?
- **Valores:** ¿todo sale de los tokens? ¿Quedó algún `style=` que no sea un valor calculado?
- **Datos:** ¿hay datos repetidos, oraciones que no aportan, o una cifra que no dice de dónde sale?
- **Tablas:** ¿texto a la izquierda y números a la derecha? ¿Nombres largos que pasan de renglón sin cortarse?
- **Textos:** ¿siguen esta guía? ¿La misma acción tiene el mismo verbo en todo lo que tocaste?
- **Riesgos:** ¿lo que no se puede deshacer está en el aviso de atención?
- **Accesibilidad:** ¿etiquetas, foco, `aria-*`, títulos sin saltos y medidas de toque de 44 px o más?
- **Celular:** ¿la pantalla funciona a 360 px sin desplazarse de costado?
- **Sin JavaScript:** ¿sigue funcionando?
