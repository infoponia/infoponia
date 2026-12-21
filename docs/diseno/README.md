# Sistema de diseño «InfoPonia»

Copia para el repo del sistema de diseño del rediseño UX/UI (artefacto «InfoPonia» de claude.ai, versión del 17/12/2026). Es la
referencia visual del sistema desde D-01-ui: reemplaza el estilo de D-47 («Diseño v2»). Si este archivo y una decisión no coinciden,
manda la decisión: avisá.

| Archivo | Qué es |
|---|---|
| `tokens.css` y `tokens.json` | Los valores: colores, letra, espacios, radios, sombras, alturas y anchos. Nada se escribe a mano |
| `bundle.css` | Los estilos de los componentes, con los nombres de clase de `core/static/core/css/infoponia.css` donde ya existen |
| `componentes/<Nombre>.md` | La ficha de cada componente: reglas, casos extremos y qué clase existe hoy en el repo |
| `componentes/<Nombre>.html` | Un ejemplo de marcado del componente. Se abre en el navegador (toma `tokens.css` y `bundle.css`; sin las fuentes, que entran en UI-12, usa la del sistema) |
| `logo/` | El logo de InfoPonia (D-01-ui, punto 14) |
| `fuentes/` | Atkinson Hyperlegible Next e IBM Plex Mono, listas para servir, con su licencia y su origen (`fuentes/LEEME.md`). UI-12 las pasa a `core/static/core/fuentes/` |

**En el repo (UI-12):** los ejemplos envuelven todo en `.ip` para no chocar con otros estilos; en `infoponia.css` las reglas van sin
ese prefijo. Las variables viejas (`--primary`, `--marca`, `--acento`, `--fondo-marca`, `--background`…) quedan como alias de los
tokens mientras dura la ronda «Rediseño 1» (D-01-ui, punto 1).

InfoPonia es un mini ERP para productores hidropónicos del Litoral. Se usa en la oficina (Gerente, Vendedora, Contador) y en el invernadero, con el celular en la mano (Capataz, Agrónomo). La interfaz tiene que leerse rápido, con buena o mala luz, por gente que no es experta en sistemas.

## Cómo se usa este sistema

- **Cada pantalla se arma con el marco** (`Menu`, `BarraSuperior`, `BloqueTitulo`, contenido, `Pie`) y con los patrones de abajo. Las piezas están en Componentes, con su clase CSS.
- **Los valores salen de `tokens.css`; nunca se escriben a mano.** Un color, un tamaño o un radio que no está en los tokens no se usa.
- **Envolvé la pantalla en `.ip`** para que tomen efecto la letra base, el foco y las piezas de `components/bundle.css`.
- **Las clases conservan los nombres de `core/static/core/css/infoponia.css`** cuando el repo ya tiene la pieza (`btn`, `field-input`, `status-badge`, `alert`, `data-table`, `card`, `modal`, `kv`, `filters`, `pager`, `dd`, `nav-item`, `bot` (el pie de página), `kpi`). Así el cambio de estilo se hace en la hoja de estilos sin tocar las plantillas. Cada componente dice qué cambia y qué es nuevo.

## Identidad en dos capas

- **La organización pone sus tres colores, su logo y su nombre:**
  - `org-principal` es para las acciones: botones, enlaces y foco.
  - `org-marca` es para el marco: el menú, el avatar y la cabecera del celular.
  - `org-acento` es solo para el bloque del título.
- **InfoPonia pone todo lo demás:** la letra, la forma de hoja, los neutros cálidos y los colores de estado. Así la pantalla se reconoce con cualquier paleta.
- **Si la organización no cargó colores, se usan los de los tokens:** azul pizarra `org-principal`, `org-marca` y `org-acento`.
- **Si a la organización le falta un color, se deriva de `org-principal`** (D-01-ui, punto 4): sin el 2, `color-mix(in srgb, org-principal 60%, #000)`; sin el 3, `color-mix(in srgb, org-principal 80%, #000)`. Los dos quedan más oscuros que el principal, que ya cumple 4,5:1 con texto blanco, así que también cumplen.
- **El color de la organización nunca se usa crudo para texto sobre fondo claro** si no llega a 4,5:1. En ese caso se usa `texto`.
- **`marca-infoponia` es solo del logo de InfoPonia.** No es un color de la interfaz. El verde de «correcto» es `estado-correcto`: otro verde, azulado.

## Color con significado

- **Ningún color es decorativo:** cada uno dice algo y va con texto, ícono o número al lado. Nunca solo color.
- **`estado-critico`:** lo que está mal ahora (alerta crítica, fuera de rango, error) y el botón final de una acción destructiva.
- **`estado-atencion`:** plazos (vencido, con atraso) y avisos de lo que no se puede deshacer o tiene un riesgo.
- **`estado-neutro`:** espera una acción, sin plazo inmediato.
- **`estado-correcto`:** terminado o dentro de lo esperado.
- **Monitoreo:** neutro dentro del rango, crítico fuera de rango. La variable se reconoce por el ícono y el nombre, no por el color.
- **Contraste:** el texto llega a 4,5:1 sobre su fondo, o a 3:1 desde 24 px. Los bordes de los controles y el foco llegan a 3:1. Cada token de color dice sobre qué fondos se puede usar.

## Letra

- **El texto va en Atkinson Hyperlegible Next.** Su cero cruzado distingue 0 de O en códigos como OC-0007.
- **IBM Plex Mono va solo para cifras y códigos dentro del contenido** (`cifra-grande`, `cifra`): montos, cantidades, valores de sensores, fechas en tablas. **Nunca en títulos**: el título va entero en la letra del texto, aunque lleve un código.
- **Escala de tamaños:**
  - `titulo-pantalla` 32 px.
  - `titulo-bloque` 24 px.
  - `titulo-zona` 20 px.
  - `texto` y `texto-fuerte` 16 px.
  - `secundario` y `etiqueta-estado` 14 px.
  - `nota` 12 px.
  - En la ficha, `dato-ficha` 20 px.
- **Lo que se lee junto va en el mismo tamaño,** por ejemplo la etiqueta y el valor de un dato de la ficha.
- **Un dato importante nunca va en letra chica ni en gris:** el rol, la fecha, una cantidad, una advertencia.

## Forma, espacio y profundidad

- **La hoja tiene tres esquinas redondeadas y la inferior izquierda casi recta:**
  - en las tarjetas: `radio-hoja` y `radio-hoja-punta`;
  - en el bloque del título y las ventanas: `radio-hoja-grande` y `radio-hoja-grande-punta`.
- **La silueta de hoja de fondo va solo en el menú y en el bloque del título.** Dentro de tablas, formularios y gráficos no hay nada decorativo.
- **Formas por pieza:**
  - Botones, etiquetas y entrada activa del menú: píldora (`radio-pildora`).
  - Campos, selectores y avisos: `radio-control`.
- **Espaciado:** se usa la escala `espacio-1` a `espacio-8`. El relleno lateral de tarjetas y el margen de las tablas es siempre `espacio-6`.
- **Bordes finos, casi sin sombras.** Solo la ventana (`sombra-ventana`) y las listas desplegables (`sombra-desplegable`) se separan del fondo.
- **Medidas de toque:** nada que se toca mide menos de `alto-toque-minimo` (44 px). Los controles de formulario miden `alto-control` (48 px). La acción principal en el celular de campo mide `alto-accion-campo` (56 px).
- **Foco:** anillo sólido de 3 px en `org-principal`, separado 2 px del control.

## Patrones de pantalla

- **Lista:**
  - `BarraFiltros` (búsqueda, hasta dos filtros y «Más filtros»), `Tabla` y paginación.
  - El código es el único enlace a la ficha.
  - En el celular, `ListaCelular`.
- **Ficha:**
  - `BloqueTitulo` con las acciones.
  - `DatosFicha` con el estado arriba.
  - Tarjetas por bloque (lo pedido, recepciones, pagos).
- **Formulario largo** (líneas que se agregan o varias secciones):
  - `Seccion` numeradas y `ResumenLateral` en vivo: se completa en el navegador con lo que ya está en la página, sin pedidos al servidor ni validaciones; lo que vale lo calcula el servidor al tocar la acción (D-01-ui, punto 8).
  - La acción va al pie del resumen.
  - Sin paso «Revisar».
- **Formulario corto:**
  - Sin resumen.
  - `QueVaAPasar` y, si hace falta, un `Aviso` antes del botón.
- **Acción con consecuencias:** `Ventana`.
- **Resultado de una acción:** `AvisoBreve`. **Sin datos:** `EstadoVacio`. **Vistas de una sección:** `Pestanas`.
- **Formulario corto sin consecuencias:** se guarda directo y se avisa con el aviso breve («Merma registrada: 5 plantas de L-1.»).
- **Un solo camino a cada destino y un solo tipo de confirmación por pantalla.**

## Menú y navegación

- **El menú son los módulos, en el orden del negocio:** producir (Producción, IoT, Inventario), comprar (Compras), vender (Comercial) y registrar (Contabilidad). Después, el análisis (Estadísticas) y, separada, la administración (Usuarios, Auditoría, Configuración). Cada rol ve solo lo suyo, en ese orden.
- **Grupos:** «Operación» (Inicio y los módulos del trabajo diario), «Análisis» (Estadísticas) y «Administración». Hoy el menú tiene un solo título, «Módulos» (`core/templates/core/base_con_sesion.html`).
- **Una entrada por módulo.** Lo que pertenece a un módulo es una pestaña adentro. Salen del menú Bitácora (pasa a pestaña de Producción), Pagos a proveedores (pestaña «Pagos» de Compras) y Alertas (la pantalla `/alertas/` sigue; se llega desde «Pendientes» del Inicio y desde un enlace «Ver todas las alertas» que se suma a la pestaña de alertas de la campana, `core/templates/core/_campana_contenido.html`).
- **Menú de cada rol:**

| Rol | Entradas |
|---|---|
| Gerente (10) | Operación: Inicio · Producción · IoT · Compras · Comercial · Contabilidad. Análisis: Estadísticas. Administración: Usuarios · Auditoría · Configuración |
| Agrónomo (6) | Operación: Inicio · Producción · IoT · Inventario · Compras. Análisis: Estadísticas |
| Vendedor (3) | Operación: Inicio · Comercial. Análisis: Estadísticas (entrada nueva: las estadísticas comerciales dejan de ser una pestaña de Comercial) |
| Contador (3) | Operación: Inicio · Compras · Contabilidad (el Contador no tiene Estadísticas, D-85 punto 6) |
| Capataz, Técnico y Transportista | Sin menú: el Inicio es el centro, con la `CabeceraCampo`. El Transportista conserva «Mi ruta» |
| Administrador | Sin cambios: «Cuentas» |

- **Pestañas de cada módulo.** Primero lo del día; después, separados por una línea y con menos peso, los datos maestros y la configuración:

| Módulo | Del día | Datos maestros y configuración |
|---|---|---|
| Producción | Órdenes de trabajo · Bitácora · Envasado (Agrónomo) | Invernaderos · Cultivos y variedades (Agrónomo) |
| IoT | Monitoreo · Comandos · Mantenimiento | «Configuración» (Gerente), con su fila de subpestañas: Reglas de actuación · Hardware · Sistema IoT · Tipos de actuador |
| Inventario | Existencias de insumos | Catálogo · Categorías |
| Compras | Pedidos · Órdenes de compra · Por recibir · Reclamos (Gerente) · Pagos (Gerente y Contador) | Proveedores. El Contador ve Pagos · Órdenes de compra y entra por Pagos |
| Comercial | Contratos · Entregas · Cobranza · Solicitudes de revisión | Clientes · Vehículos (Gerente) |
| Contabilidad | Libro de gestión | Ejercicios · Plan de cuentas |
| Estadísticas | Gerente: Resumen · Producción · Comercial · Compras · Resultados. Agrónomo: solo producción. Vendedor: solo comercial | — |

- **Siempre se sabe dónde se está:**

| Pantalla | Arriba del título | Título | Ejemplo |
|---|---|---|---|
| Pestaña de un módulo | El módulo, chico | La pestaña | Comercial / **Cobranza** |
| Ficha | Flecha a la lista madre | El registro | ← Entregas / **OT-0010 · Súper Del Parque** |
| Formulario | Flecha a donde se abrió | El botón que la abrió | ← Órdenes de trabajo / **Planificar siembra** |

- **La entrada activa se marca por módulo, no por dirección:** cada pantalla dice a qué entrada pertenece (Envasado marca Producción; Pagos marca Compras). El título de la pestaña del navegador sigue el mismo orden: «Cobranza · Comercial · {organización}».
- **«Volver» lleva a la pantalla madre**, con el ícono `back` (D-109, punto 6). **El logo lleva al Inicio.**
- **En el celular,** los roles de oficina conservan el botón «Menú» con el panel (misma lista agrupada). Las pestañas se desplazan de costado dentro de su franja, sin que se desplace la página, y la activa queda a la vista.
- **Ninguna URL cambia.** «Panel de control» pasa a «Inicio»: ojo con `despues_de="Panel de control"` en `maestros/apps.py` y `contabilidad/apps.py`, y con los textos que lo nombran (por ejemplo, `_ventana_quitar_transportista.html`).

## Tablas y formularios

- **En las tablas,** el texto va a la izquierda y los números a la derecha, y cada encabezado se alinea con su columna. Nada centrado.
- **En una fila con campos,** todos los controles van en la misma línea y las ayudas debajo. Una ayuda nunca corre un control.
- **Los nombres largos pasan de renglón; nunca se cortan.** Se diseña con el caso extremo: el largo máximo del modelo.
- **Los selectores muestran código y nombre.** El resto va como ayuda.
- **Toda cifra calculada dice de dónde sale.**

## Monitoreo y producción

- **Sensores:** se agrupan por variable, con una `TarjetaSensor` por sensor. El color dice solo el estado: neutro dentro del rango y `estado-critico` fuera de rango, siempre con «▲», «▼» o «Fuera de rango».
- **Línea de tiempo de lotes:** las cinco etapas tienen color propio, cada una con un tono distinto (`etapa-germinacion` celeste, `etapa-crecimiento` verde, `etapa-floracion` lila, `etapa-fructificacion` terracota y `etapa-maduracion` dorado; validados el 17/12/2026), siempre con el nombre escrito y con leyenda. Los lotes no tienen color.
- **Período:** se elige con `Opciones` compactas al lado de lo que afecta.

## Celular de campo

- **Sin menú lateral:** arriba va la `CabeceraCampo` y en el cuerpo el saludo, «Hoy» y una `TareaCampo` por orden, primero las vencidas.
- **Medidas de toque:** las acciones principales miden `alto-accion-campo` (56 px) y nada que se toca mide menos de 44 px, porque se usa con guantes o con las manos mojadas.
- **Conexión:** el estado de conexión se ve siempre en la cabecera.

## Correos y documentos

- **Correos:** cada uno sale en dos versiones, HTML y texto, con la estructura de `Correo`. Llevan estilos en línea y un ancho máximo de 600 px, así que no usan `bundle.css`.
- **Documentos:** los comprobantes impresos y en PDF llevan la identidad como membrete dentro de la hoja (`Documento`), nunca como una franja de color a sangre. Se arman solo con tablas y bloques, por xhtml2pdf.
- **Firma de InfoPonia:** va discreta al pie, con la gota en `marca-infoponia`.

## Contenido y voz

- **Trato:**
  - Dentro del sistema, voseo: «Elegí el lote», «Si te equivocaste, se corrige con otra merma».
  - En portales y correos a clientes y proveedores, usted: «Confirme la recepción».
- **Botones:** verbo en infinitivo y objeto («Registrar merma», «Anular cobro»), sin punto final y con mayúscula solo en la primera palabra. «Cancelar» y «Volver» pueden ir solos.
- **Títulos:**
  - Las pantallas que son un lugar llevan un sustantivo («Órdenes de compra»).
  - Las de tarea repiten el botón que las abrió («Registrar merma»).
  - «Órdenes» nunca va sola.
- **Mensajes:**
  - Ayudas en indicativo.
  - Errores que dicen qué pasó y cómo se arregla, sin culpar y sin códigos internos.
  - Confirmaciones con el resultado primero («Reclamo RCL-0003 emitido.»).
- **Formato del texto:** sin emoji, sin signos de exclamación y sin mayúsculas sostenidas.

## Iconografía

- **Íconos de trazo,** en un cuadro de 24 × 24, con puntas y uniones redondeadas y en `currentColor`. Trazo 2; en el menú, 1,8 en las entradas inactivas y 2,6 en la activa.
- **El ícono acompaña a un texto; no lo reemplaza.** Un botón que es solo ícono lleva `aria-label` con el verbo y el objeto.
- **«Qué va a pasar» usa viñetas, no íconos.** Los íconos quedan para los avisos, el menú y las acciones.
- **Logo de InfoPonia** (una gota con una hoja, en `marca-infoponia`), en `logo/`:
  - `infoponia-logo.svg`: completo, en color, para el ingreso, los portales y los documentos;
  - `infoponia-logo-mono.svg` (una tinta, `#1E2620`) y `infoponia-logo-blanco.svg` (sobre fondos oscuros, donde el verde no se lee);
  - `infoponia-isotipo.svg` (y sus versiones `-mono` y `-blanco`): la gota sola, desde 24 px. En el pie va el isotipo junto a «InfoPonia · versión…», para no repetir el nombre;
  - `infoponia-favicon.svg` y `favicon.ico`: versión simplificada para 16 y 32 px, sin la nervadura ni la tira de la hoja;
  - `infoponia-app.svg`, `apple-touch-icon.png`, `icono-192.png` y `icono-512.png`: ícono de app;
  - `infoponia-logo-correo.png`: 120 px de alto, para los correos y el PDF, porque no todos los programas de correo ni xhtml2pdf dibujan SVG. Va con texto alternativo «InfoPonia».
  - El texto del logo está convertido a trazos (letra Figtree, licencia OFL en `logo/LICENCIA_Figtree_OFL.txt`): no hace falta instalar la letra. `logo/muestra.png` muestra todas las versiones.
- **Formas de la marca:** la gota es la burbuja de los íconos de tareas y de los estados vacíos; la hoja, la esquina de las tarjetas. No se usan como adorno dentro del contenido.
