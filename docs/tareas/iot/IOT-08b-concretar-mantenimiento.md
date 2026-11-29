# IOT-08b · Concretar un mantenimiento técnico (con bitácora, consumo de repuestos y asiento)

Estado: pendiente | App: iot (y migraciones en core, produccion y contabilidad) | Rama: feature/iot-08b-concretar-mantenimiento | Ronda: IoT 2 · Mantenimiento técnico

Depende de: **IOT-08a** (la ficha de la orden, las reservas de repuestos y el enlace del Inicio), **COM-04a** (`consumos.cerrar_reserva`,
`consumos.registrar_consumo_de_orden` y `Consumo.orden`), **CON-04a** (cómo un caso de uso de producción asienta un consumo) y **CON-05**
(«sin ejercicio no hay asiento»). Si alguna no está mergeada, frená.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo
que necesitás no está en «Leer», frená (L9). No hay prototipo de estas pantallas: diseñalas con los componentes de `iot` y anotá en el
«Cierre» lo que decidiste (D-61).

**Qué resuelve.** El Técnico **concreta** una orden de mantenimiento, manual o automática: dice cuándo hizo el trabajo, qué hizo, cómo quedó
cada equipo y qué repuestos usó. El equipo reparado vuelve a «activo» con sus alertas de falla resueltas; el que no tiene arreglo queda fuera
de servicio y el Agrónomo recibe el aviso; los repuestos salen del stock, con su asiento en la cuenta nueva 5.1.08 «Gastos de Mantenimiento
de Hardware»; y queda un registro de bitácora del mantenimiento (R056).

## Casos de uso incluidos

| Código | Caso de uso | Extracto | Marcas |
|---|---|---|---|
| IOT-CNC-MNT | Concretar Mantenimiento Técnico (todo) | docs/casos_de_uso/iot/mantenimiento_manual.md | v0.1, aprobada (D-111) |
| IOT-CNS-MNT | Consultar Mantenimientos: la ficha de una orden **concretada** y el botón «Concretar» (regla 3 y 4) | docs/casos_de_uso/iot/mantenimiento_manual.md | Lo demás es de IOT-08a |
| IOT-BAJ-HDW, IOT-BAJ-SIS | Bajas: **los textos** de la precondición d (regla 2 y regla 4) | docs/casos_de_uso/iot/mantenimiento_manual.md, «Lo que cambia de IOT-07» | Solo el texto (D-111, punto 18) |
| CON-CNS-PCT | Consultar plan de cuentas: la cuenta **5.1.08** | docs/casos_de_uso/contabilidad/plan_de_cuentas.md | D-111, punto 13 |

## Leer

- Casos de uso:
  - `docs/casos_de_uso/iot/mantenimiento_manual.md`: IOT-CNC-MNT completo, las reglas 3 y 4 de IOT-CNS-MNT y, de «Cómo se aplica», las
    filas de IOT-08b de «Modelo y migraciones», «Servicios» (la parte de IOT-08b), «Pantallas» (las filas de 08b), «Lo que cambia de
    IOT-07», «Lo que usa de otras apps» y «Estadísticas»;
  - de `docs/casos_de_uso/iot/hardware.md`: IOT-MOD-HDW (postcondición b, reglas 7 y 8) y la regla 2 de IOT-BAJ-HDW;
  - de `docs/casos_de_uso/contabilidad/plan_de_cuentas.md`: la regla 2 y la tabla de «Cómo se aplica».
- Modelo: docs/modelo/iot.md («MantenimientoTecnico»); docs/modelo/produccion.md («Bitacora», «Consumo», «ReservaInsumo» y «Listas
  fijas»); docs/modelo/contabilidad.md («Plan de cuentas aprobado»).
- Decisiones: **D-111**, D-68 (puntos 2 y 3), D-73, D-79, D-84 (punto 7), D-86, D-92 (puntos 4 a 6), D-102, D-107, D-36, D-37, D-44, D-61.
- API: docs/api/produccion.md (secciones 9 y 10: `cerrar_reserva`, `registrar_consumo_de_orden`); docs/api/stock.md (regla 3,
  `reevaluar_alertas_del_insumo`); docs/api/asientos.md (completo); docs/api/alertas.md (`resolver_alerta_de_estado`);
  docs/api/notificaciones.md.
- Patrones: docs/patrones/asientos.md (completo), docs/patrones/bloqueos.md («IoT: mantenimiento manual» y «Contabilidad: el ejercicio se
  bloquea último»), docs/patrones/datos_de_migracion.md, docs/patrones/auditoria.md, docs/patrones/verificacion_a_mano.md.
- Reglas: .claude/rules/pruebas.md, .claude/rules/interfaz.md.
- Código a leer: `iot/servicios/mantenimiento_manual.py` (IOT-08a), `iot/servicios/hardware.py` (`volver_a_activar`, `TIPOS_DE_FALLA`,
  `tiene_comando_pendiente`), `iot/servicios/mantenimiento.py` (los textos de las bajas, `seccion_de_mantenimientos`);
  `produccion/servicios/consumos.py`, `produccion/servicios/asientos_de_produccion.py` (`asentar_consumo`, `enlace_de_origen`),
  `produccion/servicios/bitacora.py` (`TIPOS_DE_FILTRO`), `produccion/migrations/0006_bitacora_tipo_comando.py` (el modelo de la migración
  que reemplaza la restricción); `contabilidad/cuentas.py`, `contabilidad/migrations/0005_plan_de_cuentas.py`,
  `contabilidad/tests/test_plan_de_cuentas_datos.py`, `contabilidad/tests/test_con_cns_pct.py`, `contabilidad/tests/fabricas.py`.

## Límites

- Crea modelos: ninguno. Suma el campo `MantenimientoTecnico.registro_bitacora` (R056) y el valor `mantenimiento` de
  `Bitacora.TipoEvento`.
- Migraciones (cada una la siguiente libre de su app; los nombres, en «Modelo y migraciones» del extracto):
  - `core` `00NN_accion_concrecion_mantenimiento` (solo `choices`);
  - `produccion` `00NN_bitacora_tipo_mantenimiento` (el valor y la restricción `bitacora_tipo_evento_valido` reemplazada con la lista
    completa);
  - `iot` `00NN_mantenimiento_registro_bitacora` (depende de la de `produccion`);
  - `contabilidad` `00NN_cuenta_gastos_de_mantenimiento` (**de datos**: la cuenta 5.1.08; reversible).
- Permitido fuera de la app:
  - `core/models.py`: la acción `CONCRECION_MANTENIMIENTO`, en `ACCIONES_DE_NEGOCIO` y sus etiquetas;
  - `produccion/models.py`: solo el valor `MANTENIMIENTO` de `Bitacora.TipoEvento` y su restricción; `produccion/servicios/bitacora.py`:
    solo sumarlo a `TIPOS_DE_FILTRO`. Nada más de `produccion`: si `cerrar_reserva` o `registrar_consumo_de_orden` no hacen lo que dice la
    API, frená y avisá;
  - `contabilidad/cuentas.py`: la constante `GASTOS_DE_MANTENIMIENTO_DE_HARDWARE`, `TODAS` y `DESCRIPCION_DE_CUENTA` (el texto de la cuenta
    nueva y el de `INSUMOS_EN_STOCK`); las pruebas de `contabilidad` que cuentan 19 cuentas y los comentarios que dicen «19 cuentas»;
  - `docs/modelo/contabilidad.md` y `docs/casos_de_uso/contabilidad/plan_de_cuentas.md`: **ya traen** la cuenta 5.1.08 (este lote); si no
    coinciden con lo que programaste, avisá;
  - al cerrar (M3), los textos de `docs/tareas/README.md`, `docs/estado.md`, `docs/disparadores.md` (si dejás algo), el extracto (con la
    marca «corregido el dd/mm/aaaa» si corregiste algo) y la sección de la tarea en `docs/revisiones_pendientes.md`.
- Dependencias nuevas: ninguna.
- Fuera de alcance: dar de baja un equipo sin arreglo (lo hace el Agrónomo con IOT-BAJ-HDW, D-111 punto 10); generar sola una orden de
  reemplazo; mover stock o asentar por el equipo retirado (no está en el stock: regla 8 de IOT-ALT-HDW); el historial del Técnico; cambiar el
  número de serie del equipo reemplazado; la orden de trabajo genérica.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Migraciones y modelo.** Pruebas (`iot/tests/test_modelos_mantenimiento.py`, suma):
   - una bitácora de tipo `mantenimiento` se guarda; un tipo inventado sigue rechazado por la restricción;
   - `registro_bitacora` es único (dos órdenes no comparten registro);
   - la cuenta 5.1.08 existe con su nombre y su tipo después de migrar, y `cuentas.TODAS` la tiene en orden (corré **todas** las de
     `contabilidad`: las que contaban 19 pasan a 20 y las demás no cambian).
   Prueba de migración (`@tag("migracion")`): las cuatro migran y vuelven atrás (la de `contabilidad` no borra la cuenta si tiene movimientos).
2. **El núcleo de volver a activar.** Sacá de `volver_a_activar` la parte que pasa un equipo a «activo» y resuelve sus alertas de falla a una
   función que usen los dos. Corré **todas** las de `test_iot_mod_hdw.py` y `test_iot_mod_hdw_ordenes.py`: no cambian.
3. **Concretar** (`datos_para_concretar`, `resumir_concrecion`, `concretar_mantenimiento`, `asentar_consumo_de_mantenimiento`). Pruebas
   (`iot/tests/test_iot_cnc_mnt.py`, `IotCncMntServicioTests`, con `PlanDeCuentasMixin`):
   - cada postcondición (a a j) con cada campo; la bitácora con su descripción y sus sectores; las reservas «consumida» y «cancelada»;
   - un equipo «funcionando» que estaba fuera de servicio pasa a activo y se resuelven sus dos alertas de falla; uno que estaba activo
     sigue igual; uno «sin reparar» que estaba activo pasa a fuera de servicio; el nodo no cambia;
   - una orden **automática** se concreta y su alerta «comando fallido» se resuelve si el actuador quedó funcionando (regla 8);
   - los repuestos: usado igual a lo reservado, menor, 0, mayor (el exceso en el consumo, la reserva topeada) y uno agregado sin reserva;
   - el faltante sin lote (5b) no impide concretar y el resumen lo avisa;
   - el asiento: cuenta 5.1.08 al Debe y 1.1.04 al Haber por el monto, con la fecha del hecho; sin asiento si el monto es $0,00; sin
     repuestos, ningún asiento; `verificar_invariantes_contables()` al final;
   - cada extensión (1a con la orden cancelada y con la orden traspasada, 5a con cada regla de la 2 a la 5, 5c, 7b);
   - quién: el Técnico de la orden sí; otro Técnico, el Agrónomo y el Gerente, no; el Técnico con la cuenta inactiva, no;
   - la alerta de stock bajo se reevalúa;
   - todo o nada: un fallo forzado después del asiento no deja nada (ni el asiento, ni el consumo, ni el cambio de estado).
   En `contabilidad/tests/test_contabilidad_no_iniciada.py`, sumá la de este caso de uso: con repuestos con precio y sin ejercicio, no se
   concreta (7a); sin repuestos, se concreta igual.
4. **Concurrencia** (en `test_mantenimiento_manual_concurrencia.py`, `IotCncMntConcurrenciaTests`): dos concreciones con repuestos a la vez
   (de órdenes distintas) toman números de asiento distintos y sin hueco; concretar y cancelar la misma orden a la vez: una sola gana; y la
   prueba que rompe el orden (el ejercicio antes que las filas del IoT) falla por *deadlock* (patrón de asientos, sección 4).
5. **Textos de las bajas y el Inicio** («Lo que cambia de IOT-07»). Corré **todas** las de `test_iot_baj_hdw.py`, `test_iot_baj_sis.py` y
   `test_inicio_tecnico.py` con los textos nuevos.
6. **Pantallas** (filas de 08b): «Concretar» en la ficha y en el Inicio del Técnico, la página de concretar con su resumen, y la ficha de
   una orden concretada (trabajo, resultado por equipo, repuestos usados y devueltos). La bitácora del invernadero lista el registro y su
   filtro tiene «Mantenimiento técnico». Pruebas (`IotCncMntVistaTests`): permisos de cada URL; el flujo con HTMX y sin JavaScript; los
   errores y el resumen a la vista (UI-06); la ventana de «contabilidad no iniciada» (7a) sale del middleware; en el celular, las dos
   opciones por equipo se leen como tarjetas.
7. **Recorrido** (`iot/tests/test_recorrido_concretar_mantenimiento.py`, D-96): un comando falla y crea la orden automática; el Técnico la
   concreta con «Quedó funcionando» y un repuesto no reservado, y el actuador vuelve a activo sin la alerta; el Agrónomo planifica un
   reemplazo de dos sensores con dos repuestos; el Técnico lo concreta con uno «funcionando» y otro «sin reparar»; el Agrónomo recibe el
   aviso; el Contador ve los dos asientos en la cuenta 5.1.08 del libro; la bitácora muestra los dos registros. Corré la red de pantallas.

Si el tiempo apremia, lo último que se recorta es: el aviso de faltante en el resumen (el faltante se registra igual); se anota como
disparador.

## Hecho cuando

- El Técnico concreta una orden manual y una automática desde su Inicio, en el celular, y cada equipo queda en el estado que corresponde.
- Los repuestos usados salen del stock, cierran sus reservas y generan su asiento en 5.1.08; sin ejercicio, la concreción con repuestos se
  rechaza con la ventana de CON-05.
- La bitácora del invernadero muestra el mantenimiento y la ficha de la orden lo detalla.
- Ninguna prueba de IOT-02 a IOT-08a, de `produccion`, de `inventario`, de `contabilidad` (salvo el conteo de cuentas) ni de `estadisticas`
  cambia de resultado.
- Pruebas: `iot/tests/test_iot_cnc_mnt.py` (`IotCncMntServicioTests` y `IotCncMntVistaTests`), la de concurrencia, la de «contabilidad no
  iniciada» y el recorrido.
- Comando de pruebas: python manage.py test iot.tests produccion.tests contabilidad.tests estadisticas.tests core.tests --keepdb --parallel
  --exclude-tag concurrencia --exclude-tag migracion (y las de concurrencia y de migración de esta tarea, con sus etiquetas).

## Verificación a mano (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code escribe los pasos para el estudiante, con mucho detalle (`docs/patrones/verificacion_a_mano.md`, D-96): qué crear a mano (no hay cargadores) con valores concretos, dónde tocar,
qué tiene que ver, por rol y por estado (Técnico, Agrónomo, Contador), y qué cubre ya una prueba. Incluye el paso de «navegador real» (concretar desde el celular, enviando hasta el final).
Antes de los pasos van tres listas: **Verifiqué** (el recorrido y las migraciones, con su resultado), **Lo cubre una prueba** (nombre de la prueba) y **No pude verificar** (y por qué). -->

## Cierre (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code suma:
### Pantallas: lo que se decidió (no hay prototipo, D-61)
| Pantalla | Qué se hizo | Por qué (paso o regla) |
-->
