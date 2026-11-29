# Casos de uso · iot · Mantenimiento técnico manual

Casos IOT-PNF-MNT «Planificar Mantenimiento Técnico», IOT-CNS-MNT «Consultar Mantenimientos» e IOT-CNC-MNT «Concretar Mantenimiento
Técnico» (v0.1). Los escribió Claude (claude.ai) el 29/11/2026 a partir de CU-05 y CU-06 de la «Documentación para la IA», del modelo
(MantenimientoTecnico, OrdenTrabajo, Consumo, Bitacora), de RF-23 y del código de `main` (d6b773a). **Todavía no están en «CU extendidos»**:
el estudiante los pega desde el LEEME del lote; hasta entonces, este archivo es la fuente. Las decisiones están en **D-111** (aprobada por el estudiante el 29/11/2026).
Reemplazan a CU-05 y CU-06 de la «Documentación para la IA» (que pasan a pesar menos que este archivo, como dicen las instrucciones del
proyecto).

**El código va en la app `iot`** (D-37, nivel 7). Si este archivo, D-111 y Drive no coinciden, avisá: no elijas en silencio. Para nombrar las
pruebas: `test_post_<letra>_<que_espera>`, `test_ext_<extension>_<que_espera>` y `test_regla_<numero>_<que_espera>`.

## Índice

| Código | Caso de uso | Actor | Tarea | Archivo de pruebas |
|---|---|---|---|---|
| IOT-PNF-MNT | Planificar Mantenimiento Técnico | Agrónomo o Gerente (alcance del IoT) | **IOT-08a** | `iot/tests/test_iot_pnf_mnt.py` |
| IOT-CNS-MNT | Consultar Mantenimientos | Agrónomo y Gerente (alcance de consulta); el Técnico, sus órdenes | **IOT-08a** | `iot/tests/test_iot_cns_mnt.py` |
| IOT-CNC-MNT | Concretar Mantenimiento Técnico | Técnico asignado | **IOT-08b** | `iot/tests/test_iot_cnc_mnt.py` |

Además: `iot/tests/test_mantenimiento_manual_concurrencia.py` (las dos tareas) y los recorridos `iot/tests/test_recorrido_planificar_mantenimiento.py`
(IOT-08a) y `iot/tests/test_recorrido_concretar_mantenimiento.py` (IOT-08b) (D-96).

---

## IOT-PNF-MNT · Planificar Mantenimiento Técnico

**Alcance:** Sistema InfoPonia. **Nivel:** Objetivo de usuario. **Módulo:** IoT / Mantenimiento.

**Actor principal:** Agrónomo a cargo del invernadero o, si el invernadero no tiene un Agrónomo activo, el Gerente (regla 1).

**Versión:** 0.1

**Personal involucrado e intereses:**

  - **Agrónomo:** quiere programar una revisión, una reparación, una calibración, un reemplazo o un mantenimiento general sobre uno o varios
    equipos, con su prioridad y una descripción del problema, y asegurarse de que los repuestos estén apartados para ese día.
  - **Técnico:** quiere enterarse en cuanto se le asigna una orden, con todo lo que necesita para hacerla: qué equipos, qué pasa, para cuándo
    y con qué repuestos.
  - **Gerente:** quiere que el IoT de un invernadero sin Agrónomo activo no quede sin mantenimiento.
  - **Organización:** quiere que un equipo en revisión no deje sin protección a los cultivos más tiempo del necesario.

**Relaciones con otros casos de uso:** no incluye otros casos de uso. Lo sigue IOT-CNC-MNT (el Técnico la concreta) o PROD-CNL-ORD (se
cancela desde la ficha de la orden o del equipo, `mantenimiento_automatico.md`). Lo precede PROD-CNL-ORD cuando se cancela una orden para
volver a planificarla.

**Precondiciones:**

a. El actor está identificado con una cuenta activa de Agrónomo o de Gerente y opera el IoT del invernadero (regla 1).

b. El invernadero está activo y tiene un sistema IoT activo o desconectado (no dado de baja).

c. El invernadero tiene un Técnico asignado (R134).

**Garantías mínimas:**

  - La orden, sus reservas, los cambios de estado de los equipos y el log se registran juntos o no se registra nada.
  - Nunca se reserva más que el stock libre de un repuesto a la fecha programada.
  - Un equipo nunca queda en dos órdenes de mantenimiento «a realizar».

**Garantías de éxito (Postcondiciones):**

a. Se creó una orden de trabajo de mantenimiento en estado «a realizar», con número correlativo, fecha de creación hoy, la fecha programada,
la descripción, la prioridad y el tipo de mantenimiento, asignada al Técnico del invernadero e incluyendo los equipos elegidos. Si el actor
es Agrónomo, quedó como quien la planificó; si es el Gerente, sin Agrónomo (R046 en 0..1).

b. Por cada repuesto elegido se creó una reserva de insumo «activa» con la cantidad indicada y la fecha de hoy.

c. Si el actor marcó «Sacar de servicio los equipos ahora», cada sensor y cada actuador «activo» de la orden pasó a «fuera de servicio».

d. El Técnico recibió una notificación con la orden (si su cuenta está activa).

e. Se creó un log de auditoría con usuario, rol, fecha, hora, el código de la orden, sus equipos, sus reservas y los equipos que cambiaron de
estado.

**Escenario principal de éxito (o Flujo Básico):**

1. El actor elige el invernadero en la pestaña «Mantenimiento» del IoT y pide planificar un mantenimiento (o lo pide desde la ficha de un
   equipo, que ya queda elegido).
2. El Sistema muestra el Técnico del invernadero, los equipos que se pueden incluir (regla 4), los tipos de mantenimiento, las prioridades y
   los repuestos que se pueden reservar, con su stock libre (regla 6).
3. El actor elige uno o más equipos, el tipo, la prioridad, la fecha programada y escribe la descripción del problema. Si corresponde, elige
   repuestos y sus cantidades, y si quiere marca «Sacar de servicio los equipos ahora».
4. El actor pide ver el resumen.
5. El Sistema valida los datos (reglas 2 a 8) y muestra el resumen: los equipos, el Técnico, la fecha, la prioridad, los repuestos con su
   stock libre a esa fecha y, si se marcó, qué equipos quedarán fuera de servicio y qué deja de hacer cada uno.
6. El actor confirma.
7. El Sistema vuelve a validar después de bloquear, registra la orden, las reservas y los cambios de estado, notifica al Técnico, registra el
   log y muestra la ficha de la orden con «Se planificó la orden OT-0231 para {Técnico}».

**Extensiones (o Flujos Alternativos):**

**\*a. En cualquier paso, el actor cancela:** el Sistema no registra nada y vuelve a donde estaba.

**2a. El invernadero no tiene Técnico asignado:** el Sistema informa «El invernadero no tiene Técnico: asignale uno modificando el
invernadero para poder planificar.» y no ofrece el formulario. El caso de uso termina.

**2b. La cuenta del Técnico está inactiva:** el Sistema lo avisa («La cuenta de {Técnico} está inactiva: verá la orden cuando se reactive, o
pasará a quien el Gerente asigne.») y sigue. En el paso 7 no se notifica.

**2c. No hay equipos que se puedan incluir** (todos dados de baja o en otra orden a realizar): el Sistema lo informa con el camino (ver las
órdenes a realizar en la lista) y el caso de uso termina.

**5a. Faltan datos o no cumplen las reglas:** el Sistema muestra cada error junto a su campo (sin perder lo cargado) y vuelve al paso 3.

**5b. Un repuesto no alcanza:** el Sistema informa «{repuesto}: hay {libre} libres para el {fecha}, pediste {cantidad}.» y vuelve al paso 3.

**5c. Un equipo ya está en otra orden de mantenimiento a realizar:** el Sistema lo informa con el código de esa orden y vuelve al paso 3.

**5d. Se marcó «Sacar de servicio» y un actuador tiene un comando pendiente:** el Sistema informa «{actuador} tiene un comando pendiente:
esperá su resultado o cancelalo antes de sacarlo de servicio.» y vuelve al paso 3.

**7a. Entre el resumen y la confirmación cambió algo** (otra operación reservó el repuesto, incluyó el equipo en otra orden, cambió el
Técnico o el actor dejó de operar el IoT del invernadero): el Sistema no registra nada, informa qué cambió y vuelve al paso 3 con lo cargado.

**Reglas de negocio:**

1. **Alcance:** opera el IoT del invernadero el Agrónomo activo a cargo o, si el invernadero no tiene un Agrónomo activo, el Gerente
   (MD-98; regla 1 de IOT-DSC-SIS; D-79 punto 2). El Gerente con un Agrónomo activo en el invernadero solo consulta (IOT-CNS-MNT).
2. **Datos obligatorios:** al menos un equipo; tipo (revisión, reparación, calibración, reemplazo o mantenimiento general, MD-111);
   prioridad (alta, media o baja); fecha programada, desde hoy; descripción del problema, de 1 a 500 caracteres sin espacios al borde.
3. **Técnico:** la orden se asigna al Técnico del invernadero (R134); no se elige (el modelo tiene uno solo por invernadero).
4. **Equipos que se pueden incluir:** los sensores, los actuadores y el nodo del sistema IoT del invernadero en estado «activo» o «fuera de
   servicio» que no estén en otra orden de mantenimiento «a realizar» (la manual o la automática). Un equipo está en una sola orden «a
   realizar» a la vez (D-111, punto 4).
5. **Calibración:** una orden de calibración incluye solo sensores.
6. **Repuestos:** insumos de la categoría «Repuestos de hardware» habilitados y activos en el invernadero, cada uno una sola vez, con cantidad
   mayor que 0 (con los decimales de su unidad), que no supere el **stock libre a la fecha programada**. En una orden de **reemplazo** se
   reserva al menos un repuesto, y el Sistema propone una unidad del insumo de cada equipo incluido (R072), que el actor puede cambiar. En los
   demás tipos los repuestos son opcionales.
7. **Sacar de servicio** (D-111, punto 5): por defecto, planificar no cambia el estado de los equipos. Si el actor marca «Sacar de servicio
   los equipos ahora», los sensores y actuadores «activos» de la orden pasan a «fuera de servicio» (un actuador fuera de servicio no recibe
   comandos ni se evalúan sus reglas; un sensor fuera de servicio no genera alertas); los que ya estaban fuera de servicio y el nodo no
   cambian. No se puede con un actuador con un comando pendiente. Si después se cancela la orden, el equipo conserva su estado y se vuelve a
   activar con IOT-MOD-HDW.
8. **Sin modificar:** una orden planificada no se modifica. Para cambiarla, se cancela (PROD-CNL-ORD) y se planifica otra.
9. **Fecha:** la fecha programada puede ser hoy. Una orden vencida (fecha programada anterior a hoy y «a realizar») se muestra «Vencida»,
   pero se puede concretar.

**Frecuencia:** baja; algunas órdenes por mes en cada invernadero. A confirmar con el Jardín Botánico.

**Temas abiertos:** ninguno propio. Lo que se aparta de CU-05 preliminar está en D-111 (puntos 4, 5 y 6).

---

## IOT-CNS-MNT · Consultar Mantenimientos

**Actores:** Agrónomo y Gerente, con el alcance de consulta del IoT; el Técnico, solo las órdenes que tiene asignadas.

**Tipo:** secundario, esencial. **Versión:** 0.1

**Objetivo:** ver las órdenes de mantenimiento de un invernadero, manuales y automáticas, y el detalle de cada una.

**Precondición:** a. El actor está identificado con una cuenta activa de Agrónomo, Gerente o Técnico.

**Postcondición:** ninguna (no se audita, SEG-14).

**Reglas:**

1. **Alcance:** el Agrónomo, los invernaderos a su cargo; el Gerente, todos (`invernaderos_que_consulta`); el Técnico solo abre la ficha de las
   órdenes asignadas a él (la lista es del Agrónomo y del Gerente; el Técnico las ve en su Inicio).
2. **Lista** (pestaña «Mantenimiento» del IoT, por invernadero): primero las «a realizar» (fecha programada, prioridad de alta a baja,
   número), después las concretadas y canceladas (fecha de resolución, de la más nueva a la más vieja), con filtro por estado. Por orden:
   código, tipo de mantenimiento, equipos (identificador), prioridad, fecha programada («Vencida» si corresponde), Técnico, estado y si es
   automática (sin Agrónomo y con alerta) o planificada. Paginada como las demás listas.
3. **Ficha de la orden:** todo lo de la lista, más la descripción, quién la planificó (o «InfoPonia» si es automática, con un enlace a su
   alerta), los repuestos reservados (cantidad, y al concretar, utilizada y devuelta), y según el estado: el motivo y la fecha de la
   cancelación, o la fecha del hecho, el trabajo realizado, el resultado de cada equipo y los consumos de la concreción.
   *(Corregido el 29/11/2026 por IOT-08b: el modelo no tiene dónde guardar el trabajo ni el resultado de cada equipo, así que la ficha los lee del registro de auditoría `concrecion_mantenimiento`
   (`trabajo_realizado`, `equipos_funcionando` y `equipos_sin_reparar`, estos como referencias: no dependen del estado actual del equipo ni de que se dé de baja después); la fecha y el Técnico salen de la
   bitácora. Si falta el registro de auditoría, el trabajo es la descripción del registro de bitácora (R056) y el resultado de cada equipo, «—»; si falta también la bitácora, «—». Mejora futura: un campo o una tabla propia.)*
4. **Acciones de la ficha:** «Cancelar orden» para quien opera el IoT del invernadero y si está «a realizar» (la ventana y el servicio de
   `mantenimiento_automatico.md`, «Cancelar la orden desde la ficha»; D-111 enmienda el punto 1 de D-79); «Concretar» para el Técnico asignado
   con la cuenta activa (IOT-08b). El Gerente con un Agrónomo activo y el Agrónomo de otro invernadero no ven acciones.
5. En la **ficha del equipo**, la sección «Órdenes de mantenimiento» (IOT-07) enlaza cada código a la ficha de la orden, y suma
   «Planificar mantenimiento» si quien mira opera el IoT y el equipo se puede incluir (regla 4 de IOT-PNF-MNT).

---

## IOT-CNC-MNT · Concretar Mantenimiento Técnico

**Alcance:** Sistema InfoPonia. **Nivel:** Objetivo de usuario. **Módulo:** IoT / Mantenimiento.

**Actor principal:** Técnico asignado a la orden.

**Versión:** 0.1

**Personal involucrado e intereses:**

  - **Técnico:** quiere registrar rápido, desde el celular, que hizo el trabajo, qué repuestos usó y cómo quedó cada equipo.
  - **Agrónomo:** quiere que un equipo reparado vuelva solo a funcionar en el sistema y enterarse si alguno no tiene arreglo.
  - **Contador:** quiere que el costo de los repuestos usados quede asentado en una cuenta propia.
  - **Organización:** quiere saber cuánto cuesta mantener el IoT y que el stock de repuestos sea el real.

**Relaciones con otros casos de uso:** lo precede IOT-PNF-MNT o la orden automática de IOT-RSV-CMD (extensión 4b.4). Si un equipo no se pudo
reparar, lo pueden seguir IOT-BAJ-HDW o un nuevo IOT-PNF-MNT de reemplazo.

**Precondiciones:**

a. El actor está identificado con una cuenta activa de Técnico y es el Técnico asignado a la orden.

b. La orden de mantenimiento está «a realizar».

c. Si se usaron repuestos con precio, la contabilidad está iniciada (CON-INI-EJE, regla 9; CON-05).

**Garantías mínimas:**

  - La concreción es atómica: la orden, la bitácora, los consumos, los movimientos de stock, los asientos, los cambios de estado, las alertas
    y el log se registran juntos o no se registra nada.
  - Una orden se concreta una sola vez.
  - Un equipo dado de baja no cambia de estado.

**Garantías de éxito (Postcondiciones):**

a. La orden quedó «concretada», con la fecha de resolución de hoy.

b. Se creó un registro de bitácora de tipo «Mantenimiento técnico» con la fecha del hecho, el Técnico como responsable, el invernadero de la
orden, los sectores de los equipos que tienen sector y una descripción con la orden, el tipo, el trabajo realizado y el resultado de cada
equipo, enlazado con la orden (R056).

c. Cada equipo que «quedó funcionando» y estaba «fuera de servicio» pasó a «activo» y sus alertas activas «dispositivo en falla» y «comando
fallido» pasaron a «resuelta» (regla 7 de IOT-MOD-HDW). El que estaba «activo» siguió así.

d. Cada equipo que «no se pudo reparar» quedó o pasó a «fuera de servicio», con sus alertas activas.

e. Por cada repuesto usado con cantidad mayor que 0 se creó un consumo de la orden (R135) con su monto al precio de referencia del día, y los
movimientos de stock que lo descuentan por FEFO (lo que los lotes no cubren, como faltante sin lote).

f. Cada reserva de la orden quedó cerrada: «consumida» con la cantidad utilizada y la devuelta, o «cancelada» si no se usó nada.

g. Por cada consumo con monto mayor que $0,00 se generó un asiento con la fecha del hecho: Debe «Gastos de Mantenimiento de Hardware» /
Haber «Insumos en Stock» (D-111, punto 13).

h. Se reevaluaron las alertas de stock de cada repuesto tocado.

i. El responsable del IoT del invernadero recibió una notificación con el resultado; si un equipo no se pudo reparar, con los caminos
(darlo de baja o planificar un reemplazo).

j. Se creó un log de auditoría con usuario, rol, fecha, hora, el código de la orden y todo lo creado o cambiado (bitácora, consumos,
reservas, equipos, alertas y asientos).

**Escenario principal de éxito (o Flujo Básico):**

1. El Técnico abre la orden desde su Inicio («Ver y concretar») y pide concretarla.
2. El Sistema muestra los equipos de la orden con su estado, la descripción, los repuestos reservados con la cantidad reservada, y propone la
   fecha de hoy y, en cada repuesto, la cantidad reservada como usada.
3. El Técnico indica la fecha en que hizo el trabajo, describe el trabajo realizado, marca por cada equipo «Quedó funcionando» o «No se pudo
   reparar», corrige las cantidades usadas y, si usó otros repuestos, los agrega con su cantidad.
4. El Técnico pide ver el resumen.
5. El Sistema valida (reglas 2 a 6) y muestra el resumen: qué equipos vuelven a funcionar, cuáles quedan fuera de servicio, cada repuesto con
   lo usado y lo que vuelve al stock, y el aviso de faltante si un repuesto no alcanza en el stock registrado.
6. El Técnico confirma.
7. El Sistema vuelve a validar después de bloquear, registra todo (postcondiciones a a j) y vuelve al Inicio con «Se concretó la orden
   OT-0231».

**Extensiones (o Flujos Alternativos):**

**\*a. En cualquier paso, el Técnico cancela:** no se registra nada.

**1a. La orden ya no está «a realizar»** (la canceló el Agrónomo o se volvió a activar el equipo) **o ya no es del Técnico** (traspaso): el
Sistema informa «Esta orden ya no está a tu cargo para concretar: {motivo}.» y vuelve al Inicio.

**5a. Faltan datos o no cumplen las reglas:** el Sistema muestra cada error junto a su campo y vuelve al paso 3.

**5b. Un repuesto supera el stock registrado:** el Sistema no lo impide (el hecho ya ocurrió): avisa en el resumen «El stock registrado de
{repuesto} no alcanza: quedará un faltante de {n}. Avisale al Agrónomo para que ajuste el stock.» y sigue. *(Corregido el 29/11/2026 por IOT-08b: el faltante no impide concretar, salvo que el repuesto nunca haya
tenido un lote: no hay de dónde descontar. Ver «Correcciones de la aplicación de IOT-08b», punto 3.)*

**5c. Un actuador que «no se pudo reparar» está activo y tiene un comando pendiente:** el Sistema informa que hay que esperar su resultado
(lo puede cancelar el Agrónomo) y vuelve al paso 3.

**7a. La contabilidad no está iniciada y hay repuestos con precio:** no se registra nada y se muestra la ventana de «contabilidad no
iniciada» (CON-05; la muestra el middleware de `contabilidad`). El Técnico avisa al Contador.

**7b. Entre el resumen y la confirmación cambió algo** (se canceló la orden, cambió de Técnico, un equipo cambió de estado o tiene un comando
pendiente): no se registra nada, el Sistema informa qué cambió y vuelve al paso 1.

**Reglas de negocio:**

1. **Quién:** solo el Técnico asignado a la orden, con la cuenta activa (D-111, punto 9). El Agrónomo y el Gerente cierran una orden
   cancelándola o volviendo a activar el equipo.
2. **Fecha del hecho:** obligatoria, desde la fecha de creación de la orden hasta hoy. Es la de la bitácora, los consumos, los movimientos
   y los asientos. La fecha de resolución de la orden es la de hoy.
3. **Trabajo realizado:** obligatorio, de 1 a 300 caracteres sin espacios al borde.
4. **Resultado por equipo:** obligatorio para cada equipo de la orden: «Quedó funcionando» o «No se pudo reparar». El nodo solo admite
   «Quedó funcionando» o «No se pudo reparar» como dato de la bitácora: no cambia de estado (su situación la da la comunicación).
5. **Repuestos usados:** por cada reserva, la cantidad usada (0 o más; puede pasar lo reservado). Se pueden agregar repuestos no reservados de
   la categoría «Repuestos de hardware» habilitados y activos en el invernadero, cada uno una vez, con cantidad mayor que 0. Lo usado de un
   repuesto reservado cierra su reserva con utilizada = la menor entre lo usado y lo reservado, y devuelta = el resto; el exceso va en el
   consumo (como D-68, punto 2). No se valida contra el stock (extensión 5b).
6. **Monto y asiento:** el monto del consumo es la cantidad por el precio de referencia del repuesto en el invernadero al concretar
   (redondeo a 2 decimales, mitad hacia arriba). Un asiento por consumo; sin asiento si el monto es $0,00 (H11).
7. **Equipo que no se pudo reparar:** no se da de baja ni mueve stock: un equipo instalado no está en el stock (regla 8 de IOT-ALT-HDW). Lo da
   de baja, si corresponde, el Agrónomo o el Gerente con IOT-BAJ-HDW, o planifica un reemplazo (D-111, punto 10).
8. **La alerta de la orden** (R048, si es automática): se resuelve si su actuador quedó funcionando (postcondición c); si no, sigue activa.

**Frecuencia:** baja; la misma que IOT-PNF-MNT más las órdenes automáticas.

**Temas abiertos:** ninguno propio. Lo que se aparta de CU-06 preliminar está en D-111 (puntos 9, 10 y 13).

---

## Cómo se aplica (D-111)

### Modelo y migraciones

| Tarea | Migración | Qué |
|---|---|---|
| IOT-08a | `core` (la siguiente libre; hoy 0055) `accion_planificacion_mantenimiento` | `RegistroAuditoria.Accion.PLANIFICACION_MANTENIMIENTO` («Planificación de mantenimiento»): solo `choices` (`docs/patrones/auditoria.md`) |
| IOT-08b | `core` (la siguiente libre) `accion_concrecion_mantenimiento` | `CONCRECION_MANTENIMIENTO` («Concreción de mantenimiento»): solo `choices` |
| IOT-08b | `produccion` (la siguiente libre; hoy 0011) `bitacora_tipo_mantenimiento` | `Bitacora.TipoEvento.MANTENIMIENTO = "mantenimiento", "Mantenimiento técnico"`; **reemplaza** la restricción `bitacora_tipo_evento_valido` con la lista completa (como `0006_bitacora_tipo_comando`, de IOT-05) |
| IOT-08b | `iot` (la siguiente libre; hoy 0006) `mantenimiento_registro_bitacora` | `MantenimientoTecnico.registro_bitacora`: `OneToOneField("produccion.Bitacora", null=True, blank=True, on_delete=PROTECT, related_name="mantenimiento_tecnico")` (R056) |
| IOT-08b | `contabilidad` (la siguiente libre; hoy 0011) `cuenta_gastos_de_mantenimiento` | Migración **de datos**: la cuenta 5.1.08 «Gastos de Mantenimiento de Hardware», Resultado negativo, con los valores escritos en la migración (no importados de `cuentas.py`, como `0005_plan_de_cuentas`); su reversa la borra solo si no tiene movimientos |

IOT-08a **no** cambia modelos de `iot` ni de `produccion`: `MantenimientoTecnico`, `ReservaInsumo` y `Consumo.orden` ya tienen lo necesario.

### Servicios (todo en `iot/servicios/mantenimiento_manual.py`, nuevo)

Errores como en el resto del IoT: `ValidationError` con código, de campo o general (`_error_general`); `PermissionDenied` para otro rol;
`Http404` fuera del alcance de consulta.

**IOT-08a:**

| Función | Qué hace |
|---|---|
| `datos_para_planificar(actor, invernadero_id, equipo_id=None) -> DatosParaPlanificar` | Lectura. `invernadero`, `tecnico` (o `None`: extensión 2a), `tecnico_inactivo`, `equipos` (regla 4, con su clase, identificador, nombre o descripción, estado y sector), `repuestos` (regla 6: `InsumoInvernadero` con nombre, unidad y stock libre a hoy), `tipos`, `prioridades`, `hoy` y `preelegido` (`equipo_id` si se puede incluir). Sin consultas por fila |
| `resumir_planificacion(actor, datos) -> ResumenDePlanificacion` | Las mismas validaciones que `planificar_mantenimiento`, sin bloquear ni escribir (paso 5): equipos, Técnico, repuestos con libre a la fecha programada, `fuera_de_servicio` (los que pasarían) y avisos. Los errores, juntos (UI-06) |
| `propuesta_de_reemplazo(actor, invernadero_id, equipo_ids) -> PropuestaDeReemplazo(repuestos, sin_repuesto)` | Regla 6: `repuestos = [(insumo_invernadero_id, Decimal)]`, una unidad del insumo de cada equipo (sumadas si dos equipos tienen el mismo), solo los habilitados y activos en el invernadero; `sin_repuesto` son los equipos cuyo insumo no se puede reservar, para avisarlo (corregido el 29/11/2026 por IOT-08a: antes devolvía solo la lista) |
| `planificar_mantenimiento(actor, datos) -> MantenimientoTecnico` | IOT-PNF-MNT completo (abajo) |
| `lista_de_mantenimientos(actor, invernadero_id, estado=None, pagina=1)` | IOT-CNS-MNT regla 2. Una consulta por tabla (con `prefetch_related("hardware")`) |
| `ficha_de_mantenimiento(actor, orden_id) -> FichaDeMantenimiento` | IOT-CNS-MNT reglas 3 y 4: la orden, reservas, alerta, `puede_cancelar`, `puede_concretar` (IOT-08a lo dejó en `False`; IOT-08b lo da `True` al Técnico de la orden, con la cuenta activa, si está «a realizar») y, si está concretada, el registro de bitácora y los consumos |

`datos` de planificar: `DatosDeMantenimiento(invernadero_id, equipo_ids, tipo, prioridad, fecha_programada, descripcion, repuestos, sacar_de_servicio, tecnico_id=None)`,
con `repuestos = [(insumo_invernadero_id, cantidad)]` y `DatosDeMantenimiento.desde_post(post, invernadero_id)` para el formulario. `tecnico_id` (corregido el 29/11/2026 por IOT-08a) es el Técnico que mostró el
resumen: **solo se compara** con el del invernadero ya bloqueado (extensión 7a: uno vacío, que no es un número o de otra cuenta da `cambio_simultaneo`) y **nunca se usa para asignar**; `None` es «no vino» y no se compara.

**`planificar_mantenimiento`, en este orden:**

1. `_exigir_operador(actor)` (`PermissionDenied`); validación de los datos sin la base (regla 2, regla 5, repuestos repetidos o con cantidad
   ≤ 0, reemplazo sin repuestos): todos los errores juntos.
2. `transaction.atomic()` y bloqueos (D-111; `docs/patrones/bloqueos.md`, «IoT: mantenimiento manual»): las cuentas del actor y del
   Técnico (una consulta, por `id`) → el invernadero (`api_alertas.bloquear_invernadero_para_alertas`) → el `SistemaIoT` → los equipos
   (`Hardware`, por `id`) → los repuestos (`TipoInsumo` → `Insumo` → `InsumoInvernadero`, `docs/patrones/stock.md`, sección 5).
3. Después de bloquear: `_actor_sigue_activo`, `puede_operar` (si no, `_error_de_alcance`), sistema no dado de baja, Técnico asignado (si
   no, `sin_tecnico`), cada equipo del sistema del invernadero, en estado admitido (`equipo_no_disponible`) y sin otra orden «a realizar»
   (`equipo_en_otra_orden`, con el código), calibración solo sensores (`calibracion_solo_sensores`), repuestos de la categoría habilitados y
   activos (`repuesto_invalido`) y `stock.disponible_para_planificar(ids, fecha_programada)` ≥ cantidad (`stock_insuficiente`, con el
   texto de 5b). Si `sacar_de_servicio`: actuador con comando pendiente → `comando_pendiente` (`tiene_comando_pendiente`).
4. La orden: `MantenimientoTecnico` con `invernadero`, `tecnico` = el del invernadero, `agronomo` = el actor si es Agrónomo (si no, nulo),
   `estado_orden = a_realizar`, `fecha_creacion_orden = hoy`, `numero = ordenes.siguiente_numero()` (de `produccion`, como `crear_orden_automatica`), `alerta` nula; `hardware.set(...)`.
5. Las reservas: `produccion.servicios.reservas.reservar(orden, iin, cantidad, hoy)` por cada repuesto (no audita; devuelve la reserva).
6. Si `sacar_de_servicio`: cada sensor y actuador «activo» pasa a `fuera_de_servicio` (`save(update_fields=["estado_hardware"])`).
7. Aviso al Técnico (`notificaciones.notificar_a_varios([tecnico], titulo, detalle, excluir=actor)`, solo si está activo): título «Nueva
   orden de mantenimiento OT-0231», detalle «{Tipo} de {equipos} en {invernadero}, para el {fecha}. Prioridad {prioridad}.».
8. Un registro de auditoría `planificacion_mantenimiento` (D-36): entidad la orden; afectados la orden, las reservas y los equipos que
   cambiaron; en `datos` (corregido el 29/11/2026 por IOT-08a): `invernadero` y `tecnico` (referencias), `equipos_de_la_orden` (referencias; **no** `equipos`, que ya existe en
   `ETIQUETAS` con otro sentido, «Equipos dados de baja»), `tipo_mantenimiento` (con sus textos en `VALORES_VISIBLES`), `prioridad_orden`, `fecha_programada_orden` (dd/mm/aaaa), `repuestos`
   (una línea de texto «Relé 5 V: 2 unidad» por repuesto) y, si hubo, `fuera_de_servicio` (referencias) con `cambios.estado_hardware` (listas «identificador: Activo» → «identificador: Fuera de servicio»).
   Revisá las claves en `RegistroAuditoria.ETIQUETAS` y no reuses una con otro sentido (tema «Claves de auditoría del extracto» de `docs/temas_abiertos.md`).

**IOT-08b:**

| Función | Qué hace |
|---|---|
| `datos_para_concretar(actor, orden_id) -> DatosParaConcretar` | Lectura para el Técnico asignado (otro actor, `PermissionDenied`; orden de otro, `Http404`; orden no «a realizar», el mensaje de 1a): equipos con estado, reservas, repuestos que se pueden agregar, `hoy` y la propuesta (fecha de hoy; usado = reservado) |
| `resumir_concrecion(actor, orden_id, datos) -> ResumenDeConcrecion` | Paso 5: las mismas validaciones sin bloquear; `activados`, `sin_reparar`, por repuesto `usado`, `devuelto` y `faltante` (lo que el stock registrado no cubre, extensión 5b) |
| `concretar_mantenimiento(actor, orden_id, datos) -> ResultadoConcrecion(orden, bitacora, consumos, asientos, activados, sin_reparar)` | IOT-CNC-MNT completo (abajo) |

`datos` de concretar: `DatosDeConcrecion(fecha, trabajo, resultados, usados, agregados)`, con `resultados = {equipo_id: "funcionando" |
"sin_reparar"}`, `usados = {reserva_id: cantidad}` y `agregados = [(insumo_invernadero_id, cantidad)]`.

**`concretar_mantenimiento`, en este orden:**

1. Actor Técnico activo (`PermissionDenied`); validación sin la base (reglas 2 a 5: `fecha_invalida`, `trabajo_obligatorio`,
   `trabajo_largo`, `resultado_incompleto` si falta algún equipo o sobra uno ajeno, `cantidad_invalida`, `repuesto_repetido`).
2. `transaction.atomic()` y bloqueos: las cuentas del actor y de los que se notifican → el invernadero → el `SistemaIoT` → los equipos de
   la orden → los repuestos (reservados y agregados, orden de `stock.md`) → la orden y sus reservas (relectura con `select_for_update`) →
   **el ejercicio, último**, lo bloquea `registrar_asiento_automatico` (`docs/patrones/asientos.md`, sección 2).
3. Después de bloquear: orden «a realizar» y del actor (si no, el mensaje de 1a con código `orden_no_pendiente` u `orden_de_otro`); las
   reservas son las mismas que vio el resumen (si no, `ordenes_cambiaron`); repuestos agregados válidos; un actuador «sin reparar» que
   estaba activo, sin comando pendiente (`comando_pendiente`).
4. Equipos: «funcionando» y «fuera de servicio» → `activo` y `api_alertas.resolver_alerta_de_estado(invernadero.pk, tipo, f"hw:{id}")` para
   cada tipo de `TIPOS_DE_FALLA` (lo mismo que hace `volver_a_activar` en `iot/servicios/hardware.py`: **sacalo a una función de núcleo**
   que usen los dos, sin cambiar las pruebas de IOT-02 ni de IOT-07). «Sin reparar» y «activo» (sensor o actuador) → `fuera_de_servicio`.
   El nodo no cambia.
5. La orden: `estado_orden = concretada`, `fecha_resolucion_orden = hoy` (sin `motivo_cancelacion`).
6. La bitácora: `Bitacora` con `tipo_evento = mantenimiento`, `invernadero` de la orden, `fecha_bitacora = fecha`, hora actual,
   `responsable = actor`, `sectores` = los de los equipos que tienen sector, sin lote ni etapa, y `descripcion_evento` (máx. 500, recortada con
   «…»): «OT-0231 · {Tipo}: {trabajo}. Funcionando: {identificadores}. Sin reparar: {identificadores}.» (omití la parte vacía). Después,
   `orden.registro_bitacora = bitacora`.
7. Repuestos: por cada uno con cantidad usada > 0, `produccion.servicios.consumos.registrar_consumo_de_orden(orden, iin, cantidad, fecha,
   actor)`; por cada reserva, `consumos.cerrar_reserva(reserva, min(usado, reservado), reservado − min(usado, reservado))`.
8. Asientos: por cada consumo, `asentar_consumo_de_mantenimiento(actor, consumo, fecha)` en `iot/servicios/asientos_de_mantenimiento.py`
   (nuevo): `asientos.registrar_asiento_automatico(actor, consumo, fecha, [(cuentas.GASTOS_DE_MANTENIMIENTO_DE_HARDWARE, DEBE, importe),
   (cuentas.INSUMOS_EN_STOCK, HABER, importe)], descripcion=consumo.descripcion_evento[:300])`, con `importe = monto_consumo` a 2 decimales;
   `None` si es $0,00. **No atrapes** `contabilidad_no_iniciada` (patrón de asientos, 2b). El enlace del asiento a su origen ya lo da el
   registrante de `produccion` («Consumo · …»): no registres otro.
9. `alertas_de_stock.reevaluar_alertas_del_insumo(iin_id)` por cada repuesto tocado. *(Corregido el 29/11/2026 por IOT-08b: va ANTES de los asientos (paso 8): la reevaluación vuelve a bloquear el invernadero y nada
   puede bloquearse después del ejercicio.)*
10. Aviso al responsable del IoT del invernadero (D-111, punto 14): título «Se concretó la orden OT-0231», detalle «{Técnico}: {trabajo}» y,
    si hubo equipos sin reparar, «{identificadores} no se pudieron reparar: dalos de baja desde su ficha o planificá un reemplazo.».
11. Un registro de auditoría `concrecion_mantenimiento`: entidad la orden; afectados la orden, la bitácora, los consumos, las reservas, los
    equipos que cambiaron, las alertas resueltas y los asientos; en `datos`, `fecha`, `funcionando`, `sin_reparar` y `repuestos` (nombre,
    usado y devuelto, como texto). *(Corregido el 29/11/2026 por IOT-08b: las claves son `fecha_del_trabajo`, `trabajo_realizado`, `equipos_funcionando`, `equipos_sin_reparar` y `repuestos_usados`; `repuestos` ya significa
    «Repuestos reservados» (IOT-08a). Ver «Correcciones de la aplicación de IOT-08b».)*

### Pantallas

Siguen `.claude/rules/interfaz.md` (Diseño v2, INV-02: nada se valida ni se recalcula mientras se escribe; UI-06: resumen y errores a la
vista; tablas como tarjetas en el celular; clases en lugar de `style`). No hay prototipo de estas pantallas: diseñalas con los componentes
existentes de `iot` (la ficha del equipo y la de la regla de actuación son la referencia más cercana) y anotá en el «Cierre» de la tarea
lo que decidiste (D-61).

| Pantalla | URL (nombre) | Tarea | Qué tiene |
|---|---|---|---|
| Pestaña «Mantenimiento» | `iot/mantenimientos/` (`iot:mantenimientos`) | 08a | Selector de invernadero (como las otras pestañas), filtro por estado, la lista de la regla 2 de IOT-CNS-MNT y «Planificar mantenimiento» si el actor opera ese invernadero. Va en `_pestanas.html` después de «Hardware» |
| Planificar | `iot/mantenimientos/planificar/?invernadero=<id>[&equipo=<id>]` (`iot:mantenimiento_planificar`) | 08a | Formulario: equipos (casillas agrupadas por clase, con estado y sector), tipo, prioridad, fecha, descripción, repuestos (filas con insumo, cantidad y «Libre: n {unidad}»; «Agregar repuesto»; con tipo «Reemplazo», el botón «Proponer un repuesto por equipo») y la casilla «Sacar de servicio los equipos ahora» con su ayuda (qué deja de hacer un equipo fuera de servicio). «Ver resumen» → resumen → «Planificar». El cambio de tipo o de equipos redibuja la parte de repuestos sin validar (`hx-swap="innerHTML show:none"`, `data-sin-envio-en-curso`) |
| Ficha de la orden | `iot/mantenimientos/<orden_id>/` (`iot:mantenimiento_ficha`) | 08a (la parte de concretada, 08b) | IOT-CNS-MNT reglas 3 y 4. «Cancelar orden» abre la ventana de IOT-07 y llama a `cancelar_mantenimiento` (ruta nueva `iot/mantenimientos/<orden_id>/cancelar/`, `iot:mantenimiento_cancelar`; la de la ficha del equipo queda igual) |
| Ficha del equipo | (la de IOT-02) | 08a | Los códigos de la sección «Órdenes de mantenimiento» enlazan a la ficha de la orden; botón «Planificar mantenimiento» (regla 5 de IOT-CNS-MNT) |
| Inicio del Técnico | (sección de IOT-07) | 08a: enlace «Ver»; 08b: «Ver y concretar» | Cada orden enlaza a su ficha. La línea de abajo cambia (ver «Lo que cambia de IOT-07») |
| Concretar | `iot/mantenimientos/<orden_id>/concretar/` (`iot:mantenimiento_concretar`) | 08b | Pensada para el celular: fecha, «Trabajo realizado», por equipo dos opciones grandes («Quedó funcionando» / «No se pudo reparar»), repuestos reservados con la cantidad usada, «Agregar repuesto usado», «Ver resumen» → resumen (con los avisos de 5b) → «Concretar» |

Permisos de las vistas: la lista y planificar, Agrónomo y Gerente (planificar, solo quien opera; quien solo consulta ve la lista sin el
botón); la ficha, además el Técnico de la orden; concretar, solo el Técnico de la orden. El menú no cambia: el Técnico llega por su Inicio.

### Lo que cambia de IOT-07 (`mantenimiento_automatico.md`)

- **Inicio del Técnico:** IOT-08a agrega a cada orden el enlace a su ficha («Ver»); IOT-08b lo cambia por «Ver y concretar» y reemplaza la
  línea «Las órdenes las cierra el Agrónomo: cancelándolas o volviendo a activar el equipo.» por «Cuando termines el trabajo, entrá a la
  orden y tocá «Concretar». Si una orden ya no hace falta, la cancela el Agrónomo.».
- **Textos de las bajas** (IOT-08b): equipo, «Está en la orden de mantenimiento OT-0231, a realizar: la concreta el Técnico o la cancelás
  desde la ficha de la orden.»; sistema, «Hay {n} orden(es) de mantenimiento a realizar ({códigos}): las concreta el Técnico o las cancelás
  desde la ficha de cada orden.».
- La cancelación, el traspaso del Técnico, las asignaciones de la cuenta y la orden automática **no cambian**. La bandeja del Capataz y las
  listas de `produccion` siguen sin mostrar mantenimientos (D-79, punto 1).

### Lo que usa de otras apps (sin cambiarlo, salvo lo dicho)

- `produccion`: `reservas.reservar`, `consumos.registrar_consumo_de_orden`, `consumos.cerrar_reserva` (`docs/api/produccion.md`, secciones
  9 y 10); `ordenes.cancelar_orden_incluida` (ya lo usa IOT-07). En `produccion/servicios/bitacora.py`, IOT-08b suma
  `Bitacora.TipoEvento.MANTENIMIENTO` a `TIPOS_DE_FILTRO`.
- `inventario`: `stock.disponible_para_planificar`, `alertas_de_stock.reevaluar_alertas_del_insumo`, la categoría
  `REPUESTOS_DE_HARDWARE` (`inventario/categorias.py`).
- `contabilidad` (IOT-08b): la constante nueva `GASTOS_DE_MANTENIMIENTO_DE_HARDWARE = "5.1.08"` en `cuentas.py`, en `TODAS` (después de
  `GASTOS_GENERALES`) y su texto en `DESCRIPCION_DE_CUENTA`: «Repuestos de hardware usados en los mantenimientos técnicos. La mueve: la
  concreción de un mantenimiento (Debe).»; la de `INSUMOS_EN_STOCK` suma «mantenimientos» a sus Haber. Las pruebas de `contabilidad` que
  cuentan 19 cuentas pasan a 20 (`test_con_cns_pct.py`, `test_plan_de_cuentas_datos.py`) y la que compara la migración con `cuentas.py`
  incluye la nueva migración.
- `core`: las dos acciones de auditoría; `notificaciones.notificar_a_varios`.

### Estadísticas

Sin cambios: «Consumo de insumos» de las estadísticas de producción ya suma todos los `Consumo` del invernadero, así que los repuestos de un
mantenimiento aparecen en la categoría «Repuestos de hardware». El plan de cuentas y el libro muestran la cuenta 5.1.08 sin tocar nada (se
leen de la tabla de cuentas). Si una prueba de `estadisticas` fija la lista de cuentas, avisá antes de cambiarla.

---

## Correcciones de la aplicación de IOT-08a (corregido el 29/11/2026 por IOT-08a)

Lo que el código hace distinto de lo escrito arriba (decidido con el estudiante al programar IOT-08a; también en el «Cierre» de la tarea):

1. **Errores nuevos de `planificar_mantenimiento` y `resumir_planificacion`:** `sin_sistema` (general: el invernadero no tiene un sistema IoT activo o desconectado, también vuelto a verificar después de bloquear), `equipos_obligatorios`, `tipo_invalido`, `prioridad_invalida`,
   `fecha_invalida`, `descripcion_obligatoria`, `descripcion_larga`, `repuesto_repetido`, `cantidad_invalida` (incluye más decimales de los que admite la unidad) y `reemplazo_sin_repuestos`. Los errores de campo van juntos (UI-06); una fila de repuesto sin insumo o sin cantidad es `repuesto_invalido` o `cantidad_invalida`.
2. **Quien solo consulta:** `datos_para_planificar` y `propuesta_de_reemplazo` dan `PermissionDenied` (la vista lo atrapa: avisa «Solo consultás el IoT de este invernadero: lo opera su Agrónomo.» y vuelve a la lista, nunca un 403 pelado); `resumir_planificacion` y `planificar_mantenimiento`
   dan el error general `fuera_de_alcance`, como la cancelación (cubre también a quien dejó de operar entre el resumen y la confirmación).
3. **«Quién la planificó» (ficha):** se decide por la alerta y no por el Agrónomo nulo: con Agrónomo, él; sin Agrónomo y con alerta, «InfoPonia»; sin alerta y sin Agrónomo, el Gerente, leído del registro de auditoría `planificacion_mantenimiento` de esa orden; sin dato, «—»
   (mejora futura: un campo propio, `docs/temas_abiertos.md`).
4. **Lecturas:** `ResumenDePlanificacion(invernadero, tecnico, tecnico_inactivo, equipos, tipo_texto, prioridad_texto, fecha_programada, descripcion, repuestos, fuera_de_servicio, avisos)`; `DatosParaPlanificar` suma `sistema`; `FichaDeMantenimiento` trae `planifico`, `automatica`, `vencida`.
   Los equipos salen agrupados (nodo, sensores, actuadores), cada grupo por identificador; el nodo se nombra con su nombre, como la ficha del sistema IoT.
5. **Aviso al Técnico:** título «Nueva orden de mantenimiento OT-0231»; detalle «{Tipo} de {equipos} en {invernadero}, para el {dd/mm/aaaa}. Prioridad alta.» (la prioridad en minúscula, como la orden automática), hasta 500 con «…».
6. **Pantallas:** el resumen es la misma página con los datos en campos ocultos («Cambiar datos» vuelve al formulario); el cambio de **tipo** redibuja los repuestos sin validar (el de equipos no: «Proponer un repuesto por equipo» lee los equipos tildados al tocarlo);
   cada opción de repuesto trae su «libres hoy» (en vez de una etiqueta por fila); «Quitar» es un botón por fila. El filtro por estado son chips-enlace con `aria-current`.
7. **Cancelar desde la ficha de la orden** (`iot:mantenimiento_cancelar`): el aviso «La alerta «comando fallido» sigue activa…» de la ventana (y del mensaje de éxito) solo sale si la orden tiene esa alerta y sigue activa; una planificada dice «Los equipos conservan su estado: si alguno quedó fuera de servicio, volvé a activarlo desde su ficha.».
   `mantenimiento_automatico.md` («Cancelar la orden desde la ficha», «el resumen») queda por actualizar a ese texto.
8. **La auditoría de la cancelación:** `cancelada_desde = iot` se muestra «IoT» (antes «Ficha del equipo (IoT)»), porque ahora también se cancela desde la ficha de la orden.

---

## Correcciones de la aplicación de IOT-08b (corregido el 29/11/2026 por IOT-08b)

Lo que el código hace distinto de lo escrito arriba (decidido con el estudiante al programar IOT-08b; también en el «Cierre» de la tarea):

1. **Claves de la auditoría `concrecion_mantenimiento`** (D-36; todas con etiqueta en `RegistroAuditoria.ETIQUETAS`): `datos` = `fecha_del_trabajo` (dd/mm/aaaa), `trabajo_realizado`, `equipos_funcionando` y `equipos_sin_reparar` (referencias; **el nodo figura
   aunque no cambie de estado**, para que la ficha le muestre su resultado), `repuestos_usados` (una línea por repuesto: «Relé 5 V: usado 2 unidad, devuelto 1 unidad» o «Fusible: usado 1 unidad (sin reserva)») y, si hubo,
   `alertas_resueltas`; `cambios` = `estado` (a_realizar → concretada), `fecha_resolucion_orden` y, si cambió alguno, `estado_hardware` (listas «norte/extractor: Fuera de servicio» → «norte/extractor: Activo»). No se usan `fecha`,
   `funcionando`, `sin_reparar` ni `repuestos` (el último ya significa «Repuestos reservados»). Afectados: la orden, la bitácora, los consumos, las reservas, los equipos que cambiaron, las alertas resueltas o creadas y los asientos.
2. **`DatosDeConcrecion`** suma `estados_vistos` (`{equipo_id: estado}`) y `desde_post(post)`. `estados_vistos` es el estado de cada equipo que mostró el resumen (campos ocultos `estado_<id>`): solo se compara con el de ahora
   (extensión 7b, `equipos_cambiaron`); `None` es «no vino» y no se compara. `desde_post` nunca lanza: las listas paralelas (`reserva`/`usado`, `agregado_insumo`/`agregado_cantidad`) de distinto largo se completan con vacío y el servicio las rechaza con su código.
3. **5b y los repuestos sin lotes** (decisión del estudiante): «Agregar repuesto usado» ofrece solo los repuestos habilitados con al menos un lote (común); un repuesto que NUNCA tuvo un lote, si llega igual (un POST armado a mano o una reserva sin lotes con
   cantidad usada mayor que cero), da el error de campo `repuesto_sin_stock_registrado` («{repuesto} nunca tuvo stock registrado en este invernadero: pedile al Agrónomo que registre su ingreso, o quitalo de la lista y anotalo en el trabajo realizado.»),
   en «agregados» o en «usados». Un repuesto reservado cuyo stock se consumió del todo (con lotes en cero) NO da este error: es el faltante de la 5b y se concreta; con usado 0 tampoco.
4. **Códigos de error** (por campo, juntos, UI-06): `fecha` (`fecha_invalida`), `trabajo` (`trabajo_obligatorio`, `trabajo_largo`), `resultados` (`resultado_incompleto`, `comando_pendiente`), `usados` (`cantidad_invalida`, `repuesto_sin_stock_registrado`),
   `agregados` (`cantidad_invalida`, `repuesto_repetido`, `repuesto_invalido`, `repuesto_sin_stock_registrado`). Generales: `orden_no_pendiente`, `orden_de_otro` (1a), `ordenes_cambiaron` (las reservas no son las del resumen o llega el id de una reserva
   que no es de la orden), `equipos_cambiaron` (7b) y `cambio_simultaneo` (cambió quién recibe el aviso). Una cantidad es inválida si no es un número finito, es negativa, pasa de 99.999.999.999 o tiene más decimales de los que admite la unidad.
5. **Extensión 1a**: al abrir una orden que nunca fue del Técnico, `Http404` (`datos_para_concretar`); al resumir o confirmar una orden que se le reasignó a otro con el formulario abierto, `orden_de_otro`: «Esta orden ya no está a tu cargo para concretar: se
   le asignó a otro Técnico.» (sin datos de la orden). Una cancelada o concretada: «…: se canceló («{motivo}»).» o «…: ya se concretó.».
6. **Bloqueos y orden** (`docs/patrones/bloqueos.md`, «IoT: mantenimiento manual»): el Técnico no opera el IoT, así que `concretar_mantenimiento` no usa `_bloquear_hasta_los_equipos` (que exige `puede_operar`) sino su propio orden: cuentas (el Técnico y los
   responsables del aviso, una consulta) → invernadero → sistema y equipos → repuestos (`TipoInsumo` → `Insumo` → `InsumoInvernadero` → `LoteInsumo`) → la orden y sus reservas → el ejercicio, último. La reevaluación de las alertas de stock va antes de
   los asientos. Si entre el resumen y la confirmación cambió quién recibe el aviso: `cambio_simultaneo`. Verificado el 29/11/2026: tomar el ejercicio antes que las cuentas, a propósito, hace fallar la prueba del orden invertido (y solo esa).
7. **Extensión 7a y el monto $ 0,00**: `asentar_consumo_de_mantenimiento` devuelve `None` sin llamar al servicio de asientos si el monto redondea a $ 0,00 (la base exige `referencia_precio > 0`, así que un repuesto «de precio $ 0» no existe; el cero sale por redondeo,
   por ejemplo 0,001 kg × $ 0,01): ese consumo no exige el ejercicio. Con monto mayor que cero y sin ejercicio, `contabilidad_no_iniciada` (no se atrapa). La prueba de este caso de uso está en `iot/tests/test_iot_cnc_mnt.py` (`IotCncMntSinContabilidadTests`) y no
   en `contabilidad/tests/test_contabilidad_no_iniciada.py`: A1 de D-37 no deja que `contabilidad` importe `iot`.
8. **Avisos** (postcondición i): el responsable es el Agrónomo si su cuenta está activa y, si no, el Gerente activo (D-09: solo puede haber uno). Sin responsable activo, se concreta sin aviso y sin error. El aviso de equipos sin reparar incluye al nodo
   si se lo marcó así; `ResultadoConcrecion.sin_reparar` no (no cambió de estado).
9. **Nombre del nodo**: los textos (bitácora, aviso, auditoría), el formulario de planificar, la página de concretar y el Inicio del Técnico lo nombran con su nombre (`nombre_nodo`, helper `identificador_de`). La ficha de la orden, el resumen de planificar y la lista
   (IOT-08a) lo muestran como «Nodo central»: quedó sin unificar (ver `docs/temas_abiertos.md`).
10. **Pantalla «Concretar»** (`iot:mantenimiento_concretar`): fecha, «Trabajo realizado», por equipo dos tarjetas de opción (el componente `bigopt` con `opt` del sistema, con radios) con el efecto de cada una dicho, «Repuestos reservados» con la cantidad usada y
    «Otros repuestos usados» (sin validar al agregar o quitar, INV-02), «Ver resumen» y «Concretar». El resumen es la misma página con los datos en campos ocultos (también `estado_<id>`).
