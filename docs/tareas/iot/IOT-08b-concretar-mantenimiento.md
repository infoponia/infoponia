# IOT-08b · Concretar un mantenimiento técnico (con bitácora, consumo de repuestos y asiento)

Estado: hecha en rama `feature/tarea-08b` (falta el PR y la revisión a mano) | App: iot (y migraciones en core, produccion y contabilidad) | Rama: feature/iot-08b-concretar-mantenimiento | Ronda: IoT 2 · Mantenimiento técnico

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

**Verifiqué** (recorrido y migraciones; D-96: no abrí un navegador ni miré capturas):
- El recorrido `iot/tests/test_recorrido_concretar_mantenimiento.py` pasa de punta a punta con el cliente de Django: un comando falla y crea la orden automática; el Técnico la concreta con «Quedó funcionando» y un repuesto no reservado; el actuador vuelve a «activo» sin su alerta; el Agrónomo planifica un reemplazo de dos sensores con dos repuestos; el Técnico lo concreta con uno «funcionando» y otro «sin reparar»; el Agrónomo recibe el aviso; el Contador ve los asientos en la cuenta 5.1.08 del libro; la bitácora muestra los dos registros.
- Las cuatro migraciones se aplican a la base de pruebas y vuelven atrás (`--tag migracion`, sin `--parallel`): `core/0056` (solo `choices`), `produccion/0011` (el tipo y la restricción), `iot/0006` (la columna `registro_bitacora`) y `contabilidad/0011` (la cuenta 5.1.08; la inversa no la borra si tiene movimientos).
- `sqlmigrate` de las cuatro (el SQL es el esperado: sin pérdida de datos).
- La red de pantallas (`demo/tests/test_red_de_pantallas.py`) pasa sin cambios en su línea de base. **No ve la página nueva**: la demo no tiene órdenes de mantenimiento, así que ninguna cuenta llega a «Concretar» siguiendo enlaces; la cubren las pruebas de vista.

**Lo cubre una prueba** (no hace falta repetirlo a mano, salvo lo que diga «navegador»):
- Cada postcondición (a a j), regla y extensión del caso de uso: `iot/tests/test_iot_cnc_mnt.py` (`IotCncMntServicioTests`, `IotCncMntSinContabilidadTests`, `IotCncMntRevisionTests`, `IotCncMntFichaTests`, `IotCncMntNodoEnLaFichaTests`, `IotCncMntDatosDelFormularioTests`, `IotCncMntLecturasTests`).
- Los permisos de cada URL, el flujo con y sin HTMX, los errores y el resumen a la vista (UI-06), «Agregar repuesto usado» sin validar (INV-02), las tarjetas de opción y la ficha de una orden concretada: `IotCncMntVistaTests`.
- La ventana de «contabilidad no iniciada» que ve el Técnico (sin botón, con a quién avisar): `IotCncMntVentanaSinContabilidadTests`.
- Concurrencia (dos concreciones, concretar contra cancelar, el orden del ejercicio): `IotCncMntConcurrenciaTests`.

**No pude verificar:**
- El aspecto real: las tarjetas de «Quedó funcionando» / «No se pudo reparar» a 360 px y a 1366 px, el resaltado de la opción elegida (`:has(input:checked)`), el foco y el desplazamiento al resumen o al primer error, el tamaño tocable de los botones. Pasos 9 a 14 y 22.
- El navegador real: el envío del formulario hasta el final, con el CSRF y el encabezado `Origin` (el cliente de Django no los ve), y que HTMX de verdad redibuje «Otros repuestos usados». Paso 22.
- La orden **automática** de verdad (un comando que falla en el nodo): el recorrido la crea con el servicio. Paso 3, opcional.
- El comportamiento sin ejercicio iniciado en tu base: depende de si ya lo iniciaste. Paso 21.

### Antes de empezar (no hay cargadores: se crea a mano)

1. `python manage.py migrate` (aplica `core 0056`, `produccion 0011`, `iot 0006` y `contabilidad 0011`) y `python manage.py runserver` (`localhost:8000`).
2. Cuentas (la contraseña de pruebas está en tu `CLAUDE.local.md`): un **Agrónomo** a cargo del invernadero «Norte», el **Técnico** de «Norte» (por ejemplo, Tomás Quiroga), un **Contador** y el **Gerente**.
3. En «Norte», un sistema IoT **activo** con su nodo (por ejemplo, «Nodo de prueba») y tres equipos: el actuador **«norte/extractor»** (tipo Extractor) y los sensores **«norte/sensor-a»** y **«norte/sensor-b»**.
4. En «Compras e Inventario», cuatro repuestos de la categoría **«Repuestos de hardware»**, habilitados en «Norte» (el Agrónomo los ingresa con un ajuste de stock «carga inicial» o con una recepción):
   - **Relé 5 V**: unidad, precio de referencia **$ 35,50**, stock **20**;
   - **Fusible**: unidad, **$ 10,00**, stock **20**;
   - **Cable**: unidad, **$ 4,00**, stock **20**;
   - **Sin stock**: unidad, **$ 5,00**, habilitado pero **sin ningún ingreso** (nunca tuvo un lote).
5. La contabilidad **iniciada**: el Contador, en «Contabilidad», «Iniciar ejercicio» (si todavía no lo hizo).

### Como Agrónomo (1366 px)

- [ ] 1. **Planificar un reemplazo.** «IoT › Mantenimiento › Planificar mantenimiento». Tildá «norte/sensor-a» y «norte/sensor-b»; tipo «Reemplazo» (el sistema propone una unidad del repuesto de cada equipo: dejá **Relé 5 V × 1** y cambiá la otra fila a **Cable × 1**); prioridad «Alta»; fecha de hoy; descripción «Los dos sensores miden mal»; marcá «Sacar de servicio los equipos ahora». «Ver resumen» → «Planificar». *Tiene que verse:* la ficha de la orden (anotá su código, por ejemplo OT-0231) con «Se planificó la orden OT-0231 para Tomás Quiroga.», los dos repuestos reservados y, en «Equipos», los dos sensores «Fuera de servicio».
- [ ] 2. **Planificar una revisión simple.** Otra orden: tipo «Reparación» del actuador «norte/extractor», **Relé 5 V × 2** reservados, descripción «El extractor hace ruido». Anotá su código (OT-0232).
- [ ] 3. *(opcional)* **La orden automática.** Hacé fallar un comando del extractor (emitilo y no lo respondas con el nodo hasta que agote sus intentos). Tiene que aparecer una orden «Orden automática» para el Técnico y la alerta «comando fallido» activa. Si no podés, salteá este paso: el recorrido la cubre.

### Como Técnico (1366 px)

- [ ] 4. **El Inicio.** Entrá como el Técnico. Tiene que verse «Mantenimientos a realizar» con las órdenes de los pasos 1 y 2, cada una con un botón verde **«Ver y concretar»**, los equipos nombrados (si una incluye el nodo, con su nombre) y, debajo, «Cuando termines el trabajo, entrá a la orden y tocá «Concretar». Si una orden ya no hace falta, la cancela el Agrónomo.». No tiene que verse «Las órdenes las cierra el Agrónomo…».
- [ ] 5. **La ficha.** Tocá «Ver y concretar» en la orden del paso 1. Sin el menú del IoT, con «Volver al inicio» y el botón verde **«Concretar»** (y ningún «Cancelar orden»).
- [ ] 6. **La página «Concretar».** Tocá «Concretar». Tiene que verse: la fecha de hoy (no se puede elegir una futura ni anterior a la creación de la orden), «Trabajo realizado» vacío, por cada sensor **dos tarjetas** («Quedó funcionando» / «No se pudo reparar», con lo que pasa con cada una: «Vuelve a activo y se resuelven sus alertas de falla.» / «Sigue fuera de servicio, con sus alertas.»), **ninguna marcada**, «Repuestos reservados» con «Reservado: 1 unidad» y la cantidad usada ya escrita y «Otros repuestos usados».
- [ ] 7. **Errores juntos (UI-06).** Tocá «Ver resumen» sin tocar nada. Tienen que verse juntos: «Describí el trabajo realizado.» y «Indicá cómo quedó cada equipo.», cada uno junto a su campo, y la pantalla se desplaza al primero (con el foco ahí). No se pierde lo escrito.
- [ ] 8. **Probar los errores de cantidad.** Escribí un trabajo, marcá un resultado por equipo y poné **1,5** en la cantidad usada del Relé: «indicá la cantidad usada (0 o más, con los decimales que admite su unidad)». Corregilo a 1.
- [ ] 9. **Otros repuestos usados, sin validar (INV-02).** Con el trabajo **vacío**, tocá «Agregar repuesto usado»: aparece una fila (sin que se vean errores y sin que la pantalla salte). El desplegable lista **Fusible** y **Cable**, y **no** «Sin stock». Elegí Fusible × 2 y tocá «Agregar repuesto usado» otra vez; después «Quitar» en la segunda fila.
- [ ] 10. **El resumen.** Resultado de «norte/sensor-a»: «Quedó funcionando»; de «norte/sensor-b»: «No se pudo reparar»; trabajo «Cambié el sensor de A y B no tiene arreglo». «Ver resumen». Tiene que verse «Revisá antes de concretar» con: fecha, trabajo, «Vuelven a funcionar»: norte/sensor-a; «Quedan fuera de servicio»: norte/sensor-b; repuestos con lo usado y «vuelve al stock 0»; «Aviso a» con el nombre del Agrónomo. Todavía no se registró nada (la orden sigue en la lista del Inicio).
- [ ] 11. **Cambiar datos.** «Cambiar datos» vuelve al formulario con todo lo escrito y las tarjetas marcadas.
- [ ] 12. **Concretar.** «Ver resumen» → **«Concretar»**. Vuelve al Inicio con el aviso verde «Se concretó la orden OT-0231.» y la orden ya no está en la lista.
- [ ] 13. **Faltante (5b).** En la orden del paso 2 (Relé × 2), poné **25** como usado (hay 20 en stock): «Ver resumen» avisa «El stock registrado de Relé 5 V no alcanza: quedará un faltante de …. Avisale al Agrónomo para que ajuste el stock.» y deja concretar. Concretala.
- [ ] 14. **Una orden ya concretada.** Con la ficha de la orden del paso 1 abierta en otra pestaña (tocá «Atrás» o abrí su dirección), no hay botón «Concretar». Si abrís a mano `/iot/mantenimientos/<id>/concretar/`, vuelve al Inicio con «Esta orden ya no está a tu cargo para concretar: ya se concretó.».

### Como Agrónomo, de nuevo (1366 px)

- [ ] 15. **El aviso.** En la campana: «Se concretó la orden OT-0231» con «Tomás Quiroga: Cambié el sensor de A y B no tiene arreglo norte/sensor-b no se pudieron reparar: dalos de baja desde su ficha o planificá un reemplazo.».
- [ ] 16. **Los equipos.** «norte/sensor-a» está «Activo» y «norte/sensor-b» «Fuera de servicio» (sin alertas nuevas ni baja automática).
- [ ] 17. **La ficha de la orden concretada.** «IoT › Mantenimiento »: la orden figura «Concretada». Su ficha tiene «Trabajo realizado» (fecha, quién y el texto), la columna **«Resultado»** de los equipos («Quedó funcionando» / «No se pudo reparar») y, en «Repuestos reservados», las columnas «Usado» y «Devuelto»; y «Repuestos consumidos» con los montos como «$ 35,50». Sin botones de «Cancelar orden» ni «Concretar».
- [ ] 18. **La bitácora.** «Producción › Bitácora» del invernadero: aparecen los registros «Mantenimiento técnico»; el filtro «Tipo» ofrece «Mantenimiento técnico» y filtra.
- [ ] 19. **Stock.** El stock de Relé 5 V, Fusible y Cable bajó lo que se usó. Si el stock quedó por debajo del mínimo, hay una alerta de stock.

### Como Contador y Gerente

- [ ] 20. **El libro y el plan.** Como Contador, «Contabilidad › Plan de cuentas»: aparece **5.1.08 Gastos de Mantenimiento de Hardware** (Egresos), con su descripción «Repuestos de hardware usados en los mantenimientos técnicos. La mueve: la concreción de un mantenimiento (Debe).». En el libro, vista por cuenta 5.1.08: un asiento por cada repuesto consumido (Debe 5.1.08 / Haber 1.1.04 «Insumos en Stock») con sus importes y el saldo de la cuenta. Como Gerente, lo mismo (solo lectura).
- [ ] 21. **Sin ejercicio** *(solo si en tu base todavía no iniciaste la contabilidad; si ya la iniciaste, la cubre una prueba y no hace falta repetirlo)*. Concretá como Técnico una orden **con repuestos**: no se concreta y aparece la ventana «Falta iniciar la contabilidad» con «La contabilidad no está iniciada. Pedile al Contador o al Gerente que la inicie. La operación no se registró.» y **sin** el botón «Iniciar ejercicio». Una orden sin repuestos sí se concreta.

### Celular (360 px) y navegador real

- [ ] 22. **Navegador real, desde el celular, hasta el final.** En una **ventana privada**, con las herramientas de desarrollo en modo celular (360 px) o desde tu celular: entrá como Técnico, abrí una orden nueva (planificá otra como Agrónomo antes), tocá «Ver y concretar» → «Concretar». *Tiene que verse:* una sola columna; cada equipo con sus **dos tarjetas una debajo de la otra**, de al menos unos 56 px de alto y fáciles de tocar con el pulgar; la elegida con borde y fondo verdes; sin desplazamiento horizontal; los botones «Ver resumen», «Concretar» y «Cancelar» a la vista. Tocá una tarjeta por equipo, escribí el trabajo, «Agregar repuesto usado» (se agrega sin recargar la página), «Ver resumen» (el resumen aparece a la vista, con el foco) y «Concretar». *Tiene que pasar:* vuelve al Inicio con el aviso verde, sin pantalla de error de CSRF ni de «Origin».
- [ ] 23. **A 1366 px**, la misma página: las dos tarjetas de cada equipo quedan **una al lado de la otra**.
- [ ] 24. **Sin JavaScript** (en las herramientas de desarrollo: «Disable JavaScript» y recargá). En «Concretar», «Agregar repuesto usado» y «Quitar» recargan la página con lo que escribiste; «Ver resumen» y «Concretar» funcionan igual; el resultado de cada equipo se elige con los círculos (aunque no se resalte la tarjeta).
- [ ] 25. **Teclado.** Con Tab se recorren las tarjetas (las flechas cambian la opción dentro de un equipo), los campos y los botones, y cada uno muestra el foco.

### Otras cuentas

- [ ] 26. **Quién ve qué.** El **Gerente** (con un Agrónomo activo) abre la ficha de una orden y no ve «Concretar» ni «Cancelar orden». El **Agrónomo** no ve «Concretar». Si pegás la dirección `/iot/mantenimientos/<id>/concretar/` con una de esas cuentas: «sin acceso» (403); con **otro Técnico** (de otro invernadero): «no encontrada» (404).

## Cierre (la completa Claude Code al cerrar)

### Qué se hizo

- **Migraciones y modelo (paso 1):** `core/0056_accion_concrecion_mantenimiento` (solo `choices`), `produccion/0011_bitacora_tipo_mantenimiento` (el tipo `mantenimiento` y la restricción `bitacora_tipo_evento_valido` reemplazada con la lista completa), `iot/0006_mantenimiento_registro_bitacora` (R056, depende de la de `produccion`) y `contabilidad/0011_cuenta_gastos_de_mantenimiento` (datos: la cuenta 5.1.08, reversible; la inversa no la borra si tiene movimientos). El plan de cuentas pasa de 19 a 20.
- **El núcleo de volver a activar (paso 2):** `hardware.pasar_a_activo(invernadero_id, equipo)` lo usan `volver_a_activar` y la concreción. Las pruebas de IOT-MOD-HDW no cambiaron.
- **El servicio (paso 3):** `datos_para_concretar`, `resumir_concrecion`, `concretar_mantenimiento` (en `iot/servicios/mantenimiento_manual.py`) y `asentar_consumo_de_mantenimiento` (`iot/servicios/asientos_de_mantenimiento.py`). La ficha de una orden concretada lee el trabajo y el resultado de cada equipo de la auditoría.
- **Concurrencia (paso 4):** `IotCncMntConcurrenciaTests`.
- **Textos de las bajas y del Inicio (paso 5):** D-111, punto 18.
- **Pantallas (paso 6):** «Concretar» (formulario y resumen), el botón «Concretar» en la ficha, «Ver y concretar» en el Inicio del Técnico y la ficha de una orden concretada. La bitácora lista el registro y su filtro tiene «Mantenimiento técnico».
- **Recorrido (paso 7):** `iot/tests/test_recorrido_concretar_mantenimiento.py`.
- **Documentación:** el extracto (`mantenimiento_manual.md`, sección «Correcciones de la aplicación de IOT-08b», más las marcas «corregido el 29/11/2026» en su lugar), `mantenimiento_automatico.md` (el tema 9 de IOT-08a, las bajas y el Inicio) y `docs/temas_abiertos.md`.

### Pruebas

- **Comando de la tarea** (en serie y sobre la rama ya con `main` hasta el PR #114, UI-07): `python manage.py test iot.tests produccion.tests contabilidad.tests estadisticas.tests core.tests comercial.tests.test_ui07_portal_y_monto comercial.tests.test_recorrido_portal_y_compra_venta demo.tests.test_red_de_pantallas --keepdb --exclude-tag concurrencia --exclude-tag migracion` → **5169 pruebas, OK**. (Con `--parallel` la corrida se cae si algo falla, por la falta de `tblib`: tema 9 de UI-06; por eso la corrí en serie.)
- **Concurrencia y migración** (`--tag concurrencia --tag migracion`, sobre `test_mantenimiento_manual_concurrencia`, `test_migraciones_concrecion`, `test_modelos_mantenimiento` y `test_plan_de_cuentas_datos`): **18 pruebas, OK** (12 de concurrencia: 6 de IOT-08a y 6 de esta tarea; 4 de migración de esta tarea y 2 de IOT-07).
- **Lo nuevo:** `iot/tests/test_iot_cnc_mnt.py` (144 pruebas: `IotCncMntServicioTests`, `IotCncMntSinContabilidadTests`, `IotCncMntRevisionTests`, `IotCncMntFichaTests`, `IotCncMntNodoEnLaFichaTests`, `IotCncMntDatosDelFormularioTests`, `IotCncMntLecturasTests`, `IotCncMntRobustezDeLasVistasTests`, `IotCncMntVistaTests` e `IotCncMntVentanaSinContabilidadTests`), el recorrido (1), `test_migraciones_concrecion.py` (4), 5 en `test_modelos_mantenimiento.py`, 2 en `test_inicio_tecnico.py` y 6 de concurrencia.
- **La red de pantallas** pasa sin cambios en su línea de base: la demo no tiene órdenes de mantenimiento, así que no llega a «Concretar» (la cubren las pruebas de vista).
- **`sqlmigrate`** de las cuatro: `core 0056` no cambia tablas; `produccion 0011` quita y vuelve a poner la restricción con la lista completa; `iot 0006` agrega la columna `registro_bitacora_id` (nula, única, con su clave foránea); `contabilidad 0011` es una operación de datos (Python).
- Una prueba de migración mía falló en la primera corrida conjunta (daba por hecho que la cuenta 5.1.08 ya estaba cargada, y un `TransactionTestCase` anterior había vaciado las tablas con un `flush`); ya parte de la migración anterior y no depende del estado previo.

### Decisiones

Ninguna decisión nueva (`D-NN`): lo decidido son correcciones al extracto de D-111 (que no cambia) y están en su sección «Correcciones de la aplicación de IOT-08b».

### Pantallas: lo que se decidió (no hay prototipo, D-61)

| Pantalla | Qué se hizo | Por qué (paso o regla) |
|---|---|---|
| **Concretar** (`iot:mantenimiento_concretar`) | Una página angosta de una columna (el marco del Técnico): fecha (con `min` = la creación de la orden y `max` = hoy), «Trabajo realizado», por equipo **dos tarjetas de opción** («Quedó funcionando» / «No se pudo reparar») con lo que pasa con cada una, «Repuestos reservados» con la cantidad usada ya escrita y «Otros repuestos usados». Botones «Ver resumen» y «Cancelar». | Paso 6 y la tabla de «Pantallas» del extracto: «pensada para el celular». |
| **Las tarjetas de opción** | Se reutilizó el componente del sistema `bigopt` con `opt` (el de «Nueva orden», UI-10), con radios dentro de `<label class="opt">`; **no se creó** `.opcion-grande`. En `iot.css` solo se sumó lo que a un grupo de radios le falta: marcar la elegida (`.bigopt .opt:has(input:checked)`), un círculo tocable de 22 px, un alto mínimo de 56 px y la grilla de dos columnas desde 480 px (a 360 px, una tarjeta debajo de la otra). Ninguna viene marcada: el resultado es obligatorio. | Ajuste 5 de la revisión del paso 4: reutilizar antes de crear. Una clase nueva habría duplicado el borde, el fondo y el relleno que `.opt` ya define. Sin `:has`, queda el círculo del radio y se entiende igual. |
| **El resumen** | La misma página con los datos en campos ocultos (más `estado_<id>` de cada equipo, para detectar un cambio de estado, 7b). Dice qué equipos vuelven a funcionar, cuáles siguen activos y cuáles quedan fuera de servicio, el nodo aparte (no cambia de estado), cada repuesto con lo usado y lo que vuelve al stock, los avisos del faltante y a quién se le avisa. `data-llevar-vista` y foco. «Concretar», «Cambiar datos» y «Cancelar». | Paso 5 del caso de uso; UI-06 (resumen a la vista); mismo patrón que «Planificar». |
| **Errores** | Juntos, cada uno junto a su campo, sin perder lo escrito; solo el primero lleva la vista y el foco. Un error general (7b) vuelve al formulario con lo cargado; una orden que ya no está a su cargo (1a) lo manda al Inicio con el aviso. | Extensiones 1a, 5a y 7b; UI-06. |
| **Otros repuestos usados** | «Agregar repuesto usado» y «Quitar» redibujan solo `#otros-repuestos` (`hx-swap="innerHTML show:none"`, `data-sin-envio-en-curso`), sin validar; sin JavaScript recargan la página con lo escrito. Solo se ofrecen los repuestos habilitados con al menos un lote. | INV-02; corrección de la 5b (decisión del estudiante). |
| **Ficha de la orden** | El botón «Concretar» (primario) solo para el Técnico de la orden «a realizar». Una orden concretada suma «Trabajo realizado» (fecha, quién, el texto), la columna «Resultado» de los equipos, «Usado» y «Devuelto» de los repuestos y «Repuestos consumidos» con el monto («$ 1.500,50»). | Reglas 3 y 4 de IOT-CNS-MNT; D-30 (ningún botón lleva a un 403). |
| **Inicio del Técnico** | «Ver» pasa a «Ver y concretar» (botón primario) y la línea de abajo es «Cuando termines el trabajo, entrá a la orden y tocá «Concretar». Si una orden ya no hace falta, la cancela el Agrónomo.». El nodo, que salía vacío, se nombra con su nombre. | «Lo que cambia de IOT-07» (D-111). El nodo vacío era un defecto de IOT-08a (anotado abajo). |
| **Ventana de «contabilidad no iniciada»** | No hay una propia: la arma el middleware de `contabilidad` y se verificó con una prueba de vista. El Técnico ve «Falta iniciar la contabilidad: La contabilidad no está iniciada. Pedile al Contador o al Gerente que la inicie. La operación no se registró.» y no tiene el botón «Iniciar ejercicio». | Extensión 7a. Dice qué pasó, a quién avisar y que no se registró nada: no se propone cambiarla. |

### Diferencias con la tarea y cambios fuera de lo previsto

Todo esto también está en `docs/temas_abiertos.md` (sección «IOT-08b») y, lo del caso de uso, en el extracto.

1. **La prueba de «contabilidad no iniciada» (7a) está en `iot/tests/test_iot_cnc_mnt.py`** (`IotCncMntSinContabilidadTests`), no en `contabilidad/tests/test_contabilidad_no_iniciada.py`, como decía el paso 3: A1 de D-37 no deja que `contabilidad` importe `iot`, y los otros casos de uso con asiento hicieron lo mismo.
2. **Dos pruebas que reescribí al implementar** (no por el servicio, sino por lo que la base permite):
   - «Varios Gerentes activos» no puede existir (D-09, restricción `un_solo_gerente_activo`): la prueba del aviso se escribió para el único Gerente activo, y un Gerente anterior inactivo no recibe nada.
   - La prueba del asiento de la fecha del hecho (H10) usaba un ejercicio que empezaba hoy, así que la fecha de ayer caía fuera; ahora el ejercicio empieza 30 días antes. (La prueba de H10 sí queda en el caso donde la fecha es anterior al ejercicio.)
3. **Un repuesto «de precio $ 0» no existe** (la base exige `referencia_precio > 0`): el monto $ 0,00 se prueba con 0,001 kg × $ 0,01. Un consumo de monto cero no tiene asiento y no exige el ejercicio.
4. **`_como_entero` (`iot/servicios/mantenimiento_manual.py`) y los `isdigit()` de `iot/views_mantenimiento.py`** (líneas 46, 148, 157 y 217) más uno en `datos_para_planificar` (`?equipo=`): aceptaban «²» (un dígito para `str.isdigit()` pero no para `int()`) y daban un 500 por una URL o un POST. Es código de IOT-08a: se arregló con `isascii() and isdigit()` (como `views_comandos.py` y `views_monitoreo.py`) y **una prueba por cada lugar** (`IotCncMntRobustezDeLasVistasTests`; sin el arreglo fallan las cuatro). Ninguna prueba existente cambió de resultado. Los mismos defectos de tareas anteriores (`views_hardware.py:183, 213 y 345`, `reglas.py:500` y otros que encontró un `grep`) **no se tocaron** y quedaron como propuesta en `docs/temas_abiertos.md`.
5. **El orden de las alertas de stock y los asientos:** la reevaluación va **antes** de los asientos (el extracto las ponía al revés): vuelve a bloquear el invernadero y nada puede bloquearse después del ejercicio.
6. **El experimento de inversión del orden de bloqueo** (con el estudiante, 29/11/2026): se tomó el ejercicio **antes** de las cuentas en `concretar_mantenimiento` a propósito y se corrieron las pruebas de concurrencia. **Fue la única que falló** la prueba del orden invertido (`test_regla_d86_tomar_el_ejercicio_antes_que_las_filas_del_iot_hace_deadlock_con_concretar`): sin las filas del IoT tomadas por la concreción ya no hay *deadlock*. Las otras cinco siguieron pasando: **no discriminan** el orden de las filas del IoT entre sí (las cuentas se bloquean primero y serializan, como en IOT-08a, tema 11). Eso queda garantizado por el código y por `docs/patrones/bloqueos.md`. El experimento se revirtió.
7. **El nombre del nodo con una función común:** `identificador_de` (`iot/servicios/mantenimiento.py`): el identificador del equipo o, el nodo, su nombre. La usan el servicio (bitácora, aviso, auditoría), el formulario y el Inicio. **Un defecto de IOT-08a que arreglé en el Inicio:** el nodo salía vacío (`e.identificador_equipo` del `Hardware` pelado). La premisa «la ficha de la orden y el formulario de planificar nombran al nodo con su nombre» **no era cierta**: el formulario lo nombra con su nombre pero la ficha, el resumen de planificar y la lista (`ficha.html`, `planificar.html`, `_tabla.html`) usan `identificador_equipo|default:"Nodo central"`. No se tocaron (son de IOT-08a y piden cargar el `NodoCentral`): quedó como propuesta.
8. **El nodo en la auditoría:** figura en `equipos_funcionando` o `equipos_sin_reparar` aunque no cambie de estado (así la ficha le muestra su «Resultado»); no figura en la lista `sin_reparar` de `ResultadoConcrecion` ni entre los afectados. Probado (`IotCncMntNodoEnLaFichaTests`).
9. **Sin ejercicio y el resumen:** el resumen no pide el ejercicio (no asienta); el rechazo es al confirmar.
10. **El tema 9 de IOT-08a** (`mantenimiento_automatico.md`, «Cancelar la orden desde la ficha» y el resumen): resuelto.
11. **Código ajeno a la tarea que se tocó:** `iot/servicios/mantenimiento.py` (el helper y los nombres del Inicio, en `iot`), `iot/templates/iot/mantenimiento/ficha.html` y `_inicio_mantenimientos.html`; `core/models.py`, `produccion/models.py` y `produccion/servicios/bitacora.py` solo en lo que permite la tarea.

### Pruebas que cambiaron (ninguna borrada ni debilitada)

- `iot/tests/test_iot_cns_mnt.py`: `test_regla_1_el_tecnico_no_ve_acciones_en_su_ficha` → `…_el_tecnico_ve_concretar_y_no_cancelar_en_su_ficha` (el Técnico de la orden ve «Concretar») y `test_regla_1_la_ficha_del_tecnico_no_tiene_acciones_ni_el_marco_del_iot` → `…_tiene_concretar_y_no_cancelar_ni_el_marco_del_iot`; dos comentarios.
- `iot/tests/test_inicio_tecnico.py`: la línea de abajo, «Ver» → «Ver y concretar» y su conteo.
- `iot/tests/test_iot_baj_hdw.py`, `test_iot_baj_sis.py`, `test_mantenimiento_vistas.py` y `test_recorrido_mantenimiento.py`: los textos de las bajas (D-111, punto 18).
- `produccion/tests/test_prod_cns_bit.py`: la lista exacta del filtro de la bitácora suma `mantenimiento`.
- `contabilidad/tests/test_con_cns_pct.py`, `test_libro_vistas.py` (un docstring), `test_plan_de_cuentas_datos.py` (las pruebas de la 0005 se comparan con las 19 cuentas que carga; las constantes y el plan, con 20) y `fabricas.py` (el plan son 20 cuentas): el conteo de 19 a 20.
- `iot/tests/test_mantenimiento_manual_concurrencia.py` y `test_modelos_mantenimiento.py`: se sumaron clases y pruebas; las anteriores no cambiaron.

### Disparadores (`docs/disparadores.md`)

No quedó ninguno que se cumpla ni uno nuevo.

### Lo que se hizo en la base de desarrollo

Nada: no se tocó la base de desarrollo local ni ninguna otra (solo las bases `test_…`).
