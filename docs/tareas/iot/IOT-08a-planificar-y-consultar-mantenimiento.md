# IOT-08a · Planificar y consultar mantenimientos técnicos

Estado: pendiente | App: iot (y una migración en core) | Rama: feature/iot-08a-planificar-mantenimiento | Ronda: IoT 2 · Mantenimiento técnico

Depende de: **IOT-07** (`MantenimientoTecnico`, la cancelación desde la ficha, el traspaso y la sección del Inicio del Técnico), **COM-05a2**
(`produccion.servicios.reservas`) y **COM-04a** (la restricción de `ReservaInsumo` con una activa por orden e insumo). Todas están mergeadas
en `main` (d6b773a); si alguna no está, frená.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo
que necesitás no está en «Leer», frená (L9). No hay prototipo de estas pantallas: diseñalas con los componentes de `iot` y anotá en el
«Cierre» lo que decidiste (D-61).

**Qué resuelve.** Hoy la única orden de mantenimiento es la automática del comando fallido (D-73). Con esta tarea, el Agrónomo (o el
Gerente, si el invernadero no tiene Agrónomo activo) **planifica** un mantenimiento sobre uno o varios equipos, para el Técnico del
invernadero, con repuestos reservados y, si quiere, sacando de servicio los equipos; y todos **ven** las órdenes en una pestaña nueva del IoT
y en la ficha de cada orden. Concretarlas es de IOT-08b.

## Casos de uso incluidos

| Código | Caso de uso | Extracto | Marcas |
|---|---|---|---|
| IOT-PNF-MNT | Planificar Mantenimiento Técnico (todo) | docs/casos_de_uso/iot/mantenimiento_manual.md | v0.1, aprobada (D-111) |
| IOT-CNS-MNT | Consultar Mantenimientos (todo, salvo lo de una orden concretada y el botón «Concretar», que suma IOT-08b) | docs/casos_de_uso/iot/mantenimiento_manual.md | v0.1, aprobada (D-111) |
| PROD-CNL-ORD | Cancelar orden, para un mantenimiento, **también desde la ficha de la orden** (el mismo servicio de IOT-07) | docs/casos_de_uso/iot/mantenimiento_automatico.md | Enmienda D-79 punto 1 (D-111 punto 16) |

## Leer

- Casos de uso:
  - `docs/casos_de_uso/iot/mantenimiento_manual.md`: IOT-PNF-MNT e IOT-CNS-MNT completos y, de «Cómo se aplica», «Modelo y migraciones»
    (la fila de IOT-08a), «Servicios» (la parte de IOT-08a), «Pantallas» (las filas de 08a), «Lo que cambia de IOT-07» (el Inicio) y «Lo que
    usa de otras apps»;
  - `docs/casos_de_uso/iot/mantenimiento_automatico.md`: «Lecturas», «Cancelar la orden desde la ficha», «El Inicio del Técnico» y «Lo que
    no tiene que cambiar en `produccion`»;
  - de `docs/casos_de_uso/iot/hardware.md`: la regla 6 de IOT-CNS-HDW, la regla 8 de IOT-ALT-HDW (el insumo del equipo) y, de «Cómo se
    aplica», «Consulta (CNS)».
- Modelo: docs/modelo/iot.md («MantenimientoTecnico», «Hardware»); docs/modelo/produccion.md («OrdenTrabajo», «ReservaInsumo»).
- Decisiones: **D-111**, D-79, D-73, D-53 (puntos 5 y 6), D-66 (punto 8), D-36, D-37, D-44, D-61, D-109 (punto 2).
- API: docs/api/produccion.md (secciones 1, 2 y 9: `siguiente_numero`, `reservas.reservar`); docs/api/stock.md (`disponible_para_planificar`,
  orden de bloqueo); docs/api/alertas.md (`bloquear_invernadero_para_alertas`); docs/api/notificaciones.md.
- Patrones: docs/patrones/bloqueos.md (en particular «IoT: mantenimiento manual»), docs/patrones/stock.md (sección 5),
  docs/patrones/auditoria.md, docs/patrones/verificacion_a_mano.md.
- Reglas: .claude/rules/pruebas.md, .claude/rules/interfaz.md.
- Código a leer: `iot/servicios/mantenimiento.py` (`crear_orden_automatica`, `cancelar_mantenimiento`, `mantenimientos_del_equipo`,
  `seccion_de_mantenimientos`), `iot/servicios/hardware.py` (`tiene_comando_pendiente`, la ficha del equipo, `_auditar_cambio_de_estado`),
  `iot/servicios/sistemas.py` (`_exigir_operador`, `_error_de_alcance`), `iot/alcance.py`, `iot/views_hardware.py` y sus plantillas
  (`iot/templates/iot/hardware/`), `iot/templates/iot/_pestanas.html`, `iot/templates/iot/_inicio_mantenimientos.html`;
  `produccion/servicios/siembras.py` (`planificar_siembra`: cómo valida contra el stock libre después de bloquear y crea las reservas) y
  `produccion/servicios/reservas.py`.

## Límites

- Crea modelos: ninguno (usa `MantenimientoTecnico` y `ReservaInsumo` como están).
- Migraciones: `core` `00NN_accion_planificacion_mantenimiento` (la siguiente libre; solo `choices`). Ninguna en `iot`, `produccion` ni de
  datos.
- Permitido fuera de la app:
  - `core/models.py`: la acción `PLANIFICACION_MANTENIMIENTO`, en `ACCIONES_DE_NEGOCIO` y las etiquetas de sus `datos` (patrón de
    auditoría), con su migración;
  - nada más de `produccion`, `inventario` ni `maestros`: solo se llaman sus funciones públicas. Si falta algo, frená y avisá;
  - al cerrar (M3), los textos de `docs/tareas/README.md`, `docs/estado.md`, `docs/casos_de_uso/iot/mantenimiento_manual.md` (si
    corregiste algo, con la marca «corregido el dd/mm/aaaa») y la sección de la tarea en `docs/revisiones_pendientes.md`.
- Dependencias nuevas: ninguna.
- Fuera de alcance: concretar (IOT-08b); modificar una orden (D-111, punto 7); la orden de trabajo genérica (límite conocido); mostrar
  mantenimientos en la bandeja del Capataz o en las listas de `produccion` (D-79, punto 1); cambios a la orden automática.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Acción de auditoría y migración de `core`.** Prueba: la que ya exige que toda acción de negocio tenga etiqueta sigue pasando.
2. **Lecturas** (`datos_para_planificar`, `propuesta_de_reemplazo`, `lista_de_mantenimientos`, `ficha_de_mantenimiento`). Pruebas
   (`iot/tests/test_iot_cns_mnt.py`, `IotCnsMntServicioTests`):
   - alcance: el Agrónomo, sus invernaderos; el Gerente, todos; el Técnico, solo la ficha de sus órdenes; otro rol, `PermissionDenied`;
   - el orden de la lista (regla 2) y el filtro por estado; una orden automática y una planificada se distinguen;
   - los equipos que se pueden incluir (regla 4): no los dados de baja ni los que están en otra orden «a realizar»;
   - los repuestos (regla 6): solo de la categoría, habilitados y activos, con el libre;
   - la propuesta de reemplazo con dos equipos del mismo insumo y con uno cuyo insumo no está habilitado;
   - sin consultas por fila (`assertNumQueries` con 1 y con 5 órdenes, y con 1 y 5 equipos).
3. **Planificar** (`resumir_planificacion`, `planificar_mantenimiento`). Pruebas (`iot/tests/test_iot_pnf_mnt.py`,
   `IotPnfMntServicioTests`): cada postcondición (a a e, con cada campo de la orden, el Agrónomo nulo si planifica el Gerente, las reservas
   con su fecha), cada extensión (2a, 2b, 2c, 5a con cada regla de la 2, 5b, 5c, 5d, 7a), las reglas 4 a 7 (calibración con un actuador,
   reemplazo sin repuestos, repuesto de otra categoría, repetido, cantidad 0, «Sacar de servicio» con un sensor activo, uno ya fuera de
   servicio y el nodo) y todo o nada (un fallo forzado en el aviso no deja ni la orden ni las reservas ni el cambio de estado). Además:
   - la orden automática no cambia: corré **todas** las de `test_iot_rsv_cmd_mantenimiento.py`, y sumá una en la que un actuador ya está
     en una orden **planificada** «a realizar»: el comando fallido no crea otra (4b.4b);
   - cancelar una orden planificada (con `cancelar_mantenimiento`) cancela sus reservas y el equipo sacado de servicio **sigue** fuera de
     servicio (D-111, punto 5);
   - el traspaso del Técnico pasa también las planificadas.
4. **Concurrencia** (`iot/tests/test_mantenimiento_manual_concurrencia.py`, `IotPnfMntConcurrenciaTests`, `@tag("concurrencia")`):
   - dos planificaciones a la vez con el mismo equipo: una sola orden;
   - dos planificaciones a la vez que reservan el último stock libre del mismo repuesto: una pasa y la otra recibe `stock_insuficiente`;
   - planificar y cancelar otra orden del mismo equipo a la vez, sin *deadlock*.
5. **Pantallas** («Pantallas» del extracto, filas de 08a): la pestaña «Mantenimiento», planificar (con el resumen y los errores a la vista,
   UI-06), la ficha de la orden con «Cancelar orden», el botón y los enlaces de la ficha del equipo, y el enlace «Ver» en el Inicio del
   Técnico. Pruebas (`IotPnfMntVistaTests`, `IotCnsMntVistaTests`): permisos y alcance de cada URL; el Gerente con Agrónomo activo ve la
   lista sin «Planificar» y la ficha sin «Cancelar»; el flujo completo con HTMX y sin JavaScript; el redibujo de los repuestos al cambiar el
   tipo no valida (INV-02); textos visibles sin códigos de tareas ni de casos de uso (D-109).
6. **Recorrido** (`iot/tests/test_recorrido_planificar_mantenimiento.py`, D-96): el Agrónomo planifica un reemplazo con un repuesto y
   sacando de servicio un sensor, lo ve en la lista y en la ficha, el Técnico lo ve en su Inicio y entra a la ficha, el Agrónomo lo cancela
   desde la ficha de la orden y el sensor sigue fuera de servicio; el Gerente de un invernadero sin Agrónomo activo planifica otro. Corré la
   red de pantallas (`demo/tests/test_red_de_pantallas.py`).

Si el tiempo apremia, lo último que se recorta es: el botón «Proponer un repuesto por equipo» (la propuesta se arma igual en el servidor al
elegir «Reemplazo»); se anota como disparador.

## Hecho cuando

- El Agrónomo y el Gerente sin Agrónomo activo planifican una orden con uno o varios equipos, con o sin repuestos y con o sin «Sacar de
  servicio», y el Técnico recibe el aviso.
- La pestaña «Mantenimiento» lista manuales y automáticas; la ficha muestra todo y permite cancelar a quien opera el IoT.
- Ninguna prueba de IOT-02 a IOT-07, de `produccion` ni de `inventario` cambia de resultado.
- Pruebas: `iot/tests/test_iot_pnf_mnt.py` (`IotPnfMntServicioTests` y `IotPnfMntVistaTests`), `iot/tests/test_iot_cns_mnt.py`
  (`IotCnsMntServicioTests` y `IotCnsMntVistaTests`), la de concurrencia y el recorrido.
- Comando de pruebas: python manage.py test iot.tests core.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion
  (y `iot.tests.test_mantenimiento_manual_concurrencia` con `--tag concurrencia`).

## Verificación a mano (la completa Claude Code al cerrar)

**Qué cubre ya una prueba (para que, si tenés poco tiempo, te concentres en lo que se ve y se siente):** el recorrido `iot/tests/test_recorrido_planificar_mantenimiento.py` hace con el cliente de Django todo el flujo (lista vacía, el cambio de tipo que propone el repuesto sin validar, el error, el resumen, planificar, la ficha, la lista, la ficha del equipo, el Inicio del Técnico, cancelar desde la ficha, volver a planificar, el Gerente con y sin Agrónomo activo). Las reglas sueltas las prueban `test_iot_pnf_mnt.py` y `test_iot_cns_mnt.py`. **Lo que solo ve un navegador** (el CSRF y `Origin`, el JavaScript de HTMX y de los desplegables, el foco, el aspecto y el celular) es lo que más hace falta mirar: pasos 3, 4, 5, 6, 17, 18, 19 y 20.

### Antes de empezar

1. Terminal con el entorno activo: `.venv\Scripts\Activate.ps1`. Hay **una migración nueva**, `core` 0055 (solo cambia las opciones de un campo, no toca datos): `python manage.py migrate`. Después, `python manage.py runserver` y abrí `http://127.0.0.1:8000/`.
2. Cuentas que ya usás (la contraseña de siempre; no la escribas en ningún archivo):
   - **Gerente**.
   - Un **Agrónomo** a cargo de «Norte» (en estos pasos, «Laura») y un **Técnico** asignado a «Norte» («Tomás Quiroga»).
   - Un **segundo Técnico** sin asignar («Nora Paz») y un **segundo Agrónomo** que no tenga «Norte».
   - Un **Capataz** (cualquiera).
3. **Datos a crear a mano**, en este orden (si algo ya existe, usalo):
   - Compras e Inventario: el insumo **«Relé 5 V»** en la categoría «Repuestos de hardware», unidad «unidad»; habilitalo en «Norte» (mínimo 0, precio de referencia 1500,00) y cargale **6 unidades** con un ajuste positivo («Carga inicial»). Otro insumo **«Fusible 10 A»** (misma categoría), habilitado en «Norte» **sin stock**.
   - IoT · Sistema IoT: el sistema de «Norte» registrado (nodo «Nodo Norte»).
   - IoT · Hardware, tres equipos en «Norte»: sensor `norte/temperatura` (variable Temperatura, calibración -10 a 60, insumo «Relé 5 V»), sensor `norte/humedad` (variable Humedad, 0 a 100, insumo «Fusible 10 A») y actuador `norte/ventilador` (tipo Ventilador, insumo «Relé 5 V»). Los tres «Activo», en «General».
   - Para los pasos 14 y 15: un invernadero **«Libre»** con **un Técnico asignado y un Gerente a cargo pero sin Agrónomo** (o con el Agrónomo dado de baja), con su sistema IoT y un sensor `libre/temperatura` (insumo «Relé 5 V»).
4. Una **ventana privada** con la sesión del Técnico («Tomás Quiroga»), abierta en el Inicio (`/`): es la que mira el paso 11.

### Pasos

1. **La pestaña (IOT-CNS-MNT regla 2).** Como Laura: menú IoT. Tiene que haber **siete pestañas**, con «Mantenimiento» entre «Hardware» y «Sistema IoT». Abrila: dice «Todavía no hay órdenes de mantenimiento en este invernadero.», arriba están los botones-filtro «Todas» (marcada), «A realizar», «Concretadas» y «Canceladas», y a la derecha el botón «Planificar mantenimiento».
2. **El formulario.** Tocá «Planificar mantenimiento». Tiene que decir «Invernadero Norte» y mostrar el Técnico «Tomás Quiroga»; los equipos agrupados en «Nodo central», «Sensores» y «Actuadores» (cada uno con su estado y su sector, «General»); tipo y prioridad sin elegir; la fecha programada con la de **hoy**; la descripción vacía; «Repuestos (opcional)»; y la casilla «Sacar de servicio los equipos ahora» **desmarcada**, con su ayuda debajo. Ningún error a la vista.
3. **Los errores, todos juntos (extensión 5a, UI-06).** Sin elegir nada, tocá «Ver resumen». Tienen que aparecer, cada uno junto a su campo: «Elegí al menos un equipo.», «Elegí el tipo de mantenimiento.», «Elegí la prioridad.» y «Describí el problema.»; la pantalla te lleva al primero y el foco queda ahí. No se creó nada (lo ves en «Mantenimiento»). Probá también, escribiendo la fecha a mano (o con JavaScript apagado), **la de ayer**: «La fecha programada no puede ser anterior a hoy.»
4. **El tipo «Reemplazo» no valida y propone (INV-02).** Tildá `norte/temperatura`, **dejá la prioridad y la descripción vacías** y elegí el tipo «Reemplazo». Solo se redibuja la parte de «Repuestos»: aparece una fila con «Relé 5 V · libres hoy: 6 unidad» y cantidad 1, y el botón «Proponer un repuesto por equipo». **No** tiene que aparecer ningún error, la pantalla no tiene que saltar ni perderse lo que tildaste.
5. **Agregar, quitar y proponer.** «Agregar repuesto» suma una fila vacía; «Quitar» saca la fila que tocás; ninguno de los dos muestra errores. Con una fila de «Fusible 10 A» y cantidad 1, «Proponer un repuesto por equipo» la reemplaza por la propuesta (el relé del sensor). Si un equipo tildado tiene un insumo que **no** está habilitado en «Norte» (probalo des-habilitando «Fusible 10 A» y tildando `norte/humedad`), «Proponer un repuesto por equipo» avisa «norte/humedad no tiene su repuesto habilitado en este invernadero…»; con el fusible habilitado, propone una unidad de cada insumo.
6. **El resumen (paso 5).** Elegí prioridad «Alta», escribí «El sensor de temperatura marca valores imposibles», marcá «Sacar de servicio los equipos ahora» y tocá «Ver resumen». Tiene que verse «Revisá la orden» con: Técnico «Tomás Quiroga», Tipo «Reemplazo», Prioridad «Alta», la fecha, los equipos, la descripción, «Relé 5 V: 1 unidad (libres para el dd/mm/aaaa: 6)» y, en «Sacar de servicio», «norte/temperatura: dejará de generar alertas». La pantalla te lleva al resumen. «Cambiar datos» vuelve al formulario con todo lo cargado; volvé a pedir el resumen.
7. **Confirmar.** «Planificar»: llegás a la ficha de la orden con el aviso verde «Se planificó la orden OT-NNNN para Tomás Quiroga.». La ficha dice: estado «A realizar», «Reemplazo», «Alta», «La planificó» Laura («Orden planificada»), el equipo `norte/temperatura` «Fuera de servicio», el repuesto «Relé 5 V · 1 unidad · Activa» y el botón «Cancelar orden».
8. **Los efectos.** (a) IoT · Hardware · `norte/temperatura`: «Fuera de servicio»; en su ficha, la sección «Órdenes de mantenimiento» tiene el código **enlazado** a la ficha de la orden y **no** ofrece «Planificar mantenimiento» (ya está en una orden). (b) Compras e Inventario · existencias de «Relé 5 V»: reservado 1, libre 5. (c) La campana de Tomás (otra ventana): «Nueva orden de mantenimiento OT-NNNN», detalle «Reemplazo de norte/temperatura en Norte, para el dd/mm/aaaa. Prioridad alta.». (d) Como Gerente, Auditoría: un registro «Planificación de mantenimiento», con «Tipo de mantenimiento: Reemplazo», «Equipos de la orden», «Repuestos reservados: Relé 5 V: 1 unidad», «Equipos sacados de servicio» y el cambio «Estado del equipo: Activo → Fuera de servicio», todo en texto legible (ninguna clave suelta).
9. **La lista.** IoT · Mantenimiento: la fila con el código (enlace), «Reemplazo», `norte/temperatura`, «Alta», la fecha, «Tomás Quiroga», «A realizar» y «Planificada». «Concretadas» dice «No hay órdenes con este estado en el invernadero.».
10. **Lo que se rechaza con la base (extensiones 5b, 5c, 5d y regla 5).** Planificá otra, con el actuador `norte/ventilador`, tipo «Reparación», prioridad «Media» y una descripción:
    - «Relé 5 V» cantidad **6**: «Ver resumen» da «Relé 5 V: hay 5 libres para el dd/mm/aaaa, pediste 6.» junto a los repuestos y conserva lo cargado. Con cantidad **1,5**: el error de la cantidad entera de la unidad. Con 5: pasa el resumen.
    - Tildá además `norte/temperatura`: «norte/temperatura ya está en la orden OT-NNNN, a realizar.».
    - Tipo «Calibración» con el ventilador: «Una calibración incluye solo sensores.».
    - IoT · Comandos: emití «Ventilador · Encender» (sin Node-RED queda «Pendiente»). Volvé a planificar con el ventilador y **marcá** «Sacar de servicio»: «norte/ventilador tiene un comando pendiente: esperá su resultado o cancelalo antes de sacarlo de servicio.». Sin marcar la casilla se puede planificar. Cancelá el comando al terminar.
11. **El Técnico.** En la ventana privada de Tomás, en `/`: la sección «Mantenimientos a realizar» tiene la orden con un botón **«Ver»**. «Ver» abre la ficha: tiene que mostrar la orden completa, **sin** «Cancelar orden», **sin** «Concretar», **sin** las pestañas del IoT, con «Volver al inicio». Escribí a mano `/iot/mantenimientos/`: «403». Como «Nora Paz» (otro Técnico), la dirección de esa ficha da «404».
12. **Cancelar desde la ficha de la orden.** Como Laura, en la ficha de la orden: «Cancelar orden». La ventana muestra el resumen (tipo, equipos, Técnico y «Relé 5 V (1)») y **no** dice «La alerta «comando fallido» sigue activa»: dice «Los equipos conservan su estado: si alguno quedó fuera de servicio, volvé a activarlo desde su ficha.». Con el motivo vacío da «Indicá el motivo de la cancelación.»; con «El sensor se calibró solo», vuelve a la ficha con «OT-NNNN cancelada. Los equipos conservan su estado…». Tiene que decir «Cancelada», el motivo y la fecha. Y: (a) `norte/temperatura` **sigue** «Fuera de servicio»; (b) las existencias de «Relé 5 V» vuelven a reservado 0 y libre 6; (c) Tomás recibe «OT-NNNN cancelada»; (d) la ficha de `norte/temperatura` vuelve a ofrecer «Planificar mantenimiento»; (e) «Volver a activar» al sensor ya no pregunta por órdenes.
13. **Por rol (qué ve cada uno).**
    - **Gerente con Laura activa:** la lista no tiene «Planificar mantenimiento» y el cartel azul dice que lo consulta; la ficha de una orden no tiene «Cancelar orden». Escribí a mano `/iot/mantenimientos/planificar/?invernadero=<id de Norte>`: te devuelve a la lista con el aviso «Solo consultás el IoT de este invernadero: lo opera su Agrónomo.» (**no** un 403). Escribí `/iot/mantenimientos/<id de la orden>/cancelar/`: «403».
    - **El otro Agrónomo** (sin «Norte»): las direcciones de «Norte» dan «404». **Capataz:** «403». **Sin sesión:** te pide ingresar.
14. **Gerente sin Agrónomo activo («Libre»).** Elegí «Libre» en el selector de invernadero: aparece el cartel verde «Operás este invernadero como Gerente…» y el botón «Planificar mantenimiento». Planificá una «Revisión» de `libre/temperatura` (prioridad «Media»): la ficha dice, en «La planificó», el nombre del Gerente; en la lista figura «Planificada».
15. **Sin Técnico, con la cuenta inactiva y sin equipos.** En «Libre»: (a) quitale el Técnico (Datos maestros · Invernaderos): la pantalla dice «El invernadero no tiene Técnico: asignale uno modificando el invernadero para poder planificar.» con el enlace, y no ofrece el formulario. (b) Con el Técnico asignado y su cuenta dada de baja (si el sistema te deja): el formulario trae «La cuenta de … está inactiva: verá la orden cuando se reactive…»; planificás igual y la campana de esa cuenta no recibe nada. (c) Si todos los equipos ya están en órdenes «a realizar»: «No hay equipos que se puedan incluir…» con el enlace a las órdenes a realizar.
16. **Dos planificaciones a la vez.** Abrí «Planificar mantenimiento» con `norte/humedad` en **dos pestañas** del navegador, completá las dos y confirmá primero una y después la otra: la segunda vuelve al formulario con «norte/humedad ya está en la orden OT-NNNN, a realizar.» y lo cargado.
17. **Sin JavaScript (opcional).** Apagá JavaScript: el tipo muestra un botón «Actualizar repuestos»; «Agregar repuesto», «Quitar» y «Proponer…» recargan la página con lo escrito y **sin** errores; «Ver resumen» y «Planificar» funcionan igual; la ventana de «Cancelar orden» es la ficha con la ventana abierta.
18. **Celular, 360 px (opcional).** Con las herramientas del navegador a 360 px de ancho: la barra de siete pestañas se **desliza hacia los costados dentro de su caja** y la página **no** se ensancha; la lista se ve como tarjetas con el rótulo de cada dato; el formulario y el resumen se leen cómodos, con los botones a ancho completo o apilados; la ficha del Técnico, sin desborde.
19. **La orden automática (opcional, con Node-RED en «Fallar cada intento»).** Que un comando se agote: la lista muestra la orden con origen «Automática»; su ficha dice «La planificó: InfoPonia» y trae el enlace «Ver la alerta «comando fallido»»; al cancelarla, la ventana **sí** dice «La alerta «comando fallido» sigue activa…».
20. **Navegador real.** Abrí `http://127.0.0.1:8000/` en una **ventana privada** (sin sesión), iniciá sesión como Laura y recorré el paso 7 **enviando los formularios hasta el final** («Ver resumen» y «Planificar»), también desde el celular o a 360 px. Después volvé a abrir la lista: la orden tiene que estar. Si aparece una página «Prohibido (403)» o «Verificación CSRF fallida», o un error en la consola (F12), avisá: lo más probable es un encabezado que el cliente de Django no puede ver. Fijate también que, al cambiar el tipo, la pantalla **no salte** ni te robe el foco.

## Cierre (la completa Claude Code al cerrar)

### Qué se hizo

- **Auditoría (`core`):** la acción `planificacion_mantenimiento` (clasificada en `ACCIONES_DE_NEGOCIO`), las etiquetas de sus `datos` (`tipo_mantenimiento`, `repuestos`, `fuera_de_servicio`; `equipos_de_la_orden` ya existía) y los textos de los cinco tipos. Migración `core` 0055: solo `choices`, `sqlmigrate` es un no-op.
- **Servicios** (`iot/servicios/mantenimiento_manual.py`, nuevo): las lecturas (`datos_para_planificar`, `propuesta_de_reemplazo`, `lista_de_mantenimientos`, `ficha_de_mantenimiento`), `resumir_planificacion` y `planificar_mantenimiento`, con sus errores de campo juntos y sus tres capas (verificar sin bloquear, bloquear, volver a verificar y escribir).
- **Lo común sacado de IOT-07** (`iot/servicios/mantenimiento.py`, sin cambiar sus pruebas): `_crear_orden` (la usa también la orden automática), `_bloquear_hasta_los_equipos` (cuentas → invernadero → sistemas y equipos; la usa también `cancelar_mantenimiento`), `_avisar_al_tecnico` y `ordenes_a_realizar_de`.
- **Pantallas:** pestaña «Mantenimiento» (`iot:mantenimientos`), «Planificar mantenimiento» (`iot:mantenimiento_planificar`, con su resumen), ficha de la orden (`iot:mantenimiento_ficha`) y «Cancelar orden» desde ella (`iot:mantenimiento_cancelar`); en la ficha del equipo, el enlace de cada código y «Planificar mantenimiento»; en el Inicio del Técnico, «Ver».
- **Documentación corregida en este PR** (ajuste d): `mantenimiento_manual.md` (con «Correcciones de la aplicación de IOT-08a») y el punto 15 de D-111.

### Pruebas

- `python manage.py test iot.tests core.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion` → **2904 OK** (sobre el `main` con UI-10).
- `python manage.py test iot --keepdb --tag concurrencia` → **61 OK** (6 de `test_mantenimiento_manual_concurrencia.py` y las de IOT-07).
- `python manage.py test demo.tests.test_red_de_pantallas --keepdb` → **19 OK** con la línea de base regenerada (abajo). `produccion` (UI-10): `test_ui10_acciones`, `test_recorrido_acciones_de_produccion` y `test_transicion_vistas` → **56 OK** (para confirmar que traer UI-10 no rompió nada). `makemigrations --check --dry-run`: «No changes detected».
- Archivos nuevos: `test_iot_cns_mnt.py` (121 pruebas: `IotCnsMntServicioTests` y sus clases hermanas, `IotCnsMntVistaTests`), `test_iot_pnf_mnt.py` (130: `IotPnfMntServicioTests`, `IotPnfMntResumenTests`, `IotPnfMntDesdePostTests`, `IotPnfMntConLasOtrasOrdenesTests`, `IotPnfMntVistaTests`), `test_mantenimiento_manual_concurrencia.py` (6) y `test_recorrido_planificar_mantenimiento.py` (1).
- **Experimento de bloqueos (concurrencia):** invertí a propósito el orden en `planificar_mantenimiento` (los repuestos antes que las cuentas y el invernadero) y las ocho pruebas de entonces **siguieron pasando**: ninguna discrimina ese orden, porque las cuentas del actor se bloquean antes en planificar y en cancelar y las serializan (el mismo caso que el traspaso de IOT-07). Las dos pruebas con barrera que había escrito prometían verificarlo y no lo hacían: las **saqué** en vez de dejar una garantía falsa. Quedan seis, por resultado (quién gana y qué código recibe el otro, sin «otros»). El orden queda garantizado por el código y por `docs/patrones/bloqueos.md`. Restauré el código original después del experimento.

### Informe de verificación (`docs/patrones/verificacion_a_mano.md`)

**Verifiqué**
- Recorrido `RecorridoDePlanificarMantenimientoTests.test_flujo_principal_planificar_consultar_ver_como_tecnico_cancelar_y_volver_a_planificar` → OK (el flujo completo por rol y estado, descrito en su encabezado).
- Migración: `makemigrations --check` limpio; `sqlmigrate core 0055` es un `-- (no-op)` (solo cambia las opciones del campo `accion`: no toca datos); aplicada en la base de pruebas.
- Las 315 pruebas de IOT-07 (y las de bajas, `test_iot_mod_hdw_ordenes`, traspaso y cancelación) pasaron **inmediatamente después del refactor común** y antes de escribir planificar.
- Red de pantallas: ningún 500, ningún código interno en los textos y los códigos de las demás pantallas sin cambios; la línea de base **suma 35 líneas y no quita ninguna** (todas son `/iot/mantenimientos/` y `/iot/mantenimientos/planificar/` con sus variantes: 200 para los Agrónomos, 403 para Capataz, Contador, Técnico, Transportista y Vendedor, y 302 para el Gerente (que en la demo tiene un Agrónomo activo y solo consulta)). La ficha de una orden no figura: la demo no tiene órdenes de mantenimiento.

**Lo cubre una prueba**
- Lecturas, alcance, lista, ficha y quién la planificó: `test_iot_cns_mnt.py` (`AlcanceDeLaListaTests`, `AlcanceDeLaFichaTests`, `AlcanceDePlanificarTests`, `ListaTests`, `FichaTests`, `EquiposParaPlanificarTests`, `TecnicoYListasFijasTests`, `RepuestosParaPlanificarTests`, `PropuestaDeReemplazoTests`).
- Planificar (postcondiciones a a e, extensiones 2a, 2b, 5a a 5d y 7a, reglas 1, 2 y 4 a 7, todo o nada, el `tecnico_id` ajeno) y el resumen: `test_iot_pnf_mnt.py`; la orden automática (4b.4b), cancelar una planificada, el traspaso y volver a activar con una planificada: `IotPnfMntConLasOtrasOrdenesTests`.
- Las listas mal formadas de repuestos (distinto largo, no numéricas, vacías) dan códigos y nunca un 500: `test_regla_6_cantidades_distintas_de_filas_nunca_dan_un_error_inesperado`.
- Pantallas, permisos de cada URL, el Gerente que solo consulta (aviso y vuelta a la lista, no 403), el redibujo de los repuestos sin validar (INV-02), una sola marca `data-llevar-vista` (UI-06), la ficha del Técnico y su «Ver», el aviso de la ventana de cancelar solo con la alerta activa, la ficha del equipo y los textos sin códigos internos (D-109): `IotCnsMntVistaTests` y `IotPnfMntVistaTests`.
- Concurrencia (dos planificaciones del mismo equipo; dos sobre el último stock; planificar y cancelar la orden del mismo equipo): `test_mantenimiento_manual_concurrencia.py`.

**No pude verificar**
- El aspecto, el CSRF y `Origin`, el JavaScript de HTMX y de los desplegables, el foco que lleva la vista y que el cambio de tipo no mueva la pantalla (pasos 3 a 6 y 20): no abro navegador.
- Las siete pestañas a 360 px: en el CSS, `.tabs` es `display:flex` con `overflow-x:auto` y cada pestaña lleva `white-space:nowrap` (`core/static/core/css/infoponia.css`, líneas 304 y 305), así que la barra debería desplazarse sola dentro de su caja sin ensanchar la página; no sumé CSS. Falta mirarlo en un navegador (paso 18).
- El flujo con Node-RED real y la orden automática vista en la lista y la ficha (paso 19): lo cubren las pruebas con órdenes armadas con la fábrica, no el nodo.
- El orden de bloqueo de los repuestos respecto del invernadero (ver «Pruebas»): no hay prueba que falle con el orden invertido.

### Lo que se hizo distinto de lo escrito (ya corregido en `mantenimiento_manual.md` y D-111 en este PR; va además a `temas_abiertos.md`)

1. La clave de auditoría de los equipos es `equipos_de_la_orden` y no `equipos` (esa ya significa «Equipos dados de baja»); van como referencias, y `cambios.estado_hardware` registra los equipos sacados de servicio.
2. `DatosDeMantenimiento` suma `tecnico_id` (solo se compara; nunca asigna) y `desde_post`.
3. `propuesta_de_reemplazo` devuelve `PropuestaDeReemplazo(repuestos, sin_repuesto)` y no una lista, para poder avisar los equipos sin repuesto.
4. Código nuevo `sin_sistema` y los de campo de la regla 2 y 6 que el extracto no nombraba (`equipos_obligatorios`, `tipo_invalido`, `prioridad_invalida`, `fecha_invalida`, `descripcion_obligatoria`, `descripcion_larga`, `repuesto_repetido`, `cantidad_invalida`, `reemplazo_sin_repuestos`).
5. Quien solo consulta: las lecturas dan `PermissionDenied` (la vista avisa y vuelve a la lista) y `planificar`/`resumir` dan `fuera_de_alcance` como la cancelación.
6. «Quién la planificó» se decide por la alerta; el Gerente se lee de la auditoría (**propuesta M3 para `temas_abiertos.md`:** `agronomo` es nulo si planifica el Gerente (D-111, punto 2) y por eso se lee del registro de auditoría; una mejora futura sería un campo propio).
7. El aviso al Técnico escribe la prioridad en minúscula («Prioridad alta.»), como la orden automática.
8. El cambio de **equipos** no redibuja los repuestos (solo el de tipo): «Proponer un repuesto por equipo» lee los equipos tildados al tocarlo; el extracto decía «tipo o equipos».
9. `mantenimiento_automatico.md` («Cancelar la orden desde la ficha», «el resumen» con el aviso de la alerta) queda **por actualizar** a lo que hace la ventana (no figura en «Permitido fuera de la app»).
10. `VALORES_VISIBLES["cancelada_desde"]["iot"]` pasa de «Ficha del equipo (IoT)» a «IoT» (una línea de `core/models.py`, sin migración; autorizado por el estudiante).

### Pruebas de IOT-02 a IOT-07 que se actualizaron (D-109, punto 2; autorizado por el estudiante; ninguna se borró ni se debilitó)

| Prueba | Afirmaba | Afirma ahora |
|---|---|---|
| `test_inicio_tecnico.py::test_regla_sin_botones_ni_enlaces` (ahora `test_regla_sin_botones_ni_formularios_y_un_solo_enlace_por_orden_a_su_ficha`) | La sección del Inicio no lleva `<a`, `<button`, `<form` ni `/iot/` | Ni `<button` ni `<form`; exactamente **un** `<a>` «Ver» por orden, a `/iot/mantenimientos/<id>/` |
| `test_mantenimiento_vistas.py` (`setUp` de `Base`) | La orden de la escena no tenía alerta | La orden de la escena es una automática y tiene su alerta «comando fallido» activa (las afirmaciones del aviso de la ventana no cambian) |
| `test_comandos_vistas.py::test_la_pestana_comandos_esta_en_el_modulo_y_activa` (IOT-05) | Las pestañas, en orden exacto: Monitoreo, Comandos, Reglas de actuación, Hardware, Sistema IoT, Tipos de actuador | Las mismas más «Mantenimiento» entre «Hardware» y «Sistema IoT» (siete, en orden exacto) |
| `test_monitoreo_vistas.py` (línea 507, IOT-04) | La misma lista de seis | La misma lista de siete |

No hay otra prueba ni texto que afirme la lista de pestañas (busqué en `iot`, `core`, `demo` y la red de pantallas). `demo/tests/datos/pantallas_esperadas.json`: +35 líneas, 0 quitadas (arriba).

### Decisiones de aplicación (validadas por el estudiante en las pausas de pruebas)

- Las lecturas y la propuesta son de quien opera el IoT del invernadero; el nodo se nombra con su nombre, como la ficha del sistema IoT; «Vencida» solo si está «a realizar» y su fecha es anterior a hoy; la ficha del Técnico la abre quien tiene la orden (otro Técnico, 404) y no tiene acciones.
- `tecnico_id` vacío o no numérico con un Técnico asignado es `cambio_simultaneo`; ausente (`None`) no se compara. `desde_post` completa con vacío la lista de repuestos más corta: la fila a medias llega al servicio, que la rechaza con su código.
- Un reemplazo reserva al menos un repuesto; los repuestos y las cantidades se validan con los decimales de la unidad; una fecha en otro formato que `aaaa-mm-dd` es `fecha_invalida`; no hay máximo de anticipación (el extracto solo dice «desde hoy»).
- Bloqueos de planificar: cuentas del actor y del Técnico → invernadero → sistema → equipos (por `id`) → `TipoInsumo` → `Insumo` → `InsumoInvernadero`; `_verificar` corre antes y después de bloquear (extensión 7a).

### Pantallas: lo que se decidió (no hay prototipo, D-61)

| Pantalla | Qué se hizo | Por qué (paso o regla) |
|---|---|---|
| Pestaña «Mantenimiento» | Cabecera «IoT» con «Planificar mantenimiento» solo si se opera; selector de invernadero del marco; filtro por estado como chips-enlace con `aria-current`; tabla apilable en el celular (`data-rotulo`) con código, tipo, equipos, prioridad, programada («Vencida»), Técnico, estado y origen; paginación de 25 como «Comandos» | Regla 2 de IOT-CNS-MNT; D-30; UI-03 y UI-05 |
| Planificar | Una página angosta en tarjetas: Técnico, equipos agrupados por clase con su estado y sector, datos de la orden, repuestos, «Sacar de servicio». El resumen es la misma página con los datos en campos ocultos y «Cambiar datos». Con Enter, el primer botón es «Ver resumen» | Pasos 2 a 7 de IOT-PNF-MNT; UI-06 (resumen y primer error con `data-llevar-vista`) |
| Repuestos | Cada opción lleva su «libres hoy»; «Agregar repuesto», «Quitar» y «Proponer un repuesto por equipo» (solo con «Reemplazo») redibujan `#repuestos` con `show:none` y `data-sin-envio-en-curso`; el tipo, igual. Sin JavaScript recargan la página | INV-02 (nada se valida al escribir); regla 6 |
| Sin Técnico, sin sistema, sin equipos | Aviso con el camino (enlace a modificar el invernadero, a Sistema IoT o a las órdenes a realizar) y sin formulario | Extensiones 2a y 2c |
| Quien solo consulta | Avisa «Solo consultás el IoT de este invernadero: lo opera su Agrónomo.» y vuelve a la lista | D-30 (nunca un 403 pelado) |
| Ficha de la orden | Estado y «Vencida»; datos en tarjetas; quién la planificó (con enlace a la alerta si es automática); equipos (con enlace a su ficha, salvo para el Técnico); repuestos reservados; motivo y fecha si está cancelada; «Cancelar orden» solo a quien opera. El Técnico la ve sin marco del IoT y con «Volver al inicio» | Reglas 3 y 4 de IOT-CNS-MNT; D-25 (marco de celular del Técnico) |
| Ventana «Cancelar orden» | La misma de la ficha del equipo; el aviso de la alerta solo con alerta activa; una planificada dice que los equipos conservan su estado | Enmienda del punto 1 de D-79; D-73, punto 4 |
| Ficha del equipo | El código enlaza a la ficha de la orden; «Planificar mantenimiento» en la sección si se opera y el equipo se puede incluir (sin consultas de más) | Regla 5 de IOT-CNS-MNT |
| Inicio del Técnico | Cada orden suma «Ver» a su ficha | Enmienda del punto 4 de D-79 |
| Pestañas | Siete; la barra se desliza sola en el celular (CSS sin cambios) | `.tabs` con `overflow-x:auto` |

### Propuestas de M3 (para aplicar vos; no las apliqué)

- **`docs/estado.md`:** pasar «Mantenimiento técnico manual» de «Siguiente» a «En curso»: «**IOT-08a** (planificar y consultar mantenimientos técnicos; D-111; `core` 0055 solo `choices`): hecha en rama `feature/iot-08a-planificar-mantenimiento`. Falta PR y revisión a mano (20 pasos, con navegador real). Sigue IOT-08b.» Y sumar «IOT-08a: 20» a «Con migración (tras despliegue)» de las revisiones pendientes.
- **`docs/tareas/README.md`:** sacar la fila de IOT-08a (queda hecha); la de IOT-08b pasa a depender solo de CON-04a y CON-05.
- **`docs/historial.md`:** «29/11/2026 · IOT-08a: planificar y consultar mantenimientos técnicos (IOT-PNF-MNT e IOT-CNS-MNT; D-111): pestaña «Mantenimiento», planificar con resumen, ficha de la orden y cancelar desde ella; auditoría `planificacion_mantenimiento` (`core` 0055).»
- **`docs/revisiones_pendientes.md`:** una sección «IOT-08a · Tarea IOT-08a (planificar y consultar mantenimientos técnicos)» con los 20 pasos de la «Verificación a mano» de arriba, uno por línea y con casilla, aclarando que hay **una** migración (`core` 0055).
- **`docs/temas_abiertos.md`:** los puntos 1 a 10 de «Lo que se hizo distinto de lo escrito», más lo del punto 6 (campo propio para quién planificó), la actualización pendiente de `mantenimiento_automatico.md` y que ninguna prueba discrimina el orden de bloqueo de los repuestos.
- **Decisión:** ninguna decisión nueva. **Disparadores:** no se crearon modelos.
- **Plan de la ronda** (`docs/tareas/ronda_iot_1.md` / «IoT 2»): IOT-08a hecha.

### Base local

No borré ni cargué datos en la base de desarrollo: todo corrió en la base de pruebas. Manejo de ramas: la rama local `feature/ui-05-menu-y-tablas-en-el-celular` se movió un commit atrás (el commit documental `c475325`, que ya estaba en `main` con otro hash) y dejé el respaldo `rescate-ui-05`.
