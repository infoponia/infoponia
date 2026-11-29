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

<!-- Al cerrar, Claude Code escribe los pasos para el estudiante, con mucho detalle (`docs/patrones/verificacion_a_mano.md`, D-96): qué crear a mano (no hay cargadores) con valores concretos, dónde tocar,
qué tiene que ver, por rol y por estado, y qué cubre ya una prueba. Incluye el paso de «navegador real» (el formulario de planificar se envía hasta el final, también desde el celular).
Antes de los pasos van tres listas: **Verifiqué** (el recorrido y las migraciones, con su resultado), **Lo cubre una prueba** (nombre de la prueba) y **No pude verificar** (y por qué). -->

## Cierre (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code suma:
### Pantallas: lo que se decidió (no hay prototipo, D-61)
| Pantalla | Qué se hizo | Por qué (paso o regla) |
-->
