# UI-17 · Pantallas de cada app según los patrones del rediseño (UI-17a a UI-17h, una subtarea y un PR por app)

Estado: pendiente | App: una sola por subtarea | Rama: feature/ui-17<letra>-<app> (una por subtarea) | Ronda: «Rediseño 1» (D-01-ui)

Depende de: UI-15 (mergeada); UI-17a, además, de UI-16. Las subtareas van **de a una y en el orden de la tabla**, porque tocan reglas comunes y
pruebas que buscan textos (`docs/patrones/trabajo_en_paralelo.md`). Si la anterior no está mergeada, frená.

**Esta tarea se hace en subtareas, una por app, cada una en su propia sesión y su propio PR.** Aprobado el plan de la subtarea, no pidas permiso
paso por paso. Si algo que necesitás no está en «Leer», frená (L9). Rige la regla de no romper con las excepciones de D-01-ui (punto 10). No hay
cambios rojos: si una pantalla necesitara uno, frená (L7).

**Qué resuelve.** Cada pantalla de la app pasa a su tipo (D-01-ui, punto 7; `docs/diseno/README.md`, «Patrones de pantalla»), con los
componentes de UI-15, los textos de la guía de redacción y sin estilos sueltos. Reemplaza a UI-08 (que quedó registrada en
`docs/tareas/core/UI-08-sistema-de-diseno.md`): hoy hay 1.740 atributos `style="` en las plantillas, y cada subtarea saca los de su app.

| Subtarea | App | Rama |
|---|---|---|
| UI-17a | `core` (cuentas, Mi perfil, auditoría, campana) | feature/ui-17a-core |
| UI-17b | `maestros` (invernaderos, sectores, cultivos, alertas, configuración) | feature/ui-17b-maestros |
| UI-17c | `inventario` (existencias, ajuste, catálogo, categorías, variedades) | feature/ui-17c-inventario |
| UI-17d | `produccion` (órdenes de trabajo, bandeja, bitácora, registros, fuera de servicio) | feature/ui-17d-produccion |
| UI-17e | `compras` (y el portal del proveedor) | feature/ui-17e-compras |
| UI-17f | `comercial` (y el portal del cliente, las cosechas, el envasado y la cámara) | feature/ui-17f-comercial |
| UI-17g | `contabilidad` y `estadisticas` | feature/ui-17g-contabilidad-estadisticas |
| UI-17h | `iot` (sin el Monitoreo, que es UI-18) | feature/ui-17h-iot |

## Leer (en cada subtarea)

- Decisiones: **D-01-ui** (puntos 7, 8 y 10), D-109 (puntos 2, 6, 7, 8 y 9), D-61, D-30, D-29 y las que nombra la sección de la app.
- Diseño: `docs/diseno/README.md` (entero) y las fichas de los componentes que usa la app, con su `.html`.
- Reglas: `.claude/rules/interfaz.md` (entera: el patrón de cada tipo, la redacción y la lista «Antes de cerrar una tarea de interfaz"),
  `.claude/rules/pruebas.md`.
- Casos de uso: los extractos que nombra la sección de la app, **solo** las partes nombradas.
- Código a leer: las plantillas, las vistas y el CSS de la app (`<app>/static/<app>/css/`); los parciales de `core/templates/core/componentes/`
  (UI-15); las pruebas de vistas de la app (`<app>/tests/test_*_vistas.py` y los recorridos); `demo/tests/test_red_de_pantallas.py`.

## Límites (en cada subtarea)

- Crea modelos: ninguno. Migraciones: ninguna. Rutas: ninguna nueva, ninguna cambia.
- Permitido:
  - las plantillas y el CSS de la app;
  - sus vistas, solo para lo amarillo: responder con la parte que pide HTMX (`HX-Request`), pasarle a la plantilla datos que ya existen,
    o elegir de antemano la única opción de una lista (hallazgo 7). Cada cambio de vista va al plan con su motivo;
  - los textos visibles que arma una vista o un servicio de la app (avisos y títulos de notificación), solo el texto (amarillo, como en
    D-109). Cada uno va al «Cierre»;
  - `infoponia.css` solo para corregir un componente común que no sirve en una pantalla de la app (va al «Cierre»; si cambia otras apps,
    frená);
  - las pruebas de la app que afirman un texto, un botón o una estructura que cambia: se actualizan y se listan en el «Cierre».
- **No se cambian** los `name` de los campos, los `name` y `value` de los botones, las rutas, los permisos ni el respaldo sin JavaScript.
- Dependencias nuevas: ninguna.
- Fuera de alcance:
  - correos y comprobantes (UI-20 y UI-21);
  - el Monitoreo (UI-18);
  - la línea de tiempo (UI-19);
  - el Inicio (UI-16);
  - cambiar lo que hace una pantalla.

## Cómo se pasa cada tipo de pantalla (en cada subtarea)

- **Lista:**
  - **Filtros:** `BarraFiltros` en una fila, con búsqueda y hasta dos filtros a la vista y el resto en «Más filtros». Las pestañas o
    «atajos» que filtran (como `?atajo=por_aprobar`) pasan a ser valores de un filtro **con el mismo parámetro de URL**, así los enlaces de
    hoy siguen andando.
  - **Tabla:** con la alineación y los márgenes del componente Tabla. El código es el único enlace a la ficha: salen la columna de
    acciones y el botón «Ver».
  - **Resto:** paginación con el parcial común; estado vacío con `_estado_vacio.html`; en el celular, `ListaCelular`.
- **Ficha:**
  - **Bloque del título:** la miga (el módulo, o la flecha a la lista madre), el nombre y las acciones. La principal va visible; las
    irreversibles van dentro de «Más acciones», separadas.
  - **Estado:** arriba de los datos, con `_datos_ficha.html`. Nunca en el bloque del título.
  - **Bloques:** cada uno en una tarjeta con su título de 24 px.
- **Formulario de tarea:** el tipo de confirmación sale de la tabla de la app, según el criterio de D-01-ui, punto 7:
  - **Largo:** secciones numeradas y resumen lateral, con la acción al pie del resumen y sin «Ver resumen». Si hoy hay una página aparte
    de resumen, queda como respaldo sin JavaScript.
  - **Corto:** «Qué va a pasar» antes del botón y, si corresponde, el aviso de atención. Sin paso de resumen con JavaScript. Hoy el resumen
    aparece al pie después de «Ver resumen» (hallazgo 11): con JavaScript, el botón principal hace la acción, y sin JavaScript queda «Ver
    resumen».
  - **Ventana:** el formulario de pocos campos va dentro de la ventana (la plantilla base de UI-15), en el bloque `ventanas`.
  - **Sin consecuencias:** se guarda directo y se avisa con el aviso breve.
  - **Altas y modificaciones de datos maestros** (invernadero, cliente, proveedor, insumo, variedad, equipo…): son formularios sin
    consecuencias aunque tengan varias secciones (no hay nada que calcular), así que se guardan directo. Si el servicio devuelve una
    advertencia (como las incompatibilidades de variedades), la advertencia va en una ventana. Es la forma en que se aplica el criterio a
    los datos maestros (D-01-ui, punto 7).
- **Confirmación o anulación:** la plantilla base de la ventana de UI-15, en su tamaño, con «Qué va a pasar», el detalle técnico plegado
  (como el contraasiento), el motivo, el aviso, las casillas y la acción. El botón final es crítico solo si destruye algo; si no, es
  principal. Cuando no se puede (un bloqueo), la ventana lo dice con «Entendido», sin pantalla aparte.
- **En todas las pantallas:**
  - los textos de la guía: «Nuevo X» pasa a verbo, «Órdenes» nunca sola, títulos de tarea iguales al botón y mensajes con el resultado
    primero;
  - la miga y la flecha de volver (`docs/diseno/README.md`, «Siempre se sabe dónde se está»);
  - el título de la pestaña del navegador, «Pantalla · Módulo · Organización»;
  - sin `style="…"`, salvo los valores calculados.

## Pasos (en cada subtarea, en este orden; corré las pruebas del paso antes de seguir)

1. **Plan con la tabla de la app.** Pantalla por pantalla, el tipo y cómo queda (la tabla de la sección de la app). Agregá las que la tabla
   no nombra, que son variantes de un tipo ya visto (parciales, pasos `calcular/`). Agregá también la lista de usos compartidos que vas a
   tocar (D-109, punto 2).
2. **Listas y fichas** de la app, con sus pruebas actualizadas.
3. **Formularios y ventanas**, con sus pruebas:
   - con HTMX, la parte que se dibuja;
   - sin HTMX, la página completa de respaldo;
   - el POST que guarda, igual que hoy.

   Corré **todas** las pruebas de los casos de uso de la app.
4. **Textos y estilos sueltos:**
   - la guía de redacción en cada plantilla y en los textos de vistas y servicios de la app;
   - Grep de `style="` en las plantillas de la app: solo quedan los valores calculados;
   - el CSS de la app sin reglas repetidas de `infoponia.css`;
   - los hallazgos de la sección de la app.
5. **Recorrido** (`<app>/tests/test_recorrido_ui17<letra>.py`, D-96): por rol, la tarea más frecuente de la app de punta a punta (está en
   la sección de la app) y una lista, una ficha y una ventana.
6. Red de pantallas entera, comando de pruebas y M1 a M4. La línea de base puede cambiar solo por los enlaces «Ver» que salen y los que se
   suman: cada línea que cambia va al «Cierre».

Si el tiempo apremia, lo último que se recorta es: los estilos sueltos del paso 4 de las pantallas de configuración de la app (se anotan para la
subtarea siguiente).

## Hecho cuando (en cada subtarea)

- Cada pantalla de la app sigue su tipo y tiene un solo tipo de confirmación.
- No quedan «Nuevo X», «Órdenes» sola ni `style="…"` que no sean valores calculados.
- Los hallazgos de la app están resueltos y los casos de uso de la sección están aplicados.
- Pruebas: las de la app (actualizadas y listadas) y `<app>/tests/test_recorrido_ui17<letra>.py`.
- Comando de pruebas: `python manage.py test <app>.tests demo.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`; en
  UI-17a, la suite entera.

## UI-17a · `core`

| Pantalla | Tipo | Cómo queda |
|---|---|---|
| Usuarios (`core:usuarios`) | Lista | Búsqueda («Nombre o email»), filtros Rol y Estado, paginación; el nombre abre la ficha |
| Ficha de una cuenta (`core:usuario`) | Ficha | Estado arriba de los datos; «Modificar» visible; «Restablecer contraseña», «Dar de baja» y «Reactivar» en «Más acciones» |
| Registrar usuario (`usuario_nuevo`) y Modificar (`usuario_modificar`) | Datos maestros | Guardar directo. La ventana de la contraseña temporal y la de la invitación (`_ventana_temporal.html`, `_ventana_invitacion.html`) pasan a la plantilla base |
| Restablecer, Reactivar, Dar de baja, Quitar foto | Ventana | Ya migradas en UI-15 (`_ventana_confirmar.html`), salvo Quitar foto, que pasa ahora |
| Mi perfil (`core:mi_perfil`) | Ficha con formularios | Bloques en tarjetas (datos, contraseña, foto, cuentas vinculadas); cada cambio se guarda directo |
| Auditoría (`core:auditoria`) y su registro | Lista y ficha | Filtros de hoy en la barra; paginación común |
| Campana (`core:campana`, página sin JavaScript) | Lista | Las dos pestañas con el componente Pestanas |
| Pantallas sin sesión | Acceso | El marco ya es de UI-14; acá, los formularios: campos de 48 px, errores debajo del campo y el botón principal |

- **Textos:** «Nuevo usuario» pasa a «Registrar usuario».
- **Tarea frecuente** para el recorrido: el Gerente registra una cuenta, la encuentra en la lista y la da de baja desde la ventana.
- Casos de uso: `docs/casos_de_uso/usuarios.md` («Pantallas»), solo para los textos que ya fija.

## UI-17b · `maestros`

| Pantalla | Tipo | Cómo queda |
|---|---|---|
| Invernaderos (`maestros:invernaderos`, la primera pestaña de Producción para el Agrónomo y el Gerente) | Lista | Filtros; el nombre abre la ficha |
| Ficha del invernadero (`maestros:invernadero`) y sus pestañas (sectores, logística, bitácora, lotes) | Ficha | Estado arriba; pestañas con el componente; «Dar de baja» en «Más acciones» |
| Registrar invernadero (`invernadero_nuevo`), Modificar | Datos maestros | Guardar directo (dirección y personal en secciones, sin resumen) |
| Dar de baja y Reactivar invernadero; Agregar y Quitar transportista; Personal | Ventana | Plantilla base |
| Sectores: Registrar sector, Modificar, Dar de baja, Reactivar, Volver a servicio | Ventana | Las `_ventana_*` de sectores pasan a la plantilla base |
| Cultivos (`maestros:cultivos`), Registrar cultivo, Renombrar, Dar de baja, Reactivar | Lista y ventanas | «Nuevo cultivo» pasa a «Registrar cultivo» |
| Alertas (`alertas:lista`) y la ficha de una alerta (`alertas:detalle`) | Lista y ficha | Filtros de severidad y estado. En la ficha, «Dónde se atiende» pasa a ser la acción principal del bloque del título, con el texto que da su registrante (hallazgo 4) |
| Configuración (`configuracion:pantalla`): Parámetros y Organización | Formularios sin consecuencias | Guardar directo, con los avisos de los colores (UI-13) como `Aviso` |

- **Hallazgo 4, alcance:** para los tipos de alerta sin enlace de origen, la ficha queda como hoy. Sumar enlaces nuevos va a
  `docs/temas_abiertos.md`.
- **Tarea frecuente:** el Gerente abre una alerta crítica desde la lista y toca la acción que la atiende.
- Casos de uso: `docs/casos_de_uso/maestros/alertas.md` (la actualización del lote 0 y «Quién puede consultar») y
  `docs/casos_de_uso/maestros/configuracion.md` (regla 5 bis, solo los textos de los avisos).

## UI-17c · `inventario`

| Pantalla | Tipo | Cómo queda |
|---|---|---|
| Existencias de insumos (`inventario:existencias`) | Lista | Filtros Invernadero y Categoría; estado del stock con su etiqueta |
| Habilitar insumo en un invernadero (`habilitar`), Modificar existencia | Ventana / datos maestros | Habilitar en ventana; Modificar se guarda directo |
| Deshabilitar existencia | Ventana | Con «Qué va a pasar» y los bloqueos que devuelve el servicio |
| Ajustar stock (`inventario:ajuste`) | Formulario corto | «Qué va a pasar» («120 → 100 L»), sin «Ver resumen» con JavaScript |
| Catálogo, Registrar insumo, Modificar, Dar de baja, Reactivar | Lista, datos maestros y ventanas | «Nuevo insumo» pasa a «Registrar insumo» |
| Categorías, Registrar categoría, Modificar, Dar de baja, Reactivar | Lista y ventanas | Ya tienen ventana (`_ventana_formulario.html`): pasa a la plantilla base |
| Variedades: Registrar variedad (`variedad_nueva`), la ficha y Modificar (`variedad`), Dar de baja, Reactivar | Datos maestros y ventanas | Guardar directo; las incompatibilidades en la ventana que dejó UI-11 |

- **Pestañas:** separador entre «Existencias de insumos» y «Catálogo · Categorías» (`docs/diseno/README.md`, «Menú y navegación»).
- **Tarea frecuente:** el Agrónomo ajusta el stock de un insumo.
- Casos de uso: `docs/casos_de_uso/inventario/insumos.md`, `insumo_invernadero.md` y `variedades.md`, solo los textos de los avisos y
  los bloqueos que ya fijan.

## UI-17d · `produccion`

| Pantalla | Tipo | Cómo queda |
|---|---|---|
| Órdenes de trabajo (`produccion:ordenes`) | Lista | Filtros Tipo, Estado e Invernadero (los que no entren, en «Más filtros»); el código abre la orden. La cabecera de D-112 queda en el bloque del título: «Planificar» (principal) y «Registrar en bitácora» (secundario), según D-01-ui |
| Nueva orden (`nueva_orden`) y Registrar en bitácora (`registrar`) | Elección | El título repite el botón: «Planificar» y «Registrar en bitácora» |
| Planificar siembra (`nueva_siembra`) y Planificar transición (`nueva_transicion`) | Formulario largo | Secciones (qué, dónde, cuándo) y resumen lateral con la distribución por sector y la fecha estimada |
| Registrar lote existente (`registrar_lote_existente`) | Formulario largo | Resumen lateral |
| Concretar siembra o transición (`concretar`, desde la bandeja) | Formulario corto (campo) | «Qué va a pasar»; los campos traen lo planificado; botón de 56 px |
| Registrar merma, Registrar aplicación, Registrar evento | Formulario corto | «Qué va a pasar» con lo calculado («211 → 199 plantas»), el aviso de atención si algo no se deshace, los totales donde se cargan; botón de 56 px en el celular. Es el boceto R4Merma validado |
| Poner sector fuera de servicio (`fuera_de_servicio`) | Formulario largo | Resumen lateral con qué pasa con cada lote y cada orden; el aviso de atención |
| Ficha de la orden (`produccion:orden`) y Cancelar orden | Ficha y ventana | Estado arriba; «Cancelar orden» en «Más acciones», en ventana con «Qué va a pasar» |
| Bitácora (`produccion:bitacora`) | Lista | Pasa a ser **pestaña de Producción** («Órdenes de trabajo · Bitácora · Envasado» para el Agrónomo; ver `docs/diseno/README.md`). El botón «Bitácora» de la cabecera (D-112) sale |
| Bandeja del Capataz (`produccion:bandeja`, «Mis órdenes») | Lista de campo | `TareaCampo` por orden |

- **Hallazgo 7:** el invernadero viene elegido cuando el rol tiene uno solo, en Planificar siembra, Aplicación y Merma (y en Planificar
  cosecha, en UI-17f). Verde si la vista ya sabe cuántos hay; si no, amarillo.
- **Hallazgo 8:** con un solo sector de germinación, el reparto se completa con la cantidad (JavaScript, sin pedidos al servidor; sin
  JavaScript, como hoy).
- **Hallazgo 11:** sale el resumen al pie de todo Producción.
- **Pestaña Envasado** para el Agrónomo: lleva a `comercial:envasado` (la pantalla es de `comercial`; acá solo la pestaña, en el parcial de
  pestañas de Producción).
- **Tarea frecuente:** el Capataz registra una merma desde el celular. El Agrónomo planifica una siembra con un solo sector y ve el reparto
  completo.
- Casos de uso: `docs/casos_de_uso/produccion/merma.md`, `aplicacion_de_insumos.md`, `bitacora.md`, `siembra.md`, `transicion.md`,
  `lote_existente.md`, `sector_fuera_de_servicio.md` y `cancelar_orden.md`, solo los textos de los resúmenes, avisos y extensiones que la
  pantalla muestra. **No cambia ninguna regla.**

## UI-17e · `compras` (y el portal del proveedor)

| Pantalla | Tipo | Cómo queda |
|---|---|---|
| Pedidos, Órdenes de compra, Por recibir, Reclamos, Pagos, Proveedores | Listas | Los «atajos» (`?atajo=por_aprobar`…) pasan a valores del filtro Estado, con el mismo parámetro. Es el boceto R4Lista validado |
| Realizar pedido (`pedido_nuevo`) | Formulario largo | Líneas de insumos y resumen lateral; sin página aparte de resumen con JavaScript |
| Ficha del pedido, Cancelar pedido, Reenviar invitación | Ficha y ventanas | |
| Generar orden de compra (`pedido_generar_orden`) | Formulario largo | Elegir cotizaciones con resumen lateral (monto por proveedor) |
| Ficha de la orden de compra (`orden_ficha`) | Ficha | Es el boceto R4Ficha validado: estado arriba con la frase («Faltan 20 unidades por recibir»), «Estimado en el pedido: …» y las acciones irreversibles en «Más acciones» |
| Aprobar o rechazar la orden (`orden_resolver`) | Ventana | Con «Qué va a pasar» |
| Registrar recepción (`recepcion_nueva`) | Formulario largo | Resumen lateral. **Hallazgo 9:** cada línea propone lo que falta recibir y muestra al lado lo pedido y lo ya recibido (CMP-REG-RCP, paso 5, del lote 0) |
| Cerrar con faltante (`cierre_faltante`) | Ventana | Con «Qué va a pasar» y el aviso de atención |
| Corregir recepción (`correccion_nueva`) | Formulario largo | Resumen lateral |
| Registrar pago (`pago_nuevo`) | Formulario corto | «Qué va a pasar» (el asiento que se genera). **Hallazgo 10:** el medio de pago con `Opciones` (radios), igual que en Registrar cobro (UI-17f) |
| Reclamos: la ficha, Emitir, Cerrar | Ficha y ventanas | |
| Proveedores: Registrar proveedor, Modificar, Dar de baja, Reactivar | Datos maestros y ventanas | «Nuevo proveedor» pasa a «Registrar proveedor» |
| Portal del proveedor (`proveedor:entrada`, `proveedor:enlace`) | Portal, formulario largo | El marco es de UI-14. Acá: quién escribe, por qué, hasta cuándo vale el enlace y qué pasa después, arriba; las líneas de la cotización con resumen lateral, que en el celular baja; una sola acción principal; trato de usted. El formulario y sus campos no cambian (D-88) |

- **Textos:** «Órdenes» pasa a «Órdenes de compra» en las flechas y los títulos de `ficha.html`, `resolver.html` y
  `recepciones/cierre_form.html`. Los avisos «Orden de compra OC-0007 aprobada» o «rechazada» (`compras/views_ordenes.py`) y los títulos de
  notificación de `compras/servicios/ordenes.py` cambian solo en el texto (amarillo; lista en `.claude/rules/interfaz.md`, «Vocabulario»).
  Las cantidades de los correos y de la auditoría **no** son de esta tarea (CMP-08).
- **Tarea frecuente:** el Agrónomo registra la recepción de una orden y confirma lo propuesto en una línea; el Gerente aprueba una orden
  desde su ficha.
- Casos de uso: `docs/casos_de_uso/compras/recepcion.md` (paso 5 y la actualización del lote 0), `pagos.md` (paso 1),
  `docs/patrones/enlace_del_proveedor.md` («Pantallas») y los demás extractos de `docs/casos_de_uso/compras/`, solo los textos que la
  pantalla muestra.

## UI-17f · `comercial` (y el portal del cliente)

| Pantalla | Tipo | Cómo queda |
|---|---|---|
| Contratos (compra-ventas y suministros), Entregas, Cobranza, Solicitudes de revisión, Faltantes, Clientes, Vehículos | Listas | El selector «Compra-ventas / Suministros» de Contratos pasa a filtro Tipo, con el mismo parámetro. **Hallazgo 5:** en Cobranza, los grupos por cliente con algo por cobrar vienen abiertos |
| Registrar compra-venta (`compra_venta_nueva`) | Formulario largo | Es el boceto R4CompraVenta validado: tres secciones (Cliente, Entrega, Variedades), resumen lateral en vivo (`resumen.js`) con la acción al pie y sin «Revisar y registrar». «Actualizar» queda solo sin JavaScript. La modalidad con `Opciones`. **Hallazgo 7:** la dirección del cliente viene elegida si tiene una sola |
| Pactar suministro y Modificar suministro | Formulario largo | Igual que la compra-venta |
| Fichas de compra-venta, suministro, cobro y solicitud | Fichas | Estado arriba; «Cancelar», «Rescindir», «Anular» en «Más acciones» |
| Cancelar compra-venta, Rescindir suministro, Dar por atendida | Ventana | Cancelar compra-venta deja de tener resumen lateral **y** ventana: todo en la ventana de anulación (motivo, cobro de lo entregado si hay, casilla) |
| Calendario e historial del suministro | Consulta y lista | |
| Planificar cosecha, Modificar cosecha (módulo Producción) | Formulario largo | Resumen lateral. Hallazgo 7, el invernadero |
| Concretar cosecha (campo), Cancelar cosecha | Formulario corto y ventana | Botón de 56 px en el celular |
| Decidir faltante (`faltante_decidir`) | Formulario corto | «Qué va a pasar» por cada detalle |
| Asignar transportista (`entrega_asignar`) | Ventana | **Hallazgo 16:** con un solo transportista, que ya es el asignado, el aviso dice «No hay otro transportista en el invernadero para reasignar la entrega.» y no «El invernadero de origen no tiene transportistas.» (`comercial/servicios/entregas.py`, `_aviso_sin_candidatos`; solo el texto y su condición, amarillo) |
| Mi ruta, Iniciar ruta, Finalizar ruta, Intento fallido, Concretar entrega, Entrega no reconocida (campo y oficina) | Campo, ventanas y formulario largo | Concretar entrega: las líneas con resumen, que en el celular baja; botones de 56 px |
| Registrar cobro (`cobranza_registrar`) | Formulario largo | Resumen lateral con lo que se cobra. **Hallazgo 10:** medio de pago con `Opciones` |
| Anular cobro (`cobro_anular`) | Ventana de anulación | Es el boceto R4Anular validado: «Qué va a pasar», contraasiento plegado, motivo, casilla y botón crítico |
| Reenviar comprobante, Reenviar aviso | Ventana simple | |
| Resolver solicitud (`solicitud_resolver`), Anular resolución | Ventana | Con la multa en «Qué va a pasar» y el aviso |
| Envasado (`comercial:envasado`, módulo Producción) | Lista y formulario largo | |
| Merma en cámara (`merma_camara`) | Formulario corto | Como la merma de Producción |
| Clientes y Vehículos: Registrar, Modificar, Dar de baja, Reactivar | Datos maestros y ventanas | «Nuevo cliente» y «Nuevo vehículo» pasan a «Registrar cliente» y «Registrar vehículo» |
| Estadísticas comerciales (`comercial:estadisticas`) | Consulta | Indicadores (`_indicador.html`); ya no es pestaña (UI-13) |
| Portal del cliente (`cliente:entrada`, `decision`, `listo`) | Portal | El marco es de UI-14. Acá: quién escribe, por qué, hasta cuándo vale y qué pasa después; una sola acción principal; trato de usted; las quejas por partes como hoy (UI-07). Ningún campo ni paso cambia (D-65) |

- **Pestañas de Comercial:** separador entre «Contratos · Entregas · Cobranza · Solicitudes de revisión» y «Clientes · Vehículos».
- **Tarea frecuente:** la Vendedora registra una compra-venta (con el resumen en vivo) y un cobro. El Transportista concreta una entrega
  desde el celular.
- Casos de uso: `docs/casos_de_uso/comercial/` (compra-venta, suministros, entregas, cobranza, solicitudes, faltantes, cámara, envasado,
  clientes y vehículos) y `docs/patrones/enlace_del_cliente.md`, solo los textos que la pantalla muestra. COM-ASG-TRP extensión 4b para el
  hallazgo 16: si su texto dice algo distinto del aviso nuevo, frená (L7).

## UI-17g · `contabilidad` y `estadisticas`

| Pantalla | Tipo | Cómo queda |
|---|---|---|
| Libro de gestión (`contabilidad:libro`) | Lista | Filtros y paginación común. **Hallazgo 6:** un enlace «Últimos asientos» que lleva a la última página (el Inicio del Contador ya muestra los 5 más recientes, UI-16) |
| Ficha del asiento (`contabilidad:asiento`) | Ficha | «Contraasentar» en «Más acciones» |
| Registrar asiento (`asiento_nuevo`) | Formulario largo | Líneas Debe y Haber con resumen lateral (las sumas y si cuadra); sin página aparte con JavaScript |
| Contraasentar (`contraasiento`) | Ventana de anulación | Con el contraasiento plegado |
| Ejercicios (`contabilidad:ejercicios`) e Iniciar ejercicio (`iniciar`) | Lista y formulario largo | Iniciar: el capital inicial con resumen lateral |
| Cerrar ejercicio (`contabilidad:cierre`) | Ventana | Deja de ser página aparte. «Qué va a pasar» con viñetas (las consecuencias que hoy están en un párrafo); la línea «Si no lo cerrás, se cierra solo el {fecha}.» (CON-CRR-EJE, regla 4, del lote 0); el aviso de atención solo para «No se puede deshacer.»; la casilla; el botón **principal, no crítico** (cerrar no destruye nada: es la tarea esperada de cada año). El recuadro negro que hoy dibuja el foco del error de la casilla ya lo corrige UI-15 para todo el sistema |
| Plan de cuentas (`contabilidad:plan`) | Lista | |
| Contabilidad no iniciada | Estado vacío | Con `_estado_vacio.html` y la acción «Iniciar ejercicio» |
| Estadísticas de producción y consolidadas (`estadisticas:produccion`, `consolidadas`) | Consulta | Indicadores con `_indicador.html`; el período con `Opciones` compactas al lado de lo que afecta; los gráficos de barras de hoy con los colores de los tokens |

- **Pestañas:** separador entre «Libro de gestión» y «Ejercicios · Plan de cuentas»; en Estadísticas, las del Gerente («Resumen ·
  Producción · Comercial · Compras · Resultados») si ya existen como vistas. Si no existen, no se crean (fuera de alcance).
- **Tarea frecuente:** el Contador registra un asiento y lo contraasienta; cierra un ejercicio en cierre.
- Casos de uso: `docs/casos_de_uso/contabilidad/ejercicio.md` (CON-CRR-EJE regla 4 y la actualización del lote 0), los extractos de asientos
  y `docs/casos_de_uso/estadisticas/estadisticas.md`, solo los textos que la pantalla muestra.

## UI-17h · `iot` (sin el Monitoreo)

| Pantalla | Tipo | Cómo queda |
|---|---|---|
| Pestañas del IoT | Navegación | «Monitoreo · Comandos · Mantenimiento» y, separada, «Configuración ▾» (Gerente), con su fila de subpestañas: Reglas de actuación · Hardware · Sistema IoT · Tipos de actuador (`docs/diseno/README.md`, «Menú y navegación») |
| Comandos (`iot:comandos`), Cancelar comando | Lista y ventana | La descripción «Órdenes enviadas a los actuadores» pasa a «Comandos enviados a los actuadores» (`iot/templates/iot/comandos/pagina.html`) |
| Emitir comando (desde el Monitoreo) | Formulario corto | **Hallazgo 12:** la acción se muestra con su nombre legible, no «Encender ENCENDER» |
| Reglas de actuación: lista, ficha, Registrar regla, Modificar, Dar de baja, Reactivar | Lista, ficha, datos maestros y ventanas | «Nueva regla» pasa a «Registrar regla» |
| Sistema IoT: Registrar, Modificar, Activar, Desactivar, Dar de baja, Regenerar token | Datos maestros y ventanas | El token se muestra una sola vez, en ventana, como hoy |
| Hardware: lista, ficha, Registrar equipo, Modificar, Dar de baja, Reactivar, Volver a activar, Cancelar orden, Avisos | Lista, ficha, datos maestros y ventanas | |
| Mantenimientos: lista, ficha, Planificar mantenimiento, Cancelar, Concretar mantenimiento | Lista, ficha, formulario largo y ventana | Planificar y Concretar con los repuestos en líneas y resumen lateral; Concretar en el celular del Técnico, con botón de 56 px |
| Tipos de actuador: lista, Registrar, Modificar, Dar de baja, Reactivar | Lista, datos maestros y ventanas | «Nuevo tipo» pasa a «Registrar tipo de actuador» |
| Invernadero sin Sistema IoT | Estado vacío | «{invernadero} no tiene Sistema IoT», con `_estado_vacio.html` (texto de `docs/casos_de_uso/iot/consultar_lecturas.md`, estado «Sin sistema») |

- **Tarea frecuente:** el Técnico concreta un mantenimiento desde el celular; el Gerente registra un equipo.
- Casos de uso: los extractos de `docs/casos_de_uso/iot/` que nombran estas pantallas, solo los textos que muestran.

## Verificación a mano (la completa Claude Code al cerrar cada subtarea)

<!-- Al cerrar, Claude Code escribe los pasos para el estudiante, con mucho detalle (D-96): la tarea frecuente de la app de punta a punta con cada
rol, cada tipo de pantalla de la app (una lista con filtros y paginación, una ficha con «Más acciones», un formulario de cada tipo de confirmación,
una ventana), a 1366 y a 360 px, con teclado y sin JavaScript. En UI-17e y UI-17f, el paso de «navegador real» de los portales (ventana privada,
enviar hasta el final). Antes de los pasos van las tres listas: Verifiqué, Lo cubre una prueba y No pude verificar. -->

## Cierre (la completa Claude Code al cerrar cada subtarea)

<!-- Al cerrar, Claude Code suma: la tabla de pantallas como quedó, los textos de vistas y servicios que cambió, las pruebas actualizadas, las líneas
de la red de pantallas que cambiaron y lo que quedó distinto de lo escrito (para docs/temas_abiertos.md). -->
