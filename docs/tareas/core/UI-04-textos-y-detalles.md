# UI-04 · Textos y detalles visuales: nombres legibles, «usted» para el cliente y el proveedor, dinero, avatar, órdenes y paginación (D-109, tanda 2b)

Estado: pendiente | App: core (toca plantillas, correos y filtros de `maestros`, `iot`, `produccion`, `comercial` y `compras`) | Rama: feature/ui-04-textos-y-detalles | Ronda: —

Depende de: UI-02 (red de pantallas). Puede ir antes o después de UI-03, pero no en paralelo con ella (tocan las mismas plantillas;
`docs/patrones/trabajo_en_paralelo.md`).

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso
paso por paso. Si algo que necesitás no está en «Leer», frená (L9).

**Esta tarea no cambia lo que el sistema hace.** Rige la regla de no romper de D-109 (punto 2). Tres riesgos concretos de esta tarea:

- **Correos:** muchas pruebas leen `mail.outbox` y afirman textos. Cada cambio de un correo se busca en las pruebas y se actualiza ahí.
- **Paginación:** cada lista arma sus enlaces conservando los filtros. El parcial común **recibe** las URL ya armadas por la vista
  y no cambia cómo se arman ni el nombre del parámetro de página.
- **Niveles de las apps (A1):** `compras` y `comercial` no se importan entre sí; un filtro se toma de la misma app o de una de nivel
  menor.

## Hallazgos incluidos

| ID | Qué |
|---|---|
| UX-06 | «hoja_verde» y tópicos técnicos como nombre de equipo |
| UX-14 | «Quitar» transportista con el verde de la acción principal |
| UX-16 | Dos anchos de contenido en el Panel de control |
| UX-17 | «Operás como … con la cuenta …» repetido |
| UX-18 | «20000 lux» sin separador |
| UX-19 | Textos de búsqueda cortados |
| UX-20 | Mismo ícono para Comercial y Pagos a proveedores |
| UX-22 | Avatar con la sigla del rol |
| UX-25 | Usted y vos mezclados en los portales |
| UX-29 | Código de orden cortado y botones apilados |
| UX-31 | Detalles de la ficha de solicitud |
| UX-32 | Jerarquía de botones de «Ver resumen» |
| UX-33 | Planificado como texto de ejemplo en Concretar siembra |
| UX-34 | «$49500,00» en los correos |
| UX-36 | Tres formatos de paginación |

El detalle de cada uno (dónde, qué se ve, causa y propuesta) está en `docs/revision_interfaz_2026-11-27.md`.

## Leer

- Decisiones: D-109 (puntos 2, 3, 7 y 12), D-29, D-47, D-61; D-65 y D-88 (enlaces del cliente y del proveedor: qué no se toca), D-70 (el identificador de los equipos no se toca)
- Revisión: `docs/revision_interfaz_2026-11-27.md` (las filas de arriba)
- Reglas: .claude/rules/interfaz.md, .claude/rules/pruebas.md; patrones docs/patrones/verificacion_a_mano.md,
  docs/patrones/enlace_del_cliente.md y docs/patrones/enlace_del_proveedor.md (solo para saber qué no cambiar)
- Código: `core/templates/core/_avatar.html`, `core/context_processors.py`, `core/menu.py`, `core/templatetags/` (filtros `sigla` e
  íconos), `core/templates/core/inicio.html`, los filtros `pesos` de `comercial`, `contabilidad` e `inventario`, las plantillas y
  correos que nombra cada paso.

## Límites

- Crea modelos: ninguno. Migraciones: ninguna.
- Permitido fuera de `core`: las plantillas, los correos `.txt` y los filtros de plantilla nombrados en los pasos; en los servicios
  del paso 5, solo el texto de los mensajes que leen el cliente o el proveedor y los asuntos de sus correos; textos de avisos
  en vistas (`messages`), nunca la lógica de la vista; `demo/tests/datos/pantallas_esperadas.json` si cambia el código de alguna
  pantalla (no debería); las pruebas que afirmen lo que cambia.
- Dependencias nuevas: ninguna.
- Fuera de alcance: mostrar u ocultar partes del portal del cliente (UI-07); unificar los cinco formateadores de pesos (UI-08): acá
  solo se usan los que ya existen.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Nombres legibles (UX-06).** Perfil familiar con su etiqueta (`get_…_display` o la de la opción): «Hoja verde», no «hoja_verde».
   Grep de dónde se muestra el perfil familiar crudo. Equipos de IoT en la ficha del invernadero y en Monitoreo: nombre por tipo y
   sector («Sensor de humedad · Maduración N1»); el identificador queda como dato secundario en la ficha del equipo y en Hardware (el
   Técnico lo necesita). **El identificador no se cambia en ningún dato ni en ninguna URL**: es lo que manda el nodo (D-70).
2. **Panel de control (UX-16 y UX-17).** Un solo ancho de contenido. «Operás como … con la cuenta …» sale; si querés, dejá solo el
   rol cuando la cuenta tiene cuentas vinculadas (ahí sí aporta). Grep de pruebas que afirmen «Operás como».
3. **Detalles visuales (UX-14, UX-18, UX-19, UX-20, UX-29, UX-31, UX-32 y UX-33).**
   - «Quitar» transportista: el estilo de acción secundaria de peligro que ya usa «Dar de baja».
   - Números de IoT con separador de miles siempre (usá el filtro que ya formatea «20.000»).
   - `placeholder` cortos: «Nombre o email», «Descripción o número».
   - Ícono propio para Pagos a proveedores en `core/menu.py` (uno de `core/templatetags/iconos.py`; si no hay uno adecuado,
     agregalo con el mismo formato).
   - Códigos de documento sin corte de línea (`white-space:nowrap` en la celda o en una clase común). Acciones de cada fila de
     Órdenes: la principal visible («Ver») y las demás en el menú «Más» de Diseño v2, si ya existe el componente; si no existe, solo
     el `nowrap` y anotalo en `docs/temas_abiertos.md`.
   - Ficha de solicitud: separador entre el código y el estado de la entrega; espacio que no corta entre «$» y el importe (en el
     filtro que arma el texto); la advertencia de multa se muestra solo cuando está elegido «aceptar» (con JavaScript; sin él queda
     como hoy, visible).
   - Botones: el que avanza («Ver resumen», «Revisar…») es `btn-primary` y va al final del formulario; en Nuevo pedido, el de
     arriba sale (o pasá su `value` exacto al de abajo si las pruebas lo usan: **el `name` y el `value` del botón no cambian**).
   - Concretar siembra: en vez de `placeholder` con el planificado, la ayuda «Vacío: 200 (lo planificado)». El comportamiento con el
     campo vacío no cambia.
4. **Avatar (UX-22, D-109 punto 12).** `_avatar.html` muestra las iniciales de la persona (primera letra del nombre y del apellido,
   en mayúscula) cuando no tiene foto. Hacelo con un filtro nuevo en `core` (`iniciales`), con la sigla del rol como respaldo si la
   cuenta no tiene nombre. **No quites `sigla` del contexto ni el filtro `sigla`**: Grep de todos sus usos.
5. **«Usted» para el cliente y el proveedor (UX-25, D-109 punto 7).** Los portales ya usan «usted»; se corrige lo que quedó en vos:
   - Los mensajes de error de los portales. Algunos los arma el servicio, como «Indicá si recibiste la entrega.» en
     `comercial/servicios/confirmacion.py`, que pasa a «Indique si recibió la entrega.». Buscá con Grep todos los mensajes que esos
     servicios devuelven al portal del cliente (`confirmacion.py`, `faltantes.py` para la decisión ante un faltante) y al del proveedor
     (`compras/servicios/cotizaciones.py` y los demás que use su vista). **Solo cambia el texto del mensaje:** el código del error
     (`respuesta_obligatoria`, etc.), el campo al que va y la condición quedan iguales.
   - Los correos al cliente (`comercial/templates/comercial/correos/*.txt`) y al proveedor (`compras/templates/compras/correo/*.txt`):
     asunto y cuerpo en «usted» («Confirme que la recibió», «Si tiene dudas, escríbale a su vendedor»). Los asuntos están en los
     servicios (por ejemplo, el diccionario de asuntos de `comercial/servicios/comprobantes.py`): Grep de cada envío.
   - Antes de cambiar, confirmá que cada correo es para el cliente o el proveedor; uno que reciba una cuenta del sistema queda en voseo.
   Lo que leen las cuentas del sistema no cambia. Ni el token, ni el flujo, ni los nombres de campos (D-65, D-88). Las pruebas que
   afirmen estos textos (por ejemplo, `comercial/tests/test_confirmacion_vistas.py`, que busca «Indicá si recibiste la entrega.») se
   actualizan en el mismo PR.
6. **Dinero en los correos (UX-34).** `${{ … }}` en `comercial/templates/comercial/correos/*.txt` pasa al filtro `pesos` de
   `comercial`; en `compras/templates/compras/correo/pago.txt`, al de `contabilidad` (nivel 2; A1). Mirá antes qué tipo de valor
   llega a cada correo (un `Decimal` o un texto ya formateado): si llega texto, formateá en la vista o el servicio que arma el
   contexto del correo, sin cambiar el monto. Pruebas: el correo dice «$ 49.500,00».
7. **Paginación (UX-36).** Un parcial `core/templates/core/_paginacion.html` con un solo texto: «Página 2 de 4 · 153 clientes» (el
   sustantivo lo pasa cada lista) y los enlaces «‹ Anterior» y «Siguiente ›». Recibe el objeto de página y las URL de la anterior y la
   siguiente **ya armadas por cada pantalla como hoy**. Grep de todas las paginaciones (`page`, `pagina`, `Página`, `Siguiente`) y
   listalas en el plan; reemplazá solo el marcado.
8. Red de pantallas entera, comando de pruebas y M1 a M4.

## Hecho cuando

- Ningún valor guardado se ve con su clave; los equipos se nombran por tipo y sector.
- Los portales, sus mensajes de error y los correos al cliente y al proveedor usan «usted»; los correos muestran «$ 1.500,50».
- El avatar sin foto muestra las iniciales.
- Todas las listas paginadas usan el mismo parcial y conservan sus filtros al cambiar de página (prueba por lista: página 2 con un
  filtro activo conserva el filtro).
- La red de pantallas pasa con la misma línea de base.
- Comando de pruebas: python manage.py test --parallel --exclude-tag concurrencia --exclude-tag migracion

## Verificación a mano (la completa Claude Code al cerrar)

**Antes de empezar.** Rama `feature/ui-04-textos-y-detalles` (con `main` integrado). `python manage.py migrate` (esta tarea no tiene migración) y `python manage.py runserver`; abrí `http://localhost:8000/`. Con `CORREO_CONSOLA=1` en tu `.env` los correos salen en la terminal del servidor. No hay datos cargados: creá a mano lo mínimo (los datos y las cuentas de la demo solo existen en la base `infoponia_demo`; nunca corras `cargar_demo` contra la base real). Hace falta: la cuenta del Gerente y un Agrónomo con nombre y apellido (por ejemplo «Laura Benítez»), un invernadero con un sector, un cultivo y una variedad de perfil «Hoja verde», un Sistema IoT con un sensor de humedad (identificador `norte/sectorA/humedad`) y un actuador «Ventilador» asignados a ese sector, un cliente con correo, y una compra-venta y un suministro con una entrega concretada para tener un comprobante. Para los pasos del portal usá una **ventana privada** (sin sesión).

1. **Panel de control (Gerente).** Entrá a «Panel de control». Tiene que verse el título y **ninguna** línea «Operás como … con la cuenta …». El título y las secciones de abajo tienen el mismo ancho. *Lo cubren* `test_flujo_principal_inicia_sesion_y_llega_al_inicio` y el recorrido; el ancho es de un navegador.
2. **Cuentas vinculadas.** Vinculá dos cuentas tuyas (Mi perfil) y cambiá de una a otra desde el menú de cuenta. Después del cambio, el Panel de control dice «Operás como **Vendedor**.» (solo el rol). *Lo cubre* `test_seg09_cambiar_de_cuenta_genera_sesion_nueva_y_llega_al_inicio`.
3. **Avatar.** En el encabezado, con la cuenta sin foto, el círculo muestra las **iniciales** («LB»), no «GER». Abrí Mi perfil y la ficha de un usuario: lo mismo. Subí una foto: se ve la foto; quitala: vuelven las iniciales. Las cuentas vinculadas del menú de cuenta siguen con la sigla del rol. *Lo cubre* `test_ui04_avatar`.
4. **Menú lateral.** «Pagos a proveedores» (como Gerente o Contador) tiene un ícono de tarjeta, distinto del carrito de «Comercial».
5. **Perfil familiar y equipos.** Producción → ficha del invernadero → «Sectores»: la tarjeta dice «Perfil familiar: **Hoja verde**» (no «hoja_verde») cuando el sector tiene plantas. Los equipos dicen «Sensor de humedad · Sector A» y «Ventilador · Sector A», sin `norte/sectorA/humedad`; al tocar uno se abre su ficha, que sí muestra el identificador. *Lo cubren* `test_la_tarjeta_del_sector_muestra_el_equipo_con_su_enlace` y `test_sectores_vistas`.
6. **Monitoreo.** IoT → Monitoreo: la tarjeta del sensor dice «Sensor de humedad» con el sector al lado; el identificador aparece al **posar el mouse**. La tabla de actuadores dice «Ventilador» y, debajo, el sector. Los números del «Umbral efectivo» llevan separador de miles («20.000 lux»); en la ficha de un equipo, la «Calibración» también («0,00 a 100.000,00 lux»). Con dos sensores del mismo tipo en el mismo sector las tarjetas se ven iguales: es un límite conocido (ver «Cierre»).
7. **«Quitar» transportista.** Ficha del invernadero → Logística: «Quitar» es un botón con borde y texto **rojos** sobre blanco (como «Dar de baja»), no verde sólido. Abre su ventana de confirmación como antes.
8. **Buscadores.** Usuarios y seguridad: el campo dice «Nombre o email» y se ve entero (a 1366 px y a 360 px). Contabilidad → Libro: «Descripción o número». Escribí algo y buscá: filtran como antes.
9. **Órdenes.** Producción → Órdenes (con una cosecha creada por un Agrónomo): el código («OT-0004») no se parte en dos líneas, ni a 1366 px ni a 360 px. Cada fila tiene «Ver» a la vista; en las cosechas del Agrónomo, un botón «⋯» abre el menú «Más» con «Modificar» y «Cancelar» (en rojo). Probalo con teclado (Tab, Enter, Escape) y sin JavaScript. Como Gerente no aparece el menú. *Lo cubre* `test_regla_la_lista_filtrada_por_cosecha_…`.
10. **Ficha de solicitud (Gerente).** Comercial → Solicitudes → una pendiente. «La entrega» dice «OT-0008 · Concretada el …» y los importes («$ 500,00 a cobrar») no se parten entre «$» y el número, ni a 360 px. **Con JavaScript:** la advertencia roja de multa (si aceptar superaría los incumplimientos tolerados) **no** se ve hasta elegir «Hubo incumplimiento (aceptar)» y desaparece al elegir «rechazar». **Sin JavaScript** (desactivalo en F12) se ve siempre, como antes. *No lo cubre una prueba (es JavaScript).*
11. **Botones «Ver resumen».** En Nueva siembra, Nueva transición, Registrar merma, Aplicación, Fuera de servicio, Lote existente, Planificar cosecha y Concretar siembra, «Ver resumen» es el botón verde sólido. Al tocarlo y ver el resumen, pasa a secundario y aparece «Confirmar…» en verde. «Nuevo pedido» de Compras **no** cambió: Enter dentro de un campo sigue revisando el pedido.
12. **Concretar siembra.** Bajo cada sector: «Vacío: 200 (lo planificado)» como ayuda, y el campo vacío (sin número gris adentro). Dejalo vacío y tocá «Ver resumen»: toma 200, como siempre.
13. **Paginación.** En una lista con más de una página (por ejemplo Clientes con 51 clientes), filtrá y andá a la página 2: el texto es «Página 2 de N · M clientes», con «‹ Anterior» y «Siguiente ›» como botones secundarios, y los filtros siguen puestos. Probalo en Clientes, Cobranza (cobros), Compra-ventas, Suministros, Entregas, Solicitudes, Libro, Auditoría, Comandos y Mantenimiento de IoT y Bitácora. Con una sola página no hay paginación (Auditoría, Comandos y Mantenimiento dicen solo «N registros/comandos/órdenes»). A 360 px los botones caben sin cortarse. *Lo cubren* `test_paginacion_comun` y las pruebas de cada lista.
14. **Correos al cliente (consola).** Concretá una entrega de un suministro de un cliente con correo y mirá la terminal: asunto «Comprobante de **su** entrega …: confirme que la recibió», cuerpo en «usted» («Confirme que la recibió…», «Si tiene dudas, escríbale a su vendedor: …») y el dinero como «$ 49.500,00» («a $ 100,00 = $ 1.000,00»). Probá también un correo de cancelación, de cobro y de faltante: ninguno dice «tu», «vos» ni «tenés». *Lo cubren* `test_trato_usted` y las pruebas de cada correo.
15. **Navegador real — portal del cliente.** Copiá de la terminal el enlace `…/cliente/<token>/` del correo de «confirme que la recibió» y abrilo en una **ventana privada**. Las pantallas hablan de «usted». Enviá sin elegir nada: el error dice «Indique si recibió la entrega.». Elegí «Tengo quejas» sin agregar ninguna: «Agregue al menos una queja o indique que recibió la entrega y está conforme.». Elegí «No recibí» sin motivo: «Cuéntenos qué pasó: el motivo es obligatorio.». Después completá y enviá **hasta el final**; reabrí el enlace: dice que ya se usó. Si aparece «Prohibido (403)» o «Verificación CSRF fallida», o un error en la consola (F12), avisá: lo más probable es un encabezado que el cliente de Django no ve.
16. **Navegador real — decisión de faltante.** Con una compra-venta «pendiente de decisión», abrí el enlace del cliente en ventana privada y enviá sin elegir: «Falta decidir qué se hace con …». Confirmá la decisión hasta el final. Como Vendedor («Registrar decisión de faltante») el mensaje es el mismo (sin «usted» ni «vos»).
17. **Navegador real — portal del proveedor.** Con un pedido de cotización a un proveedor con correo, abrí el enlace de la invitación (ventana privada) y escribí «abc» en una cantidad: «Ingrese una cantidad válida.». Completá y enviá hasta el final: «Recibimos su cotización…». El correo de pago al proveedor dice «$ 49.500,00» si pagás una orden de ese monto.
18. **Roles.** Capataz: el avatar muestra sus iniciales, no hay menú lateral, y `/usuarios/`, `/auditoria/` y `/contabilidad/` dan 403. Contador: avatar con iniciales y «Pagos a proveedores» en el menú. *Lo cubre* `test_recorrido_textos_y_detalles`.
19. **Opcional — sin JavaScript y en el celular.** Con JavaScript desactivado: las listas paginan por enlace común, el menú «Más» de Órdenes se abre (es un `<details>`) y la advertencia de multa queda visible. A 360 px, repasá Órdenes, la ficha de solicitud, una lista paginada y el Panel de control: nada se corta ni desborda.

## Cierre (la completa Claude Code al cerrar)

**Qué se hizo** (D-109, tanda 2b; sin modelos, sin migraciones y sin dependencias):
- **Paso 1 (UX-06).** «Perfil familiar: Hoja verde» (filtro nuevo `perfil_legible` en `maestros/templatetags/formato_maestros.py`, que solo traduce claves). Equipos de IoT por tipo y sector en la ficha del invernadero (`iot/servicios/hardware.py`, solo el texto) y en Monitoreo; el identificador queda en el `title`, en la ficha del equipo y en Hardware. El estado de las órdenes ya mostraba su etiqueta.
- **Paso 2 (UX-16, UX-17).** Un solo ancho en el Panel de control (también en las cuatro secciones que usaban `narrow`); sin «con la cuenta …»; con cuentas vinculadas queda «Operás como **Rol**.».
- **Paso 3.** UX-14 «Quitar» como `btn btn-danger btn-sm`; UX-18 `floatformat:"-2g"` en Monitoreo y `"2g"` en la calibración; UX-19 placeholders «Nombre o email» y «Descripción o número» (el `aria-label` conserva el texto completo); UX-20 ícono `card`; UX-29 `nowrap` en los códigos de documento de 12 tablas y menú «Más» en las filas de Órdenes; UX-31 separador, importes con `nowrap` y advertencia de multa con `solicitud.js`; UX-32 «Ver resumen» primario hasta que hay resumen (12 formularios); UX-33 ayuda «Vacío: N (lo planificado)» en Concretar siembra.
- **Paso 4 (UX-22).** Filtro `iniciales` y `_avatar.html`; `sigla` sigue en el contexto y como filtro.
- **Paso 5 (UX-25).** «Usted» en los 18 correos de `comercial`, en los asuntos de siete servicios y en los mensajes de error del portal del cliente y del proveedor; frase impersonal en la decisión de faltante (la leen el cliente y el Vendedor). Los avisos al Vendedor y las cuentas del sistema siguen en voseo. Ningún código de error, campo o condición cambió.
- **Paso 6 (UX-34).** `|pesos` en los tres correos de comprobante de `comercial` y en el pago de `compras` (filtro de `contabilidad`, A1).
- **Paso 7 (UX-36).** `core/_paginacion.html` en las 13 paginaciones; el parámetro sigue siendo `pagina`.

**Pruebas.** Antes de integrar `main`: `core`, `comercial`, `compras`, `contabilidad`, `inventario`, `iot`, `maestros`, `produccion` y `demo` completos con `--parallel --exclude-tag concurrencia --exclude-tag migracion`: **11.935 OK** (incluye la red de pantallas, sin tocar `pantallas_esperadas.json`). Con `main` (#123, `/salud/`) integrado: `core` y `demo` **1.092 OK**; las otras siete apps **10.859 OK**. No corrí las etiquetas `concurrencia` ni `migracion` (la tarea no toca bloqueos ni migraciones).
Pruebas nuevas: `core/tests/test_ui04_avatar.py`, `maestros/tests/test_formato_maestros.py`, `demo/tests/test_trato_usted.py`, `demo/tests/test_paginacion_comun.py`, `demo/tests/test_recorrido_textos_y_detalles.py`, y una prueba en `compras/tests/test_cmp_env_cot.py` y otra en `produccion/tests/test_eventos_vistas.py`.

**Pruebas existentes que se actualizaron** (D-109 punto 2; ninguna se borró ni se debilitó): asuntos y cuerpos de correos al cliente, de «tu/tenés/vos» a «su/tiene/usted» (`test_com_anl_rsc`, `test_com_asg_trp`, `test_com_cnc_ent`, `test_com_cnf_ent`, `test_com_cnl_cvt`, `test_com_evl_dsc`, `test_com_mod_sum`, `test_com_pct_sum`, `test_com_pnf_ent`, `test_com_reg_cvt`, `test_com_rsc_sum`, `test_com_rsv_qja`, `test_com_rsv_sum`, `test_resolucion_vistas` y seis recorridos de `comercial`); asuntos agregados en `test_enlaces`, `test_com_dcd_flt` y `test_prod_asg_cam`; mensajes del portal (`test_confirmacion_vistas`, `test_faltantes_vistas`, `test_recorrido_faltantes`, `test_ui06_llevar_vista`); «$5000,00» → «$ 5.000,00» (`test_com_cnc_ent`) y «300.00» → «$ 300,00» (`test_cmp_reg_pag`); «Operás como … con la cuenta …» (`test_usr_ini_ses`, `test_usr_vnc_cta`); la paginación («Registros 1 a 25 de 28» → «Página 1 de 2 · 28 registros» en `test_aud_cns_reg`; «página 1 de 2» → «Página 1 de 2 ·» en `test_libro_vistas`); el equipo del sector (`test_registrantes_maestros`) y la tarjeta (`test_sectores_vistas`, que ahora envía la clave real `hoja_verde`); Monitoreo (`test_ui07_monitoreo`, `test_recorrido_monitoreo_por_variable`); `placeholder="40"` → ayuda (`test_produccion_vistas`); el importe con `nowrap` (`test_solicitudes_vistas`).

**Decisiones.** Ninguna nueva. El control de voseo de `test_trato_usted` usa una lista de palabras que salió de un barrido: 59 candidatos únicos; el voseo real hacia cliente y proveedor eran 21 formas, más «recibiste» y «reconocés» que el barrido por terminación no ve (el resto, falsos positivos o voseo hacia el Vendedor, que se queda).

**Pantallas: lo que se corrigió del prototipo (D-61).**
- *Órdenes:* tenía hasta tres botones por fila; ahora «Ver» y un menú «Más» (el componente ya existía en sectores). Pide: UX-29.
- *Concretar siembra:* el planificado era un `placeholder`; ahora es una ayuda asociada al campo con `aria-describedby`. Pide: UX-33.
- *Panel de control:* se mantiene el rol cuando hay cuentas vinculadas (SEG-09).
- *Monitoreo:* los actuadores muestran el sector (`select_related("sector")` en la consulta; el número de consultas no cambia).
- *Buscadores:* el `aria-label` conserva el texto completo que el `placeholder` ya no tiene.

**Lo que se implementó distinto de lo escrito** (para `docs/temas_abiertos.md`):
1. **Paso 7:** el parcial recibe `base` (los filtros, como ya hacía `contabilidad/_paginacion.html`) y no las URL ya armadas: es más simple que armar la URL con `with`/`add`. Un solo estilo de enlace, `btn btn-ghost btn-sm`: **cambian de aspecto** las listas de `comercial` (Clientes, Cobranza, Compra-ventas, Entregas, Solicitudes, Suministros y su calendario), que usaban un enlace de texto. Con una sola página el parcial no se ve, salvo en Auditoría, Comandos y Mantenimiento (`siempre`), que ya mostraban su total.
2. **UX-31:** el espacio que no corta no se puso en el filtro `pesos` (unas 40 pruebas buscan «$ 1.500,50»): los importes de la ficha van en `<span class="nowrap">`. Pendiente para UI-08.
3. **UX-32:** el botón oculto «Revisar pedido» de Nuevo pedido no se tocó (es lo que hace que Enter revise el pedido).
4. **UX-20:** «Pagos a proveedores» se registra en `compras/apps.py`, no en `core/menu.py`.
5. **Archivos fuera de «Permitido» aprobados en el plan:** `compras/apps.py`, `core/forms.py` y `contabilidad/forms.py` (placeholders), `iot/servicios/hardware.py` y `monitoreo.py`, `faltantes.py`/`confirmacion.py`/`cotizaciones.py` y los asuntos de siete servicios (solo texto), `core/static/core/css/infoponia.css` (reglas `.menu a` y `.kb > summary`, repetidas de `sectores.css`: UI-08 las unifica) y `core/templatetags/iconos.py`.
6. **Avatar:** las cuentas vinculadas (menú de cuenta, Mi perfil y ficha de usuario) siguen con la sigla del rol; la tarea no las nombraba.
7. «Ingresá una cantidad válida.» de `inventario/unidades.py` se reemplaza solo en `cotizaciones.py`; `inventario` no se tocó.
8. **Pendientes que no entraban:** Concretar transición sigue con el planificado en `placeholder` (UX-33 nombra solo la siembra); en Monitoreo, dos sensores del mismo tipo y sector se ven iguales (el identificador está en el `title`).

**Verifiqué:** el recorrido `RecorridoDeTextosYDetallesTests` (Gerente, Capataz, Contador y un rol sin acceso, sobre la demo) y la red de pantallas completa con la misma línea de base. No hay migración, así que no corresponde `sqlmigrate`.
**Lo cubre una prueba:** las pruebas nuevas de arriba; además `test_trato_usted` (voseo en correos, portales y asuntos), `test_paginacion_comun` (las 13 listas) y las de cada servicio.
**No pude verificar:** el aspecto a 360 y 1366 px, el menú «Más», los botones y el avatar; el JavaScript de la advertencia de multa; los portales del cliente y del proveedor con CSRF y `Origin` reales; el envío real de correo. Todo eso está en la «Verificación a mano».
