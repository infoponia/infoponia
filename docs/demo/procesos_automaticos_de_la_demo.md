# Procesos automáticos en la demo de la defensa

Guía para mostrar los procesos automáticos de InfoPonia (el proceso diario, D-56, y la revisión del IoT, D-71 y D-108) con la demo cargada por
`cargar_demo`. Solo dice lo que se verificó en el código o en las pruebas de `demo/tests`; lo que no se pudo verificar dice **«a verificar en vivo»**.
Los datos de la demo están en `datos_de_la_demo.md` (secciones 1 a 16).

## Antes de empezar: leer esto

1. **Las corridas con `--fecha` no se pueden deshacer.** Cada una cambia la base de verdad (cancela pedidos, vence partidas, asienta mermas,
   crea alertas). Ensayá en una **rama de Neon aparte**, o **recargá la demo** (reiniciar la rama `vivo` desde `main`, migrar y `cargar_demo`) antes
   de la defensa.
2. **Corré las fechas en orden creciente.** Por ejemplo, en el paso 20: HOY+2 (aviso) **antes** de HOY+6 (vencimiento). Después de HOY+6 la partida
   ya venció y el aviso no se puede volver a mostrar.
3. **Usá siempre `--solo`.** Un `proceso_diario --fecha …` completo corre **todos** los pasos, también el 63, y puede armar otro pedido automático de
   Norte (y correr pasos que no querés mostrar todavía).
4. **Los HOY+N se calculan desde el día de la carga**, no desde el día de la defensa. `python manage.py estado_demo` imprime las fechas ya resueltas
   (HOY, HOY+1, HOY+2, HOY+3, HOY+4, HOY+6, HOY+8) y dice qué escenas siguen listas. Corrélo antes de cada escena.
5. **La carga envía correos** (si el servicio tiene configurado el correo del sistema): a **proveedor3**, la invitación al pedido de bandejas de la
   sección 16 y el acuse de recibo de su cotización; y a los clientes, los comprobantes de S-1 y S-2 (DAT-02). **agronomo2** recibe, por la cotización,
   una notificación dentro del sistema («Pedido … cubierto»), no un correo. Sin el correo configurado nada llega y no es un error. Las invitaciones a los
   proveedores (la de la sección 16 y las del paso 63) necesitan además `URL_DEL_SITIO` en el servicio: sin ella el enlace queda relativo y la invitación no sale.

Comando general (en la Shell del servicio demo de Render): `python manage.py proceso_diario --fecha AAAA-MM-DD --solo <código>`.
`python manage.py proceso_diario --listar` muestra los códigos. Cada corrida imprime «<paso>: procesados N · creados N · resueltos N · …».

## Secuencia recomendada (orden creciente)

| Día | Comandos (con `--solo`) |
|---|---|
| HOY | `revisar_vencimientos` · `generar_pedidos_automaticos` · `reasignar_camara` |
| HOY+1 | `pre_reservar_suministros` (después de la transición de LN-2) |
| HOY+2 | `vencer_partidas_en_camara` · `pedidos_vencidos` · `recordatorio_de_validez` |
| HOY+4 | `revisar_vencimientos` · `pedidos_vencidos` · `pedidos_sin_cotizacion_elegible` |
| HOY+6 | `vencer_partidas_en_camara` |

Esta secuencia la recorre una prueba (`demo/tests/test_recorrido_procesos.py`) con el comando real y los tres roles; cada paso, además, tiene
su prueba (ver «Prueba» en la tabla).

## Procesos que la demo ya muestra o muestra con la carga

| Paso (código) | Comando y fecha | Qué se tiene que ver | Hace falta algo en vivo antes | Prueba |
|---|---|---|---|---|
| 10 · `revisar_vencimientos` | `--fecha HOY --solo revisar_vencimientos` | «creados 1»: alerta de insumo **por vencer** del Fungicida biológico (lote de 3 l, vence HOY+3), en Norte, para agronomo1 (pantalla Alertas). | No. | `test_procesos_de_la_demo` |
| 10 (segunda parte) | `--fecha HOY+4 --solo revisar_vencimientos` (después de la corrida de HOY) | «creados 1 · resueltos 1»: nace la alerta **vencido** y la «por vencer» pasa a resuelta. No aparece «bajo el mínimo» (quedan 5 l contra un mínimo de 2). En HOY+3 todavía no está vencido (vence desde el día siguiente). | No. | `test_procesos_de_la_demo` |
| 63 · `generar_pedidos_automaticos` | `--fecha HOY --solo generar_pedidos_automaticos` | «procesados 2 · creados 1»: un pedido de Norte con la Solución nutritiva A (12 l = 20 × 1,2 − 12), invitando a proveedor1 y proveedor3, con fecha límite HOY+3; notificación «Pedido … creado automáticamente» a agronomo1 y correos a los proveedores. Sur no genera pedido. Una segunda corrida el mismo día no crea otro. | No. | `test_procesos_de_la_demo` |
| 60 · `pedidos_vencidos` (pedido de Norte, «nadie cotizó») | `--fecha HOY+4 --solo pedidos_vencidos` (después del 63 de HOY) | El pedido automático de Norte pasa a **cancelado** («nadie cotizó»). En HOY+3 (su fecha límite) todavía no. | No, pero antes tiene que haber corrido el 63. | `test_procesos_de_la_demo` |
| 20 · `vencer_partidas_en_camara` | `--fecha HOY+2 --solo vencer_partidas_en_camara` | «creados 1»: aviso **«partida por vencer»** de la partida de LS-2 (40 plantas de Albahaca Genovesa, Sur; fecha límite HOY+5). En HOY+1 todavía no avisa. | No. | `test_carga_camara` |
| 20 (vencimiento) | `--fecha HOY+6 --solo vencer_partidas_en_camara` (después de HOY+2) | «procesados 1 · resueltos 1»: la partida **vence** (queda «vencida»), con su merma en cámara (40 plantas) y un asiento Debe «Pérdidas por Mermas» / Haber «Productos Terminados» por $ 4.800,00, que el Contador ve en el libro de gestión. En HOY+5 todavía no vence (el día de la fecha límite se entrega). | No. | `test_carga_camara`, `test_recorrido_procesos` |
| 25 · `reasignar_camara` | `--fecha HOY --solo reasignar_camara` | **Red de seguridad:** revisa la partida con stock libre y reintenta asignarla a quien la espera. Sin contratos de Albahaca imprime «procesados 1 · creados 0»; no promete ningún resultado visible. | No. | `test_carga_camara` |
| 60 · `pedidos_vencidos` (pedido de Sur, con cotización) | `--fecha HOY+2 --solo pedidos_vencidos` | «creados 1»: notificación **«Venció el pedido …»** a agronomo2 (hay una cotización para revisar). El pedido sigue «en cotización». En HOY+1 (su fecha límite) todavía no. | No. | `test_carga_pedido` |
| 61 · `recordatorio_de_validez` | `--fecha HOY+2 --solo recordatorio_de_validez` | «creados 1»: notificación **«Vence mañana una cotización del pedido …»** a agronomo2, una sola vez. En HOY+1 no (el pedido no venció) y en HOY+3 tampoco. | No. | `test_carga_pedido` |
| 62 · `pedidos_sin_cotizacion_elegible` | `--fecha HOY+4 --solo pedidos_sin_cotizacion_elegible` | «resueltos 1»: el pedido de Sur se **cancela** por «sin cotizaciones elegibles» (la validez de la cotización era HOY+3) y agronomo2 recibe «Se canceló el pedido …». En HOY+3 todavía se puede elegir. | No. | `test_carga_pedido`, `test_recorrido_procesos` |
| 40 · `pre_reservar_suministros` | `--fecha HOY+1 --solo pre_reservar_suministros` | «procesados 1 · creados 1»: S-2 reserva 40 plantas de LN-2 para HOY+8 y crea su cosecha. Sin la transición, aparece la alerta «Período sin cobertura completa». | **Sí:** agronomo1 planifica y capataz1 concreta la transición de LN-2 a Maduración. | `test_carga_suministros` (DAT-02) |

## Procesos que no tienen escena precargada, y por qué

| Paso (código) | Qué pasa con la demo cargada | Cómo se muestra |
|---|---|---|
| 5 · `abrir_ejercicio` | El ejercicio empezó el día 1 del mes y no venció: «procesados 1 · creados 0 · sin cambios». Con `--fecha` posterior al cierre dejaría el ejercicio «en cierre» para el resto de la demo. | `--fecha HOY --solo abrir_ejercicio` dice «sin cambios». **No lo corras con una fecha lejana.** |
| 33 · `resolver_suministros` | Red de seguridad: la resolución de S-1 corre **en línea** al aceptar la solicitud (no la espera). Con S-1 y S-2 sin incumplimientos: «0 suministros resueltos». | `--fecha HOY --solo resolver_suministros`. |
| 27 · `avisar_enlaces_vencidos` | Necesita una compra-venta con un faltante y su enlace de decisión sin respuesta: una cadena larga que toca el stock del guion. | Sin escena. A verificar en vivo si se arma esa compra-venta. |
| 35 · `cerrar_rescisiones` | Necesita un suministro rescindido que conservó períodos dentro de la ventana, lo que exige reservar stock (decisión del estudiante: no se carga). | Sin escena. |
| 30 · `vencer_pagos` | Necesita una entrega de suministro **concretada** y sin cobro, que solo existe después del guion en vivo de S-1. Según el código, el pago vence el día de la concreción + el plazo de pago del contrato (10 días en S-1) y la mora empieza el día siguiente (`concrecion.py:399`, `cobranza.py:199`). | **A verificar en vivo:** la fecha exacta (concreción + 11 días, según el código) no se probó con una entrega real. Crea la alerta «pago en mora» para el Gerente. |
| 50 · `planificar_entregas` | Necesita una entrega «a realizar» con envío y transportista cuya fecha programada ya pasó. Según el código avisa al Gerente y al Vendedor «Entrega atrasada: …» (`entregas.py:929-954`), una sola vez por fecha. | **A verificar en vivo:** la fecha (cualquier día posterior a la fecha programada de la entrega, que sale de la ficha) y el texto no se probaron. |

## Revisión periódica del IoT (`revision_iot`, D-71 y D-108)

| Comando | Qué pasa con la demo cargada | En vivo |
|---|---|---|
| `python manage.py revision_iot` | El sistema de Norte está registrado pero **nunca se comunicó**: sin Node-RED imprime «Norte: 0 alertas generadas» (y sigue en 0 aunque se simule más tarde con `--ahora`). Verificado en `test_procesos_de_la_demo`. | — |
| `python manage.py revision_iot --ahora AAAA-MM-DDTHH:MM` | Con Node-RED conectado (token regenerado en la pantalla): según el código, **sin comunicación** del nodo a los más de 3 minutos (alerta crítica con correo) y **sin actividad** de un sensor a los más de 5 (`iot/servicios/revision.py:238-252`, valores iniciales de la configuración). | **A verificar en vivo:** con Node-RED conectado, cortá el envío y corré la revisión con `--ahora` (hora local) unos 4 minutos después (nodo) y unos 6 (sensor). No se pudo probar sin Node-RED. |

## Qué cubre cada archivo de pruebas

- `demo/tests/test_procesos_de_la_demo.py`: pasos 5, 10, 33, 60 (Norte), 63 y la revisión IoT con los datos base.
- `demo/tests/test_carga_camara.py`: la sección 15 y los pasos 20 y 25, con los bordes HOY+1, HOY+2, HOY+5 y HOY+6 y el asiento.
- `demo/tests/test_carga_pedido.py`: la sección 16 y los pasos 60, 61 y 62 (Sur), con sus bordes.
- `demo/tests/test_recorrido_procesos.py`: la secuencia de arriba con `call_command` y el ingreso de agronomo1, agronomo2 y contador1.
- `demo/tests/test_estado_demo.py`: las ocho escenas y las fechas que imprime `estado_demo`.
