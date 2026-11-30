# Matriz de trazabilidad: casos de uso contra pruebas

**Es una pista, no una prueba.** La genera `python manage.py matriz_trazabilidad` (QA-06, hallazgo H-09 del informe QA del 27/11/2026) leyendo los documentos de `docs/casos_de_uso/` y las pruebas de `*/tests/`. Una cita en un docstring no garantiza que la prueba verifique el elemento, y un elemento sin cita puede estar cubierto con otras palabras: hay que confirmarlo a mano.

- **Por docstring:** alguna prueba del caso de uso cita el elemento en su docstring (aunque el nombre también lo cite).
- **Solo por nombre:** el nombre de una prueba lo cita (`test_ext_1a_…`, `test_post_a_…`, `test_regla_3_…`) y ningún docstring lo hace.
- **Ninguna:** ninguna prueba asignable al caso de uso lo cita.
- Una prueba se asigna a un caso de uso por el código en el nombre del archivo, y si no por el de su docstring, su clase o su cabecera. Las pruebas sin caso de uso asignable no cuentan como cobertura.

## Totales

Elementos (reglas, extensiones y postcondiciones) de 146 casos de uso: 2731.

- Por docstring: 2000 de 2731 (73,2 %)
- Solo por nombre: 151 de 2731 (5,5 %)
- Sin prueba que la cite: 580 de 2731 (21,2 %)

## Sin prueba que la cite

Ordenada por app del documento y por caso de uso.

### (raíz)

- USR-ALT-USR · Regla 6
- USR-BAJ-USR · Postcondición f
- USR-GST-PRF · Regla 3
- USR-INI-SES · Regla 6
- USR-VNC-CTA · Regla 2

### comercial

- COM-ANL-CBR · Extensión *a
- COM-ANL-CBR · Extensión *b
- COM-ANL-CBR · Regla «Cobro anulado»
- COM-ANL-SRV · Extensión *a
- COM-ANL-SRV · Extensión *b
- COM-ANL-SRV · Regla «Quién anula»
- COM-ANL-SRV · Regla «Bloqueos»
- COM-ANL-SRV · Regla «Contador»
- COM-ASG-TRP · Extensión *a
- COM-ASG-TRP · Extensión *b
- COM-ASG-TRP · Regla «Entrega en curso»
- COM-ASG-TRP · Regla «Fecha»
- COM-ASG-TRP · Regla «Alerta»
- COM-ASG-TRP · Regla «Avisos»
- COM-BAJ-CLT · Postcondición b
- COM-BAJ-CLT · Regla 2
- COM-CNC-ENT · Extensión *a
- COM-CNC-ENT · Extensión *b
- COM-CNC-ENT · Regla «Fecha real»
- COM-CNC-ENT · Regla «Aceptación en una compra-venta»
- COM-CNC-ENT · Regla «Recepción en un suministro»
- COM-CNC-ENT · Regla «Costo de lo entregado, perdido o devuelto»
- COM-CNC-ENT · Regla «Precio y montos»
- COM-CNC-ENT · Regla «Última entrega de una venta»
- COM-CNC-ENT · Regla «Medio de pago»
- COM-CNC-ENT · Regla «Asiento de la entrega»
- COM-CNC-ENT · Regla «Estado del detalle de venta»
- COM-CNC-ENT · Regla «Retraso en un suministro»
- COM-CNC-ENT · Regla «Cierre del suministro»
- COM-CNC-ENT · Regla «Entrega no realizada»
- COM-CNC-ENT · Regla «Cantidad consumida de un envase»
- COM-CNC-ENT · Regla «Envases sin envasado planificado»
- COM-CNC-ENT · Regla «Stock de envases inconsistente»
- COM-CNF-ENT · Extensión *a
- COM-CNF-ENT · Extensión *b
- COM-CNF-ENT · Regla «Es de uso único»
- COM-CNF-ENT · Regla «Significado de la confirmación»
- COM-CNF-ENT · Regla «Sin confirmación tácita»
- COM-CNF-ENT · Regla «Información visible»
- COM-CNF-ENT · Regla «Discrepancia en revisión»
- COM-CNF-ENT · Regla «Queja registrada»
- COM-CNF-ENT · Regla «Entrega no reconocida»
- COM-CNF-ENT · Regla «Reenvío del acuse»
- COM-CNL-CVT · Extensión *a
- COM-CNL-CVT · Extensión *b
- COM-CNL-CVT · Regla «Reservas y cámara»
- COM-CNL-CVT · Regla «Envases»
- COM-CNL-CVT · Regla «Venta que el cliente nunca retira»
- COM-CNS-EST · Regla 9
- COM-CNS-SRV · Postcondición a
- COM-CNS-SUM · Postcondición a
- COM-DCD-FLT · Postcondición m
- COM-DCD-FLT · Extensión 7a
- COM-DCD-FLT · Regla «Detalle pendiente de decisión»
- COM-DCD-FLT · Regla «Cantidad disponible»
- COM-DCD-FLT · Regla «Enlace de decisión»
- COM-DCD-FLT · Regla «Opciones del cliente»
- COM-DCD-FLT · Regla «Aceptación»
- COM-DCD-FLT · Regla «Rechazo»
- COM-DCD-FLT · Regla «Partida de cámara por rechazo»
- COM-DCD-FLT · Regla «Estado de la venta»
- COM-DCD-FLT · Regla «Entrega»
- COM-DCD-FLT · Regla «Vencimiento sin respuesta»
- COM-DCD-FLT · Regla «Avisos»
- COM-DCD-FLT · Regla «Sin contabilidad»
- COM-DCD-FLT · Regla «Cliente dado de baja»
- COM-EVL-DSC · Extensión *a
- COM-EVL-DSC · Extensión *b
- COM-EVL-DSC · Extensión 1a
- COM-EVL-DSC · Regla «Discrepancia evaluable»
- COM-EVL-DSC · Regla «Una discrepancia por entrega»
- COM-EVL-DSC · Regla «Estados de una solicitud de revisión»
- COM-EVL-DSC · Regla «Origen de la discrepancia»
- COM-EVL-DSC · Regla «Aplicación de la indemnización»
- COM-EVL-DSC · Regla «Asiento de la indemnización»
- COM-EVL-DSC · Regla «Resolución del contrato»
- COM-EVL-DSC · Regla «Avisos»
- COM-INI-RUT · Extensión *a
- COM-INI-RUT · Extensión *b
- COM-INI-RUT · Regla «Vehículo de la ruta»
- COM-INI-RUT · Regla «La ruta lleva todas sus entregas»
- COM-INI-RUT · Regla «Al menos una entrega»
- COM-INI-RUT · Regla «Ruta del día»
- COM-INI-RUT · Regla «Iniciar no descuenta envases»
- COM-INI-RUT · Regla «Entregas sin envasado»
- COM-MOD-SUM · Extensión *a
- COM-MOD-SUM · Extensión *b
- COM-MOD-SUM · Extensión 5f
- COM-MOD-SUM · Regla «Par (variedad, dirección)»
- COM-MOD-SUM · Regla «Terminación por mutuo acuerdo»
- COM-MOD-SUM · Regla «Incumplimientos tolerados»
- COM-MOD-SUM · Regla «Vencimiento de pago»
- COM-MOD-SUM · Regla «No modificable»
- COM-MOD-SUM · Regla «Comprobante»
- COM-PCT-SUM · Extensión *a
- COM-PCT-SUM · Extensión *b
- COM-PCT-SUM · Extensión 3a
- COM-PCT-SUM · Extensión 3a.2a
- COM-PCT-SUM · Extensión 13a.1a
- COM-PCT-SUM · Extensión 13a.1b
- COM-PCT-SUM · Extensión 13a.1c
- COM-PCT-SUM · Regla «Vendedor responsable e invernaderos habilitados»
- COM-PCT-SUM · Regla «Correo del cliente»
- COM-PCT-SUM · Regla «Datos del contrato»
- COM-PCT-SUM · Regla «Calendario de entregas»
- COM-PCT-SUM · Regla «Precio de cada entrega»
- COM-PCT-SUM · Regla «Datos del precio»
- COM-PCT-SUM · Regla «Cláusula del suministrado»
- COM-PCT-SUM · Regla «Stock maduro libre para la fecha de un período»
- COM-PCT-SUM · Regla «Cosechas automáticas»
- COM-PCT-SUM · Regla «Estado inicial»
- COM-PNF-ENT · Extensión 1b
- COM-PNF-ENT · Extensión 7a
- COM-PNF-ENT · Extensión 8a
- COM-PNF-ENT · Regla «Período listo para entrega»
- COM-PNF-ENT · Regla «Invernadero de origen»
- COM-PNF-ENT · Regla «Fecha programada»
- COM-PNF-ENT · Regla «Cantidad planificada de una línea»
- COM-PNF-ENT · Regla «Peso de una entrega»
- COM-PNF-ENT · Regla «Transportista candidato»
- COM-PNF-ENT · Regla «Capacidad de carga»
- COM-PNF-ENT · Regla «Límite de entregas diarias»
- COM-PNF-ENT · Regla «Límite de localidades»
- COM-PNF-ENT · Regla «Capacidad libre del vehículo»
- COM-PNF-ENT · Regla «Agrupamiento en un suministro»
- COM-PNF-ENT · Regla «Recuperación diaria»
- COM-PNF-ENT · Regla «Avisos de una entrega sin transportista»
- COM-PNF-ENT · Regla «Aviso de envasado»
- COM-REG-CBR · Extensión *a
- COM-REG-CBR · Extensión *b
- COM-REG-CBR · Extensión 8a
- COM-REG-CBR · Regla «Asiento del cobro»
- COM-REG-CBR · Regla «Alerta «pago vencido»»
- COM-REG-CBR · Regla «Avisos»
- COM-REG-CVT · Extensión *a
- COM-REG-CVT · Extensión *b
- COM-REG-CVT · Extensión 3a
- COM-REG-CVT · Extensión 3a.2a
- COM-REG-CVT · Regla «Stock maduro libre disponible para la fecha pactada»
- COM-REG-CVT · Regla «Estado inicial»
- COM-REG-CVT · Regla «Cosechas automáticas»
- COM-REG-CVT · Regla «Reserva desde cámara»
- COM-RSC-SUM · Extensión *a
- COM-RSC-SUM · Extensión *b
- COM-RSC-SUM · Regla «Constancia»
- COM-RSV-QJA · Postcondición a
- COM-RSV-QJA · Postcondición b
- COM-RSV-QJA · Postcondición c
- COM-RSV-QJA · Postcondición d
- COM-RSV-QJA · Postcondición h
- COM-RSV-QJA · Postcondición i
- COM-RSV-QJA · Extensión *a
- COM-RSV-QJA · Extensión *b
- COM-RSV-QJA · Extensión 1a
- COM-RSV-QJA · Extensión 1a1
- COM-RSV-QJA · Extensión 5b
- COM-RSV-QJA · Extensión 6c
- COM-RSV-QJA · Extensión 7a
- COM-RSV-QJA · Extensión 8b
- COM-RSV-QJA · Extensión 9a
- COM-RSV-QJA · Regla «Queja resoluble»
- COM-RSV-QJA · Regla «Estados de una solicitud de revisión»
- COM-RSV-QJA · Regla «Observaciones»
- COM-RSV-QJA · Regla «Decisión sobre la queja completa»
- COM-RSV-QJA · Regla «Monto de la indemnización»
- COM-RSV-QJA · Regla «Estado de la mercadería u otro»
- COM-RSV-QJA · Regla «Aplicación de la indemnización»
- COM-RSV-QJA · Regla «Asiento de la indemnización»
- COM-RSV-QJA · Regla «Cantidad de incumplimientos»
- COM-RSV-QJA · Regla «Resolución del contrato»
- COM-RSV-QJA · Regla «Bitácora»
- COM-RSV-QJA · Regla «Avisos»
- COM-RSV-SUM · Extensión 5b
- COM-RSV-SUM · Regla «Disparador»
- COM-RSV-SUM · Regla «Solo contratos vigentes»
- COM-RSV-SUM · Regla «Recuperación diaria»
- COM-RSV-SUM · Regla «Estados»
- COM-RSV-SUM · Regla «Qué se deshace»
- COM-RSV-SUM · Regla «Cosechas a realizar»
- COM-RSV-SUM · Regla «Líneas de cámara»
- COM-RSV-SUM · Regla «Entregas a realizar»
- COM-RSV-SUM · Regla «Períodos sin reserva»
- COM-RSV-SUM · Regla «Multa por resolución»
- COM-RSV-SUM · Regla «Sin otros asientos»
- COM-RSV-SUM · Regla «Sin bitácora»
- COM-RSV-SUM · Regla «Alerta «suministro resuelto»»
- COM-RSV-SUM · Regla «Avisos»

### compras

- CMP-ALT-PRV · Regla 5
- CMP-APR-ODC · Extensión *a
- CMP-APR-ODC · Extensión 1a
- CMP-APR-ODC · Extensión 5a.4a
- CMP-APR-ODC · Extensión 5a.6a
- CMP-APR-ODC · Extensión 7a
- CMP-APR-ODC · Regla «El Gerente no elige»
- CMP-APR-ODC · Regla «Proveedor inactivo»
- CMP-AUT-PED · Regla «Un invernadero que falla no impide los demás (D-56, punto 5)»
- CMP-CNL-PED · Extensión *a
- CMP-CNS-ODC · Regla 7
- CMP-CNS-ODC · Regla 9
- CMP-CNS-PED · Postcondición a
- CMP-COR-RCP · Extensión *a
- CMP-COR-RCP · Extensión *b
- CMP-COR-RCP · Regla «Antes del pago»
- CMP-COR-RCP · Regla «Solo si el lote conserva la cantidad»
- CMP-COR-RCP · Regla «Asiento»
- CMP-COR-RCP · Regla «Estado de la línea y de la orden»
- CMP-COR-RCP · Regla «Tránsito»
- CMP-COR-RCP · Regla «Aviso al proveedor»
- CMP-COR-RCP · Regla «Alertas»
- CMP-CRR-FLT · Postcondición e
- CMP-CRR-FLT · Extensión *a
- CMP-CRR-FLT · Extensión *b
- CMP-CRR-FLT · Regla «Pago»
- CMP-CRR-FLT · Regla «Inconveniente no repuesto»
- CMP-EMT-RCL · Regla 1
- CMP-ENV-COT · Postcondición e
- CMP-ENV-COT · Extensión *a
- CMP-ENV-COT · Extensión 3a
- CMP-ENV-COT · Extensión 10a
- CMP-ENV-COT · Regla «Detalles abiertos»
- CMP-ENV-COT · Regla «Precio unitario cotizado»
- CMP-ENV-COT · Regla «Plazo de entrega»
- CMP-ENV-COT · Regla «Insumo cotizado»
- CMP-ENV-COT · Regla «Estado inicial»
- CMP-ENV-COT · Regla «Destinatario del aviso de pedido cubierto»
- CMP-GNR-ODC · Extensión *a
- CMP-GNR-ODC · Extensión 1a
- CMP-GNR-ODC · Extensión 5a
- CMP-GNR-ODC · Regla «Cobertura mínima de un detalle»
- CMP-GNR-ODC · Regla «Resolución en una sola operación»
- CMP-GNR-ODC · Regla «Fecha de entrega esperada»
- CMP-MOD-PRV · Regla 3
- CMP-REG-PAG · Extensión *a
- CMP-REG-PAG · Extensión 2a
- CMP-REG-PAG · Regla «Quién registra»
- CMP-REG-PAG · Regla «Asiento»
- CMP-REG-PAG · Regla «Sin anulación»
- CMP-REG-PAG · Regla «Aviso y bandeja»
- CMP-REG-PAG · Regla «Baja del proveedor»
- CMP-REG-RCP · Extensión *a
- CMP-REG-RCP · Extensión *b
- CMP-REG-RCP · Extensión 5a.1a
- CMP-REG-RCP · Extensión 5b
- CMP-REG-RCP · Extensión 7f
- CMP-REG-RCP · Extensión 8a
- CMP-REG-RCP · Extensión 11a
- CMP-REG-RCP · Regla «Estado de la línea»
- CMP-REG-RCP · Regla «Stock y tránsito»
- CMP-REG-RCP · Regla «Movimiento de insumo»
- CMP-REG-RCP · Regla «Asiento»
- CMP-REG-RCP · Regla «Precio de referencia»
- CMP-REG-RCP · Regla «Alerta de insumo bajo el mínimo»
- CMP-REG-RCP · Regla «Fecha de recepción»
- CMP-REG-RCP · Regla «Pago diferido»
- CMP-REG-RCP · Regla «Avisos»
- CMP-RLZ-PED · Extensión *a
- CMP-RLZ-PED · Extensión 6a
- CMP-RLZ-PED · Regla «Enlace del proveedor»
- CMP-RLZ-PED · Regla «Estado inicial»
- CMP-RLZ-PED · Regla «Alerta de insumo bajo el mínimo»

### contabilidad

- CON-CNS-LGS · Postcondición a
- CON-CNS-LGS · Regla 7
- CON-CNS-LGS · Regla 8
- CON-CNS-PCT · Postcondición a
- CON-CTR-ASI · Extensión *a
- CON-CTR-ASI · Extensión *b
- CON-CTR-ASI · Extensión 8a
- CON-CTR-ASI · Regla «Aviso al Gerente»
- CON-INI-EJE · Extensión *b
- CON-REG-ASI · Extensión *b
- CON-REG-ASI · Regla «Tipo de asiento»
- CON-REG-ASI · Regla «Ejercicio del asiento»
- CON-REG-ASI · Regla «Apertura»
- CON-REG-ASI · Regla «Auditoría»

### estadisticas

- EST-CNS-CNS · Postcondición a
- EST-CNS-CNS · Regla 5
- EST-CNS-CNS · Regla 6
- EST-CNS-PRD · Postcondición a
- EST-CNS-PRD · Regla 3
- EST-CNS-PRD · Regla 6
- EST-CNS-PRD · Regla 8

### inventario

- CMP-AJT-STK · Extensión *a
- CMP-AJT-STK · Extensión *b
- CMP-AJT-STK · Extensión 1a
- CMP-AJT-STK · Extensión 12c
- CMP-AJT-STK · Regla «Qué es un ajuste»
- CMP-AJT-STK · Regla «Recuento físico»
- CMP-AJT-STK · Regla «Carga inicial»
- CMP-AJT-STK · Regla «Rotura o pérdida»
- CMP-AJT-STK · Regla «Fecha y hora»
- CMP-AJT-STK · Regla «Asiento de un ajuste»
- CMP-AJT-STK · Regla «Cobertura de reservas»
- CMP-AJT-STK · Regla «Resolución de la alerta «stock inconsistente»»
- CMP-AJT-STK · Regla «Regularización de un stock negativo»
- CMP-ALT-INS · Regla 7
- CMP-CNS-IIN · Postcondición a
- CMP-CNS-TIN · Regla 3
- CMP-HAB-IIN · Regla 7
- CMP-HAB-IIN · Regla 8
- CMP-REV-VNC · Regla 9
- PROD-BAJ-VAR · Regla 4
- PROD-CNS-VAR · Postcondición a
- PROD-CNS-VAR · Regla 6

### iot

- IOT-ALT-HDW · Regla 6
- IOT-ALT-HDW · Regla 10
- IOT-ALT-RGL · Regla 8
- IOT-ALT-RGL · Regla 10
- IOT-BAJ-RGL · Regla 3
- IOT-CNC-MNT · Extensión *a
- IOT-CNL-CMD · Regla 6
- IOT-CNS-HDW · Postcondición a
- IOT-DSC-SIS · Regla 4
- IOT-DSC-SIS · Regla 6
- IOT-EMT-CMD · Extensión *a
- IOT-EMT-CMD · Extensión 7a
- IOT-EMT-CMD · Extensión 7b
- IOT-EMT-CMD · Regla «Estado inicial e intentos»
- IOT-EMT-CMD · Regla «Desconexión del sistema»
- IOT-ENT-INF · Postcondición y
- IOT-ENT-INF · Extensión *b
- IOT-ENT-INF · Regla «Origen de los mensajes»
- IOT-ENT-INF · Regla «Formato unificado»
- IOT-ENT-INF · Regla «Fecha y hora de la lectura»
- IOT-ENT-INF · Regla «Lectura atrasada»
- IOT-ENT-INF · Regla «Lectura válida»
- IOT-ENT-INF · Regla «Umbral efectivo»
- IOT-ENT-INF · Regla «Rango de la solución»
- IOT-ENT-INF · Regla «Disparo de una regla»
- IOT-ENT-INF · Regla «Comando automático»
- IOT-ENT-INF · Regla «Estados de los equipos»
- IOT-ENT-INF · Regla «Modo del nodo»
- IOT-ENT-INF · Regla «Anuncio de equipos»
- IOT-MOD-SIS · Postcondición a
- IOT-PNF-MNT · Extensión *a
- IOT-PNF-MNT · Regla 3
- IOT-PNF-MNT · Regla 8
- IOT-REG-SIS · Extensión *a
- IOT-REG-SIS · Extensión 9a
- IOT-REG-SIS · Regla «Token»
- IOT-REG-SIS · Regla «Guía de integración del nodo»
- IOT-REG-SIS · Regla «Hardware»
- IOT-RSV-CMD · Regla «Intervalo de reintento»
- IOT-RSV-CMD · Regla «Intento fallido»
- IOT-RSV-CMD · Regla «Respuesta tardía o repetida»
- IOT-RSV-CMD · Regla «Comando repetido en el nodo»
- IOT-RSV-CMD · Regla «Ejecución»
- IOT-RSV-CMD · Regla «Conectividad»
- IOT-RSV-CMD · Regla «Sistema desconectado»

### maestros

- ADM-MOD-CFG · Regla «Los campos ya existen»
- ADM-MOD-CFG · Regla «Mensajes de error por campo»
- ADM-MOD-CFG · Regla «Los consumidores leen el valor vigente con `obtener()` en cada uso»
- PROD-ALT-INV · Regla 6
- PROD-ALT-INV · Regla 8
- PROD-CNS-CLT · Postcondición a
- PROD-CNS-INV · Postcondición a
- PROD-CNS-SCT · Postcondición a
- PROD-MOD-INV · Regla «Un invernadero inactivo no se modifica (regla 5)»

### produccion

- PROD-ASG-CAM · Extensión 1b
- PROD-ASG-CAM · Extensión 8a
- PROD-ASG-CAM · Extensión 9a
- PROD-ASG-CAM · Regla «Qué es»
- PROD-ASG-CAM · Regla «Cuándo se ejecuta»
- PROD-ASG-CAM · Regla «Cantidad sin cubrir»
- PROD-ASG-CAM · Regla «Cantidad a reservar»
- PROD-ASG-CAM · Regla «Reserva creada»
- PROD-ASG-CAM · Regla «Sin cosecha ni descuento de stock»
- PROD-ASG-CAM · Regla «Detalle que deja de estar pendiente»
- PROD-ASG-CAM · Regla «Detalle pendiente cubierto en parte»
- PROD-ASG-CAM · Regla «Planificación de la entrega»
- PROD-ASG-CAM · Regla «Avisos»
- PROD-ASG-STK · Postcondición g
- PROD-ASG-STK · Postcondición i
- PROD-ASG-STK · Extensión 8a
- PROD-ASG-STK · Extensión 10a
- PROD-ASG-STK · Regla «Orden de asignación»
- PROD-ASG-STK · Regla «Cosechas automáticas»
- PROD-ASG-STK · Regla «Una reserva por invernadero»
- PROD-ASG-STK · Regla «Estado inicial de la reserva»
- PROD-ASG-STK · Regla «Cobertura parcial»
- PROD-ASG-STK · Regla «Alerta por invernadero sin Capataz activo»
- PROD-ASG-STK · Regla «Faltante y entrega»
- PROD-ASG-STK · Regla «Avisos»
- PROD-CNC-CSC · Postcondición l
- PROD-CNC-CSC · Postcondición q
- PROD-CNC-CSC · Extensión *a
- PROD-CNC-CSC · Extensión *b
- PROD-CNC-CSC · Extensión 10a.3a
- PROD-CNC-CSC · Extensión 10a.3b
- PROD-CNC-CSC · Extensión 10b
- PROD-CNC-CSC · Extensión 14a
- PROD-CNC-CSC · Regla «Valores propuestos»
- PROD-CNC-CSC · Regla «Fecha efectiva válida»
- PROD-CNC-CSC · Regla «Cantidad cosechada válida»
- PROD-CNC-CSC · Regla «Stock libre de un lote»
- PROD-CNC-CSC · Regla «Excedente de un lote»
- PROD-CNC-CSC · Regla «Plantas no cosechadas»
- PROD-CNC-CSC · Regla «Cantidad cubierta de una línea de lote cosechada»
- PROD-CNC-CSC · Regla «Resolución de la reserva»
- PROD-CNC-CSC · Regla «Faltante»
- PROD-CNC-CSC · Regla «Costo por planta de un lote»
- PROD-CNC-CSC · Regla «Liberación de agujeros»
- PROD-CNC-CSC · Regla «Fin del lote»
- PROD-CNC-SMB · Extensión *a
- PROD-CNC-SMB · Extensión *b
- PROD-CNC-SMB · Extensión 11a
- PROD-CNC-SMB · Extensión 17a
- PROD-CNC-SMB · Extensión 20a
- PROD-CNC-SMB · Regla «Semilla utilizada»
- PROD-CNC-SMB · Regla «Cantidad consumida»
- PROD-CNC-SMB · Regla «Monto de consumo»
- PROD-CNC-SMB · Regla «Etapa inicial del lote»
- PROD-CNC-SMB · Regla «Stock que no cubre el consumo»
- PROD-CNC-TRN · Extensión *a
- PROD-CNC-TRN · Extensión *b
- PROD-CNC-TRN · Extensión 14a
- PROD-CNC-TRN · Regla «Fecha efectiva válida»
- PROD-CNC-TRN · Regla «Fecha de entrada a la etapa actual»
- PROD-CNC-TRN · Regla «Cantidad ubicada válida»
- PROD-CNC-TRN · Regla «Total ubicado válido»
- PROD-CNC-TRN · Regla «Plantas sin trasladar»
- PROD-CNC-TRN · Regla «Merma de la transición»
- PROD-CNC-TRN · Regla «Liberación de agujeros de origen»
- PROD-CNC-TRN · Regla «Agujeros de destino»
- PROD-CNC-TRN · Regla «Ocupaciones sin plantas»
- PROD-CNC-TRN · Regla «Etapa del lote»
- PROD-CNC-TRN · Regla «Fecha máxima de cosecha estimada»
- PROD-CNC-TRN · Regla «Sin insumos ni asientos, y con prioridad opcional»
- PROD-CNL-ORD · Extensión *a
- PROD-CNL-ORD · Extensión *b
- PROD-CNL-ORD · Extensión 2a
- PROD-CNL-ORD · Extensión 8c
- PROD-CNL-ORD · Extensión 8e
- PROD-CNL-ORD · Extensión 9b
- PROD-CNL-ORD · Regla «Quién lo ejecuta»
- PROD-CNL-ORD · Regla «Órdenes que cancela el Agrónomo»
- PROD-CNL-ORD · Regla «Estados»
- PROD-CNL-ORD · Regla «Motivo y fecha»
- PROD-CNL-ORD · Regla «Reservas de insumo»
- PROD-CNL-ORD · Regla «Agujeros comprometidos»
- PROD-CNL-ORD · Regla «Transición cancelada»
- PROD-CNL-ORD · Regla «Cosecha cancelada»
- PROD-CNL-ORD · Regla «Recobertura del contrato»
- PROD-CNL-ORD · Regla «Lotes excluidos»
- PROD-CNL-ORD · Regla «Camino de faltante»
- PROD-CNL-ORD · Regla «Detalle que espera la decisión del cliente»
- PROD-CNL-ORD · Regla «Sin contabilidad ni bitácora»
- PROD-CNL-ORD · Regla «Alerta «stock inconsistente»»
- PROD-CNL-ORD · Regla «Mantenimiento cancelado»
- PROD-CNL-ORD · Regla «Orden de presentación»
- PROD-CNL-ORD · Regla «Avisos»
- PROD-MOD-CSC · Extensión *a
- PROD-MOD-CSC · Extensión *b
- PROD-MOD-CSC · Extensión 2a
- PROD-MOD-CSC · Extensión 11a
- PROD-MOD-CSC · Regla «Datos modificables»
- PROD-MOD-CSC · Regla «Lotes»
- PROD-MOD-CSC · Regla «Validaciones de fecha»
- PROD-MOD-CSC · Regla «Fecha prometida»
- PROD-MOD-CSC · Regla «Avisos»
- PROD-PNF-CSC · Postcondición c
- PROD-PNF-CSC · Postcondición j
- PROD-PNF-CSC · Extensión *a
- PROD-PNF-CSC · Extensión *b
- PROD-PNF-CSC · Extensión 14a
- PROD-PNF-CSC · Extensión 16a
- PROD-PNF-CSC · Extensión 16b
- PROD-PNF-CSC · Regla «Alcance de la orden»
- PROD-PNF-CSC · Regla «Capataz del invernadero»
- PROD-PNF-CSC · Regla «Stock libre de un lote»
- PROD-PNF-CSC · Regla «Fecha máxima de cosecha»
- PROD-PNF-CSC · Regla «Horizonte de planificación de cosecha»
- PROD-PNF-CSC · Regla «Cantidad cubierta de una línea de reserva»
- PROD-PNF-CSC · Regla «Cantidad sin cubrir de un detalle»
- PROD-PNF-CSC · Regla «Validación de vencimiento»
- PROD-PNF-CSC · Regla «Advertencia de retraso»
- PROD-PNF-CSC · Regla «Cantidad a cosechar»
- PROD-PNF-ENV · Extensión *a
- PROD-PNF-ENV · Extensión *b
- PROD-PNF-ENV · Extensión 1a
- PROD-PNF-ENV · Extensión 8d
- PROD-PNF-ENV · Regla «Invernadero de origen»
- PROD-PNF-ENV · Regla «Modificación»
- PROD-PNF-ENV · Regla «Entrega sin envasado»
- PROD-PNF-ENV · Regla «Sin cantidad sugerida»
- PROD-PNF-ENV · Regla «Planificador de la entrega»
- PROD-PNF-SMB · Extensión *a
- PROD-PNF-SMB · Extensión *b
- PROD-PNF-SMB · Extensión 4b
- PROD-PNF-SMB · Extensión 17a
- PROD-PNF-SMB · Extensión 19a
- PROD-PNF-SMB · Regla «Capacidad libre de un sector»
- PROD-PNF-SMB · Regla «Semilla de la variedad»
- PROD-PNF-SMB · Regla «Capataz del invernadero»
- PROD-PNF-TRN · Extensión *a
- PROD-PNF-TRN · Extensión *b
- PROD-PNF-TRN · Extensión 11a
- PROD-PNF-TRN · Extensión 14a
- PROD-PNF-TRN · Regla «Lote trasladable (Pasos 2 y 3, y extensiones 3a y 13a)»
- PROD-PNF-TRN · Regla «Etapa destino (Paso 4)»
- PROD-PNF-TRN · Regla «Lote completo (Pasos 4 y 13)»
- PROD-PNF-TRN · Regla «Sectores de origen (Pasos 2 y 11)»
- PROD-PNF-TRN · Regla «Sector elegible (Pasos 7 a 9, y extensión 3c)»
- PROD-PNF-TRN · Regla «Capacidad libre de un sector (Pasos 7 y 9)»
- PROD-PNF-TRN · Regla «Agujeros comprometidos (Paso 13)»
- PROD-PNF-TRN · Regla «Compatibilidad por perfil familiar (Paso 7 y extensiones 3c y 13c)»
- PROD-PNF-TRN · Regla «Umbral ambiental (Paso 7)»
- PROD-PNF-TRN · Regla «Fecha de entrada a la etapa actual (Paso 2)»
- PROD-PNF-TRN · Regla «Fecha programada propuesta (Pasos 4 a 6, y extensiones 4a, 6a y 6b)»
- PROD-PNF-TRN · Regla «Ejemplo»
- PROD-PNF-TRN · Regla «Fecha máxima de cosecha estimada (Pasos 7 y 11)»
- PROD-PNF-TRN · Regla «Distribución (Pasos 8 a 10, y extensiones 9a, 9b y 10a)»
- PROD-PNF-TRN · Regla «Capataz del invernadero (Pasos 4 y 13)»
- PROD-PNF-TRN · Regla «Sin insumos y con prioridad opcional»
- PROD-PNF-TRN · Regla «Merma posterior a la planificación»
- PROD-PNR-FDS · Extensión *a
- PROD-PNR-FDS · Extensión *b
- PROD-PNR-FDS · Extensión 12b
- PROD-PNR-FDS · Extensión 15b
- PROD-PNR-FDS · Regla «Agujeros libres de un sector»
- PROD-PNR-FDS · Regla «Cantidad a reubicar válida»
- PROD-PNR-FDS · Regla «Plantas sin reubicar»
- PROD-PNR-FDS · Regla «Valor de la merma»
- PROD-PNR-FDS · Regla «Reubicación»
- PROD-PNR-FDS · Regla «Último sector de su tipo»
- PROD-PNR-FDS · Regla «Un sector fuera de servicio»
- PROD-PNR-FDS · Regla «Fin del período fuera de servicio»
- PROD-PNR-FDS · Regla «Hardware»
- PROD-PRR-SUM · Extensión 4a
- PROD-PRR-SUM · Extensión 5a
- PROD-PRR-SUM · Regla «Asignación»
- PROD-PRR-SUM · Regla «Cobertura incompleta»
- PROD-PRR-SUM · Regla «Alerta «período sin cobertura completa»»
- PROD-PRR-SUM · Regla «Orden de la ejecución diaria»
- PROD-REG-APL · Extensión *a
- PROD-REG-APL · Extensión *b
- PROD-REG-APL · Extensión 1a
- PROD-REG-APL · Extensión 8d
- PROD-REG-APL · Extensión 10d
- PROD-REG-APL · Regla «Qué es una aplicación de insumos»
- PROD-REG-APL · Regla «Fecha y hora»
- PROD-REG-APL · Regla «Stock insuficiente»
- PROD-REG-APL · Regla ««como gasto»»
- PROD-REG-APL · Regla ««como costo de los lotes»»
- PROD-REG-APL · Regla «Reparto del costo entre los lotes de plantas»
- PROD-REG-APL · Regla «se trabaja en centavos»
- PROD-REG-APL · Regla «Imputación de costo»
- PROD-REG-APL · Regla «Costo por planta de un lote (promedio ponderado móvil)»
- PROD-REG-APL · Regla «Asientos»
- PROD-REG-EVT · Regla 7
- PROD-REG-LTE · Extensión *a
- PROD-REG-LTE · Extensión *b
- PROD-REG-LTE · Regla «Costo estimado»
- PROD-REG-LTE · Regla «Asiento»
- PROD-REG-LTE · Regla «Sin otras cargas previas»
- PROD-REG-LTE · Regla «Aplicación de Insumos sobre lotes previos»
- PROD-REG-MRM · Postcondición o
- PROD-REG-MRM · Extensión *a
- PROD-REG-MRM · Extensión *b
- PROD-REG-MRM · Extensión 9a
- PROD-REG-MRM · Extensión 11a
- PROD-REG-MRM · Regla «Cantidad válida en un lote»
- PROD-REG-MRM · Regla «Cantidad válida en una partida»
- PROD-REG-MRM · Regla «Costo por planta de un lote»
- PROD-REG-MRM · Regla «Valorización de la merma»
- PROD-REG-MRM · Regla «Liberación de agujeros»
- PROD-REG-MRM · Regla «Fin del lote y de la partida»
- PROD-REG-MRM · Regla «Stock libre de una partida»
- PROD-REG-MRM · Regla «Recorte de reservas de cámara»
- PROD-REG-MRM · Regla «Plantas comprometidas de un lote»
- PROD-REG-MRM · Regla 1
- PROD-REG-MRM · Regla 2
- PROD-VNC-CAM · Extensión 5a
- PROD-VNC-CAM · Regla «Asiento»
- PROD-VNC-CAM · Regla «Producto reservado»
- PROD-VNC-CAM · Regla «Orden»

## Revisión a mano de las diez primeras

Lo escribe una persona después de revisar a mano las diez primeras de la lista anterior. El comando conserva sin cambios lo que haya entre las dos marcas de abajo y recalcula todo lo demás.

<!-- revision-a-mano:inicio -->

Revisadas a mano el 30/11/2026 las diez primeras de la lista (QA-06, paso 4). **7 están cubiertas con otro nombre y 3 no.** Los docstrings propuestos no se aplicaron (la tarea no cambia docstrings existentes).

| # | Elemento | Resultado | Dónde está la cobertura | Docstring que habría que agregar |
|---|---|---|---|---|
| 1 | USR-ALT-USR · Regla 6 («el rol no se modifica después del alta», D-11) | Cubierta con otro nombre | `core/tests/test_usr_mod_usr.py` líneas 182 y 1140, que citan «USR-MOD-USR regla 2 y D-11» | «USR-ALT-USR regla 6 y USR-MOD-USR regla 2 y D-11: …» |
| 2 | USR-BAJ-USR · Postcondición f (cancelar pedidos del Agrónomo dado de baja) | **Sin cubrir, por diseño** | El documento la marca «(Para más adelante)»: no se programó todavía | Ninguno hasta que se programe |
| 3 | USR-GST-PRF · Regla 3 (desde el perfil se cambia la contraseña y se vinculan cuentas) | Cubierta en parte | El cambio de contraseña desde «Mi perfil» está en `test_usr_cmb_ctr.py` líneas 389 y 446. Vincular desde el perfil: no encontré una prueba que parta del perfil | «USR-GST-PRF regla 3: …» en esas dos pruebas |
| 4 | USR-INI-SES · Regla 6 (la identificación no se audita, SEG-14) | **Sin cubrir** | Busqué «SEG-14», «no se audita» y la auditoría del inicio de sesión en todas las pruebas: solo aparece para consultas de comercial, no para el login | Prueba nueva (tarea aparte) |
| 5 | USR-VNC-CTA · Regla 2 (el vínculo es transitivo, D-17) | Cubierta con otro nombre (probable) | `core/tests/test_usr_vnc_cta.py` línea 174 («los dos grupos se unen en uno solo») y línea 357 | «USR-VNC-CTA regla 2 y regla 3: …» en la prueba de la línea 174 |
| 6 | COM-ANL-CBR · Extensión *a (cancelar antes del paso 4) | Cubierta en parte | `test_regla_la_lectura_no_escribe_nada` (comercial/tests/test_com_anl_cbr.py:285): los pasos 1 y 2 son de solo lectura | «Extensión *a: …» |
| 7 | COM-ANL-CBR · Extensión *b (falla del Sistema) | Cubierta con otro nombre | `test_garantia_si_falla_el_contraasiento_el_cobro_sigue_vigente_…` (línea 512) | «Extensión *b y garantía mínima: …» |
| 8 | COM-ANL-CBR · Regla «Cobro anulado» | Cubierta con otro nombre | `test_post_a_el_cobro_queda_anulado_y_conserva_su_vinculo_…` (línea 87) y `test_regla_la_entrega_vuelve_a_ser_cobrable_…` (línea 296) | «Regla «Cobro anulado»: …» en ambas |
| 9 | COM-ANL-SRV · Extensión *a (cancelar antes de confirmar) | **Sin cubrir** | No hay prueba de que cancelar no escriba nada (a diferencia de COM-ANL-CBR) | Prueba nueva (tarea aparte) |
| 10 | COM-ANL-SRV · Extensión *b (falla del Sistema) | Cubierta con otro nombre | `test_garantia_la_anulacion_es_atomica` (comercial/tests/test_com_anl_srv.py:299) | «Extensión *b y garantía mínima: …» |

Lo que se aprende de las diez: las extensiones `*a` y `*b` (cancelar y falla) se prueban como «lectura que no escribe» o «garantía atómica» y no se citan por su identificador (en estas diez hay cuatro y tres estaban cubiertas, una de ellas en parte). Son 77 de las 580 de la lista (13 %). El grueso son **reglas** (388, el 67 %), más 159 extensiones y 33 postcondiciones: antes de revisar el resto conviene mirar primero las reglas con nombre, que es donde una cobertura con otras palabras es más probable.
<!-- revision-a-mano:fin -->

## Pruebas sin caso de uso asignable

No cuentan como cobertura. Por app de la prueba; «cita un elemento» son las que nombran una regla, extensión o postcondición pero no un caso de uso.

- comercial: 853 pruebas (121 citan un elemento)
- compras: 53 pruebas (10 citan un elemento)
- contabilidad: 167 pruebas (3 citan un elemento)
- core: 340 pruebas (10 citan un elemento)
- demo: 93 pruebas (0 citan un elemento)
- estadisticas: 8 pruebas (0 citan un elemento)
- inventario: 152 pruebas (8 citan un elemento)
- iot: 346 pruebas (49 citan un elemento)
- maestros: 309 pruebas (3 citan un elemento)
- produccion: 446 pruebas (39 citan un elemento)

## Citas que no se pudieron cruzar

Citas de regla por nombre que no coinciden con ninguna regla de su caso de uso: 75 (no se listan).

- `comercial/tests/test_camara_concurrencia.py::test_regla_la_venta_primero_y_la_asignacion_no_encuentra_stock_libre` · Extensión 2a · más de un caso de uso posible (PROD-ASG-CAM, PROD-VNC-CAM)
- `comercial/tests/test_camino_de_faltante.py::test_regla_con_correo_crea_el_enlace_vigente_que_vence_con_la_vigencia_configurada` · Regla «Enlace de decisión» · más de un caso de uso posible (PROD-CNC-CSC, PROD-CNL-ORD, PROD-REG-MRM, PROD-VNC-CAM)
- `comercial/tests/test_clientes_vistas.py::test_regla_5_sin_correo_la_ficha_dice_necesario_para_pactar_suministros` · Regla 5 · no existe en COM-CNS-CLT
- `comercial/tests/test_clientes_vistas.py::test_regla_6_un_cliente_sin_direcciones_dice_cuando_se_piden` · Regla 6 · no existe en COM-CNS-CLT
- `comercial/tests/test_clientes_vistas.py::test_regla_6_una_direccion_inactiva_se_muestra_con_su_marca_sin_acciones` · Regla 6 · no existe en COM-MOD-CLT
- `comercial/tests/test_com_atn_enr.py::test_post_b_la_entrega_que_llego_no_avisa_a_nadie` · Postcondición s · no existe en COM-ATN-ENR
- `comercial/tests/test_com_cnc_ent.py::test_ext_10b_sin_confirmar_el_exceso_no_se_registra` · Extensión 10b.2 · no existe en COM-CNC-ENT
- `comercial/tests/test_com_cnc_ent.py::test_ext_4a_la_entrega_pasa_a_manana_sin_transportista_y_sigue_a_realizar` · Extensión 4a.2 · no existe en COM-CNC-ENT
- `comercial/tests/test_com_cnc_ent.py::test_ext_9a_declarar_que_no_se_usaron_envases_no_registra_consumo_pero_avisa` · Extensión 9a.2 · no existe en COM-CNC-ENT
- `comercial/tests/test_com_cnc_ent.py::test_post_l_una_compra_venta_no_crea_enlace_de_confirmacion` · Postcondición s · no existe en COM-CNC-ENT
- `comercial/tests/test_com_cnc_ent.py::test_regla_el_intento_fallido_no_es_un_incumplimiento_de_la_empresa` · Extensión 4a.4 · no existe en COM-CNC-ENT
- `comercial/tests/test_com_cnc_ent.py::test_regla_un_retiro_no_tiene_intento_fallido_y_otros_roles_no_lo_registran` · Extensión 1a.3 · no existe en COM-CNC-ENT
- `comercial/tests/test_com_cnf_ent.py::test_ext_3b_2_el_resumen_de_no_recibi_trae_el_motivo` · Extensión 3b.2 · no existe en COM-CNF-ENT
- `comercial/tests/test_com_cnf_ent.py::test_ext_8a_si_el_envio_falla_informa_y_se_puede_volver_a_pedir` · Extensión 8a.2 · no existe en COM-CNF-ENT
- `comercial/tests/test_com_cnf_ent.py::test_post_c_no_recibi_audita_el_motivo_y_ningun_cambio_de_valores` · Postcondición n · no existe en COM-CNF-ENT
- `comercial/tests/test_com_cnl_cvt.py::test_regla_15_de_8_13_un_medio_que_no_es_efectivo_va_a_banco` · Regla 15 · no existe en COM-CNL-CVT
- `comercial/tests/test_com_cns_est.py::test_post_a_es_una_consulta_pura_no_escribe_ni_audita` · Postcondición a · no existe en COM-CNS-EST
- `comercial/tests/test_com_cns_srv.py::test_regla_8_de_cns_sum_la_ficha_del_suministro_lista_sus_solicitudes_de_la_mas_reciente_a_la_mas_antigua` · Regla 8 · no existe en COM-CNS-SRV
- `comercial/tests/test_com_cns_veh.py::test_pre_a_las_acciones_segun_el_estado` · Regla 4 · no existe en COM-CNS-VEH
- `comercial/tests/test_com_cns_veh.py::test_regla_4_de_alt_en_la_modificacion_se_suma_el_transportista_actual` · Regla 4 · no existe en COM-CNS-VEH
- `comercial/tests/test_com_cns_veh.py::test_regla_4_de_alt_los_disponibles_son_los_activos_sin_vehiculo_con_su_invernadero` · Regla 4 · no existe en COM-CNS-VEH
- `comercial/tests/test_com_dcd_flt.py::test_ext_1a_2_las_ventas_que_el_vendedor_puede_decidir_y_1a_2a_sin_ninguna` · Extensión 1a.2 · no existe en COM-DCD-FLT
- `comercial/tests/test_com_evl_dsc.py::test_ext_5a_el_cliente_recibe_el_aviso_de_que_no_fue_reconocida_con_las_observaciones` · Extensión 5a.5 · no existe en COM-EVL-DSC
- `comercial/tests/test_com_evl_dsc.py::test_ext_6d_si_la_indemnizacion_supera_el_monto_a_cobrar_el_resto_se_reintegra` · Extensión 6d · no existe en COM-EVL-DSC
- `comercial/tests/test_com_evl_dsc.py::test_ext_6d_si_la_indemnizacion_supera_lo_que_queda_por_cobrar_el_asiento_es_compuesto` · Extensión 6d · no existe en COM-EVL-DSC
- `comercial/tests/test_com_mod_clt.py::test_post_c_corregir_una_direccion_a_otra_igual_a_una_activa_se_rechaza` · Regla 6 · no existe en COM-MOD-CLT
- `comercial/tests/test_com_mod_clt.py::test_post_c_los_errores_de_una_correccion_van_por_campo` · Regla 6 · no existe en COM-MOD-CLT
- `comercial/tests/test_com_mod_clt.py::test_regla_6_una_direccion_nueva_igual_a_una_activa_se_rechaza_pero_no_a_una_inactiva` · Regla 6 · no existe en COM-MOD-CLT
- `comercial/tests/test_com_pnf_ent.py::test_ext_6a_cada_motivo_queda_en_la_alerta` · Extensión 6a.2 · no existe en COM-PNF-ENT
- `comercial/tests/test_com_pnf_ent.py::test_post_j_se_asigna_el_transportista_la_alerta_se_resuelve_y_se_avisa` · Extensión 1b.4 · no existe en COM-PNF-ENT
- `comercial/tests/test_com_pnf_ent.py::test_post_k_en_cualquier_otro_caso_la_entrega_queda_sin_cambios_y_sin_avisos` · Extensión 1b.6 · no existe en COM-PNF-ENT
- `comercial/tests/test_com_pnf_ent.py::test_post_n_la_atrasada_con_transportista_se_avisa_una_vez` · Postcondición n · no existe en COM-PNF-ENT
- `comercial/tests/test_com_pnf_ent.py::test_post_n_si_cambia_la_fecha_programada_el_aviso_vuelve_a_salir` · Postcondición n · no existe en COM-PNF-ENT
- `comercial/tests/test_com_pnf_ent.py::test_post_n_una_entrega_de_hoy_o_sin_transportista_no_se_avisa_como_atrasada` · Postcondición n · no existe en COM-PNF-ENT
- `comercial/tests/test_com_reg_cbr.py::test_regla_15_de_8_13_los_demas_medios_van_a_banco` · Regla 15 · no existe en COM-REG-CBR
- `comercial/tests/test_com_reg_cbr.py::test_regla_9_el_cobro_sin_ejercicio_no_se_registra` · Regla 9 · no existe en COM-REG-CBR
- `comercial/tests/test_com_rsv_qja.py::test_ext_4a_sin_monto_o_con_cero_la_queja_se_acepta_sin_indemnizacion` · Extensión 4a.4 · no existe en COM-RSV-QJA
- `comercial/tests/test_com_rsv_sum.py::test_ext_1a_con_dos_candidatos_se_procesan_del_que_supero_la_tolerancia_antes_al_que_la_supero_despues` · Extensión 1a.3 · no existe en COM-RSV-SUM
- `comercial/tests/test_com_rsv_sum.py::test_ext_1a_sin_candidatos_no_registra_nada` · Extensión 1a.2 · no existe en COM-RSV-SUM
- `comercial/tests/test_com_rsv_sum.py::test_ext_6a_si_al_repetir_vuelve_a_cambiar_no_registra_nada_y_queda_pendiente` · Extensión 6a.3 · no existe en COM-RSV-SUM
- `comercial/tests/test_com_rsv_sum.py::test_ext_6a_una_cosecha_que_se_concreto_antes_de_bloquear_deja_su_reserva_lista_y_se_trata_como_las_demas` · Extensión 6a.2 · no existe en COM-RSV-SUM
- `comercial/tests/test_com_rsv_sum.py::test_ext_6a_una_reserva_nueva_de_otro_invernadero_obliga_a_repetir_una_vez` · Extensión 6a.1 · no existe en COM-RSV-SUM
- `comercial/tests/test_compra_ventas_vistas.py::test_ext_4a_tras_el_alta_vuelve_a_la_venta_con_el_cliente_elegido` · Extensión 4a · no existe en COM-ALT-CLT
- `comercial/tests/test_compra_ventas_vistas.py::test_ext_7a_el_enlace_a_la_modificacion_y_el_regreso_con_la_direccion_nueva` · Extensión 7a · no existe en COM-MOD-CLT
- `comercial/tests/test_concrecion_concurrencia.py::test_ext_5c_iniciar_la_ruta_contra_planificar_una_entrega_del_mismo_transportista` · Extensión 5c · no existe en COM-PNF-ENT
- `comercial/tests/test_confirmacion_vistas.py::test_ext_2a_la_vigencia_calculada_vence_el_enlace_sin_cambiar_su_estado` · Extensión 2a · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_ext_2a_un_token_que_no_existe_es_no_valido_sin_mas_datos` · Extensión 2a · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_ext_2a_usado_vencido_y_anulado_dicen_el_motivo_y_dan_el_contacto_del_vendedor` · Extensión 2a · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_ext_2b_el_producto_con_discrepancia_pendiente_muestra_el_aviso_de_revision` · Extensión 2b · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_ext_3a_4a_4b_y_6a_los_errores_vuelven_al_formulario_con_lo_elegido` · Extensión 3a · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_ext_3a_4a_4b_y_6a_los_errores_vuelven_al_formulario_con_lo_elegido` · Extensión 3a.4a · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_ext_3a_4a_4b_y_6a_los_errores_vuelven_al_formulario_con_lo_elegido` · Extensión 3a.4b · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_ext_3a_4a_4b_y_6a_los_errores_vuelven_al_formulario_con_lo_elegido` · Extensión 3a.6a · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_ext_3a_4a_4b_y_6a_los_errores_vuelven_al_formulario_con_lo_elegido` · Extensión 3b.1a · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_ext_4a_cambiar_la_respuesta_vuelve_al_formulario_con_lo_elegido` · Extensión 4a · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_ext_4a_cambiar_la_respuesta_vuelve_al_formulario_con_lo_elegido` · Extensión 4b · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_ext_6a_con_el_enlace_usado_el_portal_y_el_enlace_dejan_de_servir` · Extensión 2a · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_ext_6a_con_el_enlace_usado_el_portal_y_el_enlace_dejan_de_servir` · Extensión 6a · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_ext_6a_el_enlace_usado_en_otra_pestana_mientras_completaba_la_respuesta` · Extensión 6a · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_ext_7a_8a_si_el_acuse_no_salio_la_pantalla_final_lo_dice_y_reenviar_lo_manda` · Extensión 7a · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_ext_7a_8a_si_el_acuse_no_salio_la_pantalla_final_lo_dice_y_reenviar_lo_manda` · Extensión 7a.3 · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_ext_7a_8a_si_el_acuse_no_salio_la_pantalla_final_lo_dice_y_reenviar_lo_manda` · Extensión 8a · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_flujo_principal_dos_quejas_el_resumen_las_lista_y_la_pantalla_final_trae_sus_numeros` · Extensión 3a · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_flujo_principal_no_recibi_registra_la_alerta_critica_y_la_pantalla_final_lo_dice` · Extensión 3b · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_confirmacion_vistas.py::test_regla_la_queja_por_retraso_solo_se_ofrece_con_retraso_y_solo_con_sus_productos` · Regla «Queja por retraso» · más de un caso de uso posible (COM-ATN-ENR, COM-CNF-ENT)
- `comercial/tests/test_datos_de_cuenta.py::test_regla_3_la_ficha_de_otros_roles_no_muestra_el_vehiculo` · Regla 3 · más de un caso de uso posible (USR-CNS-USR, USR-GST-PRF)
- `comercial/tests/test_datos_de_cuenta.py::test_regla_3_los_demas_roles_no_tienen_el_dato` · Regla 3 · más de un caso de uso posible (USR-CNS-USR, USR-GST-PRF)
- `comercial/tests/test_datos_de_cuenta.py::test_regla_3_un_transportista_sin_vehiculo_ve_sin_vehiculo` · Regla 3 · más de un caso de uso posible (USR-CNS-USR, USR-GST-PRF)
- `comercial/tests/test_datos_de_cuenta.py::test_regla_3_un_vehiculo_inactivo_no_cuenta` · Regla 3 · más de un caso de uso posible (USR-CNS-USR, USR-GST-PRF)
- `comercial/tests/test_datos_de_cuenta.py::test_regla_3_una_consulta_para_el_transportista_y_ninguna_para_los_demas` · Regla 3 · más de un caso de uso posible (USR-CNS-USR, USR-GST-PRF)
- `comercial/tests/test_entregas_concurrencia.py::test_regla_dos_asignaciones_de_la_misma_entrega_la_segunda_ve_la_entrega_cambiada` · Extensión 8a · más de un caso de uso posible (COM-ASG-TRP, COM-CNL-CVT)
- `comercial/tests/test_envasado_vistas.py::test_ext_4a_sin_envases_habilitados_lo_dice_y_ofrece_habilitarlos` · Extensión 4a · no existe en CMP-HAB-IIN
- `comercial/tests/test_extensiones_entregas.py::test_post_g_el_paso_50_les_busca_otro_despues_de_la_baja` · Postcondición g · más de un caso de uso posible (COM-BAJ-VEH, COM-MOD-VEH)
- `comercial/tests/test_extensiones_entregas.py::test_regla_1_con_entregas_a_realizar_devuelve_las_del_transportista_ordenadas` · Regla 1 · más de un caso de uso posible (COM-BAJ-VEH, COM-MOD-VEH)
- `comercial/tests/test_extensiones_entregas.py::test_regla_2_carga_maxima_asignada_es_el_mayor_peso_de_un_dia_desde_hoy` · Regla 2 · más de un caso de uso posible (COM-BAJ-VEH, COM-MOD-VEH)
- `comercial/tests/test_extensiones_entregas.py::test_regla_2_no_se_baja_la_capacidad_por_debajo_de_la_carga_asignada_real` · Regla 2 · más de un caso de uso posible (COM-BAJ-VEH, COM-MOD-VEH)
- `comercial/tests/test_extensiones_entregas.py::test_regla_3_no_se_quita_ni_se_cambia_el_transportista_con_entregas_a_realizar_reales` · Regla 3 · más de un caso de uso posible (COM-BAJ-VEH, COM-MOD-VEH)
- `comercial/tests/test_faltantes_vistas.py::test_ext_1a_2_la_lista_trae_la_venta_sin_correo_con_el_contacto_del_cliente` · Extensión 1a.1 · no existe en COM-DCD-FLT
- `comercial/tests/test_faltantes_vistas.py::test_ext_1a_2_la_lista_trae_la_venta_sin_correo_con_el_contacto_del_cliente` · Extensión 1a.2 · no existe en COM-DCD-FLT
- `comercial/tests/test_indemnizaciones.py::test_regla_monto_de_la_indemnizacion_tabla` · Regla «Monto de la indemnización» · más de un caso de uso posible (COM-EVL-DSC, COM-RSV-QJA)
- `comercial/tests/test_indemnizaciones.py::test_regla_retraso_ejemplo_de_la_regla` · Regla «Retraso» · más de un caso de uso posible (COM-EVL-DSC, COM-RSV-QJA)
- `comercial/tests/test_indemnizaciones.py::test_regla_retraso_solo_suma_los_detalles_con_dias_mayores_que_cero` · Regla «Retraso» · más de un caso de uso posible (COM-EVL-DSC, COM-RSV-QJA)
- `comercial/tests/test_indemnizaciones.py::test_regla_tope_del_monto_manual_ejemplo_de_la_regla` · Regla «Tope del monto manual» · más de un caso de uso posible (COM-EVL-DSC, COM-RSV-QJA)
- `comercial/tests/test_indemnizaciones.py::test_regla_tope_del_monto_manual_invalidos` · Regla «Tope del monto manual» · más de un caso de uso posible (COM-EVL-DSC, COM-RSV-QJA)
- `comercial/tests/test_indemnizaciones.py::test_regla_tope_del_monto_manual_suma_los_detalles_de_la_queja` · Regla «Tope del monto manual» · más de un caso de uso posible (COM-EVL-DSC, COM-RSV-QJA)
- `comercial/tests/test_indemnizaciones.py::test_regla_tope_del_monto_manual_un_centavo_mas_se_rechaza` · Regla «Tope del monto manual» · más de un caso de uso posible (COM-EVL-DSC, COM-RSV-QJA)
- `comercial/tests/test_indemnizaciones.py::test_regla_tope_del_monto_manual_valores_validos` · Regla «Tope del monto manual» · más de un caso de uso posible (COM-EVL-DSC, COM-RSV-QJA)
- `comercial/tests/test_modelos_comercial.py::test_post_a_un_vehiculo_inactivo_no_tiene_transportista` · Postcondición a · más de un caso de uso posible (COM-BAJ-VEH, COM-MOD-VEH)
- `comercial/tests/test_prod_asg_cam.py::test_post_d_con_otro_detalle_pendiente_la_venta_no_vuelve_a_abierta_y_el_enlace_sigue` · Extensión 5b · no existe en PROD-ASG-CAM
- `comercial/tests/test_prod_asg_stk.py::test_ext_5a_un_capataz_con_la_cuenta_inactiva_cuenta_como_sin_capataz` · Regla 5 · no existe en PROD-ASG-STK
- `comercial/tests/test_prod_asg_stk.py::test_regla_10_de_8_8_resta_lo_cubierto_por_las_reservas_no_liberadas_de_esa_fecha` · Regla 10 · no existe en PROD-ASG-STK
- `comercial/tests/test_prod_asg_stk.py::test_regla_10_de_8_8_un_periodo_sin_reservas_tiene_toda_su_cantidad_sin_cubrir` · Regla 10 · no existe en PROD-ASG-STK
- `comercial/tests/test_prod_asg_stk.py::test_regla_9_de_8_8_un_lote_cosechado_cubre_lo_menor_entre_lo_cosechado_y_lo_reservado` · Regla 9 · no existe en PROD-ASG-STK
- `comercial/tests/test_prod_cnc_csc.py::test_regla_9_sin_ejercicio_la_cosecha_no_se_registra` · Regla 9 · no existe en PROD-CNC-CSC
- `comercial/tests/test_prod_pnf_csc.py::test_ext_12a_terminar_sin_cubrir_todo_el_detalle_advierte_y_sigue` · Extensión 12a · no existe en PROD-PNF-CSC
- `comercial/tests/test_prod_prr_sum.py::test_ext_3a_sin_ninguna_planta_disponible_no_crea_reserva_y_genera_la_misma_alerta` · Extensión 3a.2 · no existe en PROD-PRR-SUM
- `comercial/tests/test_prod_prr_sum.py::test_ext_3b_si_sigue_sin_alcanzar_la_alerta_sigue_activa_con_la_cantidad_actualizada` · Extensión 3b.2 · no existe en PROD-PRR-SUM
- `comercial/tests/test_prod_vnc_cam.py::test_ext_3a_2a_el_cliente_con_correo_recibe_el_enlace_nuevo_y_va_a_la_auditoria` · Extensión 3a.2a · no existe en PROD-VNC-CAM
- `comercial/tests/test_prod_vnc_cam.py::test_ext_3a_2a_sin_stock_el_detalle_abierto_pasa_a_pendiente_de_decision_sin_enlace` · Extensión 3a.2a · no existe en PROD-VNC-CAM
- `comercial/tests/test_prod_vnc_cam.py::test_ext_3a_un_periodo_de_suministro_se_vuelve_a_cubrir_o_queda_sin_cubrir_sin_cambiar_de_estado` · Extensión 3a.2a · no existe en PROD-VNC-CAM
- `comercial/tests/test_resolucion_vistas.py::test_ext_8a_reenviar_comprobante_de_un_suministro_resuelto_reenvia_el_aviso_de_resolucion` · Extensión 8a · no existe en COM-CNS-SUM
- `comercial/tests/test_resolucion_vistas.py::test_regla_con_multa_cero_la_ficha_dice_que_no_hay_multa` · Extensión 5a · no existe en COM-CNS-SUM
- `comercial/tests/test_simular.py::test_ext_9e_con_stock_para_uno_solo_de_dos_periodos_el_segundo_da_su_disponible_real` · Extensión 9e · más de un caso de uso posible (COM-MOD-SUM, COM-PCT-SUM)
- `comercial/tests/test_simular.py::test_regla_una_partida_que_vence_antes_de_la_fecha_del_periodo_no_cuenta_para_ese_periodo` · Regla «Partida elegible» · más de un caso de uso posible (COM-MOD-SUM, COM-PCT-SUM)
- `comercial/tests/test_suministros_concurrencia.py::test_regla_una_modificacion_con_detalle_nuevo_y_una_compra_venta_por_el_ultimo_stock` · Extensión 5b.3 · no existe en COM-MOD-SUM
- `comercial/tests/test_suministros_vistas.py::test_ext_4a_tras_el_alta_vuelve_al_pacto_con_el_cliente_elegido` · Extensión 4a · no existe en COM-ALT-CLT
- `comercial/tests/test_suministros_vistas.py::test_ext_4b_cargar_el_correo_vuelve_al_pacto_con_el_mismo_cliente_elegido` · Extensión 4b · no existe en COM-MOD-CLT
- `comercial/tests/test_suministros_vistas.py::test_ext_4b_un_cliente_sin_correo_bloquea_las_secciones_y_ofrece_cargar_el_correo` · Extensión 4b · no existe en COM-MOD-CLT
- `comercial/tests/test_vehiculos_vistas.py::test_post_a_confirmar_da_de_baja_y_avisa_al_transportista` · Postcondición a · más de un caso de uso posible (COM-BAJ-VEH, COM-MOD-VEH)
- `comercial/tests/test_vehiculos_vistas.py::test_post_a_confirmar_da_de_baja_y_avisa_al_transportista` · Postcondición b · más de un caso de uso posible (COM-BAJ-VEH, COM-MOD-VEH)
- `comercial/tests/test_vehiculos_vistas.py::test_post_c_reactivar_deja_el_vehiculo_activo_sin_transportista_con_un_aviso` · Postcondición c · más de un caso de uso posible (COM-BAJ-VEH, COM-MOD-VEH)
- `comercial/tests/test_vehiculos_vistas.py::test_post_c_reactivar_es_solo_post_y_uno_activo_se_rechaza_con_el_motivo` · Postcondición c · más de un caso de uso posible (COM-BAJ-VEH, COM-MOD-VEH)
- `comercial/tests/test_vehiculos_vistas.py::test_pre_c_con_entregas_a_realizar_la_ventana_no_ofrece_confirmar` · Regla 1 · más de un caso de uso posible (COM-BAJ-VEH, COM-MOD-VEH)
- `comercial/tests/test_vehiculos_vistas.py::test_regla_1_los_errores_van_por_campo_y_el_formulario_conserva_lo_escrito` · Regla 1 · más de un caso de uso posible (COM-ALT-VEH, COM-MOD-VEH)
- `comercial/tests/test_vehiculos_vistas.py::test_regla_1_los_errores_van_por_campo_y_el_formulario_conserva_lo_escrito` · Regla 2 · más de un caso de uso posible (COM-ALT-VEH, COM-MOD-VEH)
- `comercial/tests/test_vehiculos_vistas.py::test_regla_1_los_errores_van_por_campo_y_el_formulario_conserva_lo_escrito` · Regla 3 · más de un caso de uso posible (COM-ALT-VEH, COM-MOD-VEH)
- `comercial/tests/test_vehiculos_vistas.py::test_regla_1_una_patente_repetida_se_informa` · Regla 1 · más de un caso de uso posible (COM-ALT-VEH, COM-MOD-VEH)
- `comercial/tests/test_vehiculos_vistas.py::test_regla_2_un_transportista_sin_invernadero_se_avisa_en_la_ficha` · Regla 4 · no existe en COM-CNS-VEH
- `comercial/tests/test_vehiculos_vistas.py::test_regla_4_un_transportista_con_vehiculo_se_rechaza_con_su_texto` · Regla 4 · más de un caso de uso posible (COM-ALT-VEH, COM-MOD-VEH)
- `comercial/tests/test_vehiculos_vistas.py::test_regla_4_un_transportista_sin_invernadero_se_puede_asignar_y_el_aviso_lo_dice` · Regla 4 · más de un caso de uso posible (COM-ALT-VEH, COM-MOD-VEH)
- `comercial/tests/test_vehiculos_vistas.py::test_regla_4_un_vehiculo_inactivo_no_se_modifica_vuelve_a_la_ficha_con_el_motivo` · Regla 4 · más de un caso de uso posible (COM-ALT-VEH, COM-MOD-VEH)
- `compras/tests/test_cmp_apr_odc.py::test_h21_con_destinos_de_dos_agronomos_avisa_a_los_dos` · Regla 1 · no existe en CMP-APR-ODC
- `compras/tests/test_cmp_apr_odc.py::test_h21_un_destino_sin_agronomo_activo_va_al_gerente_salvo_que_el_gerente_sea_quien_actuo` · Regla 2 · no existe en CMP-APR-ODC
- `compras/tests/test_cmp_apr_odc.py::test_h21_un_destino_sin_agronomo_activo_va_al_gerente_salvo_que_el_gerente_sea_quien_actuo` · Regla 3 · no existe en CMP-APR-ODC
- `compras/tests/test_cmp_apr_odc.py::test_paso_5a_3_el_resumen_del_rechazo_dice_que_se_descarta_y_a_quien_se_avisa` · Extensión 5a.3 · no existe en CMP-APR-ODC
- `compras/tests/test_cmp_aut_ped.py::test_ext_5b_un_proveedor_dado_de_baja_entre_la_lectura_y_el_bloqueo_no_se_invita` · Extensión 5b · no existe en CMP-RLZ-PED
- `compras/tests/test_cmp_aut_ped.py::test_paso_5_una_invitacion_y_un_enlace_vigente_por_proveedor` · Postcondición a · no existe en CMP-AUT-PED
- `compras/tests/test_cmp_aut_ped.py::test_paso_6_audita_alta_pedido_como_infoponia_con_el_origen_el_margen_y_los_insumos` · Postcondición b · no existe en CMP-AUT-PED
- `compras/tests/test_cmp_aut_ped.py::test_post_c_con_un_solo_insumo_el_aviso_va_en_singular` · Postcondición c · no existe en CMP-AUT-PED
- `compras/tests/test_cmp_aut_ped.py::test_post_c_notifica_al_agronomo_del_invernadero_y_a_nadie_mas` · Postcondición c · no existe en CMP-AUT-PED
- `compras/tests/test_cmp_aut_ped.py::test_post_d_envia_un_correo_a_cada_proveedor_con_su_enlace_y_sin_precios` · Postcondición d · no existe en CMP-AUT-PED
- `compras/tests/test_cmp_aut_ped.py::test_post_e_la_alerta_de_bajo_el_minimo_sigue_activa` · Postcondición e · no existe en CMP-AUT-PED
- `compras/tests/test_cmp_aut_ped.py::test_post_f_el_resumen_cuenta_invernaderos_revisados_y_pedidos_creados` · Postcondición f · no existe en CMP-AUT-PED
- `compras/tests/test_cmp_cnl_ped.py::test_ext_7a_con_el_correo_sin_configurar_la_cancelacion_permanece_y_no_sale_nada` · Regla 5 · no existe en CMP-CNL-PED
- `compras/tests/test_cmp_cnl_ped.py::test_regla_automaticas_cada_causa_completa_su_texto_fijo` · Regla 3 · no existe en CMP-CNL-PED
- `compras/tests/test_cmp_env_cot.py::test_ext_12a_con_el_correo_sin_configurar_la_cotizacion_se_registra_igual` · Regla 5 · no existe en CMP-ENV-COT
- `compras/tests/test_cmp_reg_pag.py::test_ext_1a_con_contador_activo_el_gerente_no_registra` · Extensión 1a.3 · no existe en CMP-REG-PAG
- `compras/tests/test_cmp_reg_pag.py::test_pre_a_el_gerente_sin_contador_ve_el_detalle_y_el_resumen` · Extensión 1a.1 · no existe en CMP-REG-PAG
- `compras/tests/test_cmp_reg_pag.py::test_regla_2_la_baja_con_un_pago_pendiente_se_rechaza_con_el_impedimento_y_no_cambia_nada` · Regla 2 · no existe en CMP-REG-PAG
- `compras/tests/test_cmp_reg_pag.py::test_regla_2_pagado_el_proveedor_se_da_de_baja` · Regla 2 · no existe en CMP-REG-PAG
- `compras/tests/test_cmp_reg_rcp.py::test_regla_7_de_8_20_una_recepcion_es_de_una_orden_un_proveedor_y_un_invernadero` · Regla 7 · no existe en CMP-REG-RCP
- `compras/tests/test_cmp_reg_rcp.py::test_regla_8_de_8_20_la_orden_debe_estar_aprobada_o_parcialmente_recibida` · Regla 8 · no existe en CMP-REG-RCP
- `compras/tests/test_cobertura.py::test_regla_14_ejemplo_1_a_20_l_10_t_mas_b_10_t_cubre` · Regla 14 · más de un caso de uso posible (CMP-ENV-COT, CMP-GNR-ODC)
- `compras/tests/test_cobertura.py::test_regla_14_ejemplo_1_a_20_l_10_t_mas_b_10_t_cubre` · Regla «Cobertura mínima» · más de un caso de uso posible (CMP-ENV-COT, CMP-GNR-ODC)
- `compras/tests/test_cobertura.py::test_regla_14_ejemplo_2_cubre_con_sobrante_de_5_lechugas` · Regla 14 · más de un caso de uso posible (CMP-ENV-COT, CMP-GNR-ODC)
- `compras/tests/test_cobertura.py::test_regla_14_ejemplo_2_cubre_con_sobrante_de_5_lechugas` · Regla «Cobertura mínima» · más de un caso de uso posible (CMP-ENV-COT, CMP-GNR-ODC)
- `compras/tests/test_cobertura.py::test_regla_14_ejemplo_3_19_lechugas_alcanzan_por_la_tolerancia` · Regla 14 · más de un caso de uso posible (CMP-ENV-COT, CMP-GNR-ODC)
- `compras/tests/test_cobertura.py::test_regla_14_ejemplo_3_19_lechugas_alcanzan_por_la_tolerancia` · Regla «Cobertura mínima» · más de un caso de uso posible (CMP-ENV-COT, CMP-GNR-ODC)
- `compras/tests/test_cobertura.py::test_regla_14_ejemplo_4_15_lechugas_no_alcanzan` · Regla 14 · más de un caso de uso posible (CMP-ENV-COT, CMP-GNR-ODC)
- `compras/tests/test_cobertura.py::test_regla_14_ejemplo_4_15_lechugas_no_alcanzan` · Regla «Cobertura mínima» · más de un caso de uso posible (CMP-ENV-COT, CMP-GNR-ODC)
- `compras/tests/test_cobertura.py::test_regla_la_tolerancia_se_lee_de_la_configuracion_en_cada_uso` · Regla 7 · no existe en CMP-ENV-COT
- `compras/tests/test_correcciones_vistas.py::test_el_gerente_corrige_cualquier_recepcion` · Extensión 1a · más de un caso de uso posible (CMP-CNS-ODC, CMP-COR-RCP)
- `compras/tests/test_correcciones_vistas.py::test_ext_2a_sin_recepciones_corregibles_se_avisa` · Extensión 2a · más de un caso de uso posible (CMP-CNS-ODC, CMP-COR-RCP)
- `compras/tests/test_correcciones_vistas.py::test_ext_5a_un_texto_que_no_es_numero_se_marca_en_su_linea` · Extensión 5a · más de un caso de uso posible (CMP-CNS-ODC, CMP-COR-RCP)
- `compras/tests/test_correcciones_vistas.py::test_ext_5a_una_cantidad_que_supera_lo_maximo_vuelve_al_formulario_con_lo_escrito` · Extensión 5a · más de un caso de uso posible (CMP-CNS-ODC, CMP-COR-RCP)
- `compras/tests/test_correcciones_vistas.py::test_ext_5b_sin_ninguna_cantidad_se_pide_al_menos_una_linea` · Extensión 5b · más de un caso de uso posible (CMP-CNS-ODC, CMP-COR-RCP)
- `compras/tests/test_correcciones_vistas.py::test_ext_9a_si_el_proveedor_se_pago_mientras_tanto_vuelve_a_la_ficha_con_el_aviso` · Extensión 9a · más de un caso de uso posible (CMP-CNS-ODC, CMP-COR-RCP)
- `compras/tests/test_correcciones_vistas.py::test_paso_5_una_linea_cerrada_con_faltante_dice_por_que_no_se_corrige` · Extensión 4b · más de un caso de uso posible (CMP-CNS-ODC, CMP-COR-RCP)
- `compras/tests/test_enlaces.py::test_d88_con_el_correo_sin_configurar_queda_pendiente_y_no_sale_nada` · Regla 5 · no existe en CMP-ENV-COT
- `compras/tests/test_modelos.py::test_d91_el_monto_pagado_es_mayor_que_cero` · Regla 13 · más de un caso de uso posible (CMP-ALT-PRV, CMP-CNS-PRV)
- `compras/tests/test_modelos.py::test_regla_10_de_8_20_el_reclamo_nace_abierto_y_sin_emitir` · Regla 10 · más de un caso de uso posible (CMP-ALT-PRV, CMP-CNS-PRV)
- `compras/tests/test_modelos.py::test_regla_10_de_8_20_emitido_si_y_solo_si_tiene_gerente_y_fecha` · Regla 10 · más de un caso de uso posible (CMP-ALT-PRV, CMP-CNS-PRV)
- `compras/tests/test_modelos.py::test_regla_10_de_8_20_solo_se_cierra_un_reclamo_emitido` · Regla 10 · más de un caso de uso posible (CMP-ALT-PRV, CMP-CNS-PRV)
- `compras/tests/test_modelos.py::test_regla_10_de_8_20_una_linea_tiene_a_lo_sumo_un_inconveniente_de_cada_tipo` · Regla 10 · más de un caso de uso posible (CMP-ALT-PRV, CMP-CNS-PRV)
- `compras/tests/test_modelos.py::test_regla_10_de_8_20_una_recepcion_tiene_a_lo_sumo_un_reclamo` · Regla 10 · más de un caso de uso posible (CMP-ALT-PRV, CMP-CNS-PRV)
- `compras/tests/test_modelos.py::test_regla_13_de_8_16_un_pedido_tiene_a_lo_sumo_una_orden` · Regla 13 · más de un caso de uso posible (CMP-ALT-PRV, CMP-CNS-PRV)
- `compras/tests/test_modelos.py::test_regla_15_de_8_13_el_medio_de_pago_es_uno_de_los_cuatro` · Regla 15 · más de un caso de uso posible (CMP-ALT-PRV, CMP-CNS-PRV)
- `compras/tests/test_modelos.py::test_regla_16_de_8_16_cada_linea_de_cotizacion_genera_un_solo_detalle_de_orden` · Regla 16 · más de un caso de uso posible (CMP-ALT-PRV, CMP-CNS-PRV)
- `compras/tests/test_modelos.py::test_regla_18_de_8_16_el_monto_es_la_suma_de_los_totales_de_sus_detalles` · Regla 18 · más de un caso de uso posible (CMP-ALT-PRV, CMP-CNS-PRV)
- `compras/tests/test_modelos.py::test_regla_1_el_tipo_y_el_estado_son_de_una_lista_cerrada` · Regla 1 · más de un caso de uso posible (CMP-ALT-PRV, CMP-CNS-PRV)
- `compras/tests/test_modelos.py::test_regla_24_de_8_16_el_estado_de_la_orden_es_de_lista_cerrada` · Regla 24 · más de un caso de uso posible (CMP-ALT-PRV, CMP-CNS-PRV)
- `compras/tests/test_modelos.py::test_regla_5_de_8_17_r026_y_el_proveedor_se_derivan_de_la_linea` · Regla 5 · más de un caso de uso posible (CMP-ALT-PRV, CMP-CNS-PRV)
- `compras/tests/test_modelos.py::test_regla_7_de_8_20_una_linea_de_la_orden_aparece_una_sola_vez_por_recepcion` · Regla 7 · más de un caso de uso posible (CMP-ALT-PRV, CMP-CNS-PRV)
- `compras/tests/test_modelos.py::test_regla_9_de_8_20_la_cantidad_recibida_no_es_negativa_y_puede_ser_cero` · Extensión 7c · más de un caso de uso posible (CMP-ALT-PRV, CMP-CNS-PRV)
- `compras/tests/test_modelos.py::test_regla_9_de_8_20_la_cantidad_recibida_no_es_negativa_y_puede_ser_cero` · Regla 9 · más de un caso de uso posible (CMP-ALT-PRV, CMP-CNS-PRV)
- `compras/tests/test_modelos.py::test_regla_cantidad_total_y_plazo_de_la_linea` · Regla 6 · no existe en CMP-ENV-COT
- `compras/tests/test_modelos.py::test_regla_extension_7e_el_tipo_otro_exige_descripcion` · Extensión 7e · más de un caso de uso posible (CMP-ALT-PRV, CMP-CNS-PRV)
- `compras/tests/test_modelos.py::test_regla_extension_7e_la_cantidad_afectada_es_mayor_que_cero` · Extensión 7e · más de un caso de uso posible (CMP-ALT-PRV, CMP-CNS-PRV)
- `compras/tests/test_ordenes_concurrencia.py::test_h22_generar_contra_la_baja_del_proveedor_gana_la_baja` · Extensión 11b · más de un caso de uso posible (CMP-APR-ODC, CMP-CNL-PED, CMP-GNR-ODC)
- `compras/tests/test_ordenes_concurrencia.py::test_h22_generar_contra_la_baja_del_proveedor_gana_la_generacion` · Regla «Proveedor inactivo» · más de un caso de uso posible (CMP-APR-ODC, CMP-CNL-PED, CMP-GNR-ODC)
- `compras/tests/test_ordenes_vistas.py::test_ext_4c_nuevo_pedido_advierte_que_el_insumo_tiene_una_orden_pendiente_de_aprobacion` · Extensión 4c · más de un caso de uso posible (CMP-APR-ODC, CMP-CNS-ODC, CMP-GNR-ODC)
- `compras/tests/test_ordenes_vistas.py::test_ext_6b_lo_que_supera_lo_pedido_se_informa_como_sobra` · Extensión 6b · más de un caso de uso posible (CMP-APR-ODC, CMP-CNS-ODC, CMP-GNR-ODC)
- `compras/tests/test_pagos_vistas.py::test_el_gerente_sin_contador_registra_y_queda_en_la_auditoria` · Extensión 1a · más de un caso de uso posible (CMP-CNS-ODC, CMP-CNS-PRV)
- `compras/tests/test_pagos_vistas.py::test_ext_1a_el_gerente_con_contador_activo_no_abre_el_formulario` · Extensión 1a · más de un caso de uso posible (CMP-CNS-ODC, CMP-CNS-PRV)
- `compras/tests/test_pagos_vistas.py::test_ext_1a_el_gerente_con_contador_activo_no_abre_el_formulario` · Extensión 1a.3 · más de un caso de uso posible (CMP-CNS-ODC, CMP-CNS-PRV)
- `compras/tests/test_pagos_vistas.py::test_ext_1a_el_gerente_con_contador_activo_ve_la_bandeja_sin_botones` · Extensión 1a · más de un caso de uso posible (CMP-CNS-ODC, CMP-CNS-PRV)
- `compras/tests/test_pagos_vistas.py::test_ext_1a_el_gerente_sin_contador_activo_ve_el_boton` · Extensión 1a · más de un caso de uso posible (CMP-CNS-ODC, CMP-CNS-PRV)
- `compras/tests/test_pagos_vistas.py::test_ext_2a_sin_pagos_pendientes_la_bandeja_lo_informa` · Extensión 2a · más de un caso de uso posible (CMP-CNS-ODC, CMP-CNS-PRV)
- `compras/tests/test_pagos_vistas.py::test_ext_5a_sin_elegir_el_medio_se_pide_y_no_se_registra_nada` · Extensión 5a · más de un caso de uso posible (CMP-CNS-ODC, CMP-CNS-PRV)
- `compras/tests/test_pagos_vistas.py::test_ext_5b_una_fecha_futura_vuelve_al_formulario_con_el_motivo` · Extensión 5b · más de un caso de uso posible (CMP-CNS-ODC, CMP-CNS-PRV)
- `compras/tests/test_pagos_vistas.py::test_ext_5b_una_fecha_mal_escrita_se_rechaza` · Extensión 5b · más de un caso de uso posible (CMP-CNS-ODC, CMP-CNS-PRV)
- `compras/tests/test_pagos_vistas.py::test_ext_8a_un_par_ya_pagado_lleva_a_la_ficha_de_la_orden_con_el_aviso` · Extensión 8a · más de un caso de uso posible (CMP-CNS-ODC, CMP-CNS-PRV)
- `compras/tests/test_pagos_vistas.py::test_paso_4_el_formulario_muestra_el_detalle_el_medio_sin_preseleccion_y_la_fecha_de_hoy` · Extensión 5a · más de un caso de uso posible (CMP-CNS-ODC, CMP-CNS-PRV)
- `compras/tests/test_pagos_vistas.py::test_regla_3_la_lista_marca_las_ordenes_con_pago_pendiente_y_ofrece_el_atajo` · Regla 3 · más de un caso de uso posible (CMP-CNS-ODC, CMP-CNS-PRV)
- `compras/tests/test_pagos_vistas.py::test_regla_4_de_cmp_cns_prv_la_ficha_del_proveedor_muestra_el_pago_de_cada_orden` · Regla 4 · más de un caso de uso posible (CMP-CNS-ODC, CMP-CNS-PRV)
- `compras/tests/test_pagos_vistas.py::test_regla_7_de_cmp_cns_odc_la_ficha_muestra_el_pago_pendiente_el_pagado_y_el_que_no_esta_listo` · Regla 7 · más de un caso de uso posible (CMP-CNS-ODC, CMP-CNS-PRV)
- `compras/tests/test_pagos_vistas.py::test_regla_8_de_cmp_cns_odc_el_boton_registrar_pago_solo_lo_ve_quien_puede_registrar` · Regla 8 · más de un caso de uso posible (CMP-CNS-ODC, CMP-CNS-PRV)
- `compras/tests/test_pasos_diarios_compras.py::test_regla_aviso_de_vencimiento_indica_por_detalle_cuantas_lineas_llegaron_y_si_alcanzan` · Regla «Aviso de vencimiento» · más de un caso de uso posible (CMP-CNL-PED, CMP-GNR-ODC)
- `compras/tests/test_pasos_diarios_compras.py::test_regla_aviso_de_vencimiento_si_un_detalle_no_puede_cubrirse_anticipa_la_cancelacion` · Regla «Aviso de vencimiento» · más de un caso de uso posible (CMP-CNL-PED, CMP-GNR-ODC)
- `compras/tests/test_pedidos_automaticos_concurrencia.py::test_ext_5b_si_el_manual_toma_solo_uno_el_paso_pide_el_otro` · Extensión 1b · más de un caso de uso posible (CMP-AUT-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_automaticos_concurrencia.py::test_ext_5b_si_el_manual_toma_solo_uno_el_paso_pide_el_otro` · Extensión 5b · más de un caso de uso posible (CMP-AUT-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_automaticos_concurrencia.py::test_ext_5b_un_pedido_manual_que_toma_los_mismos_insumos_no_genera_uno_repetido` · Extensión 5b · más de un caso de uso posible (CMP-AUT-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_automaticos_concurrencia.py::test_regla_dos_corridas_a_la_vez_crean_un_solo_pedido` · Extensión 1a · más de un caso de uso posible (CMP-AUT-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_vistas.py::test_el_agronomo_no_ve_los_pedidos_de_otro` · Regla 1 · más de un caso de uso posible (CMP-CNS-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_vistas.py::test_el_gerente_ve_la_ficha_en_modo_consulta` · Regla 1 · más de un caso de uso posible (CMP-CNS-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_vistas.py::test_el_inicio_del_agronomo_ofrece_pedir_los_insumos_bajo_el_minimo` · Extensión 1a · más de un caso de uso posible (CMP-CNS-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_vistas.py::test_el_pedido_de_otro_agronomo_es_403_y_uno_inexistente_404` · Regla 1 · más de un caso de uso posible (CMP-CNS-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_vistas.py::test_ext_3a_1a_habilitar_un_insumo_que_no_esta_habilitado_lo_agrega_al_pedido` · Extensión 3a · no existe en CMP-HAB-IIN
- `compras/tests/test_pedidos_vistas.py::test_ext_3a_1a_habilitar_un_insumo_que_no_esta_habilitado_lo_agrega_al_pedido` · Extensión 3a.1a · no existe en CMP-HAB-IIN
- `compras/tests/test_pedidos_vistas.py::test_ext_3a_sin_motivo_el_error_sale_junto_al_campo_y_no_se_cancela` · Extensión 3a · más de un caso de uso posible (CMP-CNS-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_vistas.py::test_ext_6a_un_pedido_que_ya_no_esta_en_cotizacion_vuelve_a_la_ficha_con_el_motivo` · Extensión 6a · más de un caso de uso posible (CMP-CNS-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_vistas.py::test_ext_a_volver_a_corregir_conserva_el_motivo_y_no_cancela` · Extensión *a · más de un caso de uso posible (CMP-CNS-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_vistas.py::test_flujo_principal_reenviar_deja_un_enlace_nuevo_reemplaza_al_viejo_y_envia_el_correo` · Regla 7 · más de un caso de uso posible (CMP-CNS-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_vistas.py::test_la_ficha_muestra_los_detalles_con_precio_de_referencia_los_invitados_y_las_cotizaciones` · Regla 4 · más de un caso de uso posible (CMP-CNS-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_vistas.py::test_la_ficha_muestra_los_detalles_con_precio_de_referencia_los_invitados_y_las_cotizaciones` · Regla 5 · más de un caso de uso posible (CMP-CNS-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_vistas.py::test_la_ficha_muestra_los_detalles_con_precio_de_referencia_los_invitados_y_las_cotizaciones` · Regla 6 · más de un caso de uso posible (CMP-CNS-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_vistas.py::test_los_filtros_de_la_lista` · Regla 2 · más de un caso de uso posible (CMP-CNS-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_vistas.py::test_reenviar_a_quien_ya_cotizo_vuelve_a_la_ficha_con_el_motivo` · Regla 7 · más de un caso de uso posible (CMP-CNS-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_vistas.py::test_reenviar_la_ventana_pide_confirmar_y_no_cambia_nada` · Regla 7 · más de un caso de uso posible (CMP-CNS-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_vistas.py::test_reenviar_solo_la_agronoma_del_pedido` · Regla 7 · más de un caso de uso posible (CMP-CNS-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_vistas.py::test_regla_3_se_marca_el_pedido_con_la_fecha_limite_vencida` · Regla 3 · más de un caso de uso posible (CMP-CNS-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_vistas.py::test_un_filtro_mal_formado_no_rompe_la_pantalla` · Regla 2 · más de un caso de uso posible (CMP-CNS-PED, CMP-RLZ-PED)
- `compras/tests/test_pedidos_vistas.py::test_un_pedido_cancelado_muestra_el_motivo` · Regla 4 · más de un caso de uso posible (CMP-CNS-PED, CMP-RLZ-PED)
- `compras/tests/test_proveedores_vistas.py::test_regla_4_la_ficha_muestra_los_datos_y_solo_las_categorias_activas` · Regla 4 · más de un caso de uso posible (CMP-CNS-PRV, CMP-MOD-PRV)
- `compras/tests/test_recepciones_vistas.py::test_ext_11a_si_quedaron_lineas_pendientes_se_ofrece_cerrarlas_con_faltante` · Extensión 11a · no existe en CMP-CRR-FLT
- `compras/tests/test_recepciones_vistas.py::test_ext_1a_el_gerente_ve_todo_y_un_agronomo_sin_destinos_el_estado_vacio` · Extensión 1a · no existe en CMP-CNS-ODC
- `compras/tests/test_recepciones_vistas.py::test_ext_2a_desde_una_recepcion_solo_se_ofrecen_sus_lineas_pendientes` · Extensión 2a · no existe en CMP-CNS-ODC
- `compras/tests/test_recepciones_vistas.py::test_ext_4a1_una_entrega_con_todo_el_destino_inactivo_no_ofrece_el_boton` · Extensión 4a1 · no existe en CMP-CNS-ODC
- `compras/tests/test_recepciones_vistas.py::test_ext_4a_sin_motivo_o_sin_lineas_vuelve_a_la_lista_con_el_error` · Extensión 4a · no existe en CMP-CNS-ODC
- `compras/tests/test_recepciones_vistas.py::test_ext_7a_un_error_de_negocio_vuelve_al_formulario_con_lo_escrito` · Extensión 7a · no existe en CMP-CNS-ODC
- `compras/tests/test_recepciones_vistas.py::test_ext_7a_un_error_de_negocio_vuelve_al_formulario_con_lo_escrito` · Extensión 7b · no existe en CMP-CNS-ODC
- `compras/tests/test_recepciones_vistas.py::test_ext_7b_un_numero_o_una_fecha_ilegibles_se_senalan_sin_llamar_al_servicio` · Extensión 7b · no existe en CMP-CNS-ODC
- `compras/tests/test_recepciones_vistas.py::test_ext_7d_una_recepcion_sin_ninguna_linea_se_rechaza` · Extensión 7d · no existe en CMP-CNS-ODC
- `compras/tests/test_recepciones_vistas.py::test_ext_9b_si_el_destino_se_vuelve_inactivo_al_registrar_se_vuelve_a_la_ficha` · Extensión 9b · no existe en CMP-CNS-ODC
- `compras/tests/test_recepciones_vistas.py::test_post_k_un_inconveniente_genera_el_reclamo_sin_emitir_y_aparece_en_la_ficha_y_en_el_atajo` · Postcondición i · no existe en CMP-CNS-ODC
- `compras/tests/test_recepciones_vistas.py::test_post_k_un_inconveniente_genera_el_reclamo_sin_emitir_y_aparece_en_la_ficha_y_en_el_atajo` · Postcondición j · no existe en CMP-CNS-ODC
- `compras/tests/test_recepciones_vistas.py::test_post_k_un_inconveniente_genera_el_reclamo_sin_emitir_y_aparece_en_la_ficha_y_en_el_atajo` · Postcondición k · no existe en CMP-CNS-ODC
- `compras/tests/test_recepciones_vistas.py::test_regla_el_correo_al_proveedor_sale_al_registrar` · Postcondición h · no existe en CMP-CNS-ODC
- `compras/tests/test_reclamos_vistas.py::test_la_ficha_muestra_los_datos_y_cada_inconveniente` · Regla 2 · más de un caso de uso posible (CMP-CNS-PRV, CMP-CRR-RCL, CMP-EMT-RCL)
- `contabilidad/tests/test_asientos_vistas.py::test_ext_3a_quitada_el_atajo_de_apertura_ya_no_precarga_nada` · Extensión 3a · más de un caso de uso posible (CON-INI-EJE, CON-REG-ASI)
- `contabilidad/tests/test_con_abr_eje.py::test_regla_11_contabilidad_iniciada_es_falso_sin_ejercicios` · Regla 11 · no existe en CON-ABR-EJE
- `contabilidad/tests/test_con_abr_eje.py::test_regla_11_contabilidad_iniciada_es_verdadero_con_un_ejercicio_en_cualquier_estado` · Regla 11 · no existe en CON-ABR-EJE
- `contabilidad/tests/test_con_abr_eje.py::test_regla_11_crear_primer_ejercicio_ya_no_existe` · Regla 11 · no existe en CON-ABR-EJE
- `contabilidad/tests/test_con_abr_eje.py::test_regla_11_la_apertura_ya_no_crea_el_primero_aunque_se_repita` · Regla 11 · no existe en CON-ABR-EJE
- `contabilidad/tests/test_contabilidad_no_iniciada.py::test_regla_9_el_asiento_manual_sin_ejercicio_lanza_contabilidad_no_iniciada` · Regla 9 · no existe en CON-REG-ASI
- `contabilidad/tests/test_contabilidad_no_iniciada.py::test_regla_9_el_asiento_manual_sin_ejercicio_muestra_la_ventana_y_no_el_formulario_con_error` · Regla 9 · no existe en CON-REG-ASI
- `contabilidad/tests/test_contabilidad_no_iniciada.py::test_regla_9_el_asiento_manual_sin_fecha_valida_tambien_muestra_la_ventana` · Regla 9 · no existe en CON-REG-ASI
- `contabilidad/tests/test_contabilidad_no_iniciada.py::test_regla_9_el_pago_a_proveedor_sin_ejercicio_muestra_la_ventana` · Regla 9 · no existe en CMP-REG-PAG
- `contabilidad/tests/test_contabilidad_no_iniciada.py::test_regla_9_el_resumen_del_asiento_manual_sin_ejercicio_lanza_lo_mismo` · Regla 9 · no existe en CON-REG-ASI
- `contabilidad/tests/test_contabilidad_no_iniciada.py::test_regla_9_el_resumen_del_pago_sin_ejercicio_muestra_la_ventana` · Regla 9 · no existe en CMP-REG-PAG
- `contabilidad/tests/test_libro_vistas.py::test_regla_1_el_contador_y_el_gerente_entran_a_todas_las_pantallas_de_consulta` · Regla 1 · más de un caso de uso posible (CON-CNS-LGS, CON-CNS-PCT, CON-CRR-EJE)
- `contabilidad/tests/test_libro_vistas.py::test_regla_1_el_vendedor_y_los_demas_roles_reciben_403_en_todas_las_pantallas` · Regla 1 · más de un caso de uso posible (CON-CNS-LGS, CON-CNS-PCT, CON-CRR-EJE)
- `contabilidad/tests/test_libro_vistas.py::test_regla_8_desde_cada_cuenta_se_va_a_su_ficha_en_el_plan` · Regla 8 · no existe en CON-CNS-PCT
- `contabilidad/tests/test_qa_bordes_contabilidad.py::test_regla_2_de_con_abr_eje_el_dia_exacto_de_cierre_el_ejercicio_sigue_abierto_en_el_resumen` · Regla 2 · más de un caso de uso posible (CON-ABR-EJE, CON-REG-ASI)
- `contabilidad/tests/test_qa_bordes_contabilidad.py::test_regla_2_de_con_abr_eje_el_dia_exacto_de_cierre_el_resumen_del_contraasiento_va_al_ejercicio_abierto` · Regla 2 · no existe en CON-CTR-ASI
- `contabilidad/tests/test_qa_bordes_contabilidad.py::test_regla_2_de_con_abr_eje_un_dia_antes_del_cierre_el_ejercicio_sigue_abierto_en_el_resumen` · Regla 2 · más de un caso de uso posible (CON-CTR-ASI, CON-REG-ASI)
- `contabilidad/tests/test_qa_bordes_contabilidad.py::test_regla_2_de_con_abr_eje_un_dia_despues_del_cierre_el_resumen_muestra_el_ejercicio_por_abrir` · Regla 2 · más de un caso de uso posible (CON-CTR-ASI, CON-REG-ASI)
- `core/tests/test_rol_contador_vistas.py::test_regla_1_el_alta_y_el_filtro_ofrecen_el_contador` · Regla 1 · más de un caso de uso posible (USR-ALT-USR, USR-CNS-USR)
- `core/tests/test_usr_alt_usr.py::test_flujo_principal_alta_con_invitacion_muestra_el_resultado_y_envia_el_correo` · Postcondición y · no existe en USR-ALT-USR
- `core/tests/test_usr_alt_usr.py::test_regla_1_administrador_da_de_alta_un_gerente` · Postcondición y · no existe en USR-ALT-USR
- `core/tests/test_usr_baj_usr.py::test_regla_1_administrador_se_da_de_baja_si_no_es_el_ultimo` · Postcondición y · no existe en USR-BAJ-USR
- `core/tests/test_usr_mod_usr.py::test_flujo_principal_administrador_modifica_sus_propios_datos` · Postcondición y · no existe en USR-MOD-USR
- `core/tests/test_usr_mod_usr.py::test_regla_1_administrador_modifica_gerente_y_administradores_incluida_la_suya` · Postcondición y · no existe en USR-MOD-USR
- `core/tests/test_usr_vnc_cta.py::test_d32_reactivar_cuyo_grupo_cambia_mientras_espera_da_cambio_simultaneo` · Regla 8 · no existe en USR-BAJ-USR
- `estadisticas/tests/test_est_cns_cns.py::test_regla_7_no_escribe_ni_audita` · Postcondición a · no existe en COM-CNS-EST
- `inventario/tests/test_ajuste_vistas.py::test_regla_5_el_faltante_sin_lote_queda_en_cero_y_se_muestra_en_el_resumen` · Regla 5 · no existe en CMP-AJT-STK
- `inventario/tests/test_baja_de_invernadero_con_insumos.py::test_regla_6_reactivar_el_invernadero_no_reactiva_los_insumos` · Regla 6 · no existe en PROD-BAJ-INV
- `inventario/tests/test_cmp_ajt_stk_concurrencia.py::test_extension_14a_trae_lo_vigente_para_volver_al_paso_con_los_valores_de_ahora` · Extensión 14a.2 · no existe en CMP-AJT-STK
- `inventario/tests/test_cmp_ajt_stk_motivos.py::test_extension_7c_se_pueden_dar_de_baja_solo_algunos` · Extensión 7c.2 · no existe en CMP-AJT-STK
- `inventario/tests/test_cmp_ajt_stk_motivos.py::test_extension_7d_el_resumen_dice_que_no_tiene_valor_y_que_el_total_no_cambia` · Extensión 7d.4 · no existe en CMP-AJT-STK
- `inventario/tests/test_cmp_ajt_stk_recuento.py::test_regla_9_sin_ejercicio_el_ajuste_no_se_registra_y_el_resumen_sigue_mostrando_el_valor` · Regla 9 · no existe en CMP-AJT-STK
- `inventario/tests/test_cmp_ajt_stk_semilla_inactiva.py::test_regla_3_de_baj_var_el_stock_que_queda_se_descarta_con_un_ajuste` · Regla 3 · no existe en CMP-AJT-STK
- `inventario/tests/test_cmp_ajt_stk_semilla_inactiva.py::test_regla_3_de_baj_var_se_dan_de_baja_los_lotes_vencidos_de_una_semilla_inactiva` · Regla 3 · no existe en CMP-AJT-STK
- `inventario/tests/test_cmp_ajt_stk_semilla_inactiva.py::test_regla_3_de_baj_var_se_descartan_tambien_con_un_recuento_a_cero` · Regla 3 · no existe en CMP-AJT-STK
- `inventario/tests/test_cmp_ajt_stk_validaciones.py::test_extension_10b_2_el_lote_nuevo_se_verifica_como_en_7a` · Extensión 10b.2 · no existe en CMP-AJT-STK
- `inventario/tests/test_cmp_ajt_stk_validaciones.py::test_extension_7b_1_el_lote_es_obligatorio` · Extensión 7b.2 · no existe en CMP-AJT-STK
- `inventario/tests/test_cmp_ajt_stk_validaciones.py::test_extension_7b_1_solo_se_ofrecen_lotes_con_cantidad_disponible_mayor_que_cero` · Extensión 7b.1 · no existe en CMP-AJT-STK
- `inventario/tests/test_cmp_ajt_stk_validaciones.py::test_extension_7d_1_el_destino_puede_ser_cualquier_lote_incluso_uno_agotado` · Extensión 7d.1 · no existe en CMP-AJT-STK
- `inventario/tests/test_cmp_ajt_stk_validaciones.py::test_extension_7d_1_el_origen_tiene_que_tener_cantidad_disponible_y_no_ser_el_faltante` · Extensión 7d.1 · no existe en CMP-AJT-STK
- `inventario/tests/test_cmp_ajt_stk_validaciones.py::test_extension_7d_el_origen_y_el_destino_son_obligatorios` · Extensión 7d.2 · no existe en CMP-AJT-STK
- `inventario/tests/test_cmp_ajt_stk_validaciones.py::test_extension_7e_que_resta_aplica_las_validaciones_de_la_rotura` · Extensión 7e.2 · no existe en CMP-AJT-STK
- `inventario/tests/test_cmp_ajt_stk_validaciones.py::test_extension_7e_que_suma_aplica_las_validaciones_de_la_carga` · Extensión 7e.2 · no existe en CMP-AJT-STK
- `inventario/tests/test_existencias_vistas.py::test_regla_1_los_errores_van_por_campo_y_no_se_guarda` · Regla 1 · más de un caso de uso posible (CMP-HAB-IIN, CMP-MOD-IIN)
- `inventario/tests/test_ingreso_por_recepcion.py::test_regla_12_de_8_15_recibir_resuelve_la_alerta_de_bajo_el_minimo_si_deja_de_estarlo` · Regla 12 · no existe en CMP-REG-RCP
- `inventario/tests/test_ingreso_por_recepcion.py::test_regla_12_de_8_15_si_sigue_bajo_el_minimo_la_alerta_sigue_activa` · Regla 12 · no existe en CMP-REG-RCP
- `inventario/tests/test_ingreso_por_recepcion.py::test_regla_22_de_8_16_el_stock_sube_y_el_transito_baja_en_lo_recibido` · Regla 22 · no existe en CMP-REG-RCP
- `inventario/tests/test_ingreso_por_recepcion.py::test_regla_22_de_8_16_no_se_ingresa_mas_de_lo_que_hay_en_transito` · Regla 22 · no existe en CMP-REG-RCP
- `inventario/tests/test_ingreso_por_recepcion.py::test_regla_2_de_8_23_las_cantidades_respetan_los_decimales_de_la_unidad` · Regla 2 · no existe en CMP-REG-RCP
- `inventario/tests/test_ingreso_por_recepcion.py::test_regla_4_de_8_23_cubre_primero_el_faltante_sin_lote_y_el_resto_forma_un_lote` · Regla 4 · no existe en CMP-REG-RCP
- `inventario/tests/test_ingreso_por_recepcion.py::test_regla_4_de_8_23_el_faltante_se_cubre_con_las_primeras_partes_y_el_resto_forma_lotes` · Regla 4 · no existe en CMP-REG-RCP
- `inventario/tests/test_ingreso_por_recepcion.py::test_regla_4_de_8_23_si_lo_recibido_no_alcanza_para_el_faltante_no_se_crea_lote` · Regla 4 · no existe en CMP-REG-RCP
- `inventario/tests/test_ingreso_por_recepcion.py::test_regla_4_de_8_23_varias_partes_forman_un_lote_cada_una_con_su_vencimiento` · Regla 4 · no existe en CMP-REG-RCP
- `inventario/tests/test_ingreso_por_recepcion.py::test_regla_6_de_8_18_no_cambia_el_precio_de_referencia_ni_audita` · Regla 6 · no existe en CMP-REG-RCP
- `inventario/tests/test_inventario_catalogo_vistas.py::test_regla_1_abrir_la_baja_con_get_no_cambia_nada` · Regla 1 · más de un caso de uso posible (CMP-ALT-TIN, CMP-BAJ-TIN, CMP-CNS-TIN, CMP-MOD-TIN)
- `inventario/tests/test_inventario_catalogo_vistas.py::test_regla_1_categoria_inexistente_da_404` · Regla 1 · más de un caso de uso posible (CMP-ALT-TIN, CMP-BAJ-TIN, CMP-CNS-TIN, CMP-MOD-TIN)
- `inventario/tests/test_inventario_catalogo_vistas.py::test_regla_1_mod_ins_quien_no_lo_usa_ve_las_acciones_deshabilitadas_con_el_nombre_de_quien_si` · Regla 1 · más de un caso de uso posible (CMP-CNS-INS, CMP-MOD-INS)
- `inventario/tests/test_inventario_catalogo_vistas.py::test_regla_1_mod_tin_una_del_sistema_no_se_modifica_ni_se_da_de_baja` · Regla 1 · más de un caso de uso posible (CMP-BAJ-TIN, CMP-MOD-TIN)
- `inventario/tests/test_inventario_catalogo_vistas.py::test_regla_1_reactivar_solo_acepta_post` · Regla 1 · más de un caso de uso posible (CMP-ALT-TIN, CMP-BAJ-TIN, CMP-CNS-TIN, CMP-MOD-TIN)
- `inventario/tests/test_inventario_catalogo_vistas.py::test_regla_2_baja_ins_muestra_el_enlace_de_un_impedimento_con_url` · Regla 2 · más de un caso de uso posible (CMP-ALT-INS, CMP-BAJ-INS, CMP-CNS-INS, CMP-MOD-INS)
- `inventario/tests/test_inventario_catalogo_vistas.py::test_regla_4_una_semilla_indica_que_viene_de_su_variedad_y_no_tiene_botones` · Regla 4 · más de un caso de uso posible (CMP-CNS-INS, CMP-MOD-INS)
- `inventario/tests/test_qa_bordes_inventario.py::test_regla_2_de_8_23_la_cantidad_cero_con_tres_decimales_se_rechaza_y_el_menor_paso_positivo_se_admite` · Regla 2 · no existe en CMP-COR-RCP
- `inventario/tests/test_salida_por_correccion.py::test_regla_11_de_8_15_si_el_stock_baja_de_lo_reservado_se_crea_la_alerta_de_stock_inconsistente` · Regla 11 · no existe en CMP-COR-RCP
- `inventario/tests/test_salida_por_correccion.py::test_regla_12_de_8_15_sin_reservas_que_se_rompan_no_se_crea_la_alerta` · Regla 12 · no existe en CMP-COR-RCP
- `inventario/tests/test_salida_por_correccion.py::test_regla_22_de_8_16_el_transito_sube_en_lo_corregido` · Regla 22 · no existe en CMP-COR-RCP
- `inventario/tests/test_salida_por_correccion.py::test_regla_2_de_8_23_las_cantidades_respetan_los_decimales_de_la_unidad` · Regla 2 · no existe en CMP-COR-RCP
- `inventario/tests/test_salida_por_correccion.py::test_regla_3_de_8_19_un_movimiento_del_tipo_nuevo_sin_origen_se_rechaza` · Regla 3 · no existe en CMP-COR-RCP
- `inventario/tests/test_salida_por_correccion.py::test_regla_6_de_8_18_no_cambia_el_precio_de_referencia_ni_audita` · Regla 6 · no existe en CMP-COR-RCP
- `inventario/tests/test_transito.py::test_regla_22_de_8_16_sumar_aumenta_el_transito_y_devuelve_la_existencia` · Regla 22 · no existe en CMP-APR-ODC
- `inventario/tests/test_variedades_concurrencia.py::test_post_a_un_alta_que_espera_al_renombre_del_cultivo_crea_su_semilla_con_el_nombre_nuevo` · Postcondición a · más de un caso de uso posible (PROD-ALT-VAR, PROD-MOD-CLT)
- `inventario/tests/test_variedades_concurrencia.py::test_post_b_el_renombre_del_cultivo_contra_el_de_la_variedad_deja_la_semilla_coherente` · Postcondición b · más de un caso de uso posible (PROD-MOD-CLT, PROD-MOD-VAR)
- `inventario/tests/test_variedades_concurrencia.py::test_regla_9_una_modificacion_contra_una_baja_ve_la_variedad_inactiva` · Regla 9 · más de un caso de uso posible (PROD-BAJ-VAR, PROD-MOD-VAR)
- `iot/tests/test_comandos_concurrencia.py::test_ext_4d_un_resultado_y_una_cancelacion_a_la_vez_una_sola_resuelve_el_comando` · Extensión 4d · no existe en IOT-CNL-CMD
- `iot/tests/test_comandos_concurrencia.py::test_ext_8a_dos_emisiones_sobre_actuadores_distintos_se_crean_las_dos` · Extensión 8a · no existe en IOT-MOD-TAC
- `iot/tests/test_comandos_concurrencia.py::test_ext_8a_el_orden_inverso_tambien_deja_un_solo_pendiente` · Extensión 8a · no existe en IOT-MOD-TAC
- `iot/tests/test_comandos_concurrencia.py::test_regla_5_si_la_cancelacion_va_primero_el_retiro_ya_no_lo_entrega` · Regla 5 · más de un caso de uso posible (IOT-CNL-CMD, IOT-RSV-CMD)
- `iot/tests/test_compatibilidad.py::test_regla_14_con_comandos_que_faltan_queda_incompatible_con_sus_acciones_y_su_alerta` · Regla 14 · más de un caso de uso posible (IOT-ALT-HDW, IOT-MOD-HDW)
- `iot/tests/test_compatibilidad.py::test_regla_14_la_alerta_se_resuelve_cuando_vuelve_a_ser_compatible` · Regla 14 · no existe en IOT-MOD-HDW
- `iot/tests/test_compatibilidad.py::test_regla_14_la_alerta_se_vincula_con_su_sistema_y_su_equipo` · Regla 14 · más de un caso de uso posible (IOT-ALT-HDW, IOT-MOD-HDW, IOT-MOD-TAC)
- `iot/tests/test_compatibilidad.py::test_regla_14_recalcular_dos_veces_no_duplica_la_alerta_ni_su_vinculo` · Regla 14 · más de un caso de uso posible (IOT-ALT-HDW, IOT-MOD-HDW, IOT-MOD-TAC)
- `iot/tests/test_compatibilidad.py::test_regla_14_recalcular_varios_actuadores_de_varios_invernaderos` · Regla 14 · no existe en IOT-MOD-TAC
- `iot/tests/test_compatibilidad.py::test_regla_14_solo_cuentan_las_acciones_activas_del_tipo` · Regla 14 · más de un caso de uso posible (IOT-ALT-HDW, IOT-MOD-HDW, IOT-MOD-TAC)
- `iot/tests/test_compatibilidad.py::test_regla_14_un_actuador_dado_de_baja_no_tiene_compatibilidad_ni_alerta` · Regla 14 · más de un caso de uso posible (IOT-ALT-HDW, IOT-MOD-HDW, IOT-MOD-TAC)
- `iot/tests/test_compatibilidad.py::test_regla_14_una_incompatibilidad_nueva_despues_de_resuelta_crea_otra_alerta` · Regla 14 · más de un caso de uso posible (IOT-ALT-HDW, IOT-MOD-HDW, IOT-MOD-TAC)
- `iot/tests/test_iot_cns_mnt.py::test_ext_2a_sin_tecnico_asignado_no_hay_tecnico` · Extensión 2a · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_ext_2b_con_la_cuenta_activa_no_hay_aviso` · Extensión 2b · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_ext_2b_con_la_cuenta_del_tecnico_inactiva_se_avisa` · Extensión 2b · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_ext_2c_si_todos_estan_en_otra_orden_no_queda_ninguno_que_incluir` · Extensión 2c · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_ext_6a_un_motivo_vacio_o_largo_vuelve_a_la_ventana_con_el_error_y_lo_escrito` · Extensión 6a · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_ext_8a_una_orden_que_ya_no_esta_a_realizar_vuelve_a_la_ficha_con_el_aviso` · Extensión 8a · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_regla_6_dos_equipos_de_insumos_distintos_dan_una_unidad_de_cada_uno` · Regla 6 · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_regla_6_dos_equipos_del_mismo_insumo_suman_dos_unidades` · Regla 6 · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_regla_6_el_libre_descuenta_las_reservas_activas` · Regla 6 · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_regla_6_ignora_equipos_de_otro_invernadero_o_que_no_existen` · Regla 6 · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_regla_6_las_consultas_no_crecen_con_la_cantidad_de_equipos` · Regla 6 · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_regla_6_las_consultas_no_crecen_con_la_cantidad_de_repuestos` · Regla 6 · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_regla_6_los_repuestos_salen_por_nombre` · Regla 6 · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_regla_6_no_ofrece_insumos_de_otra_categoria` · Regla 6 · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_regla_6_no_ofrece_repuestos_de_otro_invernadero` · Regla 6 · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_regla_6_no_ofrece_un_insumo_que_no_esta_habilitado_en_el_invernadero` · Regla 6 · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_regla_6_no_ofrece_una_existencia_inactiva_ni_un_insumo_inactivo` · Regla 6 · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_regla_6_ofrece_un_repuesto_habilitado_con_su_libre` · Regla 6 · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_regla_6_sin_equipos_la_propuesta_es_vacia` · Regla 6 · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_regla_6_un_equipo_cuyo_insumo_no_esta_habilitado_va_a_sin_repuesto` · Regla 6 · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_regla_6_un_insumo_con_la_existencia_inactiva_va_a_sin_repuesto` · Regla 6 · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_mnt.py::test_regla_6_un_repuesto_sin_stock_se_ofrece_con_libre_cero` · Regla 6 · no existe en IOT-CNS-MNT
- `iot/tests/test_iot_cns_rgl.py::test_regla_2_motivo_sensor_en_un_sector_fuera_de_servicio` · Extensión 5d · no existe en IOT-CNS-RGL
- `iot/tests/test_iot_cns_rgl.py::test_regla_2_motivos_sensor_fuera_de_servicio_y_sistema_desconectado` · Extensión *a · no existe en IOT-CNS-RGL
- `iot/tests/test_iot_cns_rgl.py::test_regla_2_motivos_sensor_fuera_de_servicio_y_sistema_desconectado` · Extensión 3c · no existe en IOT-CNS-RGL
- `iot/tests/test_iot_cns_tac.py::test_regla_7_de_iot_alt_tac_el_catalogo_se_muestra_con_comandos_y_unidades` · Regla 7 · no existe en IOT-CNS-TAC
- `iot/tests/test_iot_emt_cmd.py::test_regla_4_de_mod_tac_acciones_con_historial_son_las_que_tuvieron_algun_comando` · Regla 4 · no existe en IOT-EMT-CMD
- `iot/tests/test_iot_emt_cmd.py::test_regla_4_de_mod_tac_los_comandos_resueltos_no_ponen_la_accion_en_uso` · Regla 4 · no existe en IOT-EMT-CMD
- `iot/tests/test_iot_emt_cmd.py::test_regla_4_de_mod_tac_no_mezcla_los_usos_de_otro_tipo` · Regla 4 · no existe en IOT-EMT-CMD
- `iot/tests/test_iot_emt_cmd.py::test_regla_4_de_mod_tac_no_se_quita_una_accion_con_un_comando_pendiente` · Regla 4 · no existe en IOT-EMT-CMD
- `iot/tests/test_iot_emt_cmd.py::test_regla_4_de_mod_tac_un_comando_pendiente_pone_su_accion_en_uso_con_su_codigo_y_valor` · Regla 4 · no existe en IOT-EMT-CMD
- `iot/tests/test_iot_emt_cmd.py::test_regla_4_de_mod_tac_una_accion_con_historial_pero_sin_pendientes_queda_inactiva_al_quitarla` · Regla 4 · no existe en IOT-EMT-CMD
- `iot/tests/test_iot_ent_inf_anuncio.py::test_ext_1c_los_identificadores_sin_registrar_no_generan_alertas_y_se_ofrecen_en_el_alta` · Extensión 1c.4 · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_anuncio.py::test_post_s_un_actuador_al_que_le_falta_un_comando_queda_incompatible_con_su_alerta` · Postcondición s · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_anuncio.py::test_post_s_un_actuador_con_todos_los_comandos_queda_compatible` · Postcondición s · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_anuncio.py::test_post_s_un_nuevo_anuncio_con_el_comando_resuelve_la_alerta` · Postcondición s · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_anuncio.py::test_post_z_un_anuncio_que_cambia_la_compatibilidad_se_audita_con_una_clave_por_actuador` · Postcondición z · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_anuncio.py::test_post_z_un_anuncio_que_no_cambia_la_compatibilidad_no_se_audita` · Postcondición z · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_estados.py::test_ext_1b3_al_volver_a_remoto_reinicia_las_reglas_activas` · Extensión 1b.3 · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_estados.py::test_ext_1b3_al_volver_a_remoto_reinicia_las_reglas_activas` · Extensión 1b3 · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_estados.py::test_ext_1b3_al_volver_a_remoto_se_llama_a_al_volver_a_remoto_con_el_sistema` · Extensión 1b.3 · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_estados.py::test_ext_1b3_al_volver_a_remoto_se_llama_a_al_volver_a_remoto_con_el_sistema` · Extensión 1b3 · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_estados.py::test_post_n_desconectado_genera_la_alerta_sin_actividad_una_sola_vez` · Postcondición n · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_estados.py::test_post_o_en_falla_de_un_equipo_ya_fuera_de_servicio_no_cambia_su_estado` · Postcondición o · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_estados.py::test_post_o_en_falla_pasa_el_equipo_a_fuera_de_servicio_y_genera_la_alerta_critica` · Postcondición o · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_estados.py::test_post_p_el_mismo_estado_repetido_no_cambia_nada` · Postcondición p · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_estados.py::test_post_p_el_primer_estado_operativo_no_marca_cambiado_en_el_invernadero` · Postcondición p · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_estados.py::test_post_p_nivel_y_posicion_con_enteros_se_aceptan` · Postcondición p · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_estados.py::test_post_p_un_segundo_estado_distinto_se_marca_cambiado_en_el_invernadero` · Postcondición p · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_estados.py::test_post_q_el_modo_informado_queda_registrado` · Postcondición q · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_estados.py::test_post_z_el_estado_informado_de_un_actuador_se_audita_como_cambio` · Postcondición z · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_estados.py::test_post_z_un_cambio_de_modo_se_audita_con_actor_none_y_el_formato_de_d36` · Postcondición z · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_estados.py::test_post_z_un_estado_que_cambia_algo_se_audita_con_cambios_y_afectados` · Postcondición z · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_estados.py::test_post_z_un_estado_que_no_cambia_nada_no_se_audita` · Postcondición z · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_lecturas.py::test_ext_5g_el_nivel_bajo_genera_la_alerta_critica_y_normal_la_resuelve` · Postcondición h · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_lecturas.py::test_post_c_resuelve_la_alerta_sin_actividad_del_sensor` · Postcondición c · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_lecturas.py::test_post_f_bajo_el_minimo_dice_minimo_efectivo` · Postcondición f · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_lecturas.py::test_post_f_fuera_del_umbral_genera_la_alerta_con_origen_en_la_telemetria` · Postcondición f · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_lecturas.py::test_post_f_la_humedad_se_compara_con_su_rango_y_su_histeresis` · Postcondición f · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_lecturas.py::test_post_f_la_luz_se_compara_en_lux_con_punto_de_miles` · Postcondición f · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_lecturas.py::test_post_f_una_lectura_dentro_del_umbral_no_genera_alertas` · Postcondición f · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_lecturas.py::test_post_f_una_segunda_lectura_fuera_no_genera_otra_alerta` · Postcondición f · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_lecturas.py::test_post_z_la_comunicacion_sola_no_se_audita` · Postcondición z · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_lecturas.py::test_post_z_un_rechazo_que_solo_actualiza_el_ultimo_mensaje_no_se_audita_pero_el_que_genera_la_alerta_si` · Postcondición z · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_lecturas.py::test_post_z_una_lectura_que_genera_una_alerta_se_audita_con_el_formato_de_d36` · Postcondición z · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_lecturas.py::test_post_z_una_lectura_que_no_cambia_nada_no_se_audita` · Postcondición z · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_lecturas.py::test_post_z_una_lectura_que_resuelve_una_alerta_se_audita` · Postcondición z · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_lecturas.py::test_regla_3_de_iot_mod_hdw_tiene_lecturas_con_lecturas_reales` · Regla 3 · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_reglas.py::test_ext_1b_3_al_volver_a_remoto_se_reinician_todas_las_reglas_activas_del_sistema` · Extensión 1b.3 · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_reglas.py::test_ext_1b_3_pasar_a_local_no_reinicia_nada` · Extensión 1b.2 · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_reglas.py::test_post_i_cada_lectura_actualiza_la_ultima_evaluacion_y_el_contador` · Postcondición i · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_reglas.py::test_post_k_la_lectura_que_completo_la_confirmacion_queda_asociada_a_la_regla` · Postcondición k · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_reglas.py::test_post_l_crea_el_registro_de_bitacora_del_comando_sin_responsable` · Postcondición l · no existe en IOT-ENT-INF
- `iot/tests/test_iot_ent_inf_reglas.py::test_post_z_la_auditoria_de_la_lectura_suma_el_comando_y_su_registro` · Postcondición z · no existe en IOT-ENT-INF
- `iot/tests/test_iot_mod_hdw_ordenes.py::test_ext_9a_con_el_tecnico_inactivo_se_cancela_sin_avisar` · Extensión 9a · no existe en IOT-MOD-HDW
- `iot/tests/test_iot_mod_rgl.py::test_precondicion_b_con_el_sistema_dado_de_baja_no_se_modifica` · Regla 9 · no existe en IOT-MOD-RGL
- `iot/tests/test_iot_mod_rgl.py::test_regla_2_la_condicion_la_accion_y_el_valor_siguen_las_reglas_del_alta` · Regla 7 · no existe en IOT-MOD-RGL
- `iot/tests/test_iot_pnf_mnt.py::test_ext_4b4b_un_actuador_en_una_orden_planificada_no_recibe_otra_del_comando_fallido` · Extensión 4b4b · no existe en IOT-PNF-MNT
- `iot/tests/test_iot_rsv_cmd.py::test_ext_4a_un_fallo_con_intentos_restantes_deja_el_comando_pendiente` · Postcondición g · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd.py::test_ext_4b_deja_el_registro_fallido_y_audita_con_la_alerta_y_el_actuador` · Postcondición m · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd.py::test_ext_4b_el_correo_no_sale_al_generarse_lo_manda_la_revision` · Postcondición j · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd.py::test_ext_4b_el_ultimo_intento_fallido_pasa_el_comando_a_fallido_y_el_actuador_a_fuera_de_servicio` · Postcondición i · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd.py::test_ext_4b_genera_la_alerta_comando_fallido_critica_con_su_texto_y_origen` · Postcondición j · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd.py::test_ext_4f_deja_el_registro_rechazado_y_audita` · Postcondición p · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd.py::test_ext_4f_genera_la_alerta_configuracion_incompatible_con_el_texto_del_estudiante` · Postcondición o · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd.py::test_ext_4f_marca_la_accion_como_incompatible_y_deja_al_actuador_incompatible` · Postcondición o · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd.py::test_post_b_cada_comando_entregado_suma_un_intento_y_registra_el_ultimo_intento` · Postcondición b · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd.py::test_post_d_ejecutado_crea_el_registro_de_bitacora_con_el_resultado` · Postcondición d · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd.py::test_post_e_ejecutado_resuelve_dispositivo_sin_actividad_y_deja_de_estar_sin_confirmar` · Postcondición e · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd.py::test_regla_4_de_cnl_un_comando_cancelado_no_se_entrega_ni_se_reintenta` · Regla 4 · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd_mantenimiento.py::test_post_k_crea_la_orden_con_cada_campo_de_la_regla` · Postcondición k · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd_mantenimiento.py::test_post_k_el_codigo_sale_de_la_secuencia_de_produccion` · Postcondición k · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd_mantenimiento.py::test_post_k_el_escalamiento_por_sin_respuesta_tambien_crea_la_orden` · Postcondición k · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd_mantenimiento.py::test_post_k_la_descripcion_incluye_el_valor_y_la_unidad_si_el_comando_los_lleva` · Postcondición k · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd_mantenimiento.py::test_post_k_la_descripcion_lleva_el_comando_la_accion_los_intentos_y_el_ultimo_resultado` · Postcondición k · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd_mantenimiento.py::test_post_k_la_orden_queda_asociada_a_la_alerta_y_la_alerta_a_la_orden` · Postcondición k · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd_mantenimiento.py::test_post_l_con_el_tecnico_inactivo_se_crea_la_orden_pero_no_se_avisa` · Postcondición l · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd_mantenimiento.py::test_post_l_el_aviso_se_recorta_a_500_con_puntos_suspensivos` · Postcondición l · no existe en IOT-RSV-CMD
- `iot/tests/test_iot_rsv_cmd_mantenimiento.py::test_post_l_notifica_al_tecnico_con_el_texto_de_d_79` · Postcondición l · no existe en IOT-RSV-CMD
- `iot/tests/test_mantenimiento_concurrencia.py::test_ext_4b_4b_si_el_escalamiento_va_primero_la_alerta_nombra_la_orden_existente_y_despues_se_cancela` · Extensión 4b · no existe en PROD-MOD-INV
- `iot/tests/test_mantenimiento_concurrencia.py::test_ext_8a_dos_cancelaciones_de_ordenes_distintas_se_hacen_las_dos` · Extensión 8a · no existe en PROD-MOD-INV
- `iot/tests/test_mantenimiento_concurrencia.py::test_regla_3_si_el_traspaso_va_primero_la_cancelacion_recibe_cambio_simultaneo` · Regla 3 · más de un caso de uso posible (PROD-CNL-ORD, PROD-MOD-INV)
- `iot/tests/test_mantenimiento_concurrencia.py::test_regla_8_si_la_cancelacion_va_primero_volver_a_activar_recibe_ordenes_cambiaron` · Regla 8 · más de un caso de uso posible (IOT-MOD-HDW, PROD-CNL-ORD)
- `iot/tests/test_mantenimiento_manual_concurrencia.py::test_post_g_dos_concreciones_a_la_vez_con_la_otra_primera_tambien_terminan_las_dos` · Postcondición g · más de un caso de uso posible (IOT-CNC-MNT, IOT-PNF-MNT)
- `iot/tests/test_mantenimiento_manual_concurrencia.py::test_post_g_dos_concreciones_con_repuestos_toman_numeros_de_asiento_distintos_y_sin_hueco` · Postcondición g · más de un caso de uso posible (IOT-CNC-MNT, IOT-PNF-MNT)
- `iot/tests/test_mantenimiento_manual_concurrencia.py::test_regla_4_dos_planificaciones_con_el_mismo_equipo_al_reves_tambien_una_sola` · Regla 4 · más de un caso de uso posible (IOT-CNC-MNT, IOT-PNF-MNT)
- `iot/tests/test_mantenimiento_manual_concurrencia.py::test_regla_4_dos_planificaciones_con_el_mismo_equipo_una_sola_orden` · Regla 4 · más de un caso de uso posible (IOT-CNC-MNT, IOT-PNF-MNT)
- `iot/tests/test_mantenimiento_manual_concurrencia.py::test_regla_4_dos_planificaciones_de_equipos_distintos_se_hacen_las_dos` · Regla 4 · más de un caso de uso posible (IOT-CNC-MNT, IOT-PNF-MNT)
- `iot/tests/test_mantenimiento_manual_concurrencia.py::test_regla_6_dos_planificaciones_que_alcanzan_juntas_reservan_las_dos` · Regla 6 · más de un caso de uso posible (IOT-CNC-MNT, IOT-PNF-MNT)
- `iot/tests/test_mantenimiento_manual_concurrencia.py::test_regla_6_dos_planificaciones_sobre_el_ultimo_stock_una_pasa_y_la_otra_recibe_stock_insuficiente` · Extensión 7a · más de un caso de uso posible (IOT-CNC-MNT, IOT-PNF-MNT)
- `iot/tests/test_mantenimiento_manual_concurrencia.py::test_regla_6_dos_planificaciones_sobre_el_ultimo_stock_una_pasa_y_la_otra_recibe_stock_insuficiente` · Regla 6 · más de un caso de uso posible (IOT-CNC-MNT, IOT-PNF-MNT)
- `iot/tests/test_reglas_concurrencia.py::test_regla_2_si_la_baja_llega_primero_la_regla_no_se_crea` · Regla 2 · más de un caso de uso posible (IOT-ALT-RGL, IOT-BAJ-HDW)
- `iot/tests/test_revision_iot.py::test_ext_bstar_1_justo_en_el_plazo_no_genera_la_alerta` · Extensión *b.1 · no existe en IOT-ENT-INF
- `iot/tests/test_revision_iot.py::test_ext_bstar_1_los_sensores_sin_confirmar_no_generan_la_alerta` · Extensión *b.1 · no existe en IOT-ENT-INF
- `iot/tests/test_revision_iot.py::test_ext_bstar_1_solo_los_sensores_activos_generan_la_alerta` · Extensión *b.1 · no existe en IOT-ENT-INF
- `iot/tests/test_revision_iot.py::test_ext_bstar_1_un_minuto_despues_del_plazo_genera_la_alerta_con_su_descripcion_y_su_origen` · Extensión *b.1 · no existe en IOT-ENT-INF
- `iot/tests/test_revision_iot.py::test_ext_bstar_2_justo_en_el_plazo_no_genera_la_alerta` · Extensión *b.2 · no existe en IOT-ENT-INF
- `iot/tests/test_revision_iot.py::test_ext_bstar_2_un_minuto_despues_del_plazo_genera_la_alerta_sin_hardware_ni_telemetria` · Extensión *b.2 · no existe en IOT-ENT-INF
- `iot/tests/test_revision_iot.py::test_ext_bstar_2_un_nodo_que_nunca_se_comunico_no_genera_la_alerta` · Extensión *b.2 · no existe en IOT-ENT-INF
- `iot/tests/test_revision_iot.py::test_ext_bstar_3_cada_identificador_se_resuelve_por_su_propio_ultimo_mensaje` · Extensión *b.3 · no existe en IOT-ENT-INF
- `iot/tests/test_revision_iot.py::test_ext_bstar_3_la_alerta_se_resuelve_recien_cuando_el_ultimo_mensaje_es_mas_viejo_que_el_plazo` · Extensión *b.3 · no existe en IOT-ENT-INF
- `iot/tests/test_revision_iot.py::test_post_z_ahora_va_como_texto_y_el_registro_se_lee_y_se_muestra` · Postcondición z · no existe en IOT-ENT-INF
- `iot/tests/test_revision_iot.py::test_post_z_cada_sistema_deja_su_propio_registro` · Postcondición z · no existe en IOT-ENT-INF
- `iot/tests/test_revision_iot.py::test_post_z_sin_cambios_la_revision_no_deja_registro` · Postcondición z · no existe en IOT-ENT-INF
- `iot/tests/test_revision_iot.py::test_post_z_un_registro_por_sistema_con_las_alertas_generadas_y_resueltas` · Postcondición z · no existe en IOT-ENT-INF
- `iot/tests/test_revision_resumenes.py::test_post_z_una_corrida_que_solo_borra_lecturas_crea_el_registro_con_afectados_vacios` · Postcondición z · no existe en IOT-ENT-INF
- `iot/tests/test_revision_resumenes.py::test_post_z_una_corrida_que_solo_calculo_resumenes_y_fotoperiodos_no_deja_registro` · Postcondición z · no existe en IOT-ENT-INF
- `iot/tests/test_revision_resumenes.py::test_regla_fotoperiodo_dentro_del_rango_resuelve_la_alerta_que_tenia` · Extensión *b.5 · no existe en IOT-ENT-INF
- `iot/tests/test_revision_resumenes.py::test_regla_fotoperiodo_fuera_del_rango_genera_la_alerta_con_su_descripcion_y_su_origen` · Extensión *b.5 · no existe en IOT-ENT-INF
- `iot/tests/test_revision_resumenes.py::test_regla_fotoperiodo_fuera_del_rango_genera_la_alerta_con_su_descripcion_y_su_origen` · Postcondición w · no existe en IOT-ENT-INF
- `iot/tests/test_revision_resumenes.py::test_regla_fotoperiodo_solo_se_calcula_para_los_sensores_de_luz_no_dados_de_baja` · Extensión *b.5 · no existe en IOT-ENT-INF
- `iot/tests/test_revision_resumenes.py::test_regla_resumenes_el_nivel_de_la_solucion_no_tiene_resumen` · Extensión *b.4 · no existe en IOT-ENT-INF
- `iot/tests/test_revision_resumenes.py::test_regla_resumenes_la_hora_en_curso_se_calcula_con_minimo_promedio_y_maximo` · Extensión *b.4 · no existe en IOT-ENT-INF
- `iot/tests/test_revision_resumenes.py::test_regla_resumenes_la_hora_en_curso_se_calcula_con_minimo_promedio_y_maximo` · Postcondición v · no existe en IOT-ENT-INF
- `iot/tests/test_revision_resumenes.py::test_regla_resumenes_un_sensor_dado_de_baja_no_se_resume_y_uno_fuera_de_servicio_si` · Extensión *b.4 · no existe en IOT-ENT-INF
- `iot/tests/test_revision_resumenes.py::test_regla_retencion_borra_las_lecturas_anteriores_a_la_medianoche_de_hoy_menos_los_dias_de_retencion` · Extensión *b.6 · no existe en IOT-ENT-INF
- `iot/tests/test_revision_resumenes.py::test_regla_retencion_borra_las_lecturas_anteriores_a_la_medianoche_de_hoy_menos_los_dias_de_retencion` · Postcondición x · no existe en IOT-ENT-INF
- `iot/tests/test_revision_resumenes.py::test_regla_retencion_conserva_las_lecturas_que_originaron_una_alerta` · Extensión *b.6 · no existe en IOT-ENT-INF
- `iot/tests/test_revision_resumenes.py::test_regla_retencion_nunca_borra_resumenes_ni_fotoperiodos` · Extensión *b.6 · no existe en IOT-ENT-INF
- `iot/tests/test_sistemas_vistas.py::test_el_gerente_con_agronomo_activo_no_ve_botones_y_escribir_a_mano_no_cambia_nada` · Regla 1 · más de un caso de uso posible (IOT-ACT-SIS, IOT-BAJ-SIS, IOT-DSC-SIS)
- `iot/tests/test_sistemas_vistas.py::test_regla_1_un_sistema_fuera_del_alcance_da_404` · Regla 1 · más de un caso de uso posible (IOT-ACT-SIS, IOT-BAJ-SIS, IOT-DSC-SIS)
- `iot/tests/test_sistemas_vistas.py::test_regla_2_de_baj_un_sistema_dado_de_baja_no_se_activa_y_lo_avisa` · Regla 2 · más de un caso de uso posible (IOT-ACT-SIS, IOT-BAJ-SIS, IOT-DSC-SIS)
- `iot/tests/test_tipos_actuador_concurrencia.py::test_regla_5_la_baja_espera_a_la_modificacion_y_las_dos_terminan` · Regla 5 · más de un caso de uso posible (IOT-BAJ-TAC, IOT-MOD-TAC)
- `iot/tests/test_tipos_actuador_concurrencia.py::test_regla_7_la_modificacion_espera_a_la_baja_y_se_rechaza_porque_ve_el_tipo_inactivo` · Regla 7 · más de un caso de uso posible (IOT-BAJ-TAC, IOT-MOD-TAC)
- `iot/tests/test_tipos_actuador_vistas.py::test_regla_3_la_lista_solo_acepta_get` · Regla 3 · más de un caso de uso posible (IOT-ALT-TAC, IOT-BAJ-TAC, IOT-CNS-TAC, IOT-MOD-TAC)
- `maestros/tests/test_configuracion_vistas.py::test_d104_un_margen_fuera_de_0_a_100_marca_su_campo_y_no_guarda` · Regla 6 · más de un caso de uso posible (ADM-MOD-CFG, ADM-MOD-ORG)
- `maestros/tests/test_configuracion_vistas.py::test_flujo_principal_guardar_sin_javascript_redirige_y_muestra_el_mensaje` · Postcondición b · más de un caso de uso posible (ADM-MOD-CFG, ADM-MOD-ORG)
- `maestros/tests/test_configuracion_vistas.py::test_post_b_cambiar_dos_valores_deja_un_registro_con_el_antes_y_el_despues_de_cada_uno` · Postcondición b · más de un caso de uso posible (ADM-MOD-CFG, ADM-MOD-ORG)
- `maestros/tests/test_configuracion_vistas.py::test_regla_1_la_entrada_del_menu_es_solo_del_gerente` · Regla 1 · más de un caso de uso posible (ADM-MOD-CFG, ADM-MOD-ORG)
- `maestros/tests/test_configuracion_vistas.py::test_regla_6_con_htmx_vuelve_solo_el_formulario_con_los_errores` · Regla 6 · más de un caso de uso posible (ADM-MOD-CFG, ADM-MOD-ORG)
- `maestros/tests/test_configuracion_vistas.py::test_regla_7_con_htmx_vuelve_solo_el_formulario_de_la_organizacion` · Regla 7 · más de un caso de uso posible (ADM-MOD-CFG, ADM-MOD-ORG)
- `maestros/tests/test_cultivos_vistas.py::test_post_c_reactivar_un_cultivo_activo_vuelve_a_la_pagina_con_el_motivo` · Postcondición c · más de un caso de uso posible (PROD-BAJ-CLT, PROD-MOD-CLT)
- `maestros/tests/test_datos_de_cuenta_transportista.py::test_regla_3_el_dato_se_arma_con_una_sola_consulta_y_los_demas_roles_con_ninguna` · Regla 3 · más de un caso de uso posible (USR-CNS-USR, USR-GST-PRF)
- `maestros/tests/test_datos_de_cuenta_transportista.py::test_regla_3_los_demas_roles_no_tienen_el_dato` · Regla 3 · más de un caso de uso posible (USR-CNS-USR, USR-GST-PRF)
- `maestros/tests/test_datos_de_cuenta_transportista.py::test_regla_3_un_transportista_inactivo_conserva_su_invernadero` · Regla 3 · más de un caso de uso posible (USR-CNS-USR, USR-GST-PRF)
- `maestros/tests/test_prod_baj_sct.py::test_post_f_deja_un_log_por_sector_con_la_accion_baja_sector` · Postcondición f · no existe en PROD-BAJ-SCT
- `maestros/tests/test_prod_baj_sct.py::test_post_f_el_tipo_de_etapa_no_cambia` · Postcondición f · no existe en PROD-BAJ-SCT
- `maestros/tests/test_prod_baj_sct.py::test_post_f_la_baja_sin_sectores_sigue_funcionando` · Postcondición f · no existe en PROD-BAJ-SCT
- `maestros/tests/test_prod_baj_sct.py::test_post_f_los_sectores_activos_y_fuera_de_servicio_pasan_a_inactivos` · Postcondición f · no existe en PROD-BAJ-SCT
- `maestros/tests/test_prod_baj_sct.py::test_post_f_no_toca_los_sectores_de_otros_invernaderos` · Postcondición f · no existe en PROD-BAJ-SCT
- `maestros/tests/test_prod_baj_sct.py::test_post_f_si_la_baja_se_rechaza_los_sectores_siguen_activos` · Postcondición f · no existe en PROD-BAJ-SCT
- `maestros/tests/test_prod_baj_sct.py::test_post_f_un_sector_ya_dado_de_baja_no_genera_otro_log` · Postcondición f · no existe en PROD-BAJ-SCT
- `maestros/tests/test_prod_baj_sct.py::test_regla_6_reactivar_el_invernadero_no_reactiva_sus_sectores` · Regla 6 · no existe en PROD-BAJ-INV
- `maestros/tests/test_sectores_modelo.py::test_post_b_no_cuenta_los_sectores_de_otro_invernadero` · Postcondición b · más de un caso de uso posible (PROD-ALT-SCT, PROD-CNS-INV)
- `maestros/tests/test_sectores_modelo.py::test_post_b_solo_con_sectores_dados_de_baja_es_falso` · Postcondición b · más de un caso de uso posible (PROD-ALT-SCT, PROD-CNS-INV)
- `maestros/tests/test_sectores_modelo.py::test_post_b_un_sector_fuera_de_servicio_cuenta` · Postcondición b · más de un caso de uso posible (PROD-ALT-SCT, PROD-CNS-INV)
- `maestros/tests/test_transportistas_vistas.py::test_regla_8_quien_no_trabaja_para_el_invernadero_vuelve_a_la_ficha_con_el_motivo` · Regla 8 · más de un caso de uso posible (PROD-CNS-INV, PROD-MOD-INV)
- `maestros/tests/test_transportistas_vistas.py::test_regla_8_sin_candidatos_la_ventana_lo_dice_y_solo_ofrece_cerrar` · Regla 8 · más de un caso de uso posible (PROD-CNS-INV, PROD-MOD-INV)
- `maestros/tests/test_transportistas_vistas.py::test_regla_8_sin_elegir_a_nadie_la_ventana_vuelve_con_el_error` · Regla 8 · más de un caso de uso posible (PROD-CNS-INV, PROD-MOD-INV)
- `maestros/tests/test_transportistas_vistas.py::test_regla_8_un_transportista_inactivo_vuelve_a_la_ventana_con_el_motivo` · Regla 8 · más de un caso de uso posible (PROD-CNS-INV, PROD-MOD-INV)
- `maestros/tests/test_transportistas_vistas.py::test_regla_9_ver_sus_entregas_solo_si_comercial_dio_la_url` · Regla 9 · más de un caso de uso posible (PROD-CNS-INV, PROD-MOD-INV)
- `produccion/tests/test_camara_nucleo.py::test_post_i_crea_su_movimiento_ingreso_a_camara_con_el_origen_y_el_costo` · Postcondición i · más de un caso de uso posible (COM-CNC-ENT, PROD-CNC-CSC, PROD-REG-MRM, PROD-VNC-CAM)
- `produccion/tests/test_camara_nucleo.py::test_regla_30_de_8_6_la_partida_queda_agotada_cuando_llega_a_cero` · Regla 30 · más de un caso de uso posible (COM-CNC-ENT, PROD-CNC-CSC, PROD-REG-MRM, PROD-VNC-CAM)
- `produccion/tests/test_fds_lectura.py::test_ext_4a_incluye_las_siembras_a_realizar_que_dejan_de_poder_hacerse` · Extensión 4a · no existe en PROD-MOD-SCT
- `produccion/tests/test_merma_concurrencia.py::test_ext_10d_una_merma_contra_concretar_la_transicion_la_merma_primera_hace_que_la_concrecion_pida_volver_a_cargar` · Extensión 10d · no existe en PROD-CNC-TRN
- `produccion/tests/test_mermas_nucleo.py::test_post_k_con_el_invernadero_inactivo_la_merma_se_registra_y_no_hay_alerta` · Postcondición k · no existe en PROD-BAJ-INV
- `produccion/tests/test_prod_cnc_smb.py::test_regla_14_el_monto_del_consumo_queda_fijo_aunque_el_precio_cambie` · Regla 14 · no existe en PROD-CNC-SMB
- `produccion/tests/test_prod_pnf_smb.py::test_ext_8a_la_fecha_pasada_se_rechaza_y_hoy_se_acepta` · Regla 8 · no existe en PROD-PNF-SMB
- `produccion/tests/test_prod_pnr_fds.py::test_post_e_el_umbral_de_merma_se_aplica_normalmente_y_la_merma_suma_a_la_acumulada` · Extensión 10b · no existe en PROD-PNR-FDS
- `produccion/tests/test_produccion_vistas.py::test_ext_8b_la_semilla_sin_habilitar_enlaza_a_habilitarla_con_el_insumo_y_el_invernadero_elegidos` · Extensión 8b · más de un caso de uso posible (CMP-HAB-IIN, PROD-PNF-SMB)

## Documentos no analizables

Sin ningún caso de uso con elementos reconocibles; no se les inventa un código.

- docs/casos_de_uso/iot/mantenimiento_automatico.md
- docs/casos_de_uso/maestros/alertas.md
- docs/casos_de_uso/usuarios_rol_contador.md

## Por caso de uso

Pruebas: la cantidad y las tres primeras, en orden de archivo y de nombre.

### AUD-CNS-REG · Consultar Registro de Auditoría

Documento: `docs/casos_de_uso/auditoria.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_la_consulta_solo_lee, test_regla_6_ver_la_lista_y_el_detalle_solo_lee_y_no_audita |
| Regla 1 | por docstring | 14 | test_d28_obtener_registro_visible_inexistente_o_fuera_de_alcance, test_d28_registro_fuera_de_alcance_da_403_e_inexistente_404, test_d36_administrador_filtra_por_cualquier_cuenta |
| Regla 2 | por docstring | 17 | test_flujo_principal_el_administrador_ve_la_lista_del_mas_reciente_al_mas_viejo, test_regla_1_los_filtros_no_amplian_el_alcance, test_regla_2_filtra_por_accion |
| Regla 3 | por docstring | 9 | test_flujo_principal_detalle_con_cambios_y_datos, test_flujo_principal_el_administrador_ve_la_lista_del_mas_reciente_al_mas_viejo, test_regla_2_filtra_por_infoponia_como_quien_actuo |
| Regla 4 | por docstring | 1 | test_regla_4_ninguna_pantalla_ofrece_modificar_ni_borrar |
| Regla 5 | por docstring | 1 | test_regla_5_ninguna_contrasena_ni_enlace_aparece_en_las_pantallas |
| Regla 6 | por docstring | 2 | test_regla_6_la_consulta_no_se_audita, test_regla_6_ver_la_lista_y_el_detalle_solo_lee_y_no_audita |
| Regla 7 | por docstring | 5 | test_regla_2_filtro_de_cuenta_que_actuo_o_fue_afectada, test_regla_7_el_detalle_vuelve_a_la_lista_con_los_mismos_filtros, test_regla_7_la_ficha_ofrece_ver_auditoria_con_la_cuenta_ya_filtrada |

### USR-ALT-USR · Alta Usuario

Documento: `docs/casos_de_uso/usuarios.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 7 | test_flujo_principal_administrador_da_de_alta_un_gerente, test_flujo_principal_alta_con_invitacion_muestra_el_resultado_y_envia_el_correo, test_flujo_principal_da_de_alta_y_muestra_la_temporal |
| Postcondición c | por docstring | 7 | test_flujo_principal_administrador_da_de_alta_un_gerente, test_flujo_principal_alta_con_invitacion_muestra_el_resultado_y_envia_el_correo, test_flujo_principal_da_de_alta_y_muestra_la_temporal |
| Postcondición d | por docstring | 12 | test_post_d_con_un_solo_pendiente_lo_dice_en_singular, test_post_d_el_alta_de_un_gerente_notifica_aunque_no_haya_otro_gerente, test_post_d_es_una_unica_notificacion_y_solo_para_el_nuevo_gerente |
| Postcondición e | por docstring | 5 | test_post_e_audita_el_alta_con_el_rol_contador, test_d36_alta_audita_el_telefono_cargado, test_post_e_audita_alta_de_gerente_con_rol_administrador |
| Regla 1 | por docstring | 11 | test_regla_1_el_alta_y_el_filtro_ofrecen_el_contador, test_regla_1_el_administrador_no_da_de_alta_un_contador, test_regla_1_gerente_da_de_alta_un_contador |
| Regla 2 | por docstring | 8 | test_regla_2_deja_dar_de_alta_con_uno_inactivo, test_regla_2_integrity_error_de_un_solo_contador_activo_da_contador_activo, test_regla_2_rechaza_el_alta_con_un_contador_activo |
| Regla 3 | por docstring | 3 | test_regla_3_integrity_error_sin_nombre_de_restriccion_da_email_repetido, test_regla_3_rechaza_email_repetido, test_regla_3_rechaza_email_repetido_con_otras_mayusculas |
| Regla 4 | por docstring | 8 | test_regla_4_alta_con_temporal_con_correo_muestra_la_temporal_y_no_envia_nada, test_regla_4_con_correo_el_formulario_ofrece_la_invitacion_marcada_por_defecto, test_regla_4_con_correo_hay_que_elegir_la_forma_de_acceso |
| Regla 5 | por docstring | 1 | test_d55_el_alta_de_la_cuenta_no_pide_invernadero_para_el_transportista |
| Regla 6 | ninguna | 0 |  |
| Regla 7 | por docstring | 2 | test_regla_7_exige_nombre_apellido_email_y_rol, test_regla_7_telefono_es_opcional |
| Regla 8 | por docstring | 7 | test_regla_8_administrador_recibe_oferta_de_reactivar_gerente_inactivo, test_regla_8_administrador_ve_reactivar_y_ver_cuenta_en_el_aviso, test_regla_8_email_de_capataz_inactivo_da_mensaje_generico_al_administrador |
| Regla 9 | por docstring | 5 | test_regla_9_acepta_telefonos_validos, test_regla_9_muestra_el_error_del_telefono_al_confirmar, test_regla_9_rechaza_letras_y_otros_simbolos |
| Regla 10 | por docstring | 7 | test_regla_10_sin_correo_el_alta_sin_elegir_da_la_temporal, test_regla_10_sin_correo_el_formulario_solo_ofrece_la_temporal, test_regla_10_sin_correo_rechaza_la_invitacion |
| Regla 11 | por docstring | 4 | test_regla_11_si_falla_el_envio_el_alta_avisa_y_ofrece_restablecer, test_regla_11_si_falla_el_envio_la_cuenta_se_crea_igual, test_regla_11_si_falla_el_envio_el_acceso_se_restablece_igual |

### USR-BAJ-USR · Baja Usuario

Documento: `docs/casos_de_uso/usuarios.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 5 | test_post_a_y_d_da_de_baja_y_audita_con_el_rol_contador, test_flujo_principal_administrador_da_de_baja_a_otro_administrador, test_flujo_principal_confirma_y_da_de_baja |
| Postcondición b | por docstring | 2 | test_post_b_administrador_que_se_da_de_baja_sale_de_su_sesion, test_post_b_la_cuenta_dada_de_baja_pierde_la_sesion |
| Postcondición c | por docstring | 9 | test_post_c_la_baja_no_crea_notificaciones, test_post_c_la_ventana_de_baja_del_gerente_muestra_el_total_y_el_detalle, test_post_c_la_ventana_sigue_mostrando_los_pendientes_si_el_servicio_rechaza_la_baja |
| Postcondición d | por docstring | 8 | test_post_a_y_d_da_de_baja_y_audita_con_el_rol_contador, test_flujo_principal_administrador_da_de_baja_a_otro_administrador, test_flujo_principal_confirma_y_da_de_baja |
| Postcondición e | por docstring | 9 | test_d43_la_baja_llama_a_los_efectos_con_la_cuenta_ya_inactiva, test_flujo_principal_baja_con_invernaderos_crea_las_alertas, test_post_e_baja_del_capataz_y_reactivacion_del_invernadero_a_la_vez_dejan_la_alerta |
| Postcondición f | ninguna | 0 |  |
| Postcondición g | por docstring | 2 | test_regla_la_asignacion_primero_y_la_baja_del_transportista_deja_la_entrega_sin_transportista_con_su_alerta, test_post_g_la_baja_deja_sus_entregas_sin_transportista_con_alerta_y_aviso_al_vendedor |
| Regla 1 | por docstring | 13 | test_regla_1_el_administrador_no_da_de_baja_a_un_contador, test_flujo_principal_administrador_da_de_baja_a_otro_administrador, test_post_b_administrador_que_se_da_de_baja_sale_de_su_sesion |
| Regla 2 | por docstring | 6 | test_regla_2_la_baja_deja_la_cuenta_en_su_grupo, test_seg11_reactivar_saca_la_cuenta_de_su_grupo, test_d32_reactivar_cuyo_grupo_cambia_mientras_espera_da_cambio_simultaneo |
| Regla 3 | por docstring | 2 | test_regla_1_administrador_da_de_baja_al_gerente, test_regla_3_la_baja_del_gerente_no_se_bloquea_por_los_pendientes |
| Regla 4 | por docstring | 24 | test_ext_asignaciones_con_datos_informa_las_entregas_a_realizar, test_la_ventana_de_baja_informa_cuantos_pedidos_se_cancelaran, test_regla_4_la_baja_del_contador_no_tiene_impedimentos |

### USR-CMB-CTR · Cambiar Contraseña

Documento: `docs/casos_de_uso/usuarios.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_reemplaza_la_contrasena |
| Postcondición b | por docstring | 1 | test_post_b_la_temporal_deja_de_serlo |
| Postcondición c | por docstring | 2 | test_post_c_cierra_las_demas_sesiones_y_mantiene_la_actual, test_post_c_voluntario_cierra_las_demas_sesiones_y_mantiene_la_actual |
| Postcondición d | por docstring | 3 | test_flujo_principal_voluntario_cambia_la_contrasena_y_vuelve_a_mi_perfil, test_post_d_crea_registro_de_auditoria, test_post_d_la_auditoria_no_guarda_ninguna_contrasena |
| Regla 1 | por docstring | 5 | test_regla_1_con_temporal_no_pide_contrasena_actual, test_regla_1_rechaza_contrasena_actual_incorrecta, test_regla_1_sin_temporal_pide_contrasena_actual |
| Regla 2 | por docstring | 3 | test_regla_2_rechaza_contrasena_igual_a_la_actual, test_regla_2_rechaza_contrasena_igual_a_la_temporal, test_regla_2_voluntario_rechaza_contrasena_igual_a_la_actual |
| Regla 3 | por docstring | 2 | test_regla_3_solo_cambia_la_cuenta_con_sesion, test_regla_3_voluntario_cambia_solo_la_cuenta_con_sesion |
| Regla 4 | por docstring | 1 | test_regla_4_las_cuentas_vinculadas_se_mantienen |

### USR-CNS-USR · Consultar Usuario

Documento: `docs/casos_de_uso/usuarios.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_regla_4_consulta_no_crea_registro_de_auditoria |
| Regla 1 | por docstring | 14 | test_regla_1_el_administrador_no_ve_al_contador, test_regla_1_la_lista_y_la_ficha_muestran_el_rol, test_regla_1_el_administrador_no_ve_ni_abre_al_contador |
| Regla 2 | por docstring | 10 | test_regla_1_el_alta_y_el_filtro_ofrecen_el_contador, test_regla_1_el_gerente_ve_al_contador_en_la_lista_y_en_el_filtro, test_flujo_principal_administrador_ve_la_lista_de_cuentas |
| Regla 3 | por docstring | 22 | test_regla_3_la_ficha_de_la_cuenta_muestra_el_vehiculo_con_la_nota, test_regla_3_la_ficha_de_un_transportista_sin_vehiculo_dice_sin_vehiculo, test_regla_3_un_transportista_con_vehiculo_ve_su_descripcion_y_la_nota |
| Regla 4 | por docstring | 3 | test_d30_acciones_permitidas_del_administrador, test_d30_ficha_del_administrador_ofrece_las_acciones_de_la_05b, test_regla_4_consulta_no_crea_registro_de_auditoria |

### USR-GST-PRF · Gestionar Mi Perfil

Documento: `docs/casos_de_uso/usuarios.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_la_instancia_queda_con_la_foto_nueva, test_regla_5_quitar_deja_la_cuenta_sin_foto_y_borra_el_archivo |
| Regla 1 | por docstring | 13 | test_regla_1_mi_perfil_muestra_el_vehiculo_despues_del_invernadero_sin_la_nota, test_flujo_principal_carga_la_foto_y_se_ve_en_el_perfil_y_en_el_encabezado, test_flujo_principal_muestra_los_datos_de_la_cuenta_con_la_que_opera |
| Regla 2 | por docstring | 4 | test_regla_2_el_administrador_ve_modificar_mis_datos, test_regla_2_el_gerente_se_lo_pide_al_administrador, test_regla_2_sin_gerente_activo_dice_el_gerente_sin_nombre |
| Regla 3 | ninguna | 0 |  |
| Regla 4 | por docstring | 2 | test_regla_4_la_consulta_no_se_audita, test_regla_4_ni_la_carga_ni_la_quita_se_auditan |
| Regla 5 | por docstring | 20 | test_flujo_principal_cambiar_reemplaza_la_foto, test_flujo_principal_carga_la_foto_y_se_ve_en_el_perfil_y_en_el_encabezado, test_flujo_principal_la_camara_del_celular_envia_por_su_propio_campo |

### USR-INI-SES · Iniciar Sesión

Documento: `docs/casos_de_uso/usuarios.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 4 | test_flujo_principal_inicia_sesion_y_llega_al_inicio, test_post_a_administrador_entra_a_cuentas, test_post_a_capataz_ve_marco_de_campo_sin_menu_lateral |
| Postcondición b | por docstring | 1 | test_flujo_principal_reemplaza_la_temporal_y_llega_al_inicio |
| Regla 1 | por docstring | 3 | test_regla_1_compara_email_sin_distinguir_mayusculas, test_regla_1_email_guardado_con_mayusculas_se_identifica, test_regla_1_identifica_con_email_y_contrasena |
| Regla 2 | por docstring | 2 | test_post_a_deja_la_cuenta_inactiva, test_regla_2_cuenta_inactiva_no_se_identifica |
| Regla 3 | por docstring | 1 | test_regla_3_toda_falla_muestra_el_mismo_mensaje_generico |
| Regla 4 | por docstring | 6 | test_seg04_con_temporal_el_cambio_voluntario_redirige_a_elegir_contrasena, test_seg04_con_temporal_redirige_a_elegir_contrasena, test_regla_4_con_temporal_htmx_recibe_hx_redirect |
| Regla 5 | por docstring | 1 | test_regla_5_opera_con_la_cuenta_indicada_aunque_tenga_vinculadas |
| Regla 6 | ninguna | 0 |  |

### USR-MOD-USR · Modificar Usuario

Documento: `docs/casos_de_uso/usuarios.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 5 | test_flujo_principal_administrador_modifica_sus_propios_datos, test_flujo_principal_modifica_los_datos, test_post_a_actualiza_los_datos_personales |
| Postcondición b | por docstring | 13 | test_flujo_principal_administrador_restablece_la_contrasena_del_gerente, test_flujo_principal_restablece_y_muestra_la_temporal, test_post_b_reactivar_deja_la_cuenta_sin_la_sesion_anterior |
| Postcondición c | por docstring | 13 | test_d43_reactivar_llama_a_los_efectos_con_la_cuenta_activa, test_flujo_principal_reactiva_y_muestra_la_temporal, test_post_b_reactivar_deja_la_cuenta_sin_la_sesion_anterior |
| Postcondición d | por docstring | 12 | test_flujo_principal_administrador_modifica_sus_propios_datos, test_post_d_la_auditoria_registra_la_salida_del_grupo, test_post_d_la_quita_de_la_foto_no_se_audita |
| Postcondición e | por docstring | 3 | test_flujo_principal_confirmar_quita_la_foto_y_avisa, test_post_e_el_gerente_quita_la_foto_de_una_cuenta_de_su_alcance, test_post_e_quitar_una_foto_que_no_hay_no_falla |
| Regla 1 | por docstring | 15 | test_d30_acciones_permitidas_del_administrador, test_d30_ficha_del_administrador_ofrece_las_acciones_de_la_05b, test_flujo_principal_administrador_modifica_sus_propios_datos |
| Regla 2 | por docstring | 2 | test_regla_2_ignora_el_rol_enviado_en_el_formulario, test_regla_2_modificar_no_recibe_rol |
| Regla 3 | por docstring | 6 | test_regla_3_cambia_el_email_si_sigue_siendo_unico, test_regla_3_cambiar_el_email_no_afecta_las_cuentas_vinculadas, test_regla_3_conservar_el_propio_email_no_es_repetido |
| Regla 4 | por docstring | 18 | test_flujo_principal_administrador_restablece_la_contrasena_del_gerente, test_flujo_principal_restablece_y_muestra_la_temporal, test_regla_10_sin_correo_la_ventana_solo_ofrece_la_temporal |
| Regla 5 | por docstring | 14 | test_regla_5_la_ventana_de_reactivacion_no_ofrece_confirmar_con_otro_activo, test_regla_5_la_ventana_de_reactivacion_ofrece_confirmar_sin_otro_activo, test_regla_5_el_administrador_no_reactiva_a_un_contador |
| Regla 6 | por docstring | 8 | test_regla_8_reactivar_desde_el_aviso_reactiva_la_cuenta, test_flujo_principal_administrador_reactiva_al_gerente_si_no_hay_otro_activo, test_flujo_principal_reactiva_y_muestra_la_temporal |
| Regla 7 | por docstring | 4 | test_regla_6_cuentas_vinculadas_marca_las_que_estan_en_el_alcance_de_quien_mira, test_regla_6_el_administrador_enlaza_a_un_gerente_anterior_del_mismo_grupo, test_regla_6_la_ficha_enlaza_solo_las_cuentas_del_alcance |
| Regla 8 | por docstring | 4 | test_flujo_principal_la_ficha_con_foto_la_muestra_y_ofrece_quitarla, test_post_e_el_gerente_quita_la_foto_de_una_cuenta_de_su_alcance, test_regla_8_modificar_datos_no_permite_cambiar_la_foto |
| Regla 9 | por docstring | 2 | test_regla_9_modificar_muestra_el_error_del_telefono, test_regla_9_rechaza_telefono_invalido |
| Regla 10 | por docstring | 6 | test_regla_10_la_ficha_de_una_cuenta_inactiva_con_foto_tambien_la_ofrece, test_regla_10_se_puede_quitar_la_foto_de_una_cuenta_inactiva, test_regla_10_sin_correo_la_ventana_solo_ofrece_la_temporal |
| Regla 11 | por docstring | 6 | test_d35_restablecer_mientras_se_acepta_invalida_el_enlace, test_regla_11_reenviar_la_invitacion_anula_el_enlace_anterior, test_regla_11_reenviar_una_invitacion_es_restablecer_el_acceso_otra_vez |

### USR-RCP-CTR · Recuperar Contraseña

Documento: `docs/casos_de_uso/usuarios.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_reemplaza_la_contrasena |
| Postcondición b | por docstring | 4 | test_d34_cuenta_con_temporal_vencida_recibe_el_enlace, test_post_b_la_temporal_deja_de_serlo, test_post_b_recuperar_con_invitacion_pendiente_la_deja_sin_invitacion |
| Postcondición c | por docstring | 2 | test_d34_no_inicia_sesion_automaticamente, test_post_c_cierra_las_sesiones_abiertas_de_la_cuenta |
| Postcondición d | por docstring | 3 | test_post_d_administrador_queda_auditado_con_su_rol, test_post_d_audita_con_usuario_y_rol_de_la_cuenta_sin_contrasenas, test_post_d_la_recuperacion_por_las_pantallas_queda_auditada |
| Regla 1 | por docstring | 6 | test_d34_dos_confirmaciones_con_el_mismo_enlace_cambian_una_sola_vez, test_d34_enlace_invalido_muestra_pedir_otro, test_regla_1_el_enlace_sirve_antes_de_la_hora |
| Regla 2 | por docstring | 3 | test_regla_2_cuenta_inactiva_no_recibe_nada, test_regla_2_email_inexistente_no_envia_nada, test_regla_2_misma_respuesta_exista_o_no_la_cuenta |
| Regla 3 | por docstring | 1 | test_regla_3_no_genera_temporal_y_mantiene_el_grupo |
| Regla 4 | por docstring | 2 | test_regla_4_errores_de_politica_en_el_formulario, test_regla_4_rechaza_la_contrasena_que_no_cumple_la_politica |
| Regla 5 | por docstring | 6 | test_pre_a_sin_correo_configurado_no_cambia_nada, test_pre_a_sin_correo_configurado_no_envia_nada, test_regla_5_con_correo_el_inicio_de_sesion_ofrece_recuperar |

### USR-VNC-CTA · Vincular y Desvincular Cuenta

Documento: `docs/casos_de_uso/usuarios.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 4 | test_post_a_me_sumo_al_grupo_de_la_otra_cuenta, test_post_a_sin_grupos_crea_un_grupo_con_las_dos, test_post_a_suma_la_otra_cuenta_a_mi_grupo |
| Postcondición b | por docstring | 5 | test_seg11_restablecer_disuelve_un_grupo_de_dos, test_post_b_desvincular_de_un_grupo_de_tres_mantiene_el_grupo, test_post_b_desvincular_disuelve_un_grupo_de_dos |
| Postcondición c | por docstring | 5 | test_post_c_desvincular_audita_las_cuentas_afectadas, test_post_c_desvincular_que_disuelve_el_grupo_audita_las_dos_cuentas, test_post_c_la_auditoria_no_guarda_ninguna_contrasena |
| Regla 1 | por docstring | 3 | test_regla_1_la_ventana_pide_el_email_y_la_contrasena, test_regla_1_pide_el_email_y_la_contrasena, test_regla_7_si_la_otra_cuenta_cambio_su_contrasena_tras_la_verificacion_no_se_vincula |
| Regla 2 | ninguna | 0 |  |
| Regla 3 | por docstring | 7 | test_post_c_unir_dos_grupos_audita_las_cuentas_que_cambiaron_de_grupo, test_regla_3_cuenta_del_mismo_grupo_informa_que_ya_esta_vinculada, test_regla_3_dos_vinculaciones_simultaneas_no_pierden_cuentas |
| Regla 4 | por docstring | 7 | test_regla_4_cuenta_con_invitacion_pendiente_no_se_vincula, test_regla_4_no_vincula_una_cuenta_consigo_misma, test_regla_4_rechaza_cuenta_con_contrasena_temporal_con_mensaje_generico |
| Regla 5 | por docstring | 6 | test_pre_c_obtener_cuenta_del_grupo_rechaza_cualquier_otra_con_permission_denied, test_regla_5_el_administrador_no_ve_vincular, test_regla_5_el_administrador_no_vincula |
| Regla 6 | por docstring | 6 | test_regla_6_cuentas_vinculadas_lista_las_otras_cuentas_del_grupo, test_regla_6_cuentas_vinculadas_marca_las_que_estan_en_el_alcance_de_quien_mira, test_regla_6_cuentas_vinculadas_sin_grupo_esta_vacia_y_no_consulta_la_base |
| Regla 7 | por docstring | 8 | test_regla_3_cuenta_del_mismo_grupo_informa_que_ya_esta_vinculada, test_regla_4_no_vincula_una_cuenta_consigo_misma, test_regla_7_contrasena_incorrecta_da_mensaje_generico |
| Regla 8 | por docstring | 4 | test_pre_c_obtener_cuenta_del_grupo_devuelve_la_propia_y_las_del_grupo, test_regla_8_desvincula_una_cuenta_inactiva_del_grupo, test_regla_8_sale_del_grupo_con_la_cuenta_con_la_que_opera |

### COM-ALT-CLT · Alta Cliente

Documento: `docs/casos_de_uso/comercial/clientes.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_crea_un_cliente_activo_con_sus_datos |
| Postcondición b | por docstring | 2 | test_flujo_principal_con_direcciones_urbana_y_rural, test_post_b_crea_las_direcciones_urbanas_y_rurales_activas |
| Postcondición c | por docstring | 7 | test_post_c_el_gerente_reactiva_sin_avisar_a_nadie, test_post_c_el_vendedor_reactiva_con_datos_corregidos_y_el_gerente_recibe_el_aviso, test_post_c_pasa_a_activo_con_los_datos_corregidos_sin_crear_otro |
| Postcondición d | por docstring | 3 | test_post_d_audita_el_alta_con_el_cliente_y_cada_direccion_creada, test_post_d_audita_la_reactivacion_con_su_propia_accion, test_post_d_un_rechazo_no_deja_registro |
| Regla 1 | por docstring | 9 | test_regla_1_dos_altas_con_el_mismo_cuit_crean_un_solo_cliente, test_regla_1_un_cuit_invalido_da_error_en_el_campo_y_conserva_lo_escrito, test_regla_1_el_cuit_es_obligatorio_y_con_digito_verificador |
| Regla 2 | por docstring | 13 | test_regla_2_el_cuit_de_un_cliente_activo_ofrece_abrir_su_ficha, test_regla_2_el_cuit_de_un_cliente_inactivo_ofrece_reactivarlo_y_avisa_al_gerente, test_regla_2_reactivar_abre_el_formulario_del_alta_con_los_datos_guardados |
| Regla 3 | por docstring | 6 | test_regla_3_los_errores_de_cada_campo_van_a_su_campo, test_regla_3_el_tipo_tiene_que_ser_juridica_o_fisica, test_regla_3_la_juridica_exige_razon_social_y_la_fisica_nombre_y_apellido |
| Regla 4 | por docstring | 2 | test_regla_3_los_errores_de_cada_campo_van_a_su_campo, test_regla_4_el_telefono_es_opcional_y_sigue_el_formato_de_d21 |
| Regla 5 | por docstring | 2 | test_regla_3_los_errores_de_cada_campo_van_a_su_campo, test_regla_5_el_correo_es_opcional_y_valido |
| Regla 6 | por docstring | 9 | test_regla_6_actualizar_redibuja_sin_guardar, test_regla_6_agregar_direccion_redibuja_sin_guardar_y_conserva_lo_escrito, test_regla_6_los_errores_de_una_direccion_van_al_campo_de_esa_direccion |
| Regla 7 | por docstring | 6 | test_regla_7_el_formulario_conserva_el_parametro_volver_solo_si_es_interno, test_regla_7_volver_acepta_solo_urls_internas, test_ext_4a_tras_el_alta_vuelve_a_la_venta_con_el_cliente_elegido |
| Regla 8 | por docstring | 1 | test_regla_8_un_cliente_se_da_de_alta_sin_contratos_ni_direcciones |

### COM-ALT-VEH · Alta Vehículo

Documento: `docs/casos_de_uso/comercial/vehiculos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_crea_un_vehiculo_activo_sin_ruta_y_sin_transportista |
| Postcondición b | por docstring | 1 | test_post_b_asigna_el_transportista_y_le_avisa |
| Postcondición c | por docstring | 3 | test_post_c_audita_el_alta_con_el_vehiculo_y_la_cuenta_del_transportista, test_post_c_sin_transportista_no_figura_en_el_alta, test_post_c_un_rechazo_no_deja_registro |
| Regla 1 | por docstring | 6 | test_regla_1_la_patente_es_obligatoria_y_con_formato_argentino, test_regla_1_la_patente_es_unica_entre_activos_e_inactivos, test_regla_1_la_patente_se_normaliza_a_mayusculas_sin_espacios_ni_guiones |
| Regla 2 | por docstring | 2 | test_regla_2_el_tipo_es_de_una_lista_cerrada, test_regla_2_la_marca_y_el_modelo_son_obligatorios_y_se_recortan |
| Regla 3 | por docstring | 4 | test_regla_3_kilogramos_con_coma_decimal_y_sin_ceros_de_mas, test_regla_3_la_capacidad_acepta_coma_o_punto_y_hasta_dos_decimales, test_regla_3_la_capacidad_tiene_que_ser_mayor_que_cero_y_valida |
| Regla 4 | por docstring | 5 | test_regla_4_el_transportista_tiene_que_ser_un_transportista_activo, test_regla_4_un_transportista_con_otro_vehiculo_no_se_ofrece_ni_se_acepta, test_regla_4_un_transportista_sin_invernadero_se_puede_asignar |
| Regla 5 | por docstring | 1 | test_regla_5_sin_transportista_el_vehiculo_se_crea_y_no_se_notifica_a_nadie |

### COM-ANL-CBR · Anular Cobro

Documento: `docs/casos_de_uso/comercial/cobranza.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_el_cobro_queda_anulado_y_conserva_su_vinculo_con_las_entregas |
| Postcondición b | por docstring | 2 | test_post_b_cliente_pago_en_fecha_por_omision_es_falso, test_post_b_la_anulacion_guarda_la_fecha_el_motivo_el_usuario_el_cobro_y_la_indicacion |
| Postcondición c | por docstring | 2 | test_post_c_la_anulacion_origina_el_contraasiento_del_cobro_completo_incluida_la_indemnizacion, test_post_c_un_cobro_en_efectivo_sin_atraso_se_contraasienta_contra_caja |
| Postcondición d | por docstring | 1 | test_post_d_cada_entrega_vuelve_a_pendiente_o_en_mora_segun_su_vencimiento_guardado |
| Postcondición e | por docstring | 4 | test_post_e_el_aviso_individual_de_mora_no_sale_porque_el_aviso_de_la_anulacion_ya_lo_dice, test_post_e_la_entrega_en_mora_tiene_su_alerta_activa_otra_vez_y_el_vendedor_recibe_el_aviso, test_post_e_una_entrega_que_nunca_estuvo_en_mora_y_queda_en_mora_manda_el_primer_correo |
| Postcondición f | por docstring | 2 | test_post_f_el_registro_de_auditoria_nombra_el_contraasiento, test_post_f_la_auditoria_registra_la_anulacion_con_sus_afectados_y_sus_datos |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | por docstring | 1 | test_ext_1a_un_cobro_de_compra_venta_no_se_anula_desde_aca |
| Extensión 3a | por docstring | 1 | test_ext_3a_el_motivo_es_obligatorio_y_de_hasta_500_sin_espacios_al_borde |
| Extensión 5a | por docstring | 1 | test_ext_5a_si_el_cobro_ya_se_anulo_en_otra_operacion_no_se_registra_nada |
| Extensión 7a | solo por nombre | 10 | test_ext_7a_con_cliente_pago_en_fecha_la_pantalla_propone_la_fecha_del_cobro_anulado, test_ext_7a_con_la_casilla_la_fecha_del_pago_es_la_del_cobro_anulado_y_el_atraso_se_calcula_a_esa_fecha, test_ext_7a_con_una_entrega_que_no_era_del_cobro_anulado_no_se_admite_la_fecha |
| Regla «Quién anula» | por docstring | 2 | test_regla_los_demas_roles_y_el_gerente_inactivo_no_anulan, test_regla_solo_el_gerente_anula_el_vendedor_del_contrato_no |
| Regla «Alcance» | por docstring | 1 | test_ext_1a_un_cobro_de_compra_venta_no_se_anula_desde_aca |
| Regla «Cobro anulado» | ninguna | 0 |  |
| Regla «Contraasiento» | por docstring | 2 | test_d102_si_el_asiento_del_cobro_esta_en_un_ejercicio_cerrado_el_contraasiento_va_al_abierto_con_la_fecha_de_hoy, test_regla_contraasiento_usa_los_movimientos_del_original_invertidos_y_la_fecha_de_hoy_aunque_el_cobro_sea_de_otra_fecha |
| Regla «Estado de las entregas» | por docstring | 1 | test_post_d_cada_entrega_vuelve_a_pendiente_o_en_mora_segun_su_vencimiento_guardado |
| Regla «Alerta y avisos» | por docstring | 2 | test_post_e_una_entrega_que_nunca_estuvo_en_mora_y_queda_en_mora_manda_el_primer_correo, test_regla_el_vendedor_inactivo_no_recibe_aviso_y_la_anulacion_sigue |
| Regla «Volver a cobrar» | por docstring | 1 | test_regla_la_entrega_vuelve_a_ser_cobrable_y_se_puede_registrar_otro_cobro |

### COM-ANL-RSC · Dejar sin Efecto la Rescisión

Documento: `docs/casos_de_uso/comercial/suministro.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 3 | test_post_a_el_suministro_vuelve_a_no_tener_rescision_y_los_detalles_vigentes_a_no_tener_fecha_de_fin, test_post_a_ni_la_multa_ni_los_incumplimientos_cambian, test_post_a_un_detalle_finalizado_antes_conserva_su_fecha_de_fin |
| Postcondición b | por docstring | 1 | test_post_b_la_proxima_pre_reserva_toma_los_periodos_que_entraron_en_la_ventana |
| Postcondición c | por docstring | 2 | test_post_c_la_constancia_sale_al_cliente, test_post_c_se_notifica_al_vendedor |
| Postcondición d | por docstring | 1 | test_post_d_un_registro_de_auditoria_con_el_motivo_y_los_datos_de_la_rescision_que_quedo_sin_efecto |
| Regla 1 | por docstring | 1 | test_regla_1_el_motivo_es_obligatorio_y_de_hasta_500_caracteres |
| Regla 2 | por docstring | 4 | test_regla_2_pasada_la_ultima_entrega_no_se_registra_nada, test_regla_2_si_el_contrato_ya_se_cerro_como_rescindido_es_contrato_cambio, test_regla_2_si_la_huella_cambio_no_se_registra_nada |
| Regla 3 | por docstring | 1 | test_regla_el_cierre_primero_y_dejar_sin_efecto_recibe_contrato_cambio |
| Regla 4 | por docstring | 2 | test_regla_4_si_la_constancia_no_se_puede_enviar_queda_pendiente_de_envio, test_regla_4_un_cliente_sin_correo_deja_la_constancia_para_imprimir |

### COM-ANL-SRV · Anular Resolución de Solicitud

Documento: `docs/casos_de_uso/comercial/solicitudes.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_la_solicitud_vuelve_a_pendiente_con_sus_campos_de_resolucion_vacios |
| Postcondición b | por docstring | 2 | test_post_b_la_anulacion_guarda_una_copia_de_la_resolucion_anulada, test_post_b_se_crea_la_anulacion_con_fecha_motivo_usuario_y_solicitud |
| Postcondición c | por docstring | 2 | test_post_c_el_contador_baja_en_uno_y_el_monto_a_cobrar_vuelve, test_post_c_la_anulacion_origina_el_contraasiento_de_la_indemnizacion_con_los_movimientos_invertidos |
| Postcondición d | por docstring | 2 | test_post_d_el_evento_de_bitacora_va_en_el_invernadero_de_origen_solo_si_estaba_aceptada, test_post_d_el_motivo_largo_se_recorta_en_el_evento_de_bitacora |
| Postcondición e | por docstring | 1 | test_post_e_se_notifica_al_vendedor_con_el_monto_a_cobrar_y_los_incumplimientos |
| Postcondición f | por docstring | 2 | test_post_f_el_registro_de_auditoria_nombra_el_contraasiento_y_no_se_audita_aparte, test_post_f_un_registro_de_auditoria_con_la_solicitud_la_anulacion_el_suministro_y_la_bitacora |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 2a | por docstring | 2 | test_ext_2a_otra_solicitud_aceptada_del_contrato_si_se_puede_anular, test_ext_2a_si_la_aceptacion_resolvio_el_contrato_no_se_puede_anular |
| Extensión 2b | por docstring | 1 | test_ext_2b_si_la_entrega_ya_se_cobro_con_el_descuento_hay_que_anular_primero_el_cobro |
| Extensión 2c | por docstring | 1 | test_ext_2c_si_la_indemnizacion_ya_se_reintegro_no_se_puede_anular_parcial_ni_total |
| Extensión 2d | por docstring | 2 | test_ext_2d_una_rechazada_vuelve_a_pendiente_sin_tocar_el_contador_ni_el_monto_a_cobrar, test_regla_solicitud_rechazada_vuelve_a_pendiente_sin_contraasiento |
| Extensión 3a | por docstring | 1 | test_ext_3a_el_motivo_es_obligatorio_y_de_hasta_500 |
| Extensión 5a | por docstring | 1 | test_ext_5a_si_otra_operacion_cambio_la_solicitud_no_registra_y_dice_la_situacion_actual |
| Regla «Quién anula» | ninguna | 0 |  |
| Regla «Bloqueos» | ninguna | 0 |  |
| Regla «Contraasiento» | por docstring | 1 | test_regla_si_el_ejercicio_del_original_esta_cerrado_el_contraasiento_va_al_abierto_con_la_fecha_de_hoy |
| Regla «Contador» | ninguna | 0 |  |
| Regla «Solicitud rechazada» | por docstring | 2 | test_ext_2d_una_rechazada_vuelve_a_pendiente_sin_tocar_el_contador_ni_el_monto_a_cobrar, test_regla_solicitud_rechazada_vuelve_a_pendiente_sin_contraasiento |
| Regla «Después» | por docstring | 1 | test_regla_la_solicitud_se_vuelve_a_resolver_con_todas_sus_reglas |

### COM-ASG-TRP · Asignar Transportista a Entrega

Documento: `docs/casos_de_uso/comercial/entregas.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_la_entrega_queda_asignada_al_transportista_elegido |
| Postcondición b | por docstring | 1 | test_post_b_con_la_fecha_vencida_pasa_a_hoy_con_el_aviso_de_retraso_y_el_correo_al_cliente |
| Postcondición c | por docstring | 1 | test_post_c_la_alerta_de_entrega_sin_transportista_queda_resuelta |
| Postcondición d | por docstring | 1 | test_post_d_avisa_al_transportista_nuevo_y_al_anterior |
| Postcondición e | por docstring | 1 | test_post_e_y_ext_1a_si_asigna_el_gerente_se_avisa_al_vendedor_y_si_asigna_el_vendedor_no |
| Postcondición f | por docstring | 1 | test_post_f_registra_la_auditoria_con_el_actor_el_anterior_el_nuevo_y_el_cambio_de_fecha |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | por docstring | 3 | test_ext_1a_el_vendedor_inactivo_no_recibe_aviso_y_la_asignacion_es_del_gerente, test_post_e_y_ext_1a_si_asigna_el_gerente_se_avisa_al_vendedor_y_si_asigna_el_vendedor_no, test_regla_quien_asigna_el_vendedor_del_contrato_o_el_gerente |
| Extensión 1b | por docstring | 2 | test_regla_la_campana_del_gerente_lleva_a_la_asignacion_de_esa_entrega, test_ext_d62_el_gerente_va_a_la_asignacion_de_esa_entrega |
| Extensión 3a | por docstring | 2 | test_ext_3a_una_entrega_en_curso_dice_que_no_se_reasigna_y_no_ofrece_el_formulario, test_ext_3a_una_entrega_en_curso_no_se_reasigna |
| Extensión 4a | por docstring | 4 | test_ext_4a_con_la_fecha_vencida_avisa_que_se_reprograma_para_hoy, test_ext_4a_con_la_fecha_vencida_los_candidatos_son_para_hoy_y_avisa_la_reprogramacion, test_ext_4a_confirmar_con_la_fecha_vencida_avisa_que_se_reprogramo |
| Extensión 4b | por docstring | 3 | test_ext_4b_ningun_candidato_cumple_dice_el_motivo_de_cada_uno_y_a_quien_acudir, test_ext_4b_sin_candidatos_el_boton_queda_deshabilitado_y_el_aviso_depende_del_rol, test_ext_4b_un_invernadero_sin_transportistas_lo_dice |
| Extensión 5a | por docstring | 4 | test_ext_5a_con_transportista_el_titulo_es_cambiar_y_no_ofrece_al_actual, test_ext_5a_el_transportista_anterior_inactivo_no_recibe_aviso, test_post_d_avisa_al_transportista_nuevo_y_al_anterior |
| Extensión 8a | por docstring | 3 | test_ext_8a_cada_causa_la_entrega_cambio_de_fecha_se_cancelo_o_salio_en_ruta, test_ext_8a_confirmar_una_entrega_que_cambio_vuelve_a_la_lista_con_el_mensaje, test_ext_8a_si_otra_operacion_la_asigno_la_huella_no_coincide_y_no_se_registra_nada |
| Extensión 8b | por docstring | 5 | test_ext_8b_cada_causa_se_dio_de_baja_se_traslado_o_inicio_su_ruta, test_ext_8b_confirmar_con_uno_que_ya_no_cumple_vuelve_al_paso_4_con_el_motivo, test_ext_8b_si_el_transportista_se_lleno_mientras_tanto_vuelve_a_los_candidatos |
| Extensión 9a | por docstring | 1 | test_ext_9a_el_correo_sale_despues_de_confirmar_y_si_falla_queda_pendiente_de_envio |
| Regla «Quién asigna» | por docstring | 2 | test_ext_1a_el_vendedor_inactivo_no_recibe_aviso_y_la_asignacion_es_del_gerente, test_regla_quien_asigna_el_vendedor_del_contrato_o_el_gerente |
| Regla «Entrega asignable» | por docstring | 2 | test_regla_un_retiro_no_se_asigna, test_regla_una_entrega_concretada_o_cancelada_no_se_asigna |
| Regla «Entrega en curso» | ninguna | 0 |  |
| Regla «Candidatos» | por docstring | 2 | test_regla_los_candidatos_no_incluyen_al_transportista_actual_y_cada_uno_trae_su_motivo, test_regla_los_candidatos_se_evaluan_para_la_fecha_de_busqueda_con_la_carga_del_dia |
| Regla «Contenido sin cambios» | por docstring | 1 | test_regla_el_contenido_de_la_entrega_no_cambia |
| Regla «Fecha» | ninguna | 0 |  |
| Regla «Sin quitar el transportista» | por docstring | 1 | test_regla_sin_quitar_el_transportista_es_obligatorio_y_tiene_que_ser_un_candidato |
| Regla «Alerta» | ninguna | 0 |  |
| Regla «Avisos» | ninguna | 0 |  |

### COM-ATN-ENR · Atender Entrega No Reconocida

Documento: `docs/casos_de_uso/comercial/confirmacion.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_la_alerta_queda_resuelta_con_el_resultado_y_la_descripcion, test_post_a_la_descripcion_es_obligatoria_y_de_hasta_500_caracteres |
| Postcondición b | por docstring | 6 | test_post_b_con_contador_el_aviso_va_solo_al_contador_y_no_al_vendedor_ni_al_gerente, test_post_b_el_aviso_usa_el_responsable_contable_y_no_pregunta_por_el_rol, test_post_b_la_entrega_que_llego_no_avisa_a_nadie |
| Postcondición c | por docstring | 1 | test_post_c_un_registro_de_auditoria_con_el_gerente_la_alerta_la_entrega_y_el_resultado |
| Regla 1 | por docstring | 4 | test_regla_1_la_ficha_trae_todo_lo_que_genero_la_entrega, test_regla_1_sin_envasado_ni_intentos_la_ficha_los_deja_vacios, test_regla_1_la_ficha_muestra_el_cobro_con_codigo_fecha_medio_y_monto |
| Regla 2 | por docstring | 2 | test_regla_2_cada_resultado_de_la_lista_cierra_la_alerta, test_regla_2_el_resultado_es_obligatorio_y_de_la_lista |
| Regla 3 | por docstring | 1 | test_regla_3_no_toca_la_entrega_el_stock_los_asientos_ni_los_incumplimientos |
| Regla 4 | por docstring | 1 | test_regla_4_el_producto_devuelto_no_reingresa_a_la_camara |
| Regla 5 | por docstring | 3 | test_regla_5_si_la_entrega_ya_se_cobro_y_no_llego_primero_se_anula_el_cobro, test_regla_5_un_cobro_anulado_no_impide_atender, test_regla_5_un_cobro_vigente_rechaza_no_llego |

### COM-BAJ-CLT · Baja Cliente

Documento: `docs/casos_de_uso/comercial/clientes.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_confirmar_da_de_baja_y_vuelve_a_la_ficha_con_un_aviso, test_post_a_pasa_a_inactivo_y_sus_direcciones_no_cambian |
| Postcondición b | ninguna | 0 |  |
| Postcondición c | por docstring | 1 | test_post_c_audita_la_baja_con_el_cambio_de_estado |
| Regla 1 | por docstring | 13 | test_regla_1_pendientes_del_cliente_informa_las_compra_ventas_abiertas_y_pendientes, test_regla_1_pendientes_del_cliente_informa_primero_los_suministros_vigentes, test_regla_1_con_htmx_llega_solo_la_ventana_con_su_texto_y_sin_pendientes |
| Regla 2 | ninguna | 0 |  |
| Regla 3 | por docstring | 1 | test_regla_1_la_baja_no_se_bloquea_y_los_demas_datos_no_cambian |

### COM-BAJ-VEH · Baja Vehículo

Documento: `docs/casos_de_uso/comercial/vehiculos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_queda_inactivo_y_sin_transportista_en_la_misma_escritura, test_post_a_un_vehiculo_inactivo_no_tiene_transportista |
| Postcondición b | por docstring | 2 | test_post_b_el_transportista_recibe_el_aviso_de_la_baja, test_post_b_sin_transportista_no_se_avisa_a_nadie |
| Postcondición c | por docstring | 1 | test_post_c_audita_la_baja_con_el_estado_y_el_transportista |
| Regla 1 | por docstring | 2 | test_pre_c_con_entregas_a_realizar_no_se_da_de_baja, test_pre_c_regla_1_no_se_da_de_baja_un_vehiculo_cuyo_transportista_tiene_entregas_reales |
| Regla 2 | por docstring | 1 | test_regla_2_un_vehiculo_inactivo_no_se_ofrece_para_asignarle_un_transportista |

### COM-CNC-ENT · Concretar Entrega

Documento: `docs/casos_de_uso/comercial/rutas.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_la_entrega_pasa_a_concretada_con_la_fecha_de_hoy |
| Postcondición b | por docstring | 1 | test_post_b_cada_linea_queda_con_cantidades_precio_y_monto_y_la_entrega_con_su_total |
| Postcondición c | por docstring | 1 | test_post_c_las_reservas_de_stock_pasan_a_entregada |
| Postcondición d | por docstring | 1 | test_post_d_la_partida_baja_lo_que_salio_y_se_registra_el_egreso_de_camara |
| Postcondición e | por docstring | 4 | test_post_e_la_diferencia_se_registra_como_merma_de_entrega_sin_asiento, test_post_e_la_merma_de_la_entrega_se_valoriza_con_el_costo_de_cada_origen, test_post_e_una_merma_por_cada_lote_de_origen_sumando_las_de_sus_origenes |
| Postcondición f | por docstring | 3 | test_post_f_lo_devuelto_de_un_lote_cosechado_crea_una_partida_con_la_vida_util_de_la_cosecha, test_post_f_lo_devuelto_vuelve_a_la_misma_partida_con_su_fecha_limite, test_post_f_se_dispara_la_asignacion_automatica_de_camara_despues_de_confirmar |
| Postcondición g | por docstring | 6 | test_post_g_cada_consumo_de_envase_asienta_costo_de_produccion_vendida_contra_insumos_en_stock, test_post_g_con_envasado_cada_reserva_de_insumo_queda_consumida_con_su_consumo_y_su_salida_de_stock, test_post_g_lo_devuelto_de_un_envase_no_asienta |
| Postcondición h | solo por nombre | 4 | test_post_h_si_no_hubo_venta_ni_cobro_no_hay_asiento_de_la_entrega, test_post_h_suministro_debita_deudores_contra_ventas_y_el_costo_contra_productos_terminados, test_post_h_un_detalle_rechazado_no_suma_a_ventas_ni_al_costo |
| Postcondición i | por docstring | 1 | test_post_i_se_notifica_al_vendedor_si_hubo_perdidas_o_devoluciones |
| Postcondición j | por docstring | 1 | test_post_j_y_k_el_pago_cierra_la_venta_y_se_programa_el_comprobante |
| Postcondición k | por docstring | 3 | test_post_j_y_k_el_pago_cierra_la_venta_y_se_programa_el_comprobante, test_post_k_se_envia_el_comprobante_de_venta_con_lo_cobrado_y_el_medio_de_pago, test_regla_6a_concretar_primero_y_la_cancelacion_no_cobra_dos_veces |
| Postcondición l | por docstring | 4 | test_post_l_el_correo_de_un_suministro_es_uno_solo_con_el_comprobante_y_el_enlace_de_confirmacion, test_post_l_la_concrecion_que_falla_no_deja_enlace, test_post_l_un_cliente_sin_correo_no_tiene_enlace_y_la_entrega_queda_no_confirmada |
| Postcondición m | por docstring | 1 | test_post_m_y_ext_14c_por_debajo_del_minimo_se_crea_una_sola_discrepancia_con_su_alerta |
| Postcondición n | por docstring | 2 | test_post_n_el_ultimo_periodo_finaliza_el_detalle_y_el_suministro, test_post_n_un_detalle_con_periodos_pendientes_no_se_finaliza |
| Postcondición o | por docstring | 4 | test_ext_4a_la_entrega_pasa_a_manana_sin_transportista_y_sigue_a_realizar, test_post_o_el_cliente_recibe_un_correo_con_el_motivo_y_la_nueva_fecha, test_post_o_las_reservas_de_insumo_siguen_activas_y_no_se_registra_ningun_consumo |
| Postcondición p | por docstring | 2 | test_post_p_se_audita_el_intento_fallido, test_post_p_y_q_un_solo_registro_de_auditoria_con_lo_modificado_y_lo_creado |
| Postcondición q | por docstring | 2 | test_post_p_y_q_un_solo_registro_de_auditoria_con_lo_modificado_y_lo_creado, test_post_q_el_registro_de_auditoria_nombra_los_asientos |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | por docstring | 1 | test_ext_1a_el_vendedor_concreta_un_retiro_sin_ruta_y_siempre_cobra |
| Extensión 3a | por docstring | 2 | test_ext_3a_en_un_suministro_no_se_puede_recibir_mas_de_lo_que_llego, test_ext_3a_en_un_suministro_se_recibe_una_parte_el_precio_se_recalcula_y_se_fija_el_vencimiento |
| Extensión 4a | por docstring | 3 | test_ext_4a_el_motivo_es_obligatorio_y_de_la_lista_y_la_descripcion_tiene_tope, test_ext_4a_la_entrega_pasa_a_manana_sin_transportista_y_sigue_a_realizar, test_regla_un_retiro_no_tiene_intento_fallido_y_otros_roles_no_lo_registran |
| Extensión 5a | por docstring | 1 | test_ext_5a_con_menos_plantas_de_las_planificadas_se_informa_que_la_diferencia_es_perdida |
| Extensión 5b | por docstring | 1 | test_ext_5b_una_cantidad_que_no_es_un_entero_entre_cero_y_lo_planificado_se_rechaza_por_campo |
| Extensión 7a | por docstring | 1 | test_ext_7a_el_cliente_rechaza_una_linea_no_se_cobra_y_vuelve_a_la_camara |
| Extensión 8a | por docstring | 1 | test_ext_8a_no_es_la_ultima_entrega_no_se_cobra_y_la_ultima_cobra_el_total |
| Extensión 8b | por docstring | 1 | test_ext_8b_si_todos_los_detalles_quedan_rechazados_la_venta_se_cancela_sin_cobro |
| Extensión 9a | por docstring | 3 | test_ext_9a_declarar_que_no_se_usaron_envases_no_registra_consumo_pero_avisa, test_ext_9a_sin_declarar_nada_ni_marcar_que_no_se_usaron_se_rechaza, test_ext_9a_sin_envasado_se_declaran_los_envases_usados_como_consumo_directo_y_se_avisa_al_agronomo |
| Extensión 10a | por docstring | 1 | test_ext_10a_una_cantidad_de_envases_invalida_se_rechaza_con_lo_que_se_puede_devolver |
| Extensión 10b | por docstring | 3 | test_ext_10b_con_exceso_la_devuelta_es_cero, test_ext_10b_el_exceso_se_confirma_se_consume_y_se_avisa_al_agronomo, test_ext_10b_sin_confirmar_el_exceso_no_se_registra |
| Extensión 13a | por docstring | 1 | test_ext_13a_corregir_un_dato_es_volver_a_pedir_el_resumen_con_el_dato_nuevo |
| Extensión 14a | por docstring | 3 | test_ext_14a_el_intento_de_una_entrega_que_ya_no_es_suya_o_ya_no_esta_a_realizar_se_rechaza, test_ext_14a_si_se_la_reasignaron_antes_de_registrar_no_se_registra_nada, test_ext_14a_si_ya_no_esta_a_realizar_no_se_registra_nada |
| Extensión 14b | por docstring | 1 | test_ext_14b_un_consumo_que_deja_el_stock_sin_cubrir_se_registra_igual_y_alerta_sin_avisar_al_actor |
| Extensión 14c | por docstring | 2 | test_ext_14c_aunque_la_diferencia_venga_de_un_rechazo_del_cliente_hay_discrepancia, test_ext_14c_con_la_cantidad_minima_cubierta_no_hay_discrepancia |
| Extensión 15a | por docstring | 3 | test_ext_15a_el_paso_50_reemite_el_enlace_con_un_token_nuevo_si_el_correo_no_salio, test_ext_15a_si_el_correo_falla_la_concrecion_queda_y_el_paso_50_reintenta, test_ext_15a_un_enlace_usado_o_vencido_no_se_reemite_y_una_concretada_sin_enlace_recibe_el_comprobante_sin_enlace |
| Regla «Entrega concretable» | por docstring | 2 | test_regla_solo_concreta_el_transportista_asignado_o_el_vendedor_de_un_retiro, test_regla_una_entrega_de_fecha_futura_no_se_concreta |
| Regla «Fecha real» | ninguna | 0 |  |
| Regla «Cantidades de una línea» | por docstring | 1 | test_regla_cantidades_de_una_linea_entregadas_mas_perdidas_mas_devueltas_son_las_planificadas |
| Regla «Aceptación en una compra-venta» | ninguna | 0 |  |
| Regla «Recepción en un suministro» | ninguna | 0 |  |
| Regla «Reparto entre orígenes» | por docstring | 1 | test_regla_con_un_solo_origen_no_hay_reparto |
| Regla «Costo de lo entregado, perdido o devuelto» | ninguna | 0 |  |
| Regla «Merma de entrega» | por docstring | 1 | test_post_e_una_merma_por_cada_lote_de_origen_sumando_las_de_sus_origenes |
| Regla «Lo devuelto a la cámara» | por docstring | 2 | test_regla_lo_devuelto_desde_un_lote_con_la_fecha_limite_pasada_asienta_su_vencimiento, test_regla_lo_devuelto_desde_un_lote_con_la_fecha_limite_pasada_nace_vencido |
| Regla «Precio y montos» | ninguna | 0 |  |
| Regla «Venta registrada por entrega (compra-venta)» | por docstring | 1 | test_regla_venta_registrada_por_entrega_una_sola_entrega_cobra_con_caja_en_efectivo_y_con_banco_en_los_demas_medios |
| Regla «Última entrega de una venta» | ninguna | 0 |  |
| Regla «Medio de pago» | ninguna | 0 |  |
| Regla «Asiento de la entrega» | ninguna | 0 |  |
| Regla «Estado del detalle de venta» | ninguna | 0 |  |
| Regla «Discrepancia de suministro» | por docstring | 1 | test_ext_14c_con_la_cantidad_minima_cubierta_no_hay_discrepancia |
| Regla «Retraso en un suministro» | ninguna | 0 |  |
| Regla «Cierre del suministro» | ninguna | 0 |  |
| Regla «Envases» | por docstring | 2 | test_post_g_por_defecto_la_devuelta_propuesta_es_la_reservada_menos_la_utilizada, test_regla_no_valida_contra_el_stock_y_lo_que_falta_sale_del_faltante_sin_lote |
| Regla «Entrega no realizada» | ninguna | 0 |  |
| Regla «Cantidad consumida de un envase» | ninguna | 0 |  |
| Regla «Exceso de envases» | por docstring | 1 | test_ext_10b_con_exceso_la_devuelta_es_cero |
| Regla «Envases sin envasado planificado» | ninguna | 0 |  |
| Regla «Stock de envases inconsistente» | ninguna | 0 |  |

### COM-CNF-ENT · Confirmar Entrega

Documento: `docs/casos_de_uso/comercial/confirmacion.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_d_confirmar_sin_quejas_confirma_y_deja_el_enlace_usado |
| Postcondición b | por docstring | 2 | test_post_b_el_acuse_de_no_recibi_deja_constancia_de_que_no_reconocio_la_entrega, test_post_b_h_el_acuse_lleva_el_numero_y_el_tipo_de_cada_queja |
| Postcondición c | por docstring | 2 | test_post_c_no_recibi_audita_el_motivo_y_ningun_cambio_de_valores, test_post_c_un_registro_de_auditoria_con_origen_cliente_mediante_enlace |
| Postcondición d | por docstring | 1 | test_post_a_d_confirmar_sin_quejas_confirma_y_deja_el_enlace_usado |
| Postcondición e | por docstring | 1 | test_post_e_cada_queja_nace_pendiente_con_su_tipo_su_motivo_el_cliente_y_los_detalles |
| Postcondición f | por docstring | 1 | test_post_f_g_cada_queja_genera_su_alerta_para_el_gerente_y_el_aviso_al_vendedor |
| Postcondición g | por docstring | 1 | test_post_f_g_cada_queja_genera_su_alerta_para_el_gerente_y_el_aviso_al_vendedor |
| Postcondición h | por docstring | 1 | test_post_b_h_el_acuse_lleva_el_numero_y_el_tipo_de_cada_queja |
| Postcondición i | por docstring | 1 | test_post_i_j_k_no_recibi_deja_no_confirmado_crea_la_alerta_critica_y_avisa_sin_quejas |
| Postcondición j | por docstring | 1 | test_post_i_j_k_no_recibi_deja_no_confirmado_crea_la_alerta_critica_y_avisa_sin_quejas |
| Postcondición k | por docstring | 1 | test_post_i_j_k_no_recibi_deja_no_confirmado_crea_la_alerta_critica_y_avisa_sin_quejas |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 2a | por docstring | 2 | test_ext_2a_cada_motivo_por_el_que_el_enlace_no_sirve, test_ext_2a_cada_motivo_por_el_que_la_confirmacion_no_sirve |
| Extensión 2b | por docstring | 1 | test_ext_2b_el_detalle_con_discrepancia_pendiente_se_marca_en_revision |
| Extensión 3a | solo por nombre | 4 | test_ext_3a_4a_una_queja_sin_detalles_se_rechaza, test_ext_3a_4b_el_motivo_es_obligatorio_en_estado_y_otro_pero_no_en_retraso, test_ext_3a_5a_quitar_una_queja_la_saca_del_resumen_y_el_resumen_no_escribe |
| Extensión 3a.4a | por docstring | 1 | test_ext_3a_4a_una_queja_sin_detalles_se_rechaza |
| Extensión 3a.4b | por docstring | 1 | test_ext_3a_4b_el_motivo_es_obligatorio_en_estado_y_otro_pero_no_en_retraso |
| Extensión 3a.5a | por docstring | 1 | test_ext_3a_5a_quitar_una_queja_la_saca_del_resumen_y_el_resumen_no_escribe |
| Extensión 3a.6a | por docstring | 1 | test_ext_3a_6a_con_quejas_pero_sin_agregar_ninguna_se_pide_una_o_estar_conforme |
| Extensión 3b | solo por nombre | 2 | test_ext_3b_1a_no_recibi_exige_el_motivo, test_ext_3b_2_el_resumen_de_no_recibi_trae_el_motivo |
| Extensión 3b.1a | por docstring | 1 | test_ext_3b_1a_no_recibi_exige_el_motivo |
| Extensión 4a | por docstring | 1 | test_ext_4a_cambiar_de_respuesta_descarta_las_quejas_y_el_motivo |
| Extensión 6a | por docstring | 2 | test_ext_6a_el_enlace_que_vencio_mientras_completaba_la_respuesta_no_registra_nada, test_ext_6a_un_segundo_envio_del_mismo_enlace_no_registra_nada |
| Extensión 7a | por docstring | 2 | test_ext_7a_si_el_acuse_no_sale_la_respuesta_queda_registrada_y_se_informa, test_ext_7a_sin_el_correo_del_sistema_el_acuse_no_sale_y_la_respuesta_queda |
| Extensión 8a | por docstring | 4 | test_ext_8a_el_acuse_de_no_recibi_se_reenvia_como_constancia, test_ext_8a_reenvia_el_acuse_al_correo_registrado_las_veces_que_haga_falta, test_ext_8a_si_el_envio_falla_informa_y_se_puede_volver_a_pedir |
| Regla «Enlace de confirmación» | por docstring | 1 | test_regla_el_ultimo_dia_de_la_vigencia_sirve_y_el_siguiente_no |
| Regla «Es de uso único» | ninguna | 0 |  |
| Regla «Significado de la confirmación» | ninguna | 0 |  |
| Regla «Sin confirmación tácita» | ninguna | 0 |  |
| Regla «Información visible» | ninguna | 0 |  |
| Regla «Discrepancia en revisión» | ninguna | 0 |  |
| Regla «Tipos de queja» | por docstring | 3 | test_regla_como_maximo_una_queja_por_tipo, test_regla_tipos_de_queja_con_retraso_se_ofrece_retraso, test_regla_tipos_de_queja_sin_retraso_son_estado_de_la_mercaderia_y_otro |
| Regla «Queja por retraso» | por docstring | 3 | test_regla_los_dias_de_retraso_son_fecha_de_resolucion_menos_periodo_mas_plazo, test_regla_retraso_solo_con_sus_lineas_y_solo_si_hay_retraso, test_regla_tipos_de_queja_con_retraso_se_ofrece_retraso |
| Regla «Motivo de la queja» | por docstring | 1 | test_ext_3a_4b_el_motivo_es_obligatorio_en_estado_y_otro_pero_no_en_retraso |
| Regla «Queja registrada» | ninguna | 0 |  |
| Regla «Entrega no reconocida» | ninguna | 0 |  |
| Regla «Contrato finalizado o resuelto» | por docstring | 1 | test_regla_el_contrato_finalizado_confirma_y_se_queja_igual_sin_tocar_nada_mas |
| Regla «Reenvío del acuse» | ninguna | 0 |  |

### COM-CNL-CVT · Cancelar Compra-venta

Documento: `docs/casos_de_uso/comercial/compra_venta.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_los_detalles_sin_entregar_pasan_a_cancelado_y_el_rechazado_no_cambia |
| Postcondición b | por docstring | 1 | test_post_b_las_reservas_quedan_liberadas_y_el_stock_vuelve_a_estar_libre |
| Postcondición c | por docstring | 2 | test_post_c_la_partida_nueva_y_la_liberada_de_la_camara_se_asignan_despues_de_confirmar, test_post_c_lo_cosechado_entra_a_la_camara_con_la_vida_util_de_su_cosecha_y_su_costo |
| Postcondición d | por docstring | 3 | test_post_d_avisa_al_capataz_y_al_agronomo_de_la_cosecha_y_al_transportista_de_la_entrega, test_post_d_la_alerta_de_entrega_sin_transportista_se_resuelve, test_post_d_se_cancelan_la_cosecha_y_la_entrega_pendientes_con_su_motivo_y_sus_envases |
| Postcondición e | por docstring | 1 | test_post_e_el_enlace_de_decision_de_una_venta_pendiente_queda_anulado |
| Postcondición f | por docstring | 5 | test_ext_6a_con_una_entrega_concretada_real_se_cancela_lo_pendiente_y_se_cobra_lo_entregado, test_post_f_el_cobro_en_efectivo_asienta_caja_contra_deudores_por_lo_cobrado, test_post_f_el_cobro_es_un_pago_de_compra_venta_por_lo_entregado_con_el_medio_elegido |
| Postcondición g | por docstring | 5 | test_ext_6a_el_comprobante_de_cancelacion_muestra_el_cobro_de_lo_entregado, test_post_g_con_el_correo_configurado_el_aviso_dice_a_quien_se_envio_el_comprobante, test_post_g_el_comprobante_de_cancelacion_sale_despues_de_confirmar |
| Postcondición h | por docstring | 2 | test_ext_6a_si_cancela_el_gerente_el_aviso_al_vendedor_dice_lo_que_se_cobro, test_post_h_si_cancela_el_gerente_se_avisa_al_vendedor_y_si_cancela_el_vendedor_no |
| Postcondición i | por docstring | 3 | test_ext_6a_la_auditoria_incluye_el_pago_y_el_paso_de_la_venta_a_concretada, test_post_i_el_registro_de_auditoria_nombra_el_asiento_del_cobro, test_post_i_registra_una_auditoria_con_el_motivo_los_estados_y_lo_deshecho |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | por docstring | 3 | test_ext_1a_una_venta_de_dos_invernaderos_cancela_las_dos_entregas, test_post_h_si_cancela_el_gerente_se_avisa_al_vendedor_y_si_cancela_el_vendedor_no, test_regla_quien_cancela_el_vendedor_del_contrato_o_el_gerente |
| Extensión 4a | por docstring | 2 | test_ext_4a_con_una_entrega_en_curso_avisa_y_no_deja_seguir, test_ext_4a_con_una_entrega_en_curso_no_se_puede_cancelar |
| Extensión 6a | por docstring | 16 | test_ext_6a_con_una_entrega_concretada_real_se_cancela_lo_pendiente_y_se_cobra_lo_entregado, test_ext_6a_con_una_entrega_concretada_ya_no_se_rechaza_pide_el_medio_de_pago_para_cobrar_lo_entregado, test_ext_6a_confirmar_sin_medio_vuelve_a_la_pantalla_con_el_error_y_no_cobra |
| Extensión 6b | por docstring | 2 | test_ext_6b_una_entrega_de_retiro_se_cancela_igual_sin_transportista_que_avisar, test_regla_la_entrega_de_retiro_se_cancela_sin_transportista_que_avisar |
| Extensión 8a | por docstring | 5 | test_ext_8a_cada_causa_una_entrega_se_cancelo_o_se_concreto_o_paso_a_estar_en_curso, test_ext_8a_si_la_venta_cambio_de_estado_no_se_registra_nada, test_ext_8a_si_la_venta_cambio_vuelve_al_paso_4_con_el_mensaje |
| Extensión 8b | por docstring | 1 | test_ext_8b_si_una_cosecha_se_concreto_en_otra_operacion_vuelve_al_paso_4 |
| Extensión 9a | por docstring | 1 | test_ext_9a_si_el_correo_falla_la_cancelacion_sigue_registrada_y_el_comprobante_queda_pendiente |
| Regla «Quién cancela» | solo por nombre | 1 | test_regla_quien_cancela_el_vendedor_del_contrato_o_el_gerente |
| Regla «Venta cancelable» | solo por nombre | 1 | test_regla_venta_cancelable_una_concretada_o_cancelada_no_se_cancela |
| Regla «Detalles afectados» | por docstring | 1 | test_regla_detalles_afectados_el_pendiente_de_decision_tambien_se_cancela |
| Regla «Reservas y cámara» | ninguna | 0 |  |
| Regla «Envases» | ninguna | 0 |  |
| Regla «Cobro de lo entregado» | solo por nombre | 1 | test_regla_cobro_de_lo_entregado_cada_medio_de_la_lista_se_admite |
| Regla «Asientos» | por docstring | 1 | test_ext_6a_sin_entregas_concretadas_la_venta_sigue_quedando_cancelada_y_sin_pago |
| Regla «Motivo» | solo por nombre | 1 | test_regla_motivo_obligatorio_de_su_lista_y_descripcion_de_hasta_300 |
| Regla «Venta que el cliente nunca retira» | ninguna | 0 |  |

### COM-CNS-CLT · Consultar Cliente

Documento: `docs/casos_de_uso/comercial/clientes.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_consultar_no_registra_ningun_cambio |
| Regla 1 | por docstring | 9 | test_regla_1_busca_y_filtra_por_estado, test_regla_1_la_lista_muestra_cliente_cuit_con_guiones_contacto_y_direcciones, test_regla_1_los_filtros_son_un_formulario_get_sin_triggers_al_tipear |
| Regla 2 | por docstring | 7 | test_regla_2_la_ficha_muestra_las_compra_ventas_del_alcance, test_regla_2_la_ficha_muestra_los_suministros_del_alcance_junto_a_las_compra_ventas, test_regla_2_la_ficha_muestra_datos_y_direcciones_y_no_inventa_tarjetas |
| Regla 3 | por docstring | 6 | test_pre_a_las_acciones_del_gerente_en_un_inactivo_son_modificar_y_reactivar, test_regla_3_de_baj_el_vendedor_no_ve_la_baja, test_regla_3_el_gerente_y_el_vendedor_activos_ven_la_ficha_otros_no |

### COM-CNS-CVT · Consultar Compra-venta

Documento: `docs/casos_de_uso/comercial/compra_venta.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_es_una_consulta_no_modifica_datos_ni_audita |
| Regla 1 | por docstring | 4 | test_regla_1_el_vendedor_ve_solo_las_suyas_y_el_gerente_todas, test_regla_1_otro_rol_o_cuenta_inactiva_recibe_permission_denied, test_regla_1_una_ficha_fuera_del_alcance_da_403_con_mensaje_y_un_id_inexistente_404 |
| Regla 2 | por docstring | 4 | test_regla_2_el_filtro_de_vendedor_es_solo_del_gerente, test_regla_2_filtra_por_cliente_y_por_estado, test_regla_2_filtra_por_rango_de_fecha_pactada_o_de_realizacion |
| Regla 3 | por docstring | 5 | test_regla_3_el_monto_es_estimado_si_esta_abierta_y_final_si_esta_concretada_o_cancelada, test_regla_3_la_lista_hace_las_mismas_consultas_con_1_y_con_10_ventas, test_regla_3_la_lista_se_pagina_de_a_50 |
| Regla 4 | por docstring | 3 | test_regla_4_la_ficha_de_un_retiro_dice_el_invernadero_con_su_direccion, test_regla_4_la_ficha_trae_cliente_vendedor_destino_fechas_y_detalles_con_subtotal, test_regla_4_cns_cvt_la_ficha_de_la_compra_venta_lista_sus_entregas |
| Regla 5 | por docstring | 2 | test_regla_la_ficha_ofrece_el_boton_solo_con_la_venta_abierta_o_pendiente_y_ningun_boton_lleva_a_un_403, test_regla_5_desde_la_ficha_se_va_al_cliente_y_se_reenvia_solo_un_comprobante_pendiente |

### COM-CNS-EST · Consultar Estadísticas Comerciales

Documento: `docs/casos_de_uso/comercial/estadisticas.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Regla 1 | por docstring | 9 | test_regla_1_el_gerente_filtra_por_vendedor, test_regla_1_el_gerente_no_filtra_por_un_vendedor_sin_contratos, test_regla_1_el_vendedor_no_filtra_por_vendedor |
| Regla 2 | por docstring | 16 | test_regla_2_cada_indicador_usa_su_fecha_y_el_filtro_de_invernadero_acota_las_entregas, test_regla_2_con_un_mes_elegido_las_fechas_del_formulario_no_cuentan, test_regla_2_el_gerente_elige_entre_todos_los_invernaderos |
| Regla 3 | por docstring | 8 | test_regla_3_a_5_el_mes_lo_define_el_parametro_hoy, test_regla_3_a_5_resultados_del_mes_son_los_del_mes_en_curso_del_vendedor, test_regla_3_cuenta_por_fecha_de_concrecion_y_solo_entregas_concretadas |
| Regla 4 | por docstring | 8 | test_regla_4_a_tiempo_es_en_la_fecha_prometida_o_antes_y_con_retraso_las_demas, test_regla_4_cuenta_solo_entregas_concretadas_en_el_periodo, test_regla_4_en_un_suministro_la_fecha_prometida_es_la_menor_de_las_lineas |
| Regla 5 | por docstring | 6 | test_regla_5_cuenta_por_fecha_de_resolucion_y_no_por_fecha_de_la_solicitud, test_regla_5_respeta_el_alcance_y_el_invernadero, test_regla_5_solo_cuentan_las_aceptadas |
| Regla 6 | por docstring | 8 | test_regla_6_coincide_con_estado_de_pago_y_monto_a_cobrar, test_regla_6_es_una_foto_a_hoy_y_no_depende_del_periodo, test_regla_6_respeta_el_alcance_y_el_invernadero |
| Regla 7 | por docstring | 7 | test_regla_7_cancelados_son_los_detalles_cancelados_de_ventas_canceladas_en_el_periodo, test_regla_7_cuenta_los_detalles_que_pasaron_a_pendiente_de_decision_en_el_periodo, test_regla_7_el_invernadero_de_un_detalle_es_el_de_sus_reservas |
| Regla 8 | por docstring | 5 | test_regla_8_a_igualdad_de_monto_ordena_por_nombre, test_regla_8_cuenta_las_entregas_de_cada_cliente_y_suma_sus_montos, test_regla_8_los_diez_clientes_con_mas_ventas_con_entregas_y_porcentaje |
| Regla 9 | ninguna | 0 |  |
| Regla 10 | por docstring | 3 | test_regla_10_cada_cliente_lleva_a_sus_contratos, test_regla_10_cada_indicador_lleva_a_su_consulta_con_el_mismo_filtro, test_regla_4_los_enlaces_de_cada_indicador_los_abre_el_gerente |
| Regla 11 | por docstring | 2 | test_regla_11_la_fecha_actual_es_la_de_la_zona_del_sistema, test_regla_11_los_dias_se_toman_en_la_zona_horaria_de_argentina |

### COM-CNS-SRV · Consultar Solicitudes de Revisión

Documento: `docs/casos_de_uso/comercial/solicitudes.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | ninguna | 0 |  |
| Regla 1 | por docstring | 4 | test_regla_1_el_gerente_ve_todas_y_el_vendedor_solo_las_de_sus_contratos, test_regla_1_el_vendedor_no_abre_la_ficha_de_una_solicitud_ajena, test_regla_1_los_demas_roles_y_las_cuentas_inactivas_no_consultan |
| Regla 2 | por docstring | 3 | test_regla_2_filtra_por_cliente_contrato_fechas_y_vendedor, test_regla_2_filtra_por_tipo_y_por_estado, test_regla_2_los_filtros_se_leen_de_la_url |
| Regla 3 | por docstring | 3 | test_regla_3_la_ficha_trae_la_entrega_las_cantidades_el_monto_y_el_estado_de_pago, test_regla_3_la_fila_trae_tipo_entrega_contrato_cliente_fechas_cantidad_e_indemnizacion, test_regla_3_una_queja_por_estado_trae_su_tope_y_una_por_retraso_los_dias |
| Regla 4 | por docstring | 3 | test_regla_3_una_queja_por_estado_trae_su_tope_y_una_por_retraso_los_dias, test_regla_4_una_pendiente_le_dice_al_vendedor_que_la_evalua_el_gerente, test_el_grupo_solicitudes_del_panel_es_solo_del_gerente_y_lleva_a_la_lista_filtrada |
| Regla 5 | por docstring | 2 | test_regla_5_una_rechazada_no_cuenta_como_incumplimiento, test_regla_5_una_resuelta_trae_la_decision_el_gerente_la_fecha_las_observaciones_y_el_descuento |
| Regla 6 | por docstring | 2 | test_regla_6_la_pestana_busca_por_el_numero_de_la_solicitud, test_regla_7_con_el_contrato_vencido_o_resuelto_la_vista_previa_dice_historial |
| Regla 7 | por docstring | 2 | test_regla_4_una_pendiente_le_dice_al_vendedor_que_la_evalua_el_gerente, test_regla_7_con_el_contrato_vencido_o_resuelto_la_vista_previa_dice_historial |

### COM-CNS-SUM · Consultar Suministro

Documento: `docs/casos_de_uso/comercial/suministro.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | ninguna | 0 |  |
| Regla 1 | por docstring | 5 | test_regla_1_el_vendedor_ve_solo_sus_suministros_y_el_gerente_todos, test_regla_1_la_ficha_fuera_del_alcance_es_403_y_un_id_que_no_existe_es_404, test_regla_1_los_demas_roles_y_las_cuentas_inactivas_no_consultan |
| Regla 2 | por docstring | 7 | test_regla_2_el_vendedor_solo_lo_filtra_el_gerente, test_regla_2_filtra_por_cliente_por_id_y_por_texto, test_regla_2_filtra_por_estado |
| Regla 3 | por docstring | 4 | test_regla_3_cada_fila_trae_los_detalles_vigentes_y_los_incumplimientos_frente_a_los_tolerados, test_regla_3_el_listado_se_pagina_de_a_50, test_regla_3_ordena_por_fecha_de_realizacion_y_numero_descendentes |
| Regla 4 | por docstring | 2 | test_regla_4_la_ficha_trae_los_datos_del_contrato_y_su_clausula_del_suministrado, test_regla_4_un_contrato_resuelto_muestra_su_fecha_de_resolucion |
| Regla 5 | por docstring | 5 | test_regla_5_cada_detalle_va_en_una_linea_con_su_precio_vigente_hoy_y_su_clausula, test_regla_5_el_historial_sale_de_una_modificacion_real, test_regla_5_el_historial_trae_cada_tramo_con_sus_fechas_del_mas_viejo_al_mas_nuevo |
| Regla 6 | por docstring | 16 | test_regla_6_cada_fila_trae_la_variedad_la_cantidad_y_el_precio_de_ese_periodo, test_regla_6_con_cantidad_sin_cubrir_calculada_manda_el_calculo, test_regla_6_el_calendario_completo_respeta_el_alcance |
| Regla 7 | por docstring | 4 | test_la_ficha_del_suministro_dice_el_estado_de_pago_y_ofrece_registrar_cobro, test_regla_7_la_ficha_del_suministro_dice_pagada_con_el_cobro_saldada_en_mora_con_los_dias_o_pendiente, test_regla_7_cns_sum_la_ficha_del_suministro_lista_sus_entregas_con_su_confirmacion |
| Regla 8 | por docstring | 3 | test_regla_8_de_cns_sum_la_ficha_del_suministro_lista_sus_solicitudes_de_la_mas_reciente_a_la_mas_antigua, test_regla_la_ficha_del_suministro_muestra_entregado_monto_vencimiento_estado_de_pago_y_discrepancias, test_la_ficha_del_suministro_trae_la_seccion_solicitudes_de_revision |
| Regla 9 | por docstring | 2 | test_regla_9_el_aviso_de_limite_de_la_ficha, test_regla_9_la_marca_al_limite_cuando_queda_un_tolerado_o_ya_se_usaron_todos |
| Regla 10 | por docstring | 11 | test_la_ficha_del_suministro_dice_el_estado_de_pago_y_ofrece_registrar_cobro, test_regla_10_con_la_rescision_acordada_solo_el_gerente_puede_dejarla_sin_efecto, test_regla_10_el_gerente_de_un_suministro_vigente_modifica_y_rescinde |

### COM-CNS-VEH · Consultar Vehículo

Documento: `docs/casos_de_uso/comercial/vehiculos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_consultar_no_registra_ningun_cambio |
| Regla 1 | por docstring | 9 | test_regla_1_busca_por_nombre_o_apellido_del_transportista, test_regla_1_busca_por_patente_sin_importar_como_se_escriba, test_regla_1_busca_por_tipo |
| Regla 2 | por docstring | 6 | test_regla_2_cada_fila_trae_el_invernadero_y_la_situacion, test_regla_2_la_ficha_de_un_vehiculo_en_ruta_y_la_de_uno_sin_transportista, test_regla_2_la_ficha_muestra_los_datos_el_transportista_y_su_invernadero |

### COM-DCD-FLT · Decidir Faltante

Documento: `docs/casos_de_uso/comercial/faltante.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_todos_los_detalles_pendientes_quedan_decididos_3b |
| Postcondición b | por docstring | 1 | test_post_b_el_enlace_queda_usado_y_no_admite_otro_envio |
| Postcondición c | por docstring | 1 | test_post_c_la_venta_pasa_a_abierta_si_queda_un_detalle_no_rechazado_y_a_cancelada_si_no |
| Postcondición d | por docstring | 1 | test_post_d_se_notifica_al_vendedor_la_decision_de_cada_detalle |
| Postcondición e | por docstring | 1 | test_post_e_el_acuse_al_cliente_sale_despues_de_confirmar_con_la_decision_y_el_monto |
| Postcondición f | por docstring | 1 | test_post_f_un_registro_de_auditoria_con_origen_cliente_mediante_enlace |
| Postcondición g | por docstring | 1 | test_post_g_h_lo_aceptado_queda_confirmado_con_la_disponible_y_sus_reservas_no_cambian |
| Postcondición h | por docstring | 1 | test_post_g_h_lo_aceptado_queda_confirmado_con_la_disponible_y_sus_reservas_no_cambian |
| Postcondición i | por docstring | 1 | test_post_i_lo_rechazado_queda_rechazado_y_sus_reservas_pasan_a_liberada |
| Postcondición j | por docstring | 2 | test_regla_con_avisar_se_avisa_al_capataz_y_al_agronomo_y_sin_avisar_a_nadie, test_post_j_la_cosecha_a_realizar_se_cancela_y_se_avisa_al_capataz_y_al_agronomo |
| Postcondición k | por docstring | 2 | test_post_k_cada_linea_ya_cosechada_vuelve_a_la_camara_como_partida_de_rechazo, test_post_k_un_rechazo_con_la_cosecha_a_realizar_no_crea_partidas |
| Postcondición l | por docstring | 1 | test_post_l_se_programa_la_asignacion_de_camara_despues_de_confirmar |
| Postcondición m | ninguna | 0 |  |
| Extensión *a | por docstring | 1 | test_ext_asterisco_a_abandonar_antes_de_confirmar_no_registra_nada |
| Extensión *b | por docstring | 1 | test_ext_asterisco_b_si_el_registro_falla_se_revierte_todo |
| Extensión 1a | por docstring | 11 | test_ext_1a_2_las_ventas_que_el_vendedor_puede_decidir_y_1a_2a_sin_ninguna, test_ext_1a_con_el_correo_sin_enviar_el_vendedor_tambien_puede, test_ext_1a_con_el_enlace_vencido_el_vendedor_decide_y_el_enlace_vencido_se_anula |
| Extensión 1a.2a | por docstring | 2 | test_ext_1a_2_las_ventas_que_el_vendedor_puede_decidir_y_1a_2a_sin_ninguna, test_ext_1a_2a_sin_ventas_para_decidir_lo_dice |
| Extensión 2a | por docstring | 4 | test_ext_2a_con_la_venta_cancelada_o_sin_pendientes_el_enlace_no_sirve, test_ext_2a_el_enlace_que_no_sirve_da_el_motivo, test_ext_2a_cada_motivo_por_el_que_el_enlace_no_sirve |
| Extensión 2b | por docstring | 2 | test_ext_2b_con_disponible_cero_solo_se_puede_rechazar, test_ext_2b_con_disponible_cero_solo_se_ofrece_no_recibir |
| Extensión 3a | por docstring | 1 | test_ext_3a_el_resumen_de_un_rechazo_dice_que_la_compra_queda_cancelada |
| Extensión 3b | por docstring | 2 | test_ext_3b_el_resumen_de_varios_detalles_suma_los_aceptados_y_los_no_pendientes, test_post_a_todos_los_detalles_pendientes_quedan_decididos_3b |
| Extensión 4a | por docstring | 2 | test_ext_4a_faltan_decisiones_de_algun_detalle, test_ext_4a_sin_elegir_vuelve_con_el_error_junto_al_producto |
| Extensión 4b | por docstring | 1 | test_ext_4b_cambiar_la_decision_antes_de_confirmar_no_guarda_nada |
| Extensión 6a | por docstring | 3 | test_ext_6a_el_enlace_dejo_de_servir_al_registrar, test_ext_6a_un_detalle_ya_no_esta_pendiente, test_ext_6a_si_el_enlace_vence_mientras_decide_termina_con_el_contacto |
| Extensión 6b | por docstring | 2 | test_ext_6b_la_cantidad_disponible_cambio_al_registrar, test_ext_6b_si_la_cantidad_cambio_antes_de_ver_el_resumen_avisa_y_pide_volver_a_elegir |
| Extensión 7a | ninguna | 0 |  |
| Extensión 8a | por docstring | 1 | test_ext_8a_si_el_acuse_falla_la_decision_sigue_registrada |
| Regla «Detalle pendiente de decisión» | ninguna | 0 |  |
| Regla «Cantidad disponible» | ninguna | 0 |  |
| Regla «Enlace de decisión» | ninguna | 0 |  |
| Regla «Opciones del cliente» | ninguna | 0 |  |
| Regla «Aceptación» | ninguna | 0 |  |
| Regla «Rechazo» | ninguna | 0 |  |
| Regla «Partida de cámara por rechazo» | ninguna | 0 |  |
| Regla «Estado de la venta» | ninguna | 0 |  |
| Regla «Entrega» | ninguna | 0 |  |
| Regla «Quién decide» | por docstring | 3 | test_ext_1a_el_gerente_no_registra_la_decision, test_ext_1a_si_el_cliente_todavia_puede_decidir_el_vendedor_no_puede, test_ext_1a_una_venta_que_el_cliente_todavia_puede_decidir_vuelve_a_la_ficha_con_aviso |
| Regla «Vencimiento sin respuesta» | ninguna | 0 |  |
| Regla «Avisos» | ninguna | 0 |  |
| Regla «Sin contabilidad» | ninguna | 0 |  |
| Regla «Cliente dado de baja» | ninguna | 0 |  |

### COM-EVL-DSC · Evaluar Discrepancia

Documento: `docs/casos_de_uso/comercial/solicitudes.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_la_discrepancia_queda_aceptada_con_fecha_gerente_y_observaciones |
| Postcondición b | por docstring | 1 | test_post_b_la_alerta_de_la_discrepancia_queda_resuelta |
| Postcondición c | por docstring | 1 | test_post_c_se_guarda_el_monto_de_la_indemnizacion_y_el_de_cada_linea |
| Postcondición d | por docstring | 1 | test_post_d_el_contrato_suma_un_incumplimiento_una_sola_vez_aunque_tenga_varias_lineas |
| Postcondición e | por docstring | 1 | test_post_e_sin_pagar_la_indemnizacion_va_contra_deudores_por_ventas |
| Postcondición f | por docstring | 2 | test_post_f_la_descripcion_del_evento_no_pasa_de_500_caracteres, test_post_f_registra_el_evento_en_la_bitacora_del_invernadero_de_origen |
| Postcondición g | por docstring | 1 | test_post_g_el_cliente_recibe_el_comprobante_y_el_vendedor_el_aviso |
| Postcondición h | por docstring | 1 | test_post_h_despues_de_confirmar_se_llama_a_resolver_si_corresponde |
| Postcondición i | por docstring | 1 | test_regla_una_discrepancia_rechazada_no_asienta_y_no_falla |
| Postcondición j | por docstring | 1 | test_post_j_y_k_un_registro_de_auditoria_con_los_cambios_y_los_afectados |
| Postcondición k | por docstring | 2 | test_post_j_y_k_un_registro_de_auditoria_con_los_cambios_y_los_afectados, test_post_k_el_registro_de_auditoria_nombra_el_asiento_y_no_se_audita_aparte |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | ninguna | 0 |  |
| Extensión 1a1 | por docstring | 1 | test_ext_1a1_y_3a_una_discrepancia_ya_resuelta_informa_la_decision_el_gerente_y_la_fecha |
| Extensión 3a | por docstring | 1 | test_ext_1a1_y_3a_una_discrepancia_ya_resuelta_informa_la_decision_el_gerente_y_la_fecha |
| Extensión 5a | por docstring | 2 | test_ext_5a_el_cliente_recibe_el_aviso_de_que_no_fue_reconocida_con_las_observaciones, test_ext_5a_rechaza_sin_indemnizacion_ni_cambios_en_el_contrato |
| Extensión 5b | por docstring | 1 | test_ext_5b_rechazar_sin_observaciones_las_pide |
| Extensión 6a | por docstring | 2 | test_ext_6a_con_la_entrega_pagada_el_asiento_va_contra_caja_o_banco_segun_el_medio_de_reintegro, test_ext_6a_con_la_entrega_pagada_todo_se_reintegra_con_el_medio_elegido |
| Extensión 6b | por docstring | 2 | test_ext_6b_si_se_superan_los_tolerados_el_resumen_lo_advierte_y_se_dispara_la_resolucion, test_ext_6b_sin_superar_los_tolerados_no_se_advierte |
| Extensión 6c | por docstring | 1 | test_ext_6c_con_el_contrato_finalizado_resuelto_o_rescindido_se_registra_como_historial |
| Extensión 7a | por docstring | 1 | test_ext_7a_el_resumen_no_escribe_y_se_puede_pedir_de_nuevo_con_otra_decision |
| Extensión 8a | por docstring | 1 | test_ext_8a_al_registrar_ya_no_esta_pendiente_no_registra_nada |
| Extensión 8b | por docstring | 3 | test_ext_8b_otra_aceptacion_de_la_misma_entrega_cambia_el_monto_a_cobrar, test_ext_8b_si_cambio_un_dato_de_la_huella_no_registra_y_dice_que_cambio, test_ext_8b_un_cobro_o_el_estado_de_pago_cambian_la_huella |
| Extensión 9a | por docstring | 4 | test_ext_9a_el_vendedor_inactivo_no_recibe_aviso, test_ext_9a_si_el_correo_falla_la_resolucion_permanece_y_el_aviso_queda_pendiente, test_ext_9a_sin_el_correo_del_sistema_el_aviso_queda_pendiente_sin_intentar |
| Regla «Discrepancia evaluable» | ninguna | 0 |  |
| Regla «Una discrepancia por entrega» | ninguna | 0 |  |
| Regla «Estados de una solicitud de revisión» | ninguna | 0 |  |
| Regla «Origen de la discrepancia» | ninguna | 0 |  |
| Regla «Observaciones» | solo por nombre | 1 | test_regla_observaciones_largas_y_decision_obligatoria |
| Regla «Decisión total» | por docstring | 1 | test_regla_decision_total_no_admite_un_monto_en_una_discrepancia |
| Regla «Monto de la indemnización» | por docstring | 3 | test_regla_el_monto_se_guarda_y_no_cambia_aunque_cambie_despues_la_clausula, test_regla_la_indemnizacion_usa_la_clausula_vigente_al_aceptar, test_regla_monto_de_la_indemnizacion_ejemplo_de_la_regla |
| Regla «Aplicación de la indemnización» | ninguna | 0 |  |
| Regla «Asiento de la indemnización» | ninguna | 0 |  |
| Regla «Cantidad de incumplimientos» | por docstring | 1 | test_regla_solo_se_registra_en_bitacora_y_cuenta_al_aceptar |
| Regla «Resolución del contrato» | ninguna | 0 |  |
| Regla «Bitácora» | por docstring | 1 | test_regla_solo_se_registra_en_bitacora_y_cuenta_al_aceptar |
| Regla «Avisos» | ninguna | 0 |  |

### COM-FIN-RUT · Finalizar Ruta

Documento: `docs/casos_de_uso/comercial/rutas.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_el_vehiculo_deja_de_estar_en_ruta_y_conserva_la_fecha_de_inicio |
| Postcondición b | por docstring | 1 | test_post_b_las_entregas_con_intento_fallido_siguen_a_realizar_para_manana_sin_transportista |
| Postcondición c | por docstring | 1 | test_post_c_se_audita_el_fin_de_ruta_con_los_intentos_fallidos |
| Regla 1 | por docstring | 3 | test_regla_1_con_entregas_a_realizar_de_la_ruta_no_se_finaliza_y_se_las_muestra, test_regla_1_la_pendiente_de_otro_transportista_no_impide_finalizar, test_ext_finalizar_con_pendientes_muestra_cada_una_con_concretar_e_intento_fallido |
| Regla 2 | por docstring | 1 | test_regla_2_el_intento_fallido_registrado_desde_aca_saca_la_entrega_de_la_ruta_y_deja_finalizar |
| Regla 3 | por docstring | 2 | test_post_a_el_vehiculo_deja_de_estar_en_ruta_y_conserva_la_fecha_de_inicio, test_regla_3_finalizar_y_volver_a_iniciar_el_mismo_dia |
| Regla 4 | por docstring | 1 | test_regla_4_la_ruta_de_ayer_vencio_sola_y_no_se_finaliza |
| Regla 5 | por docstring | 1 | test_regla_5_solo_el_transportista_finaliza_su_ruta |

### COM-INI-RUT · Iniciar Ruta

Documento: `docs/casos_de_uso/comercial/rutas.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_el_vehiculo_queda_en_ruta_con_la_fecha_de_hoy |
| Postcondición b | por docstring | 1 | test_post_b_las_entregas_y_sus_reservas_no_cambian |
| Postcondición c | por docstring | 1 | test_post_c_se_audita_con_el_vehiculo_y_los_cambios |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | por docstring | 1 | test_ext_1a_sin_vehiculo_o_con_el_vehiculo_inactivo_no_hay_ruta |
| Extensión 1b | por docstring | 1 | test_ext_1b_con_la_ruta_de_hoy_iniciada_se_ofrece_concretar_y_no_se_vuelve_a_iniciar |
| Extensión 1c | por docstring | 1 | test_ext_1c_una_ruta_de_un_dia_anterior_ya_no_esta_vigente_y_se_reemplaza |
| Extensión 2a | por docstring | 1 | test_ext_2a_sin_entregas_se_informa_la_proxima_fecha_y_no_se_inicia |
| Extensión 2b | por docstring | 1 | test_ext_2b_las_demoradas_van_primero_con_sus_dias_de_retraso |
| Extensión 2c | por docstring | 1 | test_ext_2c_las_entregas_sin_envasado_se_senalan |
| Extensión 5a | por docstring | 1 | test_ext_5a_si_la_inicio_otro_dispositivo_no_se_registra_nada |
| Extensión 5b | por docstring | 1 | test_ext_5b_si_el_vehiculo_dejo_de_ser_suyo_no_se_registra_nada |
| Extensión 5c | por docstring | 1 | test_ext_5c_si_las_entregas_cambiaron_se_informa_lo_agregado_y_lo_quitado |
| Extensión 5d | por docstring | 1 | test_ext_5d_si_ya_no_le_queda_ninguna_entrega_no_se_inicia |
| Regla «Quién lo ejecuta» | por docstring | 1 | test_regla_solo_el_transportista_inicia_su_ruta |
| Regla «Vehículo de la ruta» | ninguna | 0 |  |
| Regla «Entregas de la ruta» | por docstring | 1 | test_regla_entregas_de_la_ruta_solo_las_con_envio_a_realizar_propias_y_de_hoy_o_antes |
| Regla «La ruta lleva todas sus entregas» | ninguna | 0 |  |
| Regla «Al menos una entrega» | ninguna | 0 |  |
| Regla «Ruta del día» | ninguna | 0 |  |
| Regla «Más de una ruta en el día» | por docstring | 1 | test_regla_mas_de_una_ruta_en_el_dia_despues_de_finalizar |
| Regla «Peso de la ruta» | por docstring | 1 | test_regla_el_peso_de_la_ruta_suma_el_de_todas_sus_entregas |
| Regla «Iniciar no descuenta envases» | ninguna | 0 |  |
| Regla «Entregas sin envasado» | ninguna | 0 |  |
| Regla «Entregas en curso» | por docstring | 1 | test_d66_11_con_la_ruta_iniciada_la_entrega_esta_en_curso_para_las_demas_operaciones |
| Regla «Orden de presentación» | por docstring | 1 | test_ext_2b_las_demoradas_van_primero_con_sus_dias_de_retraso |

### COM-MOD-CLT · Modificar Cliente

Documento: `docs/casos_de_uso/comercial/clientes.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_sin_cambios_no_audita_y_vuelve_a_la_ficha, test_post_a_actualiza_los_datos_indicados |
| Postcondición b | por docstring | 1 | test_post_b_agrega_una_direccion_activa |
| Postcondición c | por docstring | 5 | test_post_c_corrige_una_direccion, test_post_c_corregir_una_direccion_a_otra_igual_a_una_activa_se_rechaza, test_post_c_corrige_en_el_lugar_una_direccion_que_nada_usa |
| Postcondición d | por docstring | 1 | test_regla_4_una_direccion_en_uso_se_corrige_creando_otra_y_la_anterior_queda_inactiva |
| Postcondición e | por docstring | 5 | test_post_e_desactivar_gana_a_la_correccion_que_el_formulario_manda_siempre, test_regla_6_una_direccion_inactiva_se_muestra_con_su_marca_sin_acciones, test_post_e_desactiva_una_direccion_y_no_se_reactiva |
| Postcondición f | por docstring | 1 | test_post_f_audita_con_el_cliente_y_los_cambios_antes_y_despues |
| Regla 1 | por docstring | 1 | test_regla_1_los_datos_siguen_las_reglas_del_alta |
| Regla 2 | por docstring | 5 | test_regla_2_contratos_vigentes_de_la_lista_cuenta_abiertas_y_pendientes_del_alcance, test_regla_2_contratos_vigentes_de_la_lista_suma_los_suministros_vigentes_del_alcance, test_regla_2_se_puede_modificar_un_inactivo_y_sigue_inactivo |
| Regla 3 | por docstring | 12 | test_regla_3_direcciones_en_uso_cuenta_los_detalles_de_suministro_en_cualquier_estado, test_regla_3_direcciones_en_uso_junta_las_de_compra_ventas_y_las_de_suministros, test_regla_3_impide_quitar_el_correo_si_hay_un_suministro_vigente |
| Regla 4 | por docstring | 17 | test_regla_3_modificar_la_direccion_de_un_suministro_crea_otra_y_deja_inactiva_la_anterior, test_regla_4_direcciones_en_uso_cuenta_las_compra_ventas_con_envio_en_cualquier_estado, test_regla_4_modificar_la_direccion_de_una_venta_crea_otra_y_deja_inactiva_la_anterior |
| Regla 5 | por docstring | 2 | test_ext_7a_el_enlace_a_la_modificacion_y_el_regreso_con_la_direccion_nueva, test_ext_4b_cargar_el_correo_vuelve_al_pacto_con_el_mismo_cliente_elegido |

### COM-MOD-SUM · Modificar Suministro

Documento: `docs/casos_de_uso/comercial/suministro.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 3 | test_post_a_el_sucesor_copia_la_clausula_y_lo_que_no_cambio, test_post_a_modificar_la_cantidad_finaliza_el_detalle_y_crea_el_sucesor, test_post_a_se_pueden_cambiar_periodo_precio_mecanismo_y_clausula_del_suministrante |
| Postcondición b | por docstring | 3 | test_post_b_agrega_un_detalle_vigente_con_su_clausula_y_reserva_los_periodos_de_la_ventana, test_post_b_el_precio_con_ajuste_del_detalle_nuevo_cuenta_desde_su_primera_entrega, test_post_b_sin_periodos_en_la_ventana_no_reserva_nada |
| Postcondición c | por docstring | 4 | test_post_c_con_periodos_por_entregar_el_contrato_sigue_vigente, test_post_c_sin_periodos_en_la_ventana_la_fecha_de_fin_es_la_de_la_ventana, test_post_c_terminar_los_detalles_sin_periodos_pendientes_finaliza_el_contrato |
| Postcondición d | por docstring | 1 | test_post_d_extender_la_duracion_actualiza_la_fecha_de_fin |
| Postcondición e | por docstring | 1 | test_post_e_cambia_los_tolerados_y_la_multa |
| Postcondición f | por docstring | 1 | test_post_f_cambia_la_clausula_del_suministrado_sin_tocar_lo_demas |
| Postcondición g | por docstring | 1 | test_post_g_el_gerente_cambia_el_vendedor_responsable |
| Postcondición h | por docstring | 1 | test_post_h_el_comprobante_modificado_sale_al_cliente_con_cada_cambio |
| Postcondición i | por docstring | 3 | test_post_i_si_cambio_el_vendedor_se_avisa_al_anterior_y_al_nuevo, test_post_i_si_modifico_el_gerente_el_vendedor_recibe_el_aviso, test_post_i_si_modifico_el_vendedor_nadie_recibe_el_aviso_del_gerente |
| Postcondición j | por docstring | 2 | test_post_j_los_detalles_nuevos_con_reservas_van_entre_los_afectados, test_post_j_un_registro_de_auditoria_con_los_cambios_y_los_detalles |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | solo por nombre | 2 | test_ext_1a_el_vendedor_nuevo_tiene_que_estar_activo_y_con_invernadero_activo, test_ext_1a_solo_el_gerente_cambia_el_vendedor |
| Extensión 5a | solo por nombre | 2 | test_ext_5a_la_fecha_tiene_que_ser_un_periodo_posterior_a_la_ventana, test_ext_5a_una_fecha_posterior_deja_los_periodos_intermedios_con_las_condiciones_actuales |
| Extensión 5b | solo por nombre | 6 | test_ext_5b_1_los_datos_del_detalle_nuevo_siguen_las_reglas_de_pactar, test_ext_5b_2_dos_detalles_nuevos_con_el_mismo_par_se_rechazan, test_ext_5b_2_el_par_de_un_detalle_vigente_se_rechaza_y_propone_modificarlo |
| Extensión 5c | solo por nombre | 2 | test_ext_5c_1a_con_otro_detalle_o_un_detalle_nuevo_no_equivale_a_terminar, test_ext_5c_1a_terminar_el_unico_detalle_equivale_a_terminar_el_contrato |
| Extensión 5d | solo por nombre | 6 | test_ext_5d_acortar_la_duracion_actualiza_la_fecha_de_fin_si_no_toca_la_ventana, test_ext_5d_acortar_la_duracion_finaliza_el_detalle_que_se_queda_sin_periodos, test_ext_5d_el_detalle_sin_ningun_periodo_hasta_la_nueva_fecha_de_fin_se_finaliza_con_ella |
| Extensión 5e | solo por nombre | 2 | test_ext_5e_los_tolerados_iguales_a_los_acumulados_se_aceptan, test_ext_5e_los_tolerados_menores_a_los_acumulados_se_rechazan |
| Extensión 5f | ninguna | 0 |  |
| Extensión 5g | solo por nombre | 1 | test_ext_5g_el_cliente_y_la_fecha_de_realizacion_no_se_pueden_cambiar |
| Extensión 6a | solo por nombre | 4 | test_ext_6a_el_ajuste_periodico_exige_porcentaje_y_meses, test_ext_6a_la_clausula_del_suministrado_y_la_multa_se_validan, test_ext_6a_la_lectura_informa_los_errores_por_campo_sin_lanzarlos |
| Extensión 7a | solo por nombre | 1 | test_ext_7a_sin_ningun_cambio_se_informa_y_no_se_registra_nada |
| Extensión 10a | solo por nombre | 2 | test_ext_10a_con_la_misma_propuesta_la_modificacion_se_registra, test_ext_10a_si_un_periodo_entro_en_la_ventana_no_se_registra_nada |
| Extensión 10b | solo por nombre | 3 | test_ext_10b_con_otra_modificacion_anterior_la_huella_vieja_se_rechaza, test_ext_10b_si_la_huella_cambio_no_se_registra_nada, test_ext_10b_un_contrato_que_ya_no_esta_vigente_no_se_modifica |
| Extensión 11a | solo por nombre | 1 | test_ext_11a_si_el_correo_falla_la_modificacion_queda_registrada_con_el_comprobante_pendiente |
| Regla «Quién modifica» | por docstring | 2 | test_ext_1a_solo_el_gerente_cambia_el_vendedor, test_regla_quien_modifica_el_vendedor_del_contrato_y_el_gerente |
| Regla «Desde cuándo rige un cambio» | por docstring | 1 | test_regla_desde_cuando_rige_es_el_primer_periodo_posterior_a_la_ventana |
| Regla «Detalle sucesor» | por docstring | 2 | test_garantia_lo_ya_reservado_no_cambia_y_las_reservas_siguen_con_el_detalle_anterior, test_post_a_modificar_la_cantidad_finaliza_el_detalle_y_crea_el_sucesor |
| Regla «Par (variedad, dirección)» | ninguna | 0 |  |
| Regla «Precio con ajuste periódico en el detalle nuevo» | por docstring | 2 | test_post_b_el_precio_con_ajuste_del_detalle_nuevo_cuenta_desde_su_primera_entrega, test_regla_precio_con_ajuste_el_sucesor_cuenta_los_meses_desde_su_primera_entrega |
| Regla «Terminación por mutuo acuerdo» | ninguna | 0 |  |
| Regla «Incumplimientos tolerados» | ninguna | 0 |  |
| Regla «Vencimiento de pago» | ninguna | 0 |  |
| Regla «No modificable» | ninguna | 0 |  |
| Regla «Comprobante» | ninguna | 0 |  |

### COM-MOD-VEH · Modificar Vehículo

Documento: `docs/casos_de_uso/comercial/vehiculos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_actualiza_los_datos_indicados |
| Postcondición b | por docstring | 4 | test_post_b_asignar_un_transportista_le_avisa_al_entrante, test_post_b_cambiar_el_transportista_avisa_al_entrante_y_al_saliente, test_post_b_cambiar_otros_datos_no_avisa_al_transportista |
| Postcondición c | por docstring | 3 | test_post_c_despues_de_reactivarlo_se_modifica_y_se_le_asigna_un_transportista, test_post_c_reactivar_deja_el_vehiculo_activo_y_sin_transportista, test_post_c_solo_se_reactiva_uno_inactivo_y_solo_el_gerente |
| Postcondición d | por docstring | 2 | test_post_d_audita_con_el_vehiculo_y_los_cambios_antes_y_despues, test_post_d_audita_el_cambio_de_transportista_con_las_dos_cuentas |
| Regla 1 | por docstring | 1 | test_regla_1_los_datos_siguen_las_reglas_del_alta |
| Regla 2 | por docstring | 4 | test_regla_2_carga_maxima_asignada_devuelve_cero_y_sin_fecha_en_com_01, test_regla_2_no_se_baja_la_capacidad_por_debajo_de_la_carga_asignada, test_regla_2_se_puede_bajar_hasta_la_carga_asignada_o_dejarla_igual_o_subirla |
| Regla 3 | por docstring | 3 | test_regla_3_entregas_a_realizar_devuelve_una_lista_vacia_en_com_01, test_regla_3_no_se_quita_ni_se_cambia_el_transportista_con_entregas_a_realizar, test_regla_3_si_no_cambia_el_transportista_ni_se_consulta |
| Regla 4 | por docstring | 4 | test_post_c_despues_de_reactivarlo_se_modifica_y_se_le_asigna_un_transportista, test_regla_4_de_alt_el_transportista_actual_se_conserva_aunque_su_cuenta_este_inactiva, test_regla_4_de_alt_el_transportista_nuevo_tiene_que_ser_valido_y_estar_libre |

### COM-PCT-SUM · Pactar Suministro

Documento: `docs/casos_de_uso/comercial/suministro.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_flujo_principal_pacta_el_suministro_con_su_clausula_su_detalle_y_su_reserva, test_post_a_el_numero_sale_de_la_secuencia_y_no_se_repite |
| Postcondición b | por docstring | 1 | test_flujo_principal_pacta_el_suministro_con_su_clausula_su_detalle_y_su_reserva |
| Postcondición c | por docstring | 1 | test_flujo_principal_pacta_el_suministro_con_su_clausula_su_detalle_y_su_reserva |
| Postcondición d | por docstring | 2 | test_post_d_reserva_los_periodos_de_la_ventana_y_solo_esos, test_post_d_la_reserva_de_un_periodo_lleva_el_detalle_y_la_fecha_del_periodo |
| Postcondición e | por docstring | 2 | test_post_e_cada_reserva_con_lote_tiene_su_cosecha_y_se_notifica_al_capataz_y_al_agronomo, test_post_e_un_periodo_con_lotes_programa_su_cosecha_con_el_capataz_del_invernadero |
| Postcondición f | por docstring | 2 | test_post_f_los_periodos_que_salen_de_camara_programan_su_entrega_despues_de_confirmar, test_post_f_un_periodo_cubierto_solo_con_camara_queda_lista_para_entrega_sin_cosecha |
| Postcondición g | por docstring | 1 | test_post_g_con_correo_el_comprobante_sale_y_el_suministro_queda_enviado |
| Postcondición h | por docstring | 1 | test_post_h_i_un_solo_registro_de_auditoria_con_todo_lo_creado |
| Postcondición i | por docstring | 1 | test_post_h_i_un_solo_registro_de_auditoria_con_todo_lo_creado |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | por docstring | 2 | test_ext_1a_el_gerente_elige_al_vendedor_y_queda_como_quien_lo_cargo, test_ext_1a_el_gerente_sin_vendedor_o_con_uno_invalido_es_rechazado |
| Extensión 3a | ninguna | 0 |  |
| Extensión 3a.2a | ninguna | 0 |  |
| Extensión 4a | por docstring | 1 | test_ext_4a_un_cliente_inactivo_o_inexistente_o_sin_elegir_se_rechaza |
| Extensión 4b | por docstring | 1 | test_ext_4b_un_cliente_sin_correo_no_se_puede_pactar |
| Extensión 6a | solo por nombre | 1 | test_ext_6a_cada_dato_del_contrato_fuera_de_rango_se_rechaza_en_su_campo |
| Extensión 8a | por docstring | 1 | test_ext_8a_la_direccion_tiene_que_ser_una_activa_del_cliente |
| Extensión 8b | por docstring | 3 | test_ext_8b_con_ajuste_periodico_el_formulario_muestra_los_tramos_de_precio, test_ext_8b_con_ajuste_periodico_el_porcentaje_y_los_meses_son_obligatorios_y_estan_en_rango, test_ext_8b_con_ajuste_periodico_se_guardan_el_porcentaje_y_los_meses |
| Extensión 9a | por docstring | 1 | test_ext_9a_la_primera_entrega_va_de_hoy_a_la_fecha_de_fin |
| Extensión 9b | solo por nombre | 1 | test_ext_9b_cada_dato_del_detalle_y_del_precio_fuera_de_rango_se_rechaza_en_su_campo |
| Extensión 9c | por docstring | 1 | test_ext_9c_el_contrato_no_repite_el_par_variedad_y_direccion |
| Extensión 9d | por docstring | 4 | test_ext_9d_el_formulario_advierte_la_superposicion_con_el_codigo_del_otro_contrato, test_ext_9d_no_hay_superposicion_con_otro_cliente_otro_estado_u_otra_direccion, test_ext_9d_sin_la_casilla_se_rechaza_y_con_la_casilla_se_registra |
| Extensión 9e | por docstring | 6 | test_ext_9e_cada_periodo_de_la_ventana_muestra_lo_que_hay_disponible_despues_de_los_anteriores, test_ext_9e_la_verificacion_es_acumulada_entre_los_detalles_de_la_misma_variedad, test_ext_9e_los_periodos_de_los_detalles_se_cubren_en_orden_de_fecha |
| Extensión 9f | por docstring | 1 | test_ext_9f_un_ajuste_que_nunca_se_aplica_se_advierte_sin_bloquear |
| Extensión 11a | por docstring | 1 | test_ext_11a_la_cantidad_minima_va_de_uno_a_la_cantidad_por_periodo |
| Extensión 11b | por docstring | 1 | test_ext_11b_los_plazos_y_las_indemnizaciones_del_suministrante_estan_en_rango |
| Extensión 12a | solo por nombre | 1 | test_ext_12a_sin_ningun_detalle_cargado_se_rechaza |
| Extensión 13a | solo por nombre | 3 | test_ext_13a_1a_al_cambiar_el_vendedor_se_vuelve_a_verificar_el_stock_de_la_ventana, test_ext_13a_1b_al_cambiar_el_cliente_se_descarta_la_direccion_de_cada_detalle, test_ext_13a_1c_al_cambiar_la_duracion_se_recalculan_la_fecha_de_fin_y_el_calendario |
| Extensión 13a.1a | ninguna | 0 |  |
| Extensión 13a.1b | ninguna | 0 |  |
| Extensión 13a.1c | ninguna | 0 |  |
| Extensión 14a | por docstring | 3 | test_ext_14a_si_el_stock_cambio_no_se_registra_nada_e_informa_el_maximo, test_ext_14a_si_un_periodo_de_la_ventana_queda_sin_cubrir_se_revierte_todo, test_regla_un_pacto_y_una_compra_venta_por_el_ultimo_stock_una_se_registra_y_la_otra_recibe_stock_insuficiente |
| Extensión 15a | por docstring | 3 | test_ext_15a_si_el_correo_falla_el_suministro_queda_registrado_con_el_comprobante_pendiente, test_ext_15a_si_pacto_el_gerente_el_vendedor_recibe_el_aviso_del_comprobante_pendiente, test_ext_15a_sin_el_correo_del_sistema_configurado_queda_pendiente_de_envio |
| Regla «Vendedor responsable e invernaderos habilitados» | ninguna | 0 |  |
| Regla «Correo del cliente» | ninguna | 0 |  |
| Regla «Fecha de fin» | por docstring | 1 | test_regla_fecha_de_fin_es_el_mismo_dia_del_mes_n_meses_despues |
| Regla «Datos del contrato» | ninguna | 0 |  |
| Regla «Calendario de entregas» | ninguna | 0 |  |
| Regla «Datos del detalle» | por docstring | 1 | test_ext_9a_la_primera_entrega_va_de_hoy_a_la_fecha_de_fin |
| Regla «Dirección y modalidad» | por docstring | 1 | test_ext_8a_la_direccion_tiene_que_ser_una_activa_del_cliente |
| Regla «Precio de cada entrega» | ninguna | 0 |  |
| Regla «Datos del precio» | ninguna | 0 |  |
| Regla «Cláusula del suministrado» | ninguna | 0 |  |
| Regla «Cláusula del suministrante» | por docstring | 1 | test_ext_11b_los_plazos_y_las_indemnizaciones_del_suministrante_estan_en_rango |
| Regla «Ventana de pre-reserva» | por docstring | 1 | test_post_d_reserva_los_periodos_de_la_ventana_y_solo_esos |
| Regla «Stock maduro libre para la fecha de un período» | ninguna | 0 |  |
| Regla «Cosechas automáticas» | ninguna | 0 |  |
| Regla «Suministro superpuesto» | por docstring | 1 | test_ext_9d_sin_la_casilla_se_rechaza_y_con_la_casilla_se_registra |
| Regla «Estado inicial» | ninguna | 0 |  |

### COM-PNF-ENT · Planificar Entrega

Documento: `docs/casos_de_uso/comercial/entregas.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_la_entrega_nace_sin_agronomo_con_fecha_de_creacion_de_hoy |
| Postcondición b | por docstring | 1 | test_post_b_la_linea_satisface_su_detalle_y_deja_vacios_los_datos_de_la_concrecion |
| Postcondición c | por docstring | 1 | test_post_c_se_asigna_el_transportista_y_se_le_avisa |
| Postcondición d | por docstring | 1 | test_post_d_sin_transportista_hay_alerta_para_el_gerente_y_aviso_al_vendedor |
| Postcondición e | por docstring | 1 | test_post_e_ext_2a_un_retiro_se_planifica_sin_transportista_y_avisa_al_vendedor |
| Postcondición f | por docstring | 1 | test_ext_4a_las_lineas_de_otro_detalle_se_agregan_a_la_entrega_existente_y_se_avisa |
| Postcondición g | por docstring | 2 | test_ext_3a_en_un_suministro_el_retraso_advierte_de_la_queja_o_la_indemnizacion, test_ext_3a_post_g_con_la_fecha_prometida_pasada_sale_hoy_y_avisa_el_retraso |
| Postcondición h | por docstring | 4 | test_post_h_cada_entrega_nueva_avisa_una_vez_y_planificar_dos_veces_no_repite_el_aviso, test_post_h_el_agronomo_recibe_planifica_el_envasado_al_crearse_la_entrega, test_post_h_el_paso_50_que_planifica_una_venta_pendiente_tambien_avisa_el_envasado |
| Postcondición i | por docstring | 2 | test_post_i_el_correo_sale_despues_de_confirmar_con_la_fecha_el_destino_y_las_variedades, test_post_i_sin_el_correo_del_sistema_configurado_queda_pendiente_de_envio |
| Postcondición j | por docstring | 2 | test_post_j_con_la_fecha_pasada_pasa_a_hoy_avisa_el_retraso_y_manda_el_correo_con_la_nueva_fecha, test_post_j_se_asigna_el_transportista_la_alerta_se_resuelve_y_se_avisa |
| Postcondición k | por docstring | 3 | test_post_k_en_cualquier_otro_caso_la_entrega_queda_sin_cambios_y_sin_avisos, test_post_k_si_la_fecha_cambia_el_recordatorio_puede_volver_a_salir, test_post_k_sin_transportista_y_para_manana_sale_un_unico_recordatorio |
| Postcondición l | por docstring | 1 | test_post_l_la_recuperacion_planifica_lo_listo_que_no_tiene_entrega |
| Postcondición m | por docstring | 1 | test_post_m_la_auditoria_la_escribe_infoponia_con_la_entrega_y_sus_reservas |
| Extensión *a | por docstring | 1 | test_ext_a_un_invernadero_que_falla_no_corta_a_los_demas |
| Extensión 1a | por docstring | 2 | test_ext_1a_un_periodo_de_un_detalle_finalizado_con_fecha_dentro_del_fin_se_planifica, test_ext_1a_un_suministro_no_vigente_no_se_planifica |
| Extensión 1b | ninguna | 0 |  |
| Extensión 2a | por docstring | 1 | test_post_e_ext_2a_un_retiro_se_planifica_sin_transportista_y_avisa_al_vendedor |
| Extensión 3a | por docstring | 2 | test_ext_3a_en_un_suministro_el_retraso_advierte_de_la_queja_o_la_indemnizacion, test_ext_3a_post_g_con_la_fecha_prometida_pasada_sale_hoy_y_avisa_el_retraso |
| Extensión 4a | por docstring | 3 | test_ext_4a_el_agrupamiento_avisa_el_envasado_con_la_entrega_completa, test_ext_4a_las_lineas_de_otro_detalle_se_agregan_a_la_entrega_existente_y_se_avisa, test_ext_4a_si_la_entrega_tiene_envasado_se_arma_una_nueva |
| Extensión 6a | por docstring | 2 | test_ext_6a_cada_motivo_queda_en_la_alerta, test_post_d_sin_transportista_hay_alerta_para_el_gerente_y_aviso_al_vendedor |
| Extensión 7a | ninguna | 0 |  |
| Extensión 8a | ninguna | 0 |  |
| Extensión 8b | por docstring | 2 | test_ext_8b_una_reserva_que_dejo_de_estar_lista_mientras_se_bloqueaba_no_se_registra, test_ext_8b_una_reserva_ya_planificada_no_se_planifica_dos_veces |
| Regla «Venta lista para entrega» | por docstring | 1 | test_regla_venta_lista_exige_la_venta_abierta |
| Regla «Período listo para entrega» | ninguna | 0 |  |
| Regla «Alcance de una entrega» | por docstring | 1 | test_regla_alcance_una_venta_de_dos_invernaderos_arma_dos_entregas |
| Regla «Invernadero de origen» | ninguna | 0 |  |
| Regla «Destino» | por docstring | 1 | test_regla_destino_la_venta_con_envio_usa_su_direccion_y_el_suministro_la_de_su_detalle |
| Regla «Fecha programada» | ninguna | 0 |  |
| Regla «Cantidad planificada de una línea» | ninguna | 0 |  |
| Regla «Datos económicos de una línea» | por docstring | 1 | test_regla_precio_el_de_la_venta_y_el_del_periodo_con_la_fecha_programada |
| Regla «Peso de una entrega» | ninguna | 0 |  |
| Regla «Transportista candidato» | ninguna | 0 |  |
| Regla «Capacidad de carga» | ninguna | 0 |  |
| Regla «Límite de entregas diarias» | ninguna | 0 |  |
| Regla «Límite de localidades» | ninguna | 0 |  |
| Regla «Capacidad libre del vehículo» | ninguna | 0 |  |
| Regla «Selección del transportista» | por docstring | 1 | test_regla_seleccion_gana_el_transportista_con_menos_entregas_ese_dia |
| Regla «Agrupamiento en un suministro» | ninguna | 0 |  |
| Regla «Entrega sin transportista» | por docstring | 1 | test_regla_los_retiros_no_entran_en_la_busqueda_de_transportista |
| Regla «Recuperación diaria» | ninguna | 0 |  |
| Regla «Avisos de una entrega sin transportista» | ninguna | 0 |  |
| Regla «Estado inicial» | por docstring | 1 | test_regla_estado_inicial_la_entrega_nace_a_realizar_y_la_de_suministro_no_confirmada |
| Regla «Aviso de envasado» | ninguna | 0 |  |

### COM-REG-CBR · Registrar Cobro de Suministro

Documento: `docs/casos_de_uso/comercial/cobranza.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_regla_el_total_es_la_suma_de_lo_a_cobrar_y_de_la_indemnizacion, test_post_a_el_monto_pagado_suma_lo_a_cobrar_y_el_atraso_de_entregas_de_contratos_distintos_del_mismo_cliente |
| Postcondición b | por docstring | 1 | test_post_b_cada_entrega_queda_pagada_y_su_monto_a_cobrar_no_cambia |
| Postcondición c | por docstring | 1 | test_post_c_la_indemnizacion_usa_la_clausula_vigente_al_vencer_y_no_la_deHOY |
| Postcondición d | por docstring | 3 | test_post_d_con_varias_entregas_el_asiento_suma_lo_cobrado_y_el_atraso_de_todas, test_post_d_efectivo_sin_atraso_va_a_caja_y_no_hay_linea_de_atraso, test_post_d_un_asiento_compuesto_con_atraso_va_contra_banco_deudores_e_indemnizaciones_por_atraso |
| Postcondición e | por docstring | 1 | test_post_e_la_alerta_pago_en_mora_de_cada_entrega_pasa_a_resuelta |
| Postcondición f | por docstring | 2 | test_post_f_el_cliente_recibe_el_comprobante_de_cobro, test_post_f_si_cobra_el_gerente_se_notifica_al_vendedor_de_cada_contrato |
| Postcondición g | por docstring | 2 | test_post_g_el_registro_de_auditoria_nombra_el_asiento_y_no_se_audita_aparte, test_post_g_la_auditoria_registra_el_cobro_con_el_actor_el_pago_las_lineas_y_las_alertas |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | solo por nombre | 2 | test_ext_1a_desde_la_alerta_se_abre_con_el_cliente_de_esa_entrega, test_ext_1a_el_vendedor_ajeno_no_abre_la_entrega |
| Extensión 1a1 | solo por nombre | 1 | test_ext_1a1_si_la_entrega_de_la_alerta_ya_esta_pagada_informa_el_cobro_y_termina |
| Extensión 3a | solo por nombre | 2 | test_ext_3a_el_resumen_advierte_la_solicitud_pendiente_y_deja_cobrar, test_ext_3a_la_entrega_con_una_solicitud_pendiente_la_trae_y_la_no_reconocida_se_marca |
| Extensión 5a | solo por nombre | 1 | test_ext_5a_sin_entregas_elegidas_lo_dice_y_no_registra |
| Extensión 8a | ninguna | 0 |  |
| Extensión 10a | solo por nombre | 1 | test_ext_10a_si_otra_sesion_ya_cobro_la_entrega_informa_el_cobro_la_fecha_y_quien |
| Extensión 10b | solo por nombre | 2 | test_ext_10b_si_cambio_la_fecha_actual_cambia_el_atraso_y_lo_dice, test_ext_10b_si_se_acepto_una_solicitud_mientras_tanto_cambia_el_monto_y_vuelve_con_los_montos_nuevos |
| Extensión 11a | solo por nombre | 4 | test_ext_11a_reenviar_exige_el_alcance_y_que_este_pendiente, test_ext_11a_si_el_correo_falla_el_cobro_permanece_pendiente_de_envio_y_se_reenvia, test_ext_11a_sin_el_correo_del_sistema_queda_pendiente_sin_intentar |
| Regla «Quién cobra» | por docstring | 1 | test_regla_quien_cobra_el_vendedor_del_contrato_y_el_gerente |
| Regla «Entrega cobrable» | por docstring | 5 | test_regla_no_entran_las_pagadas_ni_las_saldadas, test_regla_un_cliente_inactivo_conserva_el_cobro_de_sus_suministros, test_regla_un_contrato_finalizado_o_resuelto_se_cobra_igual |
| Regla «Un cliente por cobro» | por docstring | 2 | test_post_a_el_monto_pagado_suma_lo_a_cobrar_y_el_atraso_de_entregas_de_contratos_distintos_del_mismo_cliente, test_regla_un_cliente_por_cobro_rechaza_entregas_de_otro_cliente |
| Regla «Sin pagos parciales» | por docstring | 1 | test_regla_sin_pagos_parciales_se_cobra_cada_entrega_completa_y_una_sola_vez |
| Regla «Monto a cobrar» | por docstring | 1 | test_regla_monto_a_cobrar_con_descuento_cobra_lo_que_queda |
| Regla «Vencimiento del pago» | por docstring | 1 | test_regla_el_dia_del_vencimiento_se_paga_sin_atraso |
| Regla «Indemnización por atraso en el pago» | por docstring | 1 | test_regla_el_ejemplo_de_la_regla_vence_el_11_se_paga_el_14_son_3_dias_y_900 |
| Regla «Fecha del pago» | por docstring | 5 | test_regla_fecha_del_pago_con_7a_nunca_es_posterior_a_hoy, test_regla_fecha_del_pago_el_resumen_de_7a_muestra_la_fecha_del_cobro_anulado, test_regla_fecha_del_pago_sin_7a_es_siempre_la_de_hoy |
| Regla «Medio de pago» | por docstring | 1 | test_regla_el_medio_de_pago_es_obligatorio_y_de_la_lista |
| Regla «Asiento del cobro» | ninguna | 0 |  |
| Regla «Indemnización aceptada después del cobro» | por docstring | 1 | test_regla_la_indemnizacion_aceptada_despues_del_cobro_se_reintegra_y_no_cambia_el_monto_a_cobrar |
| Regla «El atraso no es un incumplimiento de la empresa» | solo por nombre | 1 | test_regla_el_atraso_no_es_un_incumplimiento_de_la_empresa |
| Regla «Alerta «pago vencido»» | ninguna | 0 |  |
| Regla «Avisos» | ninguna | 0 |  |

### COM-REG-CVT · Registrar Compra-venta

Documento: `docs/casos_de_uso/comercial/compra_venta.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_flujo_principal_registra_la_venta_con_su_detalle_su_reserva_y_su_cosecha |
| Postcondición b | por docstring | 1 | test_flujo_principal_registra_la_venta_con_su_detalle_su_reserva_y_su_cosecha |
| Postcondición c | por docstring | 2 | test_flujo_principal_registra_la_venta_con_su_detalle_su_reserva_y_su_cosecha, test_post_c_el_numero_sale_de_la_secuencia_y_no_se_repite |
| Postcondición d | por docstring | 1 | test_flujo_principal_registra_la_venta_con_su_detalle_su_reserva_y_su_cosecha |
| Postcondición e | por docstring | 2 | test_flujo_principal_registra_la_venta_con_su_detalle_su_reserva_y_su_cosecha, test_post_e_se_notifica_la_cosecha_al_capataz_y_al_agronomo |
| Postcondición f | por docstring | 1 | test_post_f_una_venta_toda_de_camara_queda_lista_para_entrega_sin_cosecha |
| Postcondición g | por docstring | 3 | test_post_g_la_venta_tiene_entregas_desde_com_05a1, test_post_g_una_venta_con_una_cosecha_pendiente_no_planifica_nada, test_post_g_una_venta_que_sale_toda_de_camara_programa_su_entrega_despues_de_confirmar |
| Postcondición h | por docstring | 1 | test_post_h_con_correo_el_comprobante_sale_y_la_venta_queda_enviada |
| Postcondición i | por docstring | 2 | test_ext_1a_el_gerente_elige_al_vendedor_y_queda_como_quien_la_cargo, test_post_i_j_un_solo_registro_de_auditoria_con_todo_lo_creado |
| Postcondición j | por docstring | 1 | test_post_i_j_un_solo_registro_de_auditoria_con_todo_lo_creado |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | por docstring | 4 | test_ext_1a_el_gerente_elige_al_vendedor_y_queda_como_quien_la_cargo, test_ext_1a_el_gerente_tiene_que_elegir_un_vendedor_activo_con_invernaderos_activos, test_ext_1a_el_gerente_ve_los_vendedores_con_sus_invernaderos |
| Extensión 3a | ninguna | 0 |  |
| Extensión 3a.2a | ninguna | 0 |  |
| Extensión 4a | por docstring | 1 | test_regla_el_cliente_es_obligatorio_y_tiene_que_estar_activo |
| Extensión 5a | por docstring | 4 | test_ext_5a_el_invernadero_de_retiro_tiene_que_ser_de_este_vendedor, test_ext_5a_retiro_en_un_invernadero_del_vendedor, test_ext_5a_un_retiro_vende_solo_el_stock_de_ese_invernadero |
| Extensión 6a | por docstring | 1 | test_regla_fecha_pactada_valida_igual_o_posterior_a_hoy |
| Extensión 7a | solo por nombre | 1 | test_ext_7a_la_modalidad_es_obligatoria |
| Extensión 8a | por docstring | 1 | test_ext_8a_sin_stock_para_la_fecha_no_hay_variedades_que_ofrecer |
| Extensión 9a | por docstring | 2 | test_ext_9a_precio_propuesto_el_de_la_venta_mas_reciente_aunque_este_cancelada_o_sea_de_otro_vendedor, test_ext_9a_una_variedad_que_nunca_se_vendio_no_propone_precio |
| Extensión 10a | por docstring | 2 | test_ext_10a_la_cantidad_es_un_entero_de_al_menos_uno_y_hasta_el_disponible, test_ext_10a_con_solo_renglones_en_blanco_registrar_pide_cargar_una_variedad |
| Extensión 10b | por docstring | 1 | test_ext_10b_una_variedad_no_se_repite_en_la_venta |
| Extensión 10c | por docstring | 1 | test_ext_10c_el_precio_es_mayor_que_cero_con_dos_decimales |
| Extensión 11a | por docstring | 1 | test_ext_11a_sin_ningun_renglon_no_se_registra |
| Extensión 13a | solo por nombre | 2 | test_ext_13a_1a_al_cambiar_la_fecha_los_renglones_que_ya_no_alcanzan_quedan_con_su_error, test_ext_13a_1b_al_cambiar_de_cliente_se_descarta_la_direccion |
| Extensión 13a.1a | por docstring | 1 | test_ext_13a_1a_al_cambiar_la_fecha_los_renglones_que_ya_no_alcanzan_quedan_con_su_error |
| Extensión 13a.1b | por docstring | 1 | test_ext_13a_1b_al_cambiar_de_cliente_se_descarta_la_direccion |
| Extensión 14a | por docstring | 2 | test_ext_14a_si_el_stock_cambio_no_se_registra_nada_e_informa_el_maximo, test_regla_dos_ventas_por_el_ultimo_stock_de_un_lote_una_registra_y_la_otra_recibe_stock_insuficiente_con_maximo_cero |
| Extensión 16a | por docstring | 5 | test_ext_16a_reenviar_lo_ve_solo_el_vendedor_responsable_o_el_gerente, test_ext_16a_reenviar_pasa_a_enviado_solo_si_estaba_pendiente, test_ext_16a_si_el_correo_falla_la_venta_queda_pendiente_de_envio |
| Extensión 16b | por docstring | 1 | test_ext_16b_un_cliente_sin_correo_recibe_el_comprobante_impreso |
| Regla «Vendedor responsable» | solo por nombre | 1 | test_regla_vendedor_responsable_el_vendedor_que_actua_es_el_responsable |
| Regla «Invernaderos habilitados» | por docstring | 2 | test_ext_5a_el_invernadero_de_retiro_tiene_que_ser_de_este_vendedor, test_regla_invernaderos_habilitados_solo_los_del_vendedor_elegido |
| Regla «Stock maduro libre disponible para la fecha pactada» | ninguna | 0 |  |
| Regla «Cantidad solicitada válida» | por docstring | 1 | test_ext_10a_la_cantidad_es_un_entero_de_al_menos_uno_y_hasta_el_disponible |
| Regla «Precio unitario» | por docstring | 1 | test_ext_10c_el_precio_es_mayor_que_cero_con_dos_decimales |
| Regla «Una variedad por venta» | por docstring | 1 | test_ext_10b_una_variedad_no_se_repite_en_la_venta |
| Regla «Fecha pactada válida» | por docstring | 1 | test_regla_fecha_pactada_valida_igual_o_posterior_a_hoy |
| Regla «Dirección de envío» | por docstring | 1 | test_regla_direccion_de_envio_activa_y_del_cliente |
| Regla «Monto estimado» | por docstring | 1 | test_ext_9_10a_el_subtotal_y_el_monto_estimado_son_cantidad_por_precio |
| Regla «Estado inicial» | ninguna | 0 |  |
| Regla «Cosechas automáticas» | ninguna | 0 |  |
| Regla «Reserva desde cámara» | ninguna | 0 |  |

### COM-RSC-SUM · Rescindir Suministro

Documento: `docs/casos_de_uso/comercial/suministro.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_el_suministro_queda_con_la_rescision_acordada_y_sigue_vigente |
| Postcondición b | por docstring | 3 | test_post_b_cada_detalle_vigente_queda_con_su_fecha_de_fin_en_su_ultimo_periodo_de_la_ventana, test_post_b_un_detalle_finalizado_antes_no_se_toca, test_post_b_un_detalle_sin_periodos_en_la_ventana_termina_en_el_ultimo_dia_de_la_ventana |
| Postcondición c | por docstring | 1 | test_ext_2a_sin_periodos_conservados_el_contrato_queda_rescindido_en_el_acto |
| Postcondición d | por docstring | 1 | test_post_d_sin_multa_ni_incumplimiento |
| Postcondición e | por docstring | 1 | test_post_e_la_constancia_sale_al_cliente |
| Postcondición f | por docstring | 2 | test_post_f_con_rescision_en_el_acto_el_aviso_dice_que_quedo_rescindido, test_post_f_se_notifica_al_vendedor_con_la_fecha_de_la_ultima_entrega |
| Postcondición g | por docstring | 1 | test_post_g_un_registro_de_auditoria_con_los_datos_de_la_rescision_y_las_fechas_de_cada_detalle |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 2a | por docstring | 2 | test_ext_2a_sin_periodos_conservados_el_contrato_queda_rescindido_en_el_acto, test_ext_2a_sin_periodos_dentro_de_la_ventana_se_rescinde_en_el_acto |
| Extensión 4a | solo por nombre | 5 | test_ext_4a_con_varios_errores_los_informa_todos_y_no_registra_nada, test_ext_4a_el_motivo_otro_exige_descripcion_y_las_demas_no, test_ext_4a_falta_el_motivo_o_no_es_de_la_lista |
| Extensión 6a | solo por nombre | 2 | test_ext_6a_si_un_periodo_entro_en_la_ventana_no_se_registra_nada, test_ext_6a_sin_conservados_no_se_compara |
| Extensión 6b | solo por nombre | 4 | test_ext_6b_si_otra_operacion_cambio_el_contrato_no_se_registra_nada, test_ext_6b_si_otro_ya_registro_la_rescision_es_rescision_acordada, test_ext_6b_si_ya_no_esta_vigente_no_se_registra_nada |
| Extensión 7a | solo por nombre | 2 | test_ext_7a_reenviar_manda_la_constancia_de_la_rescision, test_ext_7a_si_el_correo_falla_la_rescision_queda_y_la_constancia_pendiente |
| Extensión 7b | solo por nombre | 1 | test_ext_7b_un_cliente_sin_correo_deja_la_constancia_para_imprimir |
| Regla «Rescisión por mutuo acuerdo» | por docstring | 1 | test_ext_4a_sin_confirmar_el_acuerdo_con_el_cliente_no_se_rescinde |
| Regla «Quién rescinde» | por docstring | 2 | test_regla_solo_el_gerente_abre_la_ventana, test_regla_solo_el_gerente_rescinde |
| Regla «Períodos que se conservan» | por docstring | 1 | test_regla_periodos_que_se_conservan_son_los_de_la_ventana_con_detalles_de_distinto_periodo |
| Regla «Fecha de fin de cada detalle» | por docstring | 2 | test_post_b_un_detalle_sin_periodos_en_la_ventana_termina_en_el_ultimo_dia_de_la_ventana, test_regla_la_pre_reserva_no_toma_periodos_posteriores_a_la_rescision |
| Regla «Motivo» | por docstring | 1 | test_ext_4a_el_motivo_otro_exige_descripcion_y_las_demas_no |
| Regla «Fecha del acuerdo» | por docstring | 1 | test_ext_4a_la_fecha_del_acuerdo_no_puede_ser_posterior_a_hoy |
| Regla «Sin multa ni incumplimiento» | por docstring | 1 | test_post_d_sin_multa_ni_incumplimiento |
| Regla «Cierre» | por docstring | 1 | test_regla_el_cierre_pasa_a_rescindido_el_dia_siguiente_a_la_ultima_entrega |
| Regla «Constancia» | ninguna | 0 |  |

### COM-RSV-QJA · Resolver Queja

Documento: `docs/casos_de_uso/comercial/solicitudes.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | ninguna | 0 |  |
| Postcondición b | ninguna | 0 |  |
| Postcondición c | ninguna | 0 |  |
| Postcondición d | ninguna | 0 |  |
| Postcondición e | por docstring | 2 | test_ext_4a_con_monto_cero_no_hay_asiento_y_no_falla, test_post_e_una_queja_por_retraso_sin_pagar_asienta_contra_deudores |
| Postcondición f | por docstring | 1 | test_post_f_el_evento_de_bitacora_lleva_los_dias_de_retraso_y_el_total |
| Postcondición g | por docstring | 2 | test_post_g_con_indemnizacion_el_cliente_recibe_el_comprobante_con_las_dos_partes, test_post_g_sin_indemnizacion_el_cliente_recibe_un_aviso_de_aceptacion_sin_comprobante |
| Postcondición h | ninguna | 0 |  |
| Postcondición i | ninguna | 0 |  |
| Postcondición j | solo por nombre | 1 | test_post_j_y_l_un_registro_de_auditoria_de_la_resolucion_de_la_queja |
| Postcondición k | por docstring | 1 | test_post_j_y_l_un_registro_de_auditoria_de_la_resolucion_de_la_queja |
| Postcondición l | por docstring | 2 | test_post_j_y_l_un_registro_de_auditoria_de_la_resolucion_de_la_queja, test_post_l_el_registro_de_auditoria_nombra_el_asiento |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | ninguna | 0 |  |
| Extensión 1a1 | ninguna | 0 |  |
| Extensión 4a | solo por nombre | 5 | test_ext_4a_3a_el_monto_cargado_no_valido_se_rechaza_con_el_tope, test_ext_4a_con_monto_cero_no_hay_asiento_y_no_falla, test_ext_4a_el_monto_acepta_coma_o_punto_y_se_guarda_con_dos_decimales |
| Extensión 4a.3a | por docstring | 1 | test_ext_4a_3a_el_monto_cargado_no_valido_se_rechaza_con_el_tope |
| Extensión 4b | por docstring | 2 | test_ext_4b_el_sistema_no_descarta_la_queja_solo_decide_el_gerente, test_ext_4b_la_ficha_destaca_un_intento_fallido_dentro_del_plazo |
| Extensión 5a | por docstring | 1 | test_ext_5a_rechaza_con_observaciones_y_avisa |
| Extensión 5b | ninguna | 0 |  |
| Extensión 6a | por docstring | 2 | test_ext_6a_con_la_entrega_pagada_el_asiento_reintegra_con_caja, test_ext_6a_con_la_entrega_pagada_se_reintegra_todo |
| Extensión 6b | solo por nombre | 1 | test_ext_6b_y_6c_los_tolerados_y_el_estado_del_contrato |
| Extensión 6c | ninguna | 0 |  |
| Extensión 6d | por docstring | 2 | test_ext_6d_con_monto_manual_mayor_que_lo_que_queda_a_cobrar_el_resto_se_reintegra, test_ext_6d_con_monto_manual_mayor_que_lo_que_queda_el_asiento_es_compuesto_con_caja_o_banco |
| Extensión 7a | ninguna | 0 |  |
| Extensión 8a | solo por nombre | 1 | test_ext_8a_y_8b_ya_resuelta_y_huella |
| Extensión 8b | ninguna | 0 |  |
| Extensión 9a | ninguna | 0 |  |
| Regla «Queja resoluble» | ninguna | 0 |  |
| Regla «Estados de una solicitud de revisión» | ninguna | 0 |  |
| Regla «Observaciones» | ninguna | 0 |  |
| Regla «Decisión sobre la queja completa» | ninguna | 0 |  |
| Regla «Monto de la indemnización» | ninguna | 0 |  |
| Regla «Retraso» | por docstring | 3 | test_regla_retraso_con_plazo_de_entrega_solo_cuentan_los_dias_pasados_del_plazo, test_regla_retraso_suma_los_detalles_con_dias_de_retraso, test_regla_retraso_dias_de_retraso |
| Regla «Estado de la mercadería u otro» | ninguna | 0 |  |
| Regla «Tope del monto manual» | por docstring | 1 | test_regla_tope_del_monto_manual_el_tope_exacto_vale_y_es_lo_pagado_por_los_detalles_de_la_queja |
| Regla «Intento fallido» | por docstring | 1 | test_ext_4b_el_sistema_no_descarta_la_queja_solo_decide_el_gerente |
| Regla «Aplicación de la indemnización» | ninguna | 0 |  |
| Regla «Asiento de la indemnización» | ninguna | 0 |  |
| Regla «Cantidad de incumplimientos» | ninguna | 0 |  |
| Regla «Resolución del contrato» | ninguna | 0 |  |
| Regla «Bitácora» | ninguna | 0 |  |
| Regla «Avisos» | ninguna | 0 |  |

### COM-RSV-SUM · Resolver Suministro por Incumplimientos

Documento: `docs/casos_de_uso/comercial/resolucion.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_el_suministro_pasa_a_resuelto_con_la_fecha_y_la_solicitud_que_lo_provoco |
| Postcondición b | por docstring | 1 | test_post_b_los_detalles_vigentes_pasan_a_resuelto_y_los_finalizados_conservan_su_estado |
| Postcondición c | por docstring | 1 | test_post_c_la_cosecha_a_realizar_se_cancela_con_su_motivo_y_su_reserva_se_libera_sin_recubrir |
| Postcondición d | por docstring | 1 | test_post_d_la_reserva_lista_para_entrega_pasa_a_liberada |
| Postcondición e | por docstring | 1 | test_post_e_regla_producto_ya_cosechado_ingresa_a_la_camara_con_su_fecha_limite_desde_la_cosecha |
| Postcondición f | por docstring | 1 | test_post_f_la_entrega_a_realizar_se_cancela_con_sus_envases_y_deja_de_contar_para_el_transportista |
| Postcondición g | por docstring | 1 | test_post_g_la_alerta_de_entrega_sin_transportista_queda_resuelta |
| Postcondición h | por docstring | 2 | test_post_h_el_asiento_lleva_la_fecha_de_la_resolucion_que_se_le_pasa, test_post_h_la_multa_asienta_indemnizaciones_por_resolucion_contra_indemnizaciones_a_pagar |
| Postcondición i | por docstring | 1 | test_post_i_la_alerta_suministro_resuelto_es_para_el_gerente_y_describe_lo_que_se_deshizo |
| Postcondición j | por docstring | 1 | test_post_j_asigna_la_camara_con_la_partida_que_ingreso_y_la_linea_de_camara_liberada |
| Postcondición k | por docstring | 1 | test_post_k_el_cliente_recibe_el_aviso_de_resolucion_con_la_multa_y_las_entregas_canceladas |
| Postcondición l | por docstring | 1 | test_post_l_avisos_al_vendedor_al_agronomo_al_capataz_y_al_transportista |
| Postcondición m | por docstring | 2 | test_post_m_el_registro_de_auditoria_de_proceso_automatico_nombra_el_asiento, test_post_m_un_solo_registro_de_auditoria_de_proceso_automatico_con_todo_lo_afectado |
| Extensión *a | por docstring | 2 | test_ext_a_una_falla_antes_de_confirmar_no_cambia_nada, test_garantia_si_falla_el_asiento_no_se_resuelve_nada |
| Extensión 1a | solo por nombre | 2 | test_ext_1a_con_dos_candidatos_se_procesan_del_que_supero_la_tolerancia_antes_al_que_la_supero_despues, test_ext_1a_sin_candidatos_no_registra_nada |
| Extensión 2a | por docstring | 1 | test_ext_2a_un_suministro_que_ya_no_esta_vigente_no_cambia_nada_y_no_deja_registro |
| Extensión 2b | por docstring | 1 | test_ext_2b_si_no_supera_los_tolerados_no_cambia_nada_y_deja_el_disparo_descartado |
| Extensión 3a | por docstring | 1 | test_ext_3a_sin_reservas_ni_entregas_solo_se_resuelven_el_suministro_y_sus_detalles |
| Extensión 3b | por docstring | 1 | test_ext_3b_las_lineas_de_camara_no_crean_partidas_y_su_stock_vuelve_a_estar_libre |
| Extensión 3c | por docstring | 1 | test_ext_3c_una_entrega_en_curso_se_cancela_igual_y_el_transportista_recibe_no_la_entregues |
| Extensión 3d | por docstring | 1 | test_ext_3d_una_entrega_sin_envasado_no_menciona_envases_al_agronomo |
| Extensión 5a | por docstring | 2 | test_ext_5a_con_multa_cero_no_hay_asiento_y_la_alerta_dice_que_el_contrato_no_prevé_multa, test_ext_5a_con_multa_cero_no_hay_asiento_y_no_falla |
| Extensión 5b | ninguna | 0 |  |
| Extensión 6a | solo por nombre | 3 | test_ext_6a_si_al_repetir_vuelve_a_cambiar_no_registra_nada_y_queda_pendiente, test_ext_6a_una_cosecha_que_se_concreto_antes_de_bloquear_deja_su_reserva_lista_y_se_trata_como_las_demas, test_ext_6a_una_reserva_nueva_de_otro_invernadero_obliga_a_repetir_una_vez |
| Extensión 6b | por docstring | 1 | test_ext_6b_sin_gerente_activo_la_alerta_se_registra_igual |
| Extensión 7a | por docstring | 1 | test_ext_7a_si_la_asignacion_de_camara_falla_la_resolucion_permanece |
| Extensión 8a | por docstring | 1 | test_ext_8a_si_el_correo_no_sale_la_resolucion_queda_y_el_comprobante_pendiente_de_envio |
| Extensión 9a | por docstring | 1 | test_ext_9a_sin_vendedor_activo_ni_agronomo_activo_no_se_envian_esas_notificaciones |
| Regla «Disparador» | ninguna | 0 |  |
| Regla «Solo contratos vigentes» | ninguna | 0 |  |
| Regla «Recuperación diaria» | ninguna | 0 |  |
| Regla «Estados» | ninguna | 0 |  |
| Regla «Qué se deshace» | ninguna | 0 |  |
| Regla «Qué no cambia» | solo por nombre | 1 | test_regla_que_no_cambia_lo_ya_ocurrido |
| Regla «Cosechas a realizar» | ninguna | 0 |  |
| Regla «Producto ya cosechado» | por docstring | 1 | test_post_e_regla_producto_ya_cosechado_ingresa_a_la_camara_con_su_fecha_limite_desde_la_cosecha |
| Regla «Líneas de cámara» | ninguna | 0 |  |
| Regla «Entregas a realizar» | ninguna | 0 |  |
| Regla «Períodos sin reserva» | ninguna | 0 |  |
| Regla «Multa por resolución» | ninguna | 0 |  |
| Regla «Sin otros asientos» | ninguna | 0 |  |
| Regla «Sin bitácora» | ninguna | 0 |  |
| Regla «Alerta «suministro resuelto»» | ninguna | 0 |  |
| Regla «Avisos» | ninguna | 0 |  |

### COM-VNC-PAG · Vencer Pagos de Suministro

Documento: `docs/casos_de_uso/comercial/cobranza.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_la_alerta_es_del_gerente_y_trae_el_cliente_el_contrato_el_monto_el_vencimiento_y_el_atraso_por_dia |
| Postcondición b | por docstring | 3 | test_post_b_se_notifica_al_vendedor_del_contrato, test_post_b_con_avisar_vendedor_el_vendedor_recibe_el_aviso, test_post_b_el_aviso_del_vendedor_aclara_la_solicitud_pendiente |
| Postcondición c | por docstring | 2 | test_post_c_el_cliente_recibe_un_correo_una_sola_vez, test_post_c_el_correo_dice_la_entrega_el_monto_el_vencimiento_y_el_atraso_por_dia |
| Postcondición d | por docstring | 4 | test_post_d_con_una_queja_o_una_discrepancia_pendiente_la_alerta_y_el_correo_lo_aclaran, test_post_d_con_una_discrepancia_pendiente_la_alerta_lo_aclara, test_post_d_con_una_queja_pendiente_la_alerta_lo_aclara |
| Postcondición e | por docstring | 1 | test_post_e_la_auditoria_la_escribe_infoponia_con_la_entrega_y_la_alerta |
| Regla 1 | por docstring | 4 | test_regla_1_el_dia_del_vencimiento_todavia_se_puede_pagar_sin_atraso, test_regla_1_una_entrega_pagada_no_entra, test_regla_1_una_entrega_saldada_no_entra |
| Regla 2 | por docstring | 2 | test_regla_2_una_sola_alerta_por_entrega_aunque_el_proceso_se_repita, test_regla_2_dos_veces_es_la_misma_alerta_activa |
| Regla 3 | por docstring | 6 | test_regla_la_anulacion_primero_y_el_paso_30_no_repite_la_alerta_ni_el_correo, test_post_e_una_entrega_que_ya_estuvo_en_mora_tiene_su_alerta_sin_otro_correo, test_regla_3_la_alerta_activa_se_ve_con_los_dias_de_atraso_calculados_al_mostrarla |
| Regla 4 | por docstring | 9 | test_regla_4_el_reintento_no_toca_las_entregas_que_ya_se_cobraron, test_regla_4_si_el_cliente_no_tiene_correo_no_se_envia, test_regla_4_si_el_correo_falla_se_reintenta_en_la_corrida_siguiente |
| Regla 5 | por docstring | 4 | test_post_d_con_una_queja_o_una_discrepancia_pendiente_la_alerta_y_el_correo_lo_aclaran, test_post_b_el_aviso_del_vendedor_aclara_la_solicitud_pendiente, test_post_d_con_una_solicitud_pendiente_el_correo_dice_que_la_empresa_la_esta_revisando |
| Regla 6 | por docstring | 3 | test_regla_6_un_contrato_resuelto_o_finalizado_entra_porque_la_deuda_sigue, test_regla_6_una_entrega_a_realizar_no_entra, test_regla_6_una_entrega_de_compra_venta_no_entra |
| Regla 7 | por docstring | 1 | test_regla_7_y_8_el_paso_no_calcula_ni_registra_la_indemnizacion_ni_toca_el_cobro |
| Regla 8 | por docstring | 1 | test_regla_7_y_8_el_paso_no_calcula_ni_registra_la_indemnizacion_ni_toca_el_cobro |
| Regla 9 | por docstring | 1 | test_regla_9_el_paso_esta_registrado_con_el_orden_30_entre_el_27_y_el_33 |
| Regla 10 | por docstring | 1 | test_regla_10_la_fecha_es_el_parametro_y_no_se_lee_dentro |

### CMP-ALT-PRV · Alta Proveedor

Documento: `docs/casos_de_uso/compras/proveedores.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 3 | test_flujo_principal_crea_una_persona_juridica_activa, test_post_a_crea_una_persona_fisica_con_nombre_y_apellido, test_nuevo_proveedor_queda_activo_por_defecto |
| Postcondición b | por docstring | 4 | test_post_b_audita_el_alta_con_usuario_rol_y_el_proveedor_creado, test_post_b_el_registro_se_lee_en_la_pantalla_de_auditoria, test_post_b_un_alta_rechazada_no_deja_registro |
| Postcondición c | por docstring | 9 | test_post_c_audita_la_reactivacion_con_el_cambio_de_estado_y_los_datos_que_cambiaron, test_post_c_el_cuit_y_el_tipo_no_cambian, test_post_c_el_proveedor_pasa_a_activo_con_los_datos_indicados |
| Regla 1 | por docstring | 18 | test_post_a_crea_una_persona_fisica_con_nombre_y_apellido, test_regla_1_el_correo_es_obligatorio, test_regla_1_el_correo_tiene_que_parecer_un_correo_de_hasta_254 |
| Regla 2 | por docstring | 17 | test_post_c_el_cuit_y_el_tipo_no_cambian, test_regla_2_el_cuit_con_guiones_se_guarda_en_once_digitos, test_regla_2_el_cuit_de_un_inactivo_ofrece_reactivarlo |
| Regla 3 | por docstring | 5 | test_regla_3_las_especialidades_son_cero_o_mas_categorias, test_regla_3_una_categoria_dada_de_baja_no_se_puede_elegir, test_regla_3_una_categoria_que_no_existe_se_rechaza |
| Regla 4 | por docstring | 3 | test_regla_4_de_baj_se_reactiva_con_el_alta_al_ingresar_su_cuit, test_regla_4_de_mod_una_categoria_dada_de_baja_conserva_su_vinculo_al_reactivar, test_regla_4_el_proveedor_no_tiene_cuenta |
| Regla 5 | ninguna | 0 |  |

### CMP-APR-ODC · Aprobar Orden de Compra

Documento: `docs/casos_de_uso/compras/ordenes_de_compra.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_e_i_queda_rechazada_con_el_motivo_el_gerente_y_la_fecha, test_post_a_la_orden_queda_aprobada_con_la_fecha_de_hoy_y_el_gerente |
| Postcondición b | por docstring | 1 | test_post_b_el_pedido_sigue_cerrado_y_las_cotizaciones_seleccionadas |
| Postcondición c | por docstring | 2 | test_post_c_se_notifica_al_agronomo_el_rechazo_con_su_motivo, test_post_c_se_notifica_al_agronomo_la_aprobacion_y_no_al_gerente_que_la_resolvio |
| Postcondición d | por docstring | 2 | test_post_d_aprobar_no_resuelve_la_alerta_de_insumo_bajo_el_minimo, test_post_d_de_apr_odc_sumar_no_resuelve_la_alerta_de_bajo_el_minimo |
| Postcondición e | por docstring | 1 | test_post_e_la_fecha_de_entrega_esperada_es_la_de_resolucion_mas_el_plazo_de_la_linea |
| Postcondición f | por docstring | 4 | test_paso_6_como_subira_el_transito_de_cada_insumo_en_cada_invernadero, test_post_f_el_transito_suma_las_lineas_de_distintos_proveedores_que_cubren_un_mismo_detalle, test_post_f_sumar_acumula_sobre_lo_que_ya_estaba_en_transito |
| Postcondición g | por docstring | 1 | test_post_b_el_pedido_sigue_cerrado_y_las_cotizaciones_seleccionadas |
| Postcondición h | por docstring | 1 | test_post_h_cada_proveedor_recibe_un_correo_con_solo_sus_lineas |
| Postcondición i | por docstring | 1 | test_post_a_e_i_queda_rechazada_con_el_motivo_el_gerente_y_la_fecha |
| Postcondición j | por docstring | 1 | test_post_j_las_cotizaciones_seleccionadas_pasan_a_descartada_y_el_pedido_sigue_cerrado |
| Postcondición k | por docstring | 1 | test_post_k_cada_proveedor_de_la_orden_recibe_el_aviso_de_que_no_fue_seleccionada |
| Postcondición l | por docstring | 1 | test_post_l_no_cambia_el_transito_ni_la_fecha_de_entrega_esperada |
| Postcondición m | por docstring | 2 | test_post_m_un_registro_de_auditoria_con_la_orden_y_sus_cotizaciones_sin_tocar_el_stock, test_post_m_un_registro_por_la_orden_y_uno_por_cada_insumo_invernadero_modificado |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | por docstring | 1 | test_garantia_si_falla_la_auditoria_no_queda_nada_ni_sale_ningun_aviso |
| Extensión 1a | ninguna | 0 |  |
| Extensión 1a1 | por docstring | 2 | test_ext_1a1_una_orden_ya_resuelta_informa_la_decision_el_gerente_y_la_fecha, test_ext_1a1_y_8a_una_orden_ya_resuelta_informa_la_decision_y_vuelve_a_la_ficha |
| Extensión 4a | por docstring | 5 | test_ext_4a_un_insumo_inactivo_en_su_invernadero_se_senala_y_no_se_puede_aprobar, test_ext_4a_un_invernadero_inactivo_se_senala_y_no_se_puede_aprobar, test_ext_4a_y_4b_con_un_destino_inactivo_o_una_cotizacion_vencida_se_puede_rechazar |
| Extensión 5a | solo por nombre | 3 | test_ext_5a_5a_la_orden_ya_resuelta_no_se_rechaza, test_ext_5a_3_rechazar_con_motivo_muestra_el_resumen_y_confirmar_rechaza, test_ext_5a_4a_volver_a_corregir_conserva_el_motivo_sin_rechazar |
| Extensión 4b | por docstring | 3 | test_ext_4a_y_4b_con_un_destino_inactivo_o_una_cotizacion_vencida_se_puede_rechazar, test_ext_4b_una_cotizacion_vencida_se_senala_y_no_se_puede_aprobar, test_ext_4b_y_8b_con_una_cotizacion_vencida_o_un_proveedor_inactivo_no_se_aprueba |
| Extensión 5a.4a | ninguna | 0 |  |
| Extensión 5a.5a | por docstring | 1 | test_ext_5a_5a_la_orden_ya_resuelta_no_se_rechaza |
| Extensión 5a.6a | ninguna | 0 |  |
| Extensión 5b | por docstring | 2 | test_ext_5b_el_motivo_es_obligatorio_y_no_cambia_nada, test_ext_5b_rechazar_sin_motivo_vuelve_a_pedirlo |
| Extensión 7a | ninguna | 0 |  |
| Extensión 8a | por docstring | 1 | test_regla_estados_de_la_orden_una_orden_resuelta_no_vuelve_a_resolverse |
| Extensión 8b | por docstring | 3 | test_ext_4a_y_8b_con_un_destino_inactivo_no_se_aprueba_y_no_cambia_nada, test_ext_4b_y_8b_con_una_cotizacion_vencida_o_un_proveedor_inactivo_no_se_aprueba, test_ext_8b_si_al_confirmar_la_aprobacion_ya_no_se_puede_se_vuelve_al_paso_4 |
| Extensión 9a | por docstring | 1 | test_ext_9a_si_el_correo_falla_o_no_esta_configurado_la_aprobacion_permanece |
| Regla «Orden resoluble» | por docstring | 3 | test_post_a_la_orden_queda_aprobada_con_la_fecha_de_hoy_y_el_gerente, test_regla_orden_resoluble_solo_las_pendientes, test_regla_orden_resuelta_si_y_solo_si_tiene_gerente_y_fecha_de_resolucion |
| Regla «El Gerente no elige» | ninguna | 0 |  |
| Regla «Decisión total» | por docstring | 1 | test_regla_decision_total_la_orden_no_se_modifica |
| Regla «Estados de la orden» | por docstring | 1 | test_regla_estados_de_la_orden_una_orden_resuelta_no_vuelve_a_resolverse |
| Regla «Estado del pedido» | por docstring | 2 | test_post_b_el_pedido_sigue_cerrado_y_las_cotizaciones_seleccionadas, test_post_j_las_cotizaciones_seleccionadas_pasan_a_descartada_y_el_pedido_sigue_cerrado |
| Regla «Destino inactivo» | por docstring | 1 | test_ext_4a_y_8b_con_un_destino_inactivo_no_se_aprueba_y_no_cambia_nada |
| Regla «Proveedor inactivo» | ninguna | 0 |  |
| Regla «Rechazo» | por docstring | 4 | test_ext_5b_el_motivo_es_obligatorio_y_no_cambia_nada, test_post_k_cada_proveedor_de_la_orden_recibe_el_aviso_de_que_no_fue_seleccionada, test_regla_rechazo_una_orden_rechazada_no_se_reabre_y_el_pedido_no_admite_otra_orden |
| Regla «Pago diferido» | por docstring | 1 | test_regla_pago_diferido_aprobar_no_registra_pagos_ni_asientos |
| Regla «Fecha de entrega esperada» | por docstring | 1 | test_post_e_la_fecha_de_entrega_esperada_es_la_de_resolucion_mas_el_plazo_de_la_linea |
| Regla «Cantidad en tránsito» | por docstring | 1 | test_post_f_el_transito_suma_las_lineas_de_distintos_proveedores_que_cubren_un_mismo_detalle |
| Regla «Alerta de insumo bajo el mínimo» | por docstring | 2 | test_post_d_aprobar_no_resuelve_la_alerta_de_insumo_bajo_el_minimo, test_post_d_de_apr_odc_sumar_no_resuelve_la_alerta_de_bajo_el_minimo |
| Regla «Avisos» | por docstring | 2 | test_post_c_se_notifica_al_agronomo_el_rechazo_con_su_motivo, test_post_c_se_notifica_al_agronomo_la_aprobacion_y_no_al_gerente_que_la_resolvio |
| Regla «Cotización vencida» | por docstring | 2 | test_ext_4b_una_cotizacion_vencida_se_senala_y_no_se_puede_aprobar, test_ext_4b_y_8b_con_una_cotizacion_vencida_o_un_proveedor_inactivo_no_se_aprueba |

### CMP-AUT-PED · Generar Pedidos Automáticos por Stock Bajo

Documento: `docs/casos_de_uso/compras/pedido_automatico.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Extensión 1a | por docstring | 3 | test_ext_1a_dos_corridas_el_mismo_dia_no_duplican, test_ext_1a_sin_insumos_bajo_el_minimo_no_crea_nada_ni_falla, test_ext_1b_si_todos_estan_ya_pedidos_no_crea_nada |
| Extensión 1b | por docstring | 4 | test_ext_1b_saltea_el_insumo_de_una_orden_pendiente_de_aprobacion, test_ext_1b_saltea_los_insumos_que_ya_estan_en_otro_pedido_en_cotizacion, test_ext_1b_si_todos_estan_ya_pedidos_no_crea_nada |
| Extensión 3a | por docstring | 5 | test_ext_3a_avisa_una_sola_vez_por_dia_y_por_invernadero, test_ext_3a_cada_invernadero_avisa_por_separado, test_ext_3a_sin_proveedores_no_crea_el_pedido_y_avisa_al_agronomo_y_al_gerente |
| Extensión 5a | por docstring | 5 | test_ext_5a_avisa_una_sola_vez_por_dia, test_ext_5a_sin_agronomo_no_crea_el_pedido_y_avisa_al_gerente, test_ext_5a_sin_gerente_activo_no_falla |
| Extensión 5b | por docstring | 6 | test_ext_5b_otro_pedido_que_toma_todos_los_insumos_no_genera_uno_repetido, test_ext_5b_si_cambia_el_agronomo_a_cargo_no_se_crea_a_nombre_del_anterior, test_ext_5b_si_se_dan_de_baja_todos_los_proveedores_no_se_crea_el_pedido |
| Extensión 8a | por docstring | 3 | test_ext_8a_sin_el_correo_del_sistema_configurado_queda_pendiente, test_ext_8a_sin_url_del_sitio_no_se_manda_un_enlace_roto, test_ext_8a_un_correo_que_falla_deja_el_enlace_pendiente_y_no_revierte_el_pedido |
| Regla «Un invernadero que falla no impide los demás (D-56, punto 5)» | ninguna | 0 |  |

### CMP-BAJ-PRV · Baja Proveedor

Documento: `docs/casos_de_uso/compras/proveedores.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_el_proveedor_queda_inactivo |
| Postcondición b | por docstring | 4 | test_post_b_audita_la_baja_con_el_cambio_de_estado, test_post_b_el_registro_se_lee_en_la_pantalla_de_auditoria, test_post_b_los_enlaces_anulados_van_en_la_auditoria_de_la_baja_sin_token |
| Regla 1 | por docstring | 1 | test_regla_1_la_baja_es_logica_y_conserva_todos_sus_datos |
| Regla 2 | por docstring | 8 | test_baja_proveedor_con_una_orden_no_terminada_se_rechaza_y_no_cambia_nada, test_pre_c_una_orden_no_terminada_impide_la_baja, test_regla_2_los_impedimentos_se_calculan_con_el_proveedor_bloqueado |
| Regla 3 | por docstring | 8 | test_regla_3_anula_el_enlace_de_cada_pedido_en_cotizacion_donde_esta_invitado, test_regla_3_el_enlace_anulado_ya_no_sirve_para_cotizar, test_regla_3_el_enlace_vigente_pasa_a_anulado_y_el_de_otro_proveedor_no |
| Regla 4 | por docstring | 1 | test_regla_4_de_baj_se_reactiva_con_el_alta_al_ingresar_su_cuit |
| Regla 5 | por docstring | 3 | test_regla_3_la_baja_no_cambia_el_pedido, test_regla_5_tener_pedidos_en_cotizacion_no_bloquea_la_baja, test_regla_5_un_pedido_en_cotizacion_o_una_cotizacion_no_elegida_no_impide |

### CMP-CNL-PED · Cancelar Pedido

Documento: `docs/casos_de_uso/compras/pedidos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_el_pedido_pasa_a_cancelado_con_su_fecha_de_cierre_su_motivo_y_su_causa, test_regla_motivo_tiene_hasta_500_caracteres |
| Postcondición b | por docstring | 1 | test_post_b_las_cotizaciones_propuesta_pasan_a_descartada |
| Postcondición c | por docstring | 2 | test_post_c_el_enlace_anulado_ya_no_sirve_al_proveedor, test_post_c_los_enlaces_vigentes_pasan_a_anulado_y_los_usados_se_conservan |
| Postcondición d | por docstring | 2 | test_post_d_el_correo_no_lleva_el_motivo_ni_a_los_otros_proveedores_ni_precios, test_post_d_se_avisa_por_correo_a_todos_los_invitados_hayan_cotizado_o_no |
| Postcondición e | por docstring | 2 | test_post_e_el_registro_no_guarda_ningun_token, test_post_e_un_solo_registro_de_auditoria_con_el_cambio_de_estado_el_motivo_y_los_cambios_de_cotizaciones_y_enlaces |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | por docstring | 1 | test_garantia_si_falla_la_auditoria_no_queda_nada_ni_sale_ningun_correo |
| Extensión 3a | por docstring | 2 | test_ext_3a_el_motivo_es_obligatorio, test_ext_3a_y_6a_juntas_no_cambian_nada |
| Extensión 6a | por docstring | 2 | test_ext_3a_y_6a_juntas_no_cambian_nada, test_regla_cuando_solo_un_pedido_en_cotizacion_y_dice_su_estado_actual |
| Extensión 7a | por docstring | 3 | test_ext_7a_con_el_correo_sin_configurar_la_cancelacion_permanece_y_no_sale_nada, test_ext_7a_si_no_sale_el_correo_la_cancelacion_permanece, test_ext_7a_un_correo_que_falla_no_impide_que_salga_el_del_otro_proveedor |
| Regla «Quién cancela» | por docstring | 4 | test_regla_quien_cancela_ni_otro_agronomo_ni_el_gerente_cancelan_a_mano, test_regla_quien_cancela_solo_un_agronomo_activo, test_regla_quien_cancela_un_pedido_que_no_existe_es_404 |
| Regla «Cuándo» | por docstring | 3 | test_regla_cuando_se_cancela_antes_de_vencer_la_fecha_limite, test_regla_cuando_se_cancela_tambien_despues_de_vencida_la_fecha_limite, test_regla_cuando_solo_un_pedido_en_cotizacion_y_dice_su_estado_actual |
| Regla «Motivo» | por docstring | 3 | test_regla_automaticas_cada_causa_completa_su_texto_fijo, test_regla_motivo_se_guarda_recortado, test_regla_motivo_tiene_hasta_500_caracteres |
| Regla «Cotizaciones y enlaces» | por docstring | 2 | test_post_b_las_cotizaciones_propuesta_pasan_a_descartada, test_regla_automaticas_descartan_cotizaciones_anulan_enlaces_y_avisan_a_los_proveedores_como_la_manual |
| Regla «Aviso a los proveedores» | por docstring | 2 | test_post_d_se_avisa_por_correo_a_todos_los_invitados_hayan_cotizado_o_no, test_regla_automaticas_descartan_cotizaciones_anulan_enlaces_y_avisan_a_los_proveedores_como_la_manual |
| Regla «Cancelaciones automáticas» | por docstring | 1 | test_regla_automaticas_cada_causa_completa_su_texto_fijo |
| Regla «Pedido y alertas» | por docstring | 1 | test_regla_pedido_y_alertas_cancelar_no_toca_stock_transito_minimo_reservas_ni_alertas |

### CMP-CNS-ODC · Consultar Orden de Compra

Documento: `docs/casos_de_uso/compras/ordenes_de_compra.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_regla_10_la_consulta_no_audita_ni_escribe |
| Regla 1 | por docstring | 8 | test_regla_1_el_agronomo_abre_la_ficha_de_sus_ordenes_y_no_la_de_otros, test_regla_1_el_agronomo_ve_las_ordenes_con_algun_destino_a_su_cargo, test_regla_1_el_contador_ve_todas_las_ordenes |
| Regla 2 | por docstring | 17 | test_regla_2_el_atajo_con_reclamo_sin_emitir_no_trae_ordenes_sin_reclamos, test_regla_2_el_atajo_por_aprobar_trae_las_pendientes_de_aprobacion, test_regla_2_el_atajo_por_recibir_trae_las_aprobadas_con_lineas_pendientes |
| Regla 3 | por docstring | 5 | test_regla_3_cada_fila_trae_el_pedido_el_agronomo_los_proveedores_y_el_monto, test_regla_3_de_la_mas_reciente_a_la_mas_antigua, test_regla_3_el_listado_del_contador_trae_lo_mismo_que_el_del_gerente |
| Regla 4 | solo por nombre | 4 | test_regla_4_el_contador_abre_la_ficha_de_cualquier_orden, test_regla_4_la_ficha_trae_cada_proveedor_con_sus_lineas_y_su_monto, test_regla_4_trae_el_pedido_de_origen_su_agronomo_el_monto_y_el_estado |
| Regla 5 | por docstring | 7 | test_regla_5_cada_linea_trae_cantidad_recibida_pendiente_precio_total_y_estado, test_regla_5_el_gerente_ve_las_lineas_de_todos_y_el_agronomo_tambien_las_de_su_orden, test_regla_5_la_fecha_de_entrega_esperada_trae_los_dias_de_atraso |
| Regla 6 | por docstring | 1 | test_regla_la_ficha_dice_quien_registro_la_recepcion_el_gerente_cuando_no_hay_agronomo |
| Regla 7 | ninguna | 0 |  |
| Regla 8 | por docstring | 7 | test_regla_8_el_contador_no_tiene_acciones_en_la_ficha, test_regla_8_el_gerente_puede_resolver_una_orden_pendiente, test_regla_8_sin_accion_si_la_orden_ya_se_resolvio_o_quien_mira_no_es_el_gerente |
| Regla 9 | ninguna | 0 |  |
| Regla 10 | por docstring | 2 | test_la_consulta_del_contador_no_audita_ni_escribe, test_regla_10_la_consulta_no_audita_ni_escribe |

### CMP-CNS-PED · Consultar Pedido

Documento: `docs/casos_de_uso/compras/pedidos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | ninguna | 0 |  |
| Regla 1 | por docstring | 7 | test_regla_1_el_agronomo_ve_los_pedidos_que_el_realizo, test_regla_1_el_gerente_ve_todos_los_pedidos, test_regla_1_la_ficha_de_un_pedido_ajeno_es_403_y_la_de_uno_inexistente_404 |
| Regla 2 | por docstring | 8 | test_regla_2_de_mod_un_proveedor_con_cotizaciones_tiene_pedidos, test_regla_2_de_mod_un_proveedor_invitado_a_un_pedido_tiene_pedidos, test_regla_2_los_filtros_se_combinan_y_uno_mal_formado_se_ignora |
| Regla 3 | por docstring | 7 | test_regla_3_cada_fila_trae_monto_proveedores_invitados_y_cotizaciones_recibidas, test_regla_3_del_mas_reciente_al_mas_viejo, test_regla_3_la_cantidad_de_consultas_no_depende_de_la_cantidad_de_pedidos |
| Regla 4 | por docstring | 3 | test_regla_4_de_cns_prv_los_pedidos_de_un_proveedor_segun_el_alcance_de_quien_mira, test_regla_4_el_pedido_con_sus_detalles_agrupados_por_invernadero_y_su_monto, test_regla_4_un_pedido_cancelado_muestra_el_motivo_la_fecha_de_cierre_y_si_fue_automatica |
| Regla 5 | por docstring | 4 | test_regla_5_los_estados_del_enlace_vencido_anulado_y_reemplazado, test_regla_5_por_cada_invitado_si_cotizo_y_el_estado_de_su_enlace, test_regla_5_se_marca_el_envio_que_fallo |
| Regla 6 | por docstring | 2 | test_regla_6_la_cotizacion_se_ve_en_solo_lectura_desde_que_llega, test_regla_6_sin_cotizaciones_la_lista_esta_vacia |
| Regla 7 | por docstring | 23 | test_regla_3_reactivado_el_proveedor_los_enlaces_anulados_no_vuelven, test_regla_7_con_el_correo_sin_configurar_queda_pendiente, test_regla_7_el_enlace_anterior_pasa_a_reemplazado_y_hay_uno_nuevo_vigente |
| Regla 8 | por docstring | 4 | test_regla_8_el_agronomo_del_pedido_en_cotizacion_puede_cancelar, test_regla_8_el_gerente_no_cancela_a_mano, test_regla_8_un_pedido_cerrado_o_cancelado_no_se_cancela |
| Regla 9 | por docstring | 1 | test_regla_9_consultar_no_audita |

### CMP-CNS-PRV · Consultar Proveedor

Documento: `docs/casos_de_uso/compras/proveedores.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_y_regla_6_la_consulta_no_audita_ni_cambia_datos |
| Regla 1 | por docstring | 7 | test_el_contador_no_abre_los_proveedores_ni_sus_ordenes_desde_la_ficha, test_pre_a_el_gerente_y_el_agronomo_activos_consultan, test_regla_1_el_listado_va_por_nombre_con_los_activos_primero |
| Regla 2 | por docstring | 9 | test_regla_2_el_texto_busca_el_cuit_con_o_sin_guiones, test_regla_2_filtra_por_estado, test_regla_2_filtra_por_texto_en_razon_social_nombre_apellido_y_cuit |
| Regla 3 | por docstring | 3 | test_regla_3_el_listado_no_hace_una_consulta_por_proveedor, test_regla_3_el_listado_trae_solo_las_categorias_activas, test_regla_3_la_lista_muestra_nombre_cuit_contacto_categorias_y_estado |
| Regla 4 | por docstring | 7 | test_regla_4_de_cns_prv_los_pedidos_de_un_proveedor_segun_el_alcance_de_quien_mira, test_regla_4_la_ficha_de_un_inactivo_tambien_se_ve, test_regla_4_la_ficha_trae_el_proveedor_con_sus_categorias_activas |
| Regla 5 | por docstring | 9 | test_regla_5_el_agronomo_solo_consulta, test_regla_5_el_gerente_modifica_y_da_de_baja_a_un_activo, test_regla_5_el_gerente_solo_reactiva_a_un_inactivo |
| Regla 6 | por docstring | 2 | test_post_a_y_regla_6_la_consulta_no_audita_ni_cambia_datos, test_la_lista_no_audita |

### CMP-COR-RCP · Corregir Recepción

Documento: `docs/casos_de_uso/compras/correccion_y_reclamos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_la_cantidad_recibida_de_la_linea_baja_y_la_corregida_queda_en_la_correccion |
| Postcondición b | por docstring | 2 | test_post_b_el_lote_baja_con_un_movimiento_del_tipo_nuevo_y_su_vinculo, test_regla_22_de_8_16_el_transito_sube_en_lo_corregido |
| Postcondición c | por docstring | 2 | test_post_c_el_detalle_de_la_orden_vuelve_a_pendiente_y_la_orden_se_recalcula, test_post_c_una_linea_que_ya_estaba_pendiente_sigue_pendiente |
| Postcondición d | por docstring | 3 | test_post_d_dos_correcciones_sucesivas_valorizan_cada_una_su_diferencia, test_post_d_el_asiento_es_el_inverso_por_la_diferencia_de_valor_acumulado, test_post_d_tres_recepciones_parciales_una_correccion_y_el_pago_dejan_proveedores_en_cero |
| Postcondición e | por docstring | 2 | test_post_e_se_reevaluan_las_alertas_del_insumo_y_se_reactiva_la_de_stock_inconsistente, test_regla_11_de_8_15_si_el_stock_baja_de_lo_reservado_se_crea_la_alerta_de_stock_inconsistente |
| Postcondición f | por docstring | 1 | test_post_f_el_proveedor_sale_de_la_bandeja_de_pagos_pendientes_y_no_hay_aviso_nuevo |
| Postcondición g | por docstring | 1 | test_post_g_el_proveedor_recibe_un_correo_con_lo_corregido_y_lo_que_sigue_pendiente |
| Postcondición h | por docstring | 1 | test_post_h_un_registro_de_auditoria_nombra_todo_lo_que_la_correccion_creo_o_modifico |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | por docstring | 1 | test_ext_1a_el_gerente_corrige_sin_agronomo_y_queda_en_la_auditoria |
| Extensión 2a | por docstring | 2 | test_ext_2a_no_hay_recepciones_corregibles_si_el_proveedor_ya_tiene_su_pago, test_ext_2a_una_recepcion_sin_nada_recibido_no_es_corregible |
| Extensión 4a | por docstring | 4 | test_ext_4a_lo_que_cubrio_un_faltante_sin_lote_no_se_puede_corregir, test_ext_4a_si_el_lote_se_consumio_entero_la_linea_no_se_puede_corregir, test_ext_4a_un_lote_parcialmente_consumido_limita_lo_maximo_corregible |
| Extensión 4b | por docstring | 1 | test_ext_4b_una_linea_cerrada_con_faltante_no_se_puede_corregir |
| Extensión 5a | por docstring | 2 | test_ext_5a_la_cantidad_cero_negativa_o_con_demasiados_decimales_se_rechaza, test_ext_5a_no_se_corrige_mas_de_lo_recibido_ni_de_lo_corregible |
| Extensión 5b | por docstring | 1 | test_ext_5b_la_correccion_incluye_al_menos_una_linea |
| Extensión 9a | por docstring | 2 | test_ext_9a_si_el_lote_se_consume_entre_el_resumen_y_la_confirmacion_no_se_registra_nada, test_ext_9a_si_el_proveedor_ya_tiene_su_pago_no_se_corrige |
| Extensión 10a | por docstring | 2 | test_ext_10a_si_el_correo_no_sale_la_correccion_queda_registrada, test_ext_10a_sin_el_correo_configurado_no_sale_nada_y_la_correccion_se_registra |
| Regla «Solo en menos» | por docstring | 1 | test_regla_la_maxima_baja_con_lo_ya_corregido_de_esa_recepcion |
| Regla «Antes del pago» | ninguna | 0 |  |
| Regla «Solo si el lote conserva la cantidad» | ninguna | 0 |  |
| Regla «Asiento» | ninguna | 0 |  |
| Regla «Estado de la línea y de la orden» | ninguna | 0 |  |
| Regla «Tránsito» | ninguna | 0 |  |
| Regla «Aviso al proveedor» | ninguna | 0 |  |
| Regla «Alertas» | ninguna | 0 |  |

### CMP-CRR-FLT · Cerrar Detalle con Faltante

Documento: `docs/casos_de_uso/compras/recepcion.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 3 | test_flujo_principal_cierra_la_linea_con_su_motivo_y_baja_el_transito_de_lo_que_falta, test_post_a_el_motivo_se_guarda_sin_espacios_de_mas_y_cada_linea_tiene_el_suyo, test_post_a_se_puede_cerrar_una_linea_de_la_que_no_llego_nada |
| Postcondición b | por docstring | 1 | test_flujo_principal_cierra_la_linea_con_su_motivo_y_baja_el_transito_de_lo_que_falta |
| Postcondición c | por docstring | 3 | test_post_c_la_orden_queda_recibida_con_faltante_si_todas_las_lineas_estan_completas_o_cerradas, test_post_c_si_quedan_lineas_pendientes_la_orden_sigue_como_estaba, test_post_c_si_todo_se_cierra_sin_haber_recibido_nada_la_orden_queda_recibida_con_faltante |
| Postcondición d | por docstring | 1 | test_post_d_cerrar_puede_activar_la_alerta_de_insumo_bajo_el_minimo |
| Postcondición e | ninguna | 0 |  |
| Postcondición f | por docstring | 1 | test_post_f_cada_proveedor_recibe_un_correo_que_avisa_que_no_se_espera_el_resto_de_sus_lineas_cerradas |
| Postcondición g | por docstring | 3 | test_post_g_cada_insumo_del_invernadero_modificado_tiene_su_registro_con_el_transito_antes_y_despues, test_post_g_el_gerente_queda_en_la_auditoria_como_quien_cerro, test_post_g_un_registro_de_cierre_con_faltante_nombra_la_orden_y_las_lineas_cerradas |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | por docstring | 3 | test_ext_1a_el_gerente_ve_las_lineas_de_todos_los_invernaderos, test_post_g_el_gerente_queda_en_la_auditoria_como_quien_cerro, test_regla_quien_cierra_es_el_agronomo_a_cargo_de_cada_linea_o_el_gerente |
| Extensión 2a | por docstring | 2 | test_ext_2a_desde_una_recepcion_solo_se_ven_sus_lineas_que_siguen_pendientes, test_ext_11a_si_quedaron_lineas_pendientes_se_ofrece_cerrarlas_con_faltante |
| Extensión 4a | por docstring | 1 | test_ext_4a_el_motivo_de_cada_linea_es_obligatorio |
| Extensión 7b | por docstring | 2 | test_ext_7b_si_el_correo_no_sale_el_cierre_queda_registrado, test_ext_7b_sin_el_correo_configurado_no_sale_nada_y_el_cierre_se_registra |
| Extensión 7a | por docstring | 1 | test_ext_7a_una_linea_que_ya_no_esta_pendiente_no_se_cierra_y_no_se_cierra_ninguna |
| Regla «Cierre con faltante» | por docstring | 3 | test_ext_4a_el_motivo_de_cada_linea_es_obligatorio, test_post_a_el_motivo_se_guarda_sin_espacios_de_mas_y_cada_linea_tiene_el_suyo, test_post_a_se_puede_cerrar_una_linea_de_la_que_no_llego_nada |
| Regla «Tránsito» | por docstring | 1 | test_post_d_cerrar_puede_activar_la_alerta_de_insumo_bajo_el_minimo |
| Regla «Estado de la orden» | por docstring | 1 | test_post_c_la_orden_queda_recibida_con_faltante_si_todas_las_lineas_estan_completas_o_cerradas |
| Regla «Pago» | ninguna | 0 |  |
| Regla «Sin asiento» | por docstring | 1 | test_regla_sin_asiento_cerrar_no_mueve_dinero_ni_toca_el_stock_ni_las_reservas |
| Regla «Inconveniente no repuesto» | ninguna | 0 |  |

### CMP-CRR-RCL · Cerrar Reclamo a Proveedor

Documento: `docs/casos_de_uso/compras/correccion_y_reclamos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_flujo_principal_el_gerente_cierra_el_reclamo_emitido |
| Postcondición b | por docstring | 1 | test_post_b_un_registro_de_auditoria_nombra_el_reclamo_y_el_cambio_de_estado |
| Regla 1 | por docstring | 2 | test_regla_1_solo_se_cierra_un_reclamo_emitido, test_requisito_emitir_y_cerrar_a_la_vez_no_cierran_un_reclamo_sin_emitir |
| Regla 2 | por docstring | 1 | test_regla_2_un_reclamo_cerrado_no_se_reabre_ni_se_cierra_dos_veces |
| Regla 3 | por docstring | 1 | test_regla_3_el_cierre_no_cambia_el_stock_las_lineas_ni_el_pago_ni_manda_correo |

### CMP-EMT-RCL · Emitir Reclamo a Proveedor

Documento: `docs/casos_de_uso/compras/correccion_y_reclamos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_flujo_principal_el_gerente_emite_el_reclamo_y_sigue_abierto |
| Postcondición b | por docstring | 2 | test_post_b_la_alerta_recepcion_con_inconvenientes_del_reclamo_queda_resuelta, test_post_b_si_la_alerta_ya_estaba_resuelta_la_emision_no_falla |
| Postcondición c | por docstring | 2 | test_post_c_el_correo_lista_todos_los_inconvenientes_del_reclamo, test_post_c_el_proveedor_recibe_un_correo_con_la_recepcion_la_orden_y_cada_inconveniente |
| Postcondición d | por docstring | 1 | test_post_d_un_registro_de_auditoria_nombra_el_reclamo_y_el_cambio |
| Regla 1 | ninguna | 0 |  |
| Regla 2 | por docstring | 1 | test_regla_2_la_ficha_trae_la_recepcion_el_proveedor_el_invernadero_y_los_inconvenientes |
| Regla 3 | por docstring | 1 | test_regla_3_emitir_no_toca_lo_recibido_ni_el_stock_ni_los_pagos |
| Regla 4 | por docstring | 3 | test_regla_4_el_agronomo_solo_ve_los_reclamos_de_sus_invernaderos, test_regla_4_las_acciones_de_la_ficha_siguen_el_estado_del_reclamo_y_el_rol, test_la_ficha_muestra_los_reclamos_y_su_enlace_salvo_al_contador |

### CMP-ENV-COT · Enviar Cotización

Documento: `docs/casos_de_uso/compras/pedidos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_la_cotizacion_nace_propuesta_con_su_fecha_validez_observaciones_y_monto |
| Postcondición b | por docstring | 1 | test_post_b_una_linea_por_detalle_cotizado_con_cantidad_total_y_plazo |
| Postcondición c | por docstring | 1 | test_post_c_el_enlace_queda_usado_con_su_fecha_de_uso |
| Postcondición d | por docstring | 1 | test_post_d_el_proveedor_recibe_el_acuse_con_el_detalle_de_su_cotizacion |
| Postcondición e | ninguna | 0 |  |
| Postcondición f | por docstring | 1 | test_post_f_una_auditoria_con_origen_proveedor_mediante_enlace |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | por docstring | 1 | test_garantia_si_falla_el_registro_no_queda_nada_y_el_enlace_sigue_sirviendo |
| Extensión 2a | por docstring | 8 | test_ext_2a_cada_motivo_por_el_que_el_enlace_no_sirve_se_informa_sin_datos_del_pedido, test_ext_2a_un_enlace_inexistente_no_registra, test_ext_2a_un_enlace_reemplazado_o_anulado_no_registra |
| Extensión 2b | por docstring | 2 | test_ext_2b_y_11b_si_ya_envio_su_cotizacion_no_registra_otra, test_ext_2b_un_enlace_usado_muestra_la_cotizacion_en_solo_lectura_hasta_el_ultimo_segundo_del_dia_limite |
| Extensión 3a | ninguna | 0 |  |
| Extensión 6a | por docstring | 3 | test_ext_6a_cantidad_no_mayor_que_cero_o_con_mas_decimales_de_los_que_admite_la_unidad, test_paso_9_revisar_con_errores_los_muestra_junto_a_cada_campo_y_conserva_lo_escrito, test_dos_cancelaciones_a_la_vez_cancelan_una_sola_vez |
| Extensión 6b | por docstring | 1 | test_ext_6b_el_precio_tiene_que_ser_mayor_que_cero_y_con_hasta_dos_decimales |
| Extensión 6c | por docstring | 2 | test_ext_6c_el_plazo_es_un_entero_de_uno_o_mas, test_paso_9_revisar_con_errores_los_muestra_junto_a_cada_campo_y_conserva_lo_escrito |
| Extensión 8a | por docstring | 1 | test_ext_8a_una_cotizacion_sin_ningun_detalle_se_rechaza |
| Extensión 9a | por docstring | 2 | test_ext_9a_la_validez_es_obligatoria_y_no_anterior_a_la_fecha_limite, test_paso_9_revisar_con_errores_los_muestra_junto_a_cada_campo_y_conserva_lo_escrito |
| Extensión 10a | ninguna | 0 |  |
| Extensión 11a | por docstring | 4 | test_ext_11a_el_pedido_dejo_de_estar_en_cotizacion, test_ext_11a_el_proveedor_paso_a_inactivo, test_ext_11a_enviar_despues_de_la_fecha_limite_no_registra_y_lo_informa |
| Extensión 11b | por docstring | 4 | test_ext_11b_enviar_desde_dos_pestanas_registra_una_sola_y_informa_la_segunda, test_ext_11b_si_ya_existe_una_cotizacion_del_proveedor_aunque_el_enlace_siga_vigente, test_ext_2b_y_11b_si_ya_envio_su_cotizacion_no_registra_otra |
| Extensión 11c | por docstring | 8 | test_ext_11c_al_cubrirse_por_primera_vez_se_avisa_y_el_pedido_sigue_en_cotizacion, test_ext_11c_con_un_detalle_sin_cubrir_no_avisa, test_ext_11c_la_tolerancia_de_la_configuracion_cuenta |
| Extensión 12a | por docstring | 2 | test_ext_12a_con_el_correo_sin_configurar_la_cotizacion_se_registra_igual, test_ext_12a_si_el_acuse_no_sale_la_cotizacion_permanece |
| Regla «Enlace del proveedor» | por docstring | 2 | test_ext_2a_un_proveedor_inactivo_no_puede_cotizar, test_regla_el_dia_de_la_fecha_limite_todavia_sirve_y_el_siguiente_no |
| Regla «Una cotización por proveedor y por pedido» | por docstring | 1 | test_c8_una_cotizacion_por_proveedor_y_por_pedido |
| Regla «Líneas de la cotización» | por docstring | 1 | test_regla_una_linea_por_detalle_del_pedido_en_cada_cotizacion |
| Regla «Detalles abiertos» | ninguna | 0 |  |
| Regla «Cantidad cotizada» | por docstring | 1 | test_regla_cantidad_cotizada_puede_superar_la_pedida |
| Regla «Precio unitario cotizado» | ninguna | 0 |  |
| Regla «Plazo de entrega» | ninguna | 0 |  |
| Regla «Subtotal y monto» | por docstring | 1 | test_regla_monto_de_la_cotizacion_es_la_suma_de_los_totales_de_sus_lineas |
| Regla «Observaciones» | solo por nombre | 1 | test_regla_observaciones_opcionales_hasta_mil_caracteres |
| Regla «Insumo cotizado» | ninguna | 0 |  |
| Regla «Validez de la cotización» | por docstring | 1 | test_regla_validez_propuesta_es_la_fecha_limite_mas_los_dias_de_la_configuracion |
| Regla «Estado inicial» | ninguna | 0 |  |
| Regla «Información visible» | por docstring | 1 | test_regla_el_proveedor_no_ve_el_precio_de_referencia_ni_a_los_otros_invitados_ni_otras_cotizaciones |
| Regla «Pedido cubierto» | por docstring | 3 | test_ext_11c_con_un_detalle_sin_cubrir_no_avisa, test_ext_11c_la_tolerancia_de_la_configuracion_cuenta, test_ext_11c_una_cotizacion_que_no_alcanza_no_avisa_hasta_que_la_suma_cubre |
| Regla «Destinatario del aviso de pedido cubierto» | ninguna | 0 |  |
| Regla «Proveedor que pasa a inactivo» | por docstring | 1 | test_regla_la_cotizacion_enviada_de_un_proveedor_que_paso_a_inactivo_se_mantiene |

### CMP-GNR-ODC · Generar Orden de Compra

Documento: `docs/casos_de_uso/compras/ordenes_de_compra.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_la_orden_nace_pendiente_con_la_fecha_de_hoy_el_monto_y_las_observaciones, test_regla_orden_nace_pendiente_sin_gerente_ni_fecha_de_resolucion |
| Postcondición b | por docstring | 2 | test_post_b_si_el_proveedor_cotizo_de_mas_el_detalle_copia_lo_cotizado, test_post_b_un_detalle_por_linea_elegida_copia_cantidad_cotizada_y_total |
| Postcondición c | por docstring | 2 | test_post_c_las_elegidas_pasan_a_seleccionada_y_el_resto_a_descartada, test_post_c_una_cotizacion_ya_descartada_se_deja_como_esta |
| Postcondición d | por docstring | 1 | test_post_d_el_pedido_pasa_a_cerrado_con_la_fecha_de_hoy |
| Postcondición e | por docstring | 1 | test_post_e_se_notifica_al_gerente_la_orden_pendiente |
| Postcondición f | por docstring | 2 | test_post_f_cada_proveedor_descartado_recibe_un_correo_y_los_seleccionados_nada, test_post_f_el_correo_de_descarte_lleva_pedido_fecha_y_monto_y_no_a_los_otros_proveedores |
| Postcondición g | por docstring | 1 | test_post_g_y_h_un_registro_de_auditoria_con_el_pedido_las_cotizaciones_la_orden_y_los_detalles |
| Postcondición h | por docstring | 1 | test_post_g_y_h_un_registro_de_auditoria_con_el_pedido_las_cotizaciones_la_orden_y_los_detalles |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | por docstring | 1 | test_garantia_si_falla_la_auditoria_no_queda_nada_ni_sale_ningun_aviso |
| Extensión 1a | ninguna | 0 |  |
| Extensión 1a1 | por docstring | 3 | test_ext_1a1_un_pedido_cancelado_informa_su_estado_sin_orden, test_ext_1a1_un_pedido_que_ya_no_esta_en_cotizacion_informa_su_estado_y_su_orden, test_ext_1a1_un_pedido_que_ya_no_esta_en_cotizacion_vuelve_a_su_ficha_con_el_motivo |
| Extensión 4a | por docstring | 4 | test_ext_4a_ofertas_insuficientes_cuando_todas_juntas_no_alcanzan_el_minimo, test_ext_4a_un_detalle_sin_lineas_se_marca_sin_ofertas_y_no_se_puede_generar, test_ext_4b_y_4c_sin_esa_cotizacion_un_detalle_que_no_alcanza_aplica_la_extension_4a |
| Extensión 4b | por docstring | 4 | test_ext_4b_una_cotizacion_de_un_proveedor_inactivo_se_muestra_pero_no_se_puede_elegir, test_ext_4b_y_4c_sin_esa_cotizacion_un_detalle_que_no_alcanza_aplica_la_extension_4a, test_ext_4b_y_4c_una_cotizacion_no_elegible_no_se_puede_elegir |
| Extensión 4c | por docstring | 3 | test_ext_4b_y_4c_sin_esa_cotizacion_un_detalle_que_no_alcanza_aplica_la_extension_4a, test_ext_4b_y_4c_una_cotizacion_no_elegible_no_se_puede_elegir, test_ext_4c_una_cotizacion_con_la_validez_vencida_se_muestra_pero_no_se_puede_elegir |
| Extensión 5a | ninguna | 0 |  |
| Extensión 6a | solo por nombre | 1 | test_ext_6a_quitar_saca_la_cotizacion_y_conserva_las_demas |
| Extensión 6b | por docstring | 3 | test_el_resumen_sin_exceso_no_trae_advertencias, test_ext_6b_comprar_de_mas_solo_advierte_e_informa_la_diferencia_de_cada_detalle, test_ext_6b_comprar_de_mas_solo_advierte |
| Extensión 8a | por docstring | 2 | test_ext_8a_la_cobertura_se_verifica_tambien_al_registrar, test_ext_8a_un_detalle_sin_cubrir_se_senala_con_cuanto_le_falta |
| Extensión 10a | solo por nombre | 1 | test_ext_10a_volver_a_corregir_devuelve_la_eleccion_sin_generar_nada |
| Extensión 11a | por docstring | 4 | test_ext_11a_si_el_pedido_se_cancelo_no_se_registra_ningun_cambio_e_informa_el_estado, test_regla_una_orden_por_pedido_la_segunda_generacion_se_rechaza, test_requisito_cancelar_mientras_se_genera_gana_la_cancelacion |
| Extensión 11b | por docstring | 3 | test_ext_11b_si_un_proveedor_elegido_se_dio_de_baja_no_se_registra_nada, test_ext_11b_si_vencio_la_validez_de_una_elegida_no_se_registra_nada, test_ext_11b_si_un_proveedor_se_dio_de_baja_se_vuelve_a_la_eleccion_sin_esa_cotizacion |
| Extensión 12a | por docstring | 2 | test_ext_12a_con_el_correo_sin_configurar_la_orden_permanece_y_no_sale_nada, test_ext_12a_si_el_correo_falla_o_no_esta_configurado_la_orden_permanece |
| Extensión 12b | por docstring | 2 | test_ext_12b_sin_gerente_activo_la_orden_queda_pendiente_y_no_hay_notificacion, test_ext_12b_sin_gerente_activo_el_mensaje_final_lo_dice |
| Regla «Aviso de vencimiento (InfoPonia)» | por docstring | 2 | test_paso_2_dice_cuando_las_cotizaciones_no_alcanzan, test_regla_aviso_de_vencimiento_el_texto_dice_cuantas_cotizaciones_hay_para_revisar |
| Regla «Pedido resoluble» | por docstring | 3 | test_regla_pedido_resoluble_exige_al_menos_una_cotizacion_propuesta, test_regla_pedido_resoluble_exige_estar_en_cotizacion, test_regla_pedido_resoluble_exige_fecha_limite_vencida |
| Regla «Agrónomo del pedido» | por docstring | 3 | test_regla_agronomo_del_pedido_otro_agronomo_no_lo_abre_y_uno_inexistente_es_404, test_regla_agronomo_del_pedido_solo_ve_los_suyos, test_requisito_solo_el_agronomo_del_pedido_genera |
| Regla «Una orden por pedido» | por docstring | 1 | test_regla_una_orden_por_pedido_la_segunda_generacion_se_rechaza |
| Regla «Cotización elegida completa» | por docstring | 3 | test_regla_cotizacion_elegida_completa_se_elige_con_todas_sus_lineas, test_regla_cotizacion_elegida_completa_una_cotizacion_repetida_se_rechaza, test_regla_cotizacion_elegida_completa_una_de_otro_pedido_o_ya_resuelta_es_invalida |
| Regla «Cobertura mínima de un detalle» | ninguna | 0 |  |
| Regla «Proveedor inactivo» | por docstring | 1 | test_ext_4b_una_cotizacion_de_un_proveedor_inactivo_se_muestra_pero_no_se_puede_elegir |
| Regla «Cotización con la validez vencida» | por docstring | 1 | test_ext_4c_una_cotizacion_con_la_validez_vencida_se_muestra_pero_no_se_puede_elegir |
| Regla «Presentación» | por docstring | 4 | test_regla_presentacion_el_sistema_no_preselecciona_ninguna_cotizacion, test_regla_presentacion_las_lineas_de_un_detalle_van_del_unitario_mas_barato_al_mas_caro, test_regla_presentacion_las_lineas_de_una_cotizacion_no_elegible_se_muestran_marcadas |
| Regla «Detalles de la orden» | por docstring | 1 | test_post_b_un_detalle_por_linea_elegida_copia_cantidad_cotizada_y_total |
| Regla «Resolución en una sola operación» | ninguna | 0 |  |
| Regla «Monto de la orden» | por docstring | 1 | test_regla_monto_de_la_orden_total_estimado_y_diferencia_en_pesos_y_porcentaje |
| Regla «Fecha de entrega esperada» | ninguna | 0 |  |
| Regla «Avisos» | por docstring | 2 | test_post_e_se_notifica_al_gerente_la_orden_pendiente, test_post_f_cada_proveedor_descartado_recibe_un_correo_y_los_seleccionados_nada |
| Regla «Cantidad en tránsito» | por docstring | 1 | test_garantia_no_modifica_stock_transito_alertas_ni_contabilidad |

### CMP-MOD-PRV · Modificar Proveedor

Documento: `docs/casos_de_uso/compras/proveedores.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_regla_2_telefono_correo_razon_social_y_especialidades_se_modifican_siempre |
| Postcondición b | por docstring | 4 | test_post_b_audita_solo_los_campos_modificados_con_antes_y_despues, test_post_b_la_auditoria_lista_los_nombres_de_las_categorias_antes_y_despues, test_post_b_un_cambio_de_cuit_se_audita_con_los_once_digitos |
| Regla 1 | por docstring | 7 | test_regla_1_el_cuit_es_unico_entre_todos_activos_e_inactivos, test_regla_1_el_telefono_puede_quedar_vacio, test_regla_1_las_validaciones_son_las_del_alta |
| Regla 2 | por docstring | 12 | test_regla_2_de_mod_un_proveedor_con_cotizaciones_tiene_pedidos, test_regla_2_de_mod_un_proveedor_invitado_a_un_pedido_tiene_pedidos, test_regla_2_con_pedidos_u_ordenes_el_mismo_cuit_no_es_un_cambio |
| Regla 3 | ninguna | 0 |  |
| Regla 4 | por docstring | 5 | test_regla_4_de_mod_una_categoria_dada_de_baja_conserva_su_vinculo_al_reactivar, test_regla_4_el_vinculo_con_una_categoria_dada_de_baja_se_conserva, test_regla_4_se_puede_quitar_una_categoria_activa_pero_no_una_dada_de_baja |

### CMP-REG-PAG · Registrar Pago a Proveedor

Documento: `docs/casos_de_uso/compras/pagos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 3 | test_post_a_el_monto_por_linea_es_el_total_si_se_recibio_todo, test_post_a_el_monto_por_linea_es_lo_recibido_por_el_unitario_si_se_recibio_una_parte_o_se_cerro_con_faltante, test_post_a_el_pago_queda_asociado_a_la_orden_y_al_proveedor_con_la_fecha_el_medio_y_el_monto |
| Postcondición b | por docstring | 4 | test_post_b_el_asiento_es_debe_proveedores_haber_banco_para_los_medios_que_no_son_efectivo, test_post_b_el_asiento_lleva_la_fecha_elegida_del_pago, test_post_b_el_efectivo_sale_de_caja |
| Postcondición c | por docstring | 1 | test_post_c_el_proveedor_deja_de_figurar_en_la_bandeja_y_el_aviso_queda_como_historia |
| Postcondición d | por docstring | 1 | test_post_d_el_proveedor_recibe_un_correo_con_el_monto_el_medio_la_fecha_y_la_orden |
| Postcondición e | por docstring | 1 | test_post_e_se_audita_el_pago_con_el_actor_los_afectados_y_el_asiento |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | por docstring | 1 | test_ext_b_si_falla_la_auditoria_del_pago_tampoco_queda_el_asiento |
| Extensión 1a | por docstring | 2 | test_ext_1a_con_contador_activo_el_gerente_no_registra, test_ext_1a_sin_contador_activo_el_gerente_registra_y_queda_como_autor_en_la_auditoria |
| Extensión 2a | ninguna | 0 |  |
| Extensión 5a | por docstring | 2 | test_ext_5a_el_medio_es_obligatorio_y_no_se_preselecciona_ninguno, test_ext_5a_un_medio_que_no_es_de_la_lista_se_rechaza |
| Extensión 5b | por docstring | 4 | test_ext_5b_una_fecha_anterior_al_primer_ejercicio_se_rechaza, test_ext_5b_una_fecha_de_un_ejercicio_cerrado_se_rechaza, test_ext_5b_una_fecha_en_un_ejercicio_en_cierre_se_acepta |
| Extensión 9a | por docstring | 2 | test_ext_9a_si_el_correo_no_sale_el_pago_queda_registrado, test_ext_9a_sin_el_correo_configurado_no_sale_nada_y_el_pago_se_registra |
| Extensión 8a | por docstring | 2 | test_ext_8a_el_detalle_de_un_par_ya_pagado_informa_el_pago, test_ext_8a_un_segundo_pago_del_mismo_par_se_rechaza_y_dice_cual_es |
| Extensión 8b | por docstring | 2 | test_ext_8b_con_banco_las_cuentas_que_no_se_usan_no_importan, test_ext_8b_si_falta_la_cuenta_caja_no_se_registra_nada_y_se_informa_cual |
| Regla «Quién registra» | ninguna | 0 |  |
| Regla «Pago diferido» | por docstring | 3 | test_pre_b_con_lineas_pendientes_no_hay_pago_que_registrar, test_pre_b_con_una_sola_linea_pendiente_de_las_dos_tampoco, test_regla_pago_diferido_el_otro_proveedor_de_la_orden_se_paga_aparte |
| Regla «Sin recepción, sin pago» | por docstring | 1 | test_regla_sin_recepcion_sin_pago_si_de_ninguna_linea_se_recibio_algo_no_hay_pago_ni_asiento |
| Regla «Monto» | por docstring | 1 | test_regla_monto_no_lo_escribe_el_actor_el_servicio_no_recibe_un_monto |
| Regla «Medio de pago» | por docstring | 3 | test_ext_5a_un_medio_que_no_es_de_la_lista_se_rechaza, test_post_b_el_asiento_es_debe_proveedores_haber_banco_para_los_medios_que_no_son_efectivo, test_post_b_el_efectivo_sale_de_caja |
| Regla «Asiento» | ninguna | 0 |  |
| Regla «Fecha» | por docstring | 3 | test_ext_5b_una_fecha_en_un_ejercicio_en_cierre_se_acepta, test_post_b_el_asiento_lleva_la_fecha_elegida_del_pago, test_regla_fecha_sin_fecha_es_hoy |
| Regla «Sin anulación» | ninguna | 0 |  |
| Regla «Aviso y bandeja» | ninguna | 0 |  |
| Regla «Baja del proveedor» | ninguna | 0 |  |

### CMP-REG-RCP · Registrar Recepción de Mercadería

Documento: `docs/casos_de_uso/compras/recepcion.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_la_recepcion_queda_con_la_fecha_de_hoy_las_observaciones_la_orden_y_el_agronomo |
| Postcondición b | por docstring | 1 | test_post_b_se_crea_un_detalle_de_recepcion_por_cada_linea_recibida_con_su_cantidad |
| Postcondición c | por docstring | 5 | test_post_c_cada_fecha_de_vencimiento_distinta_forma_su_lote_con_su_movimiento_y_su_vinculo, test_post_c_cubre_primero_el_faltante_sin_lote_y_el_resto_forma_el_lote, test_post_c_el_lote_nuevo_lleva_la_cantidad_el_ingreso_de_hoy_y_el_vencimiento |
| Postcondición d | por docstring | 1 | test_post_d_la_linea_pasa_a_completo_cuando_lo_recibido_acumulado_iguala_lo_pedido |
| Postcondición e | por docstring | 4 | test_post_e_la_orden_queda_recibida_con_faltante_si_todas_estan_completas_o_cerradas_y_una_cerrada, test_post_e_la_orden_queda_recibida_si_todas_sus_lineas_estan_completas, test_post_e_la_primera_recepcion_pone_la_orden_parcialmente_recibida |
| Postcondición f | por docstring | 3 | test_post_e_una_recepcion_en_cero_igual_pone_la_orden_parcialmente_recibida_sin_ingresar_nada, test_post_f_el_asiento_es_debe_insumos_en_stock_haber_proveedores_originado_en_la_recepcion, test_post_f_el_asiento_suma_el_valor_de_todas_las_lineas_recibidas |
| Postcondición g | por docstring | 2 | test_post_g_recibir_resuelve_la_alerta_de_bajo_el_minimo_si_el_insumo_deja_de_estarlo, test_regla_12_de_8_15_recibir_resuelve_la_alerta_de_bajo_el_minimo_si_deja_de_estarlo |
| Postcondición h | por docstring | 1 | test_post_h_el_proveedor_recibe_un_correo_con_lo_recibido_lo_no_aceptado_y_lo_pendiente |
| Postcondición i | por docstring | 2 | test_post_i_cada_inconveniente_queda_con_su_tipo_cantidad_y_descripcion_en_su_linea, test_post_sin_inconvenientes_no_hay_reclamo_ni_alerta_ni_vinculo |
| Postcondición j | por docstring | 2 | test_post_j_el_reclamo_nace_abierto_y_sin_emitir_y_agrupa_todos_los_inconvenientes_de_la_recepcion, test_post_sin_inconvenientes_no_hay_reclamo_ni_alerta_ni_vinculo |
| Postcondición k | por docstring | 2 | test_post_k_la_alerta_para_el_gerente_es_activa_y_no_leida_e_identifica_la_recepcion, test_post_sin_inconvenientes_no_hay_reclamo_ni_alerta_ni_vinculo |
| Postcondición l | por docstring | 3 | test_post_l_cada_insumo_del_invernadero_modificado_tiene_su_registro_con_el_transito_antes_y_despues, test_post_l_el_asiento_lo_audita_la_funcion_de_asientos_y_no_la_recepcion, test_post_l_un_registro_de_auditoria_nombra_todo_lo_que_la_recepcion_creo_o_modifico |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | por docstring | 2 | test_ext_1a_el_gerente_registra_la_recepcion_sin_agronomo_y_queda_en_la_auditoria, test_ext_1a_el_gerente_ve_las_entregas_de_todos_los_invernaderos_y_un_agronomo_sin_destinos_ninguna |
| Extensión 4a | por docstring | 2 | test_ext_4a_una_linea_de_un_destino_inactivo_se_lista_sin_permitir_recibirla, test_ext_4a_y_9b_una_linea_de_un_invernadero_o_un_insumo_inactivo_no_se_recibe |
| Extensión 4a1 | por docstring | 1 | test_ext_4a1_una_entrega_con_todo_el_destino_inactivo_se_marca_bloqueada |
| Extensión 5a | por docstring | 2 | test_ext_5a_lo_danado_no_cuenta_como_recibido_y_la_linea_sigue_pendiente_por_esa_cantidad, test_post_i_cada_inconveniente_queda_con_su_tipo_cantidad_y_descripcion_en_su_linea |
| Extensión 5a.1a | ninguna | 0 |  |
| Extensión 5b | ninguna | 0 |  |
| Extensión 5c | por docstring | 1 | test_post_i_cada_inconveniente_queda_con_su_tipo_cantidad_y_descripcion_en_su_linea |
| Extensión 5d | por docstring | 1 | test_ext_5d_una_linea_tiene_a_lo_sumo_un_inconveniente_de_cada_tipo |
| Extensión 5e | por docstring | 2 | test_ext_5e_un_vencimiento_anterior_a_hoy_no_es_un_ingreso, test_regla_extension_5e_nunca_ingresa_un_lote_ya_vencido |
| Extensión 7a | por docstring | 1 | test_ext_7a_la_cantidad_recibida_no_supera_lo_que_falta_recibir |
| Extensión 7b | por docstring | 1 | test_ext_7b_una_cantidad_negativa_o_con_decimales_que_la_unidad_no_admite_se_rechaza |
| Extensión 7c | por docstring | 1 | test_ext_7c_una_linea_en_cero_solo_se_registra_con_un_inconveniente_que_no_sea_otro |
| Extensión 7d | por docstring | 1 | test_ext_7d_la_recepcion_incluye_al_menos_una_linea |
| Extensión 7e | por docstring | 1 | test_ext_7e_un_inconveniente_incompleto_se_rechaza |
| Extensión 7f | ninguna | 0 |  |
| Extensión 8a | ninguna | 0 |  |
| Extensión 9a | por docstring | 1 | test_ext_9a_una_linea_que_ya_no_esta_pendiente_no_se_recibe |
| Extensión 9b | por docstring | 1 | test_ext_4a_y_9b_una_linea_de_un_invernadero_o_un_insumo_inactivo_no_se_recibe |
| Extensión 10a | por docstring | 2 | test_ext_10a_si_el_correo_no_sale_la_recepcion_queda_registrada, test_ext_10a_sin_el_correo_configurado_no_sale_nada_y_la_recepcion_se_registra |
| Extensión 11a | ninguna | 0 |  |
| Regla «Quién registra» | por docstring | 4 | test_ext_1a_el_gerente_registra_la_recepcion_sin_agronomo_y_queda_en_la_auditoria, test_paso_4_las_lineas_de_una_entrega_respetan_el_alcance_y_la_existencia, test_regla_el_agronomo_de_otro_invernadero_de_la_misma_orden_no_registra_la_recepcion |
| Regla «Una recepción» | solo por nombre | 1 | test_regla_una_recepcion_que_apunta_a_una_orden_que_no_existe_es_404 |
| Regla «Línea recibible» | por docstring | 2 | test_ext_9a_una_linea_que_ya_no_esta_pendiente_no_se_recibe, test_paso_2_solo_las_ordenes_aprobadas_o_parcialmente_recibidas_con_lineas_pendientes |
| Regla «Cantidad recibida» | por docstring | 1 | test_ext_7c_una_linea_en_cero_solo_se_registra_con_un_inconveniente_que_no_sea_otro |
| Regla «Inconvenientes» | por docstring | 1 | test_ext_5a_lo_danado_no_cuenta_como_recibido_y_la_linea_sigue_pendiente_por_esa_cantidad |
| Regla «Retraso» | por docstring | 1 | test_paso_2_una_linea_atrasada_marca_los_dias_de_atraso_y_la_entrega_mas_proxima |
| Regla «Reclamo sin emitir» | por docstring | 1 | test_post_j_el_reclamo_nace_abierto_y_sin_emitir_y_agrupa_todos_los_inconvenientes_de_la_recepcion |
| Regla «Estado de la línea» | ninguna | 0 |  |
| Regla «Estado de la orden» | por docstring | 2 | test_post_e_la_primera_recepcion_pone_la_orden_parcialmente_recibida, test_post_e_una_recepcion_en_cero_igual_pone_la_orden_parcialmente_recibida_sin_ingresar_nada |
| Regla «Stock y tránsito» | ninguna | 0 |  |
| Regla «Movimiento de insumo» | ninguna | 0 |  |
| Regla «Lotes de la recepción» | por docstring | 3 | test_post_c_cada_fecha_de_vencimiento_distinta_forma_su_lote_con_su_movimiento_y_su_vinculo, test_post_c_cubre_primero_el_faltante_sin_lote_y_el_resto_forma_el_lote, test_regla_el_vencimiento_es_obligatorio_si_el_insumo_lo_controla_y_no_va_si_no_lo_controla |
| Regla «Asiento» | ninguna | 0 |  |
| Regla «Precio de referencia» | ninguna | 0 |  |
| Regla «Alerta de insumo bajo el mínimo» | ninguna | 0 |  |
| Regla «Destino inactivo» | por docstring | 1 | test_ext_4a_y_9b_una_linea_de_un_invernadero_o_un_insumo_inactivo_no_se_recibe |
| Regla «Fecha de recepción» | ninguna | 0 |  |
| Regla «Pago diferido» | ninguna | 0 |  |
| Regla «Avisos» | ninguna | 0 |  |

### CMP-RLZ-PED · Realizar Pedido

Documento: `docs/casos_de_uso/compras/pedidos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 3 | test_post_a_el_pedido_de_dos_invernaderos_agrupa_los_detalles, test_post_a_el_pedido_nace_en_cotizacion_con_sus_fechas_y_su_agronomo, test_regla_pedido_nace_en_cotizacion_sin_fecha_de_cierre |
| Postcondición b | por docstring | 2 | test_post_a_el_pedido_de_dos_invernaderos_agrupa_los_detalles, test_post_b_un_detalle_por_par_con_el_precio_de_referencia_copiado_ahora |
| Postcondición c | por docstring | 2 | test_post_c_y_d_una_invitacion_y_un_enlace_vigente_por_proveedor_sin_guardar_el_token, test_regla_un_proveedor_se_invita_una_sola_vez_por_pedido |
| Postcondición d | por docstring | 1 | test_post_c_y_d_una_invitacion_y_un_enlace_vigente_por_proveedor_sin_guardar_el_token |
| Postcondición e | por docstring | 1 | test_post_e_cada_proveedor_recibe_su_correo_con_su_enlace_el_detalle_y_la_fecha_limite |
| Postcondición f | por docstring | 1 | test_post_f_alerta_de_bajo_el_minimo_sigue_sin_resolver |
| Postcondición g | por docstring | 1 | test_post_g_un_registro_de_auditoria_con_el_pedido_los_detalles_y_las_invitaciones |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | por docstring | 1 | test_ext_b_si_falla_el_registro_no_queda_nada_ni_sale_ningun_correo |
| Extensión 1a | por docstring | 2 | test_post_f_alerta_de_bajo_el_minimo_sigue_sin_resolver, test_ext_1a_pedir_desde_la_alerta_o_el_inicio_incluye_ese_insumo_con_la_cantidad_sugerida |
| Extensión 2a | por docstring | 2 | test_ext_2a_sin_insumos_bajo_el_minimo_da_una_lista_vacia, test_ext_2a_sin_insumos_bajo_el_minimo_se_informa_y_se_sigue_con_el_catalogo |
| Extensión 3a | por docstring | 4 | test_ext_3a_el_catalogo_de_un_invernadero_a_cargo_ofrece_sus_insumos_habilitados_con_su_stock, test_ext_3a_el_catalogo_de_un_invernadero_ajeno_se_rechaza, test_ext_3a_1a_si_los_datos_de_la_habilitacion_no_sirven_se_muestran_sus_errores |
| Extensión 3a.1a | por docstring | 1 | test_ext_3a_1a_si_los_datos_de_la_habilitacion_no_sirven_se_muestran_sus_errores |
| Extensión 3b | por docstring | 1 | test_pasos_3_y_4_agregar_y_quitar_un_insumo_vuelve_a_dibujar_el_formulario_sin_perder_lo_escrito |
| Extensión 4a | por docstring | 2 | test_ext_4a_la_cantidad_tiene_que_ser_mayor_que_cero_y_con_los_decimales_de_la_unidad, test_extensiones_4a_5a_8a_y_8b_los_errores_vuelven_junto_a_cada_campo_y_se_conserva_lo_escrito |
| Extensión 4b | por docstring | 3 | test_ext_4b_el_mismo_par_insumo_invernadero_no_se_repite, test_regla_detalle_unico_un_par_insumo_invernadero_por_pedido, test_regla_la_misma_fila_no_se_agrega_dos_veces_desde_la_lista |
| Extensión 4c | por docstring | 10 | test_ext_4c_el_resumen_advierte_del_insumo_ya_pedido_y_deja_continuar, test_ext_4c_entre_varios_gana_el_pedido_mas_reciente, test_ext_4c_la_lista_de_insumos_bajo_el_minimo_marca_el_que_tiene_orden_pendiente |
| Extensión 5a | por docstring | 2 | test_ext_5a_un_pedido_sin_detalles_se_rechaza, test_extensiones_4a_5a_8a_y_8b_los_errores_vuelven_junto_a_cada_campo_y_se_conserva_lo_escrito |
| Extensión 6a | ninguna | 0 |  |
| Extensión 7a | por docstring | 2 | test_ext_7a_el_filtro_por_especialidad_propuesto_usa_las_categorias_de_los_insumos_del_pedido, test_ext_7a_y_7b_el_filtro_propuesto_por_categoria_y_seleccionar_todos |
| Extensión 7b | por docstring | 1 | test_ext_7a_y_7b_el_filtro_propuesto_por_categoria_y_seleccionar_todos |
| Extensión 8a | por docstring | 4 | test_ext_8a_la_fecha_limite_tiene_que_ser_desde_manana, test_ext_8a_sin_fecha_limite_se_rechaza, test_regla_fecha_limite_es_posterior_al_dia_del_pedido |
| Extensión 8b | por docstring | 2 | test_ext_8b_sin_proveedores_se_rechaza, test_extensiones_4a_5a_8a_y_8b_los_errores_vuelven_junto_a_cada_campo_y_se_conserva_lo_escrito |
| Extensión 10a | por docstring | 1 | test_10a_volver_a_corregir_conserva_los_datos_sin_validar |
| Extensión 11a | por docstring | 6 | test_ext_5b_un_proveedor_dado_de_baja_entre_la_lectura_y_el_bloqueo_no_se_invita, test_ext_11a_un_insumo_que_dejo_de_estar_habilitado_no_registra_nada, test_ext_11a_un_invernadero_que_dejo_de_estar_activo_no_registra_nada |
| Extensión 12a | por docstring | 4 | test_ext_12a_si_un_correo_falla_el_pedido_y_la_invitacion_quedan_y_el_enlace_queda_pendiente, test_ext_12a_solo_falla_el_de_un_proveedor_y_el_otro_sale, test_ext_12a_un_envio_correcto_deja_el_enlace_enviado |
| Regla «Insumo pedible» | por docstring | 2 | test_regla_insumo_no_pedible_se_rechaza, test_regla_insumo_pedible_solo_activo_habilitado_en_invernadero_activo_a_cargo |
| Regla «Insumo bajo el mínimo» | por docstring | 3 | test_regla_bajo_el_minimo_es_libre_mas_transito_menor_que_el_minimo_con_su_sugerida, test_regla_el_stock_libre_no_cuenta_lotes_vencidos, test_regla_sin_minimo_no_esta_bajo_el_minimo |
| Regla «Cantidad sugerida» | por docstring | 1 | test_regla_bajo_el_minimo_es_libre_mas_transito_menor_que_el_minimo_con_su_sugerida |
| Regla «Cantidad pedida» | por docstring | 2 | test_ext_4a_la_cantidad_tiene_que_ser_mayor_que_cero_y_con_los_decimales_de_la_unidad, test_regla_detalle_cantidad_y_precio_son_mayores_que_cero |
| Regla «Detalle único» | por docstring | 3 | test_ext_4b_el_mismo_par_insumo_invernadero_no_se_repite, test_regla_el_mismo_insumo_puede_ir_a_invernaderos_distintos, test_regla_detalle_unico_un_par_insumo_invernadero_por_pedido |
| Regla «Insumo ya pedido» | por docstring | 1 | test_ext_4c_el_resumen_advierte_del_insumo_ya_pedido_y_deja_continuar |
| Regla «Precio y monto estimado» | por docstring | 3 | test_post_b_un_detalle_por_par_con_el_precio_de_referencia_copiado_ahora, test_post_resumen_agrupa_por_invernadero_con_subtotales_y_monto_estimado, test_regla_monto_estimado_es_la_suma_de_cantidad_por_precio_de_referencia |
| Regla «Fecha límite de cotizaciones» | por docstring | 2 | test_regla_fecha_limite_propuesta_es_hoy_mas_los_dias_de_la_configuracion, test_regla_fecha_limite_es_posterior_al_dia_del_pedido |
| Regla «Proveedores invitables» | por docstring | 3 | test_regla_proveedores_invitables_son_los_activos_con_su_especialidad, test_regla_un_proveedor_inactivo_o_inexistente_no_se_puede_invitar, test_pasos_6_y_8_la_fecha_limite_propuesta_y_los_proveedores_activos_sin_marcar |
| Regla «Enlace del proveedor» | ninguna | 0 |  |
| Regla «Estado inicial» | ninguna | 0 |  |
| Regla «Efectos sobre el inventario» | por docstring | 1 | test_garantia_el_pedido_no_modifica_stock_transito_minimo_ni_reservas |
| Regla «Alerta de insumo bajo el mínimo» | ninguna | 0 |  |

### CON-ABR-EJE · Abrir Ejercicio Contable

Documento: `docs/casos_de_uso/contabilidad/ejercicio.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_el_ejercicio_abierto_pasa_a_en_cierre, test_regla_2_al_dia_siguiente_del_cierre_abre_el_nuevo |
| Postcondición b | por docstring | 3 | test_post_b_el_nuevo_empieza_el_dia_siguiente_al_cierre_aunque_pasen_dias, test_post_b_el_nuevo_empieza_el_dia_siguiente_al_cierre_del_anterior_y_dura_doce_meses, test_regla_2_al_dia_siguiente_del_cierre_abre_el_nuevo |
| Postcondición c | por docstring | 4 | test_post_c_avisa_al_contador_que_el_ejercicio_paso_a_en_cierre, test_post_c_el_aviso_numera_el_ejercicio_por_fecha_de_inicio, test_post_c_sin_contador_avisa_al_gerente |
| Postcondición d | por docstring | 3 | test_post_d_avisa_que_se_cerro_solo, test_post_d_cerrado_sin_contador_aunque_haya_uno_activo, test_post_d_el_anterior_en_cierre_se_cierra_solo_antes_de_abrir_el_nuevo |
| Postcondición e | por docstring | 2 | test_post_e_audita_con_origen_infoponia, test_post_e_audita_el_cierre_automatico |
| Regla 1 | por docstring | 4 | test_post_d_el_anterior_en_cierre_se_cierra_solo_antes_de_abrir_el_nuevo, test_regla_1_si_el_abierto_no_vencio_no_hace_nada, test_regla_1_tras_la_apertura_hay_un_abierto_y_uno_en_cierre_a_lo_sumo |
| Regla 2 | por docstring | 3 | test_regla_1_si_el_abierto_no_vencio_no_hace_nada, test_regla_2_al_dia_siguiente_del_cierre_abre_el_nuevo, test_regla_2_de_con_abr_eje_el_dia_exacto_de_cierre_el_ejercicio_sigue_abierto_en_el_resumen |
| Regla 3 | por docstring | 2 | test_regla_3_el_cierre_es_un_anio_menos_un_dia_despues_del_inicio, test_regla_3_un_29_de_febrero_cierra_el_28_de_febrero |
| Regla 4 | por docstring | 3 | test_regla_4_sin_ningun_ejercicio_no_audita_ni_avisa, test_regla_4_sin_ningun_ejercicio_no_crea_nada, test_post_sin_ningun_ejercicio_dice_contabilidad_no_iniciada_y_no_crea_nada |
| Regla 5 | por docstring | 6 | test_regla_5_si_el_abierto_vencio_lo_recupera_y_asienta_en_el_nuevo, test_regla_5_un_hecho_del_ejercicio_que_paso_a_en_cierre_va_a_ese_ejercicio, test_regla_5_dos_asientos_a_la_vez_con_el_abierto_vencido_abren_un_solo_ejercicio |
| Regla 6 | por docstring | 1 | test_regla_h8_cada_ejercicio_numera_por_su_cuenta |
| Regla 7 | por docstring | 2 | test_regla_7_el_paso_es_el_primero_de_todos, test_regla_7_el_paso_esta_registrado_con_orden_5_antes_del_de_inventario |
| Regla 8 | por docstring | 1 | test_regla_8_sin_hoy_usa_la_fecha_del_invernadero |

### CON-CNS-LGS · Consultar Libro de Gestión

Documento: `docs/casos_de_uso/contabilidad/libro_de_gestion.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | ninguna | 0 |  |
| Regla 1 | por docstring | 3 | test_regla_1_el_contador_activo_consulta, test_regla_1_el_gerente_consulta_haya_o_no_contador_activo, test_regla_1_el_vendedor_y_los_demas_roles_no_consultan |
| Regla 2 | por docstring | 16 | test_regla_2_el_texto_busca_en_la_descripcion_el_numero_exacto_y_el_origen, test_regla_2_el_total_y_el_tipo_de_cada_asiento_salen_sin_consultas_por_fila, test_regla_2_filtra_por_anulados_si_no_o_todos |
| Regla 3 | por docstring | 5 | test_regla_3_los_movimientos_de_la_cuenta_traen_su_saldo_acumulado, test_regla_3_cada_pagina_arranca_con_el_saldo_que_dejo_la_anterior, test_regla_3_la_paginada_coincide_con_la_lista_completa |
| Regla 4 | por docstring | 7 | test_regla_4_el_signo_depende_del_tipo_y_el_saldo_contrario_se_marca, test_regla_4_la_cuenta_de_resultado_arranca_en_cero, test_regla_4_la_cuenta_patrimonial_arranca_con_el_saldo_acumulado |
| Regla 5 | por docstring | 16 | test_regla_5_el_contraasiento_puede_estar_en_otro_ejercicio, test_regla_5_el_documento_de_origen_con_registrante_trae_su_enlace, test_regla_5_el_documento_de_origen_sin_registrante_muestra_solo_el_texto_del_tipo |
| Regla 6 | por docstring | 3 | test_regla_6_los_asientos_de_un_ejercicio_cerrado_se_ven, test_regla_6_el_ejercicio_en_cierre_y_el_cerrado_llevan_su_aviso, test_regla_6_un_asiento_de_un_ejercicio_cerrado_se_ve_y_lo_dice |
| Regla 7 | ninguna | 0 |  |
| Regla 8 | ninguna | 0 |  |
| Regla 9 | por docstring | 2 | test_regla_9_la_consulta_no_audita, test_regla_9_el_libro_no_audita |

### CON-CNS-PCT · Consultar Plan de Cuentas

Documento: `docs/casos_de_uso/contabilidad/plan_de_cuentas.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | ninguna | 0 |  |
| Regla 1 | por docstring | 4 | test_regla_1_el_contador_ve_el_plan, test_regla_1_el_gerente_ve_el_plan_con_y_sin_contador_activo, test_regla_1_el_vendedor_y_los_demas_roles_reciben_403 |
| Regla 2 | por docstring | 6 | test_regla_2_cada_cuenta_trae_su_codigo_su_nombre_y_su_tipo, test_regla_2_el_buscador_filtra_por_codigo_y_por_nombre, test_regla_2_muestra_las_20_cuentas_ordenadas_por_codigo_con_sus_rubros |
| Regla 3 | por docstring | 3 | test_regla_3_cada_cuenta_del_plan_tiene_su_descripcion, test_regla_3_la_pantalla_muestra_la_descripcion_de_cada_cuenta, test_regla_3_cada_cuenta_tiene_su_descripcion |
| Regla 4 | por docstring | 3 | test_regla_4_cada_cuenta_enlaza_al_libro_por_cuenta_con_el_ejercicio_abierto, test_regla_4_un_saldo_contrario_a_su_naturaleza_se_marca, test_regla_4_una_cuenta_con_movimientos_muestra_su_saldo_y_una_sin_movimientos_lo_dice |
| Regla 5 | por docstring | 1 | test_regla_5_avisa_que_no_hay_iva |
| Regla 6 | por docstring | 2 | test_regla_6_la_consulta_no_audita, test_regla_6_el_arbol_se_arma_con_una_sola_consulta |

### CON-CRR-EJE · Cerrar Ejercicio Contable

Documento: `docs/casos_de_uso/contabilidad/ejercicio.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_y_b_el_contador_que_cierra_queda_asociado, test_post_a_b_y_c_el_contador_confirma_y_el_ejercicio_queda_cerrado_con_su_auditoria |
| Postcondición b | por docstring | 4 | test_post_a_y_b_el_contador_que_cierra_queda_asociado, test_post_b_si_lo_cierra_el_gerente_la_asociacion_queda_vacia, test_post_a_b_y_c_el_contador_confirma_y_el_ejercicio_queda_cerrado_con_su_auditoria |
| Postcondición c | por docstring | 4 | test_post_c_el_cierre_del_contador_se_audita_con_su_cambio_de_estado_y_el_contador, test_post_c_el_cierre_del_gerente_se_audita_sin_cambio_de_contador, test_post_c_todo_o_nada_si_falla_la_auditoria_el_ejercicio_no_se_cierra |
| Regla 1 | por docstring | 4 | test_regla_1_el_ejercicio_abierto_no_se_cierra_a_mano, test_regla_1_la_apertura_primero_y_el_cierre_a_la_vez_el_cierre_ve_que_ya_se_cerro_solo, test_regla_1_un_ejercicio_que_no_esta_en_cierre_vuelve_a_la_lista_con_un_aviso |
| Regla 2 | por docstring | 5 | test_regla_2_despues_del_cierre_un_asiento_automatico_con_fecha_en_su_rango_va_al_abierto, test_regla_2_despues_del_cierre_un_asiento_manual_con_fecha_en_su_rango_se_rechaza, test_regla_2_el_cierre_es_definitivo_y_no_hay_reapertura |
| Regla 3 | por docstring | 1 | test_regla_3_el_cierre_no_genera_asientos_ni_cambia_los_saldos |
| Regla 4 | por docstring | 7 | test_regla_4_el_cierre_no_tiene_verificaciones_que_lo_bloqueen, test_regla_4_el_resumen_es_de_lectura_y_no_audita, test_regla_4_el_resumen_trae_rango_cantidad_y_totales |
| Regla 5 | por docstring | 9 | test_regla_5_el_contador_activo_cierra, test_regla_5_el_gerente_cierra_si_no_hay_contador_activo, test_regla_5_el_gerente_con_contador_activo_es_rechazado |

### CON-CTR-ASI · Contraasentar Asiento

Documento: `docs/casos_de_uso/contabilidad/asientos_manuales.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_numero_fecha_descripcion_vinculo_y_sin_origen |
| Postcondición b | por docstring | 2 | test_post_b_el_asiento_anulado_y_sus_movimientos_no_se_modifican, test_post_b_los_movimientos_son_los_del_anulado_con_debe_y_haber_invertidos |
| Postcondición c | por docstring | 1 | test_post_c_el_ejercicio_guarda_el_nuevo_ultimo_numero |
| Postcondición d | por docstring | 2 | test_post_d_el_gerente_que_contraasienta_no_se_notifica_a_si_mismo, test_post_d_se_notifica_al_gerente_con_el_texto_del_extracto |
| Postcondición e | por docstring | 1 | test_post_e_se_audita_el_contraasiento_sus_movimientos_y_el_vinculo |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | por docstring | 4 | test_ext_1a_el_gerente_sin_contador_activo_contraasienta, test_ext_1a_el_gerente_con_contador_activo_no_contraasienta, test_ext_1a_el_gerente_contraasienta_sin_contador_activo_y_queda_como_autor |
| Extensión 1b | por docstring | 5 | test_ext_1b_un_asiento_ya_anulado_muestra_su_contraasiento_con_enlace, test_ext_1b_un_contraasiento_no_se_puede_contraasentar_y_la_pantalla_lo_explica, test_ext_1b_un_asiento_inexistente_es_404 |
| Extensión 3a | por docstring | 2 | test_ext_3a_falta_el_motivo_se_marca_junto_al_campo_y_conserva_la_fecha, test_ext_3a_falta_el_motivo |
| Extensión 3b | por docstring | 3 | test_ext_3b_el_resumen_de_una_fecha_en_el_ejercicio_en_cierre_lo_indica, test_ext_3b_el_resumen_indica_que_va_al_ejercicio_en_cierre, test_ext_3b_la_fecha_en_un_ejercicio_en_cierre_se_acepta |
| Extensión 3c | por docstring | 2 | test_ext_3c_una_fecha_cerrada_futura_o_mal_escrita_se_rechaza_junto_al_campo, test_ext_3c_la_fecha_en_un_ejercicio_cerrado_anterior_o_futura_se_rechaza |
| Extensión 8a | ninguna | 0 |  |
| Extensión 6a | por docstring | 4 | test_ext_6a_dos_contraasientos_del_mismo_asiento_a_la_vez_gana_uno_solo, test_ext_6a_si_otro_usuario_lo_anuló_mientras_tanto_vuelve_a_la_ficha_con_el_aviso, test_ext_1b_un_asiento_ya_anulado_no_se_anula_dos_veces_y_se_muestra_su_contraasiento |
| Extensión 6b | por docstring | 1 | test_ext_6b_el_ejercicio_cambia_de_estado_mientras_se_registra |
| Extensión 7a | por docstring | 1 | test_ext_7a_sin_gerente_activo_el_contraasiento_queda_y_se_deja_constancia_en_la_auditoria |
| Regla «Quién registra» | por docstring | 3 | test_regla_quien_registra_solo_el_responsable_contrasienta_los_demas_reciben_403, test_regla_quien_registra_el_contador_activo_contraasienta, test_regla_quien_registra_el_vendedor_y_los_demas_no_contraasientan |
| Regla «Qué se anula» | por docstring | 2 | test_regla_que_se_anula_un_asiento_automatico_tambien_se_anula, test_regla_que_se_anula_un_asiento_de_un_ejercicio_cerrado_tambien_se_anula |
| Regla «Movimientos» | por docstring | 1 | test_post_b_los_movimientos_son_los_del_anulado_con_debe_y_haber_invertidos |
| Regla «Motivo» | por docstring | 2 | test_ext_3a_falta_el_motivo, test_regla_motivo_de_mas_de_300_caracteres_se_rechaza |
| Regla «Ejercicio y fecha» | por docstring | 1 | test_regla_ejercicio_y_fecha_la_fecha_de_hoy_es_valida_y_va_al_abierto |
| Regla «Numeración» | por docstring | 1 | test_regla_h8_el_contraasiento_toma_el_numero_siguiente_del_ejercicio |
| Regla «Aviso al Gerente» | ninguna | 0 |  |
| Regla «Sin efecto operativo (C5, advertido en el paso 2)» | por docstring | 1 | test_regla_sin_efecto_operativo_no_toca_otras_entidades |

### CON-INI-EJE · Iniciar Ejercicio Contable

Documento: `docs/casos_de_uso/contabilidad/ejercicio.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_crea_el_ejercicio_abierto_con_cierre_a_12_meses_y_numero_1 |
| Postcondición b | por docstring | 1 | test_post_b_el_asiento_es_el_numero_1_sin_origen_con_la_fecha_de_inicio_y_su_descripcion |
| Postcondición c | por docstring | 1 | test_post_c_un_movimiento_por_linea_con_importe_y_debe_igual_haber |
| Postcondición d | por docstring | 4 | test_post_d_audita_ejercicio_asiento_y_cada_movimiento_con_el_actor_y_su_rol, test_post_d_el_alta_del_ejercicio_lleva_el_actor_y_el_origen_puesta_en_marcha, test_post_d_el_asiento_se_audita_con_numero_fecha_descripcion_y_ejercicio |
| Postcondición e | por docstring | 2 | test_post_e_la_contabilidad_queda_iniciada, test_regla_10_desaparece_cuando_la_contabilidad_esta_iniciada |
| Extensión *a | por docstring | 1 | test_extension_a_cancelar_no_escribe_nada |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | por docstring | 5 | test_post_d_el_gerente_sin_contador_queda_como_autor_con_rol_gerente, test_regla_1_el_gerente_con_contador_activo_recibe_403_con_el_mensaje_de_iniciar, test_regla_1_el_gerente_con_un_contador_activo_no_inicia |
| Extensión 1b | por docstring | 5 | test_paso_8_con_volver_ofrece_volver_a_la_operacion, test_ext_1b_htmx_el_contador_ve_la_ventana_con_el_boton_en_otra_pestana, test_ext_1b_pagina_comun_el_referer_del_mismo_sitio_va_como_volver |
| Extensión 2a | por docstring | 6 | test_el_resumen_con_un_ejercicio_existente_lanza_contabilidad_ya_iniciada, test_ext_2a_con_la_contabilidad_iniciada_se_muestra_el_aviso_y_no_el_formulario, test_ext_2a_con_un_ejercicio_en_cualquier_estado_lanza_contabilidad_ya_iniciada |
| Extensión 5a | por docstring | 2 | test_ext_5a_una_fecha_futura_se_rechaza_con_fecha_futura, test_paso_5_cada_error_vuelve_al_formulario_marcado_junto_a_su_campo_y_con_lo_escrito |
| Extensión 5b | por docstring | 2 | test_ext_5b_una_fecha_tan_antigua_que_el_cierre_ya_paso_se_rechaza_y_dice_la_minima, test_regla_4_fecha_inicio_minima_es_el_dia_siguiente_a_hoy_menos_12_meses |
| Extensión 5c | por docstring | 3 | test_ext_5c_el_capital_inicial_en_cero_o_vacio_tambien_es_obligatorio, test_ext_5c_el_capital_inicial_es_obligatorio, test_ext_5c_solo_capital_sin_contrapartida_se_rechaza_por_desbalance |
| Extensión 5d | por docstring | 1 | test_ext_5d_el_debe_y_el_haber_distintos_se_rechazan_con_la_diferencia_en_el_mensaje |
| Extensión 5e | por docstring | 6 | test_el_resumen_omite_las_lineas_en_cero, test_ext_5e_las_lineas_en_cero_o_vacias_se_omiten, test_ext_5e_un_importe_con_mas_de_dos_decimales_o_que_no_es_decimal_se_rechaza |
| Extensión 7a | por docstring | 2 | test_ext_7a_si_otro_crea_el_ejercicio_a_la_vez_la_restriccion_unica_lo_traduce_a_contabilidad_ya_iniciada, test_ext_7a_si_otro_inicio_a_la_vez_la_pantalla_dice_que_ya_esta_iniciada |
| Extensión 7b | por docstring | 2 | test_ext_7b_si_una_cuenta_del_asiento_ya_no_existe_no_se_registra_nada, test_ext_7b_si_una_cuenta_ya_no_existe_vuelve_al_formulario_con_el_mensaje |
| Regla 1 | por docstring | 13 | test_el_resumen_exige_los_mismos_permisos, test_regla_1_el_contador_inicia, test_regla_1_el_contador_y_el_gerente_sin_contador_ven_el_formulario |
| Regla 2 | por docstring | 2 | test_ext_2a_con_un_ejercicio_en_cualquier_estado_lanza_contabilidad_ya_iniciada, test_ext_2a_el_segundo_inicio_despues_de_uno_exitoso_no_duplica |
| Regla 3 | por docstring | 2 | test_garantias_minimas_si_falla_el_asiento_de_apertura_no_queda_el_ejercicio, test_regla_3_no_toca_ninguna_otra_entidad_y_las_invariantes_se_cumplen |
| Regla 4 | por docstring | 7 | test_ext_5a_una_fecha_futura_se_rechaza_con_fecha_futura, test_ext_5b_una_fecha_tan_antigua_que_el_cierre_ya_paso_se_rechaza_y_dice_la_minima, test_paso_2_el_formulario_trae_la_fecha_de_hoy_el_rango_las_cinco_cuentas_y_el_texto_de_la_regla_7 |
| Regla 5 | por docstring | 5 | test_paso_2_calcular_con_htmx_devuelve_solo_el_formulario_con_el_cierre_correcto_de_cada_fecha, test_paso_2_el_formulario_trae_la_fecha_de_hoy_el_rango_las_cinco_cuentas_y_el_texto_de_la_regla_7, test_post_a_crea_el_ejercicio_abierto_con_cierre_a_12_meses_y_numero_1 |
| Regla 6 | por docstring | 7 | test_ext_5c_el_capital_inicial_es_obligatorio, test_paso_2_el_formulario_trae_la_fecha_de_hoy_el_rango_las_cinco_cuentas_y_el_texto_de_la_regla_7, test_regla_6_las_cinco_cuentas_permitidas_se_aceptan_con_su_lado |
| Regla 7 | por docstring | 3 | test_paso_2_el_formulario_trae_la_fecha_de_hoy_el_rango_las_cinco_cuentas_y_el_texto_de_la_regla_7, test_regla_6_una_cuenta_fuera_de_las_cinco_no_se_permite_en_la_apertura, test_regla_6_una_cuenta_que_no_es_de_las_cinco_enviada_a_mano_se_ignora |
| Regla 8 | por docstring | 6 | test_ext_5c_solo_capital_sin_contrapartida_se_rechaza_por_desbalance, test_ext_5d_el_debe_y_el_haber_distintos_se_rechazan_con_la_diferencia_en_el_mensaje, test_ext_5e_un_importe_con_un_solo_decimal_se_acepta_en_dos_decimales |
| Regla 9 | por docstring | 33 | test_regla_9_el_cobro_sin_ejercicio_no_se_registra, test_regla_9_al_iniciar_la_contabilidad_el_paso_del_dia_siguiente_resuelve_y_asienta_la_multa, test_regla_9_al_iniciar_la_contabilidad_el_paso_del_dia_siguiente_vence_la_partida_y_asienta |
| Regla 10 | por docstring | 7 | test_regla_10_desaparece_cuando_la_contabilidad_esta_iniciada, test_regla_10_el_contador_ve_la_advertencia_con_el_acceso_a_la_pantalla, test_regla_10_el_gerente_la_ve_solo_si_no_hay_contador_activo |
| Regla 11 | por docstring | 3 | test_regla_11_la_apertura_ya_no_crea_el_primero_aunque_se_repita, test_regla_4_sin_ningun_ejercicio_no_crea_nada, test_post_sin_ningun_ejercicio_dice_contabilidad_no_iniciada_y_no_crea_nada |
| Regla 12 | por docstring | 2 | test_post_d_audita_ejercicio_asiento_y_cada_movimiento_con_el_actor_y_su_rol, test_post_d_el_gerente_sin_contador_queda_como_autor_con_rol_gerente |

### CON-REG-ASI · Registrar Asiento Manual

Documento: `docs/casos_de_uso/contabilidad/asientos_manuales.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_el_asiento_no_tiene_origen_ni_contraasiento |
| Postcondición b | por docstring | 1 | test_post_b_un_movimiento_por_linea_con_debe_igual_a_haber |
| Postcondición c | por docstring | 1 | test_post_c_el_ejercicio_guarda_el_nuevo_ultimo_numero |
| Postcondición d | por docstring | 1 | test_post_d_se_audita_el_asiento_y_cada_movimiento_con_usuario_y_rol |
| Extensión *a | por docstring | 1 | test_flujo_principal_se_puede_cancelar_volviendo_al_libro |
| Extensión *b | ninguna | 0 |  |
| Extensión 1b | por docstring | 2 | test_c4_corrige_precarga_las_lineas_del_asiento_anulado_y_la_descripcion_sugerida, test_c4_el_asiento_correcto_es_un_manual_comun_sin_vinculo_con_el_contraasiento |
| Extensión 1a | por docstring | 4 | test_ext_1a_el_gerente_con_contador_activo_ve_el_motivo_y_no_el_formulario, test_ext_1a_el_gerente_sin_contador_activo_ve_el_formulario_y_registra, test_ext_1a_el_gerente_con_contador_activo_no_registra |
| Extensión 3a | por docstring | 4 | test_ext_3a_quitada_el_atajo_de_apertura_ya_no_precarga_nada, test_extension_3a_quitada_el_atajo_de_apertura_ya_no_se_ofrece_pero_el_de_venta_previa_si, test_extension_3a_quitada_enviar_el_atajo_de_apertura_a_mano_no_precarga_nada |
| Extensión 3b | por docstring | 2 | test_ext_3b_el_atajo_de_venta_previa_precarga_caja_y_ventas, test_ext_3b_la_venta_de_produccion_previa_es_un_asiento_manual_comun |
| Extensión 5a | por docstring | 1 | test_ext_5a_falta_la_descripcion |
| Extensión 5b | por docstring | 3 | test_ext_5b_el_desbalance_se_informa_con_la_diferencia, test_ext_5b_debe_y_haber_distintos_se_rechaza_con_la_diferencia, test_ext_5b_todo_al_debe_es_un_asiento_desbalanceado |
| Extensión 5c | por docstring | 6 | test_ext_5c_una_cuenta_elegida_sin_importe_se_marca_y_una_fila_vacia_se_omite, test_ext_5c_con_menos_de_dos_movimientos_no_hay_asiento, test_ext_5c_importe_negativo_o_con_mas_de_dos_decimales_se_marca_en_su_linea |
| Extensión 5d | por docstring | 3 | test_ext_5d_el_resumen_de_una_fecha_en_el_ejercicio_en_cierre_lo_indica, test_ext_5d_el_resumen_indica_que_el_asiento_va_al_ejercicio_en_cierre, test_ext_5d_la_fecha_en_un_ejercicio_en_cierre_se_acepta |
| Extensión 5e | por docstring | 6 | test_ext_5e_una_fecha_que_el_ejercicio_no_admite_se_rechaza_con_su_motivo_en_el_campo_fecha, test_ext_5e_con_el_abierto_vencido_una_fecha_anterior_al_primero_se_rechaza, test_ext_5e_la_fecha_anterior_al_primer_ejercicio_se_rechaza |
| Extensión 7a | por docstring | 1 | test_ext_7a_cuenta_inexistente_o_vacia_se_marca_en_su_linea |
| Extensión 7b | por docstring | 4 | test_ext_7b_si_el_cierre_toma_el_bloqueo_primero_el_manual_se_rechaza, test_ext_7b_si_el_manual_toma_el_bloqueo_primero_entra_y_despues_se_cierra, test_ext_7b_si_el_ejercicio_cambia_mientras_se_confirma_vuelve_al_formulario_con_el_aviso |
| Regla «Quién registra» | por docstring | 4 | test_regla_quien_registra_el_vendedor_recibe_403, test_regla_quien_registra_el_contador_activo_registra, test_regla_quien_registra_el_vendedor_y_los_demas_roles_no_registran |
| Regla «Tipo de asiento» | ninguna | 0 |  |
| Regla «Descripción» | por docstring | 3 | test_ext_5a_falta_la_descripcion, test_regla_descripcion_de_mas_de_300_caracteres_se_rechaza, test_regla_descripcion_se_guarda_recortada |
| Regla «Balance» | por docstring | 1 | test_ext_5c_con_menos_de_dos_movimientos_no_hay_asiento |
| Regla «Ejercicio del asiento» | ninguna | 0 |  |
| Regla «Fecha» | por docstring | 2 | test_regla_fecha_de_hoy_es_valida, test_regla_fecha_es_la_del_hecho_y_va_al_ejercicio_que_la_contiene |
| Regla «Numeración» | por docstring | 1 | test_regla_h8_la_numeracion_es_correlativa_por_ejercicio_y_sigue_el_orden_de_registro |
| Regla «Plan de cuentas» | por docstring | 1 | test_regla_plan_de_cuentas_no_hay_restricciones_sobre_que_cuentas_se_usan |
| Regla «Apertura» | ninguna | 0 |  |
| Regla «Sin efecto operativo» | por docstring | 1 | test_regla_sin_efecto_operativo_solo_toca_la_contabilidad |
| Regla «Auditoría» | ninguna | 0 |  |

### EST-CNS-CNS · Consultar Estadísticas Consolidadas

Documento: `docs/casos_de_uso/estadisticas/estadisticas.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | ninguna | 0 |  |
| Regla 1 | por docstring | 5 | test_regla_1_solo_el_gerente, test_regla_1_el_gerente_entra, test_regla_1_sin_sesion_pide_iniciar_sesion |
| Regla 2 | por docstring | 11 | test_d93_punto_2_el_previo_es_el_periodo_anterior_y_se_comparan_los_totales, test_regla_2_la_comparacion_apagada_no_calcula_el_periodo_anterior, test_regla_2_con_la_comparacion_apagada_no_hay_diferencias |
| Regla 3 | por docstring | 4 | test_regla_3_2_comerciales_son_los_de_com_cns_est_para_el_mismo_periodo, test_regla_3_2_suma_todos_los_vendedores_y_todos_los_invernaderos, test_regla_3_2_muestra_las_cuatro_tarjetas_y_los_seis_bloques_con_los_textos_de_comercial |
| Regla 4 | por docstring | 4 | test_pestana_produccion_cada_invernadero_lleva_a_la_pantalla_de_produccion_con_el_mismo_periodo, test_pestana_resultados_cada_cuenta_lleva_al_libro_con_el_periodo, test_pestana_resumen_cada_cifra_lleva_a_su_pestana_con_el_mismo_filtro |
| Regla 5 | ninguna | 0 |  |
| Regla 6 | ninguna | 0 |  |
| Regla 7 | por docstring | 4 | test_regla_7_no_escribe_ni_audita, test_regla_7_la_consulta_no_audita, test_regla_7_la_consulta_no_audita_y_solo_se_consulta_con_get |

### EST-CNS-PRD · Consultar Estadísticas de Producción

Documento: `docs/casos_de_uso/estadisticas/estadisticas.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | ninguna | 0 |  |
| Regla 1 | por docstring | 15 | test_regla_alcance_el_agronomo_ve_solo_sus_invernaderos, test_regla_alcance_el_gerente_ve_todos_y_puede_filtrar_por_uno, test_regla_alcance_no_mezcla_otros_invernaderos |
| Regla 2 | por docstring | 16 | test_regla_2_un_periodo_invalido_muestra_el_error_y_ningun_dato, test_regla_2_un_periodo_invalido_muestra_el_error_y_ningun_dato, test_regla_filtros_comparar_trae_el_periodo_anterior_y_la_comparacion_de_cada_indicador |
| Regla 3 | ninguna | 0 |  |
| Regla 4 | por docstring | 5 | test_regla_alertas_iot_con_iot_se_muestran_y_se_comparan, test_regla_indicador_6_con_iot_y_sin_alertas_muestra_cero, test_regla_indicador_6_sin_iot_en_el_alcance_el_bloque_no_se_muestra |
| Regla 5 | por docstring | 5 | test_pestana_produccion_cada_invernadero_lleva_a_la_pantalla_de_produccion_con_el_mismo_periodo, test_regla_5_el_agronomo_con_un_invernadero_tiene_los_enlaces_con_su_invernadero_y_el_periodo, test_regla_5_el_consolidado_de_varios_invernaderos_no_enlaza_a_lo_que_se_mira_de_a_uno |
| Regla 6 | ninguna | 0 |  |
| Regla 7 | por docstring | 2 | test_regla_alcance_un_rol_sin_acceso_no_tiene_invernaderos, test_regla_acceso_capataz_tecnico_vendedor_y_contador_reciben_403 |
| Regla 8 | ninguna | 0 |  |
| Regla 9 | por docstring | 3 | test_regla_9_la_consulta_no_audita, test_regla_9_solo_se_consulta_con_get, test_regla_menu_la_entrada_es_del_agronomo_y_del_gerente |

### CMP-AJT-STK · Ajustar Stock de Insumo

Documento: `docs/casos_de_uso/inventario/ajuste_de_stock.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 3 | test_extension_7a_la_carga_inicial_crea_un_lote_nuevo_con_su_movimiento, test_extension_7b_la_rotura_descuenta_del_lote_con_un_ajuste_negativo, test_post_a_y_d_cada_lote_que_cambia_queda_ajustado_con_un_movimiento |
| Postcondición b | por docstring | 6 | test_extension_7a_la_carga_inicial_crea_un_lote_nuevo_con_su_movimiento, test_extension_7a_un_insumo_que_no_controla_vencimiento_se_carga_sin_fecha, test_post_b_la_mercaderia_encontrada_crea_un_lote_nuevo_con_su_movimiento |
| Postcondición c | por docstring | 3 | test_post_c_el_faltante_sin_lote_queda_en_cero_con_su_movimiento_y_se_conserva, test_post_c_el_recuento_combina_diferencias_lotes_nuevos_y_faltante_en_una_sola_operacion, test_post_c_y_e_el_faltante_que_queda_en_cero_asienta_insumos_contra_diferencias |
| Postcondición d | por docstring | 5 | test_extension_7a_la_carga_inicial_crea_un_lote_nuevo_con_su_movimiento, test_extension_7a_la_descripcion_opcional_se_guarda_en_el_movimiento, test_extension_7b_la_rotura_descuenta_del_lote_con_un_ajuste_negativo |
| Postcondición e | por docstring | 9 | test_post_e_el_vencimiento_asienta_un_asiento_por_cada_lote_dado_de_baja, test_post_e_la_carga_inicial_asienta_insumos_en_stock_contra_capital_inicial, test_post_e_la_descripcion_del_asiento_nombra_el_ajuste_el_insumo_y_el_lote |
| Postcondición f | por docstring | 3 | test_extension_7d_la_correccion_mueve_cantidad_de_un_lote_a_otro_sin_cambiar_el_total, test_extension_7d_registra_una_salida_y_una_entrada_por_correccion_la_entrada_se_origina_en_su_salida, test_post_f_la_correccion_entre_lotes_no_asienta |
| Postcondición g | por docstring | 1 | test_post_g_el_stock_actual_queda_actualizado |
| Postcondición h | por docstring | 5 | test_post_h_la_carga_que_cubre_el_minimo_resuelve_la_alerta_bajo_el_minimo, test_regla_inconsistente_la_resuelve_cuando_el_stock_vuelve_a_cubrir, test_post_h_cargar_stock_que_vuelve_a_cubrir_las_reservas_resuelve_la_alerta |
| Postcondición i | por docstring | 3 | test_ext_12b_un_ajuste_que_deja_el_stock_sin_cubrir_las_reservas_advierte_y_se_puede_confirmar, test_post_i_si_la_alerta_ya_estaba_activa_sigue_activa_sin_duplicarse, test_post_i_un_ajuste_que_deja_el_stock_sin_cubrir_las_reservas_deja_la_alerta_activa |
| Postcondición j | por docstring | 6 | test_post_j_dar_de_baja_un_lote_vencido_resuelve_su_alerta_de_vencido, test_post_j_la_baja_de_un_lote_no_resuelve_las_alertas_de_otros_lotes, test_post_j_se_reevalua_la_alerta_bajo_el_minimo_y_se_crea_si_el_ajuste_lo_baja |
| Postcondición k | por docstring | 5 | test_post_k_el_cambio_de_stock_de_una_suma_y_de_una_resta_va_como_texto, test_post_k_l_y_m_todo_motivo_audita_un_registro_con_su_motivo_y_sus_movimientos, test_post_k_el_cambio_de_stock_va_como_texto_con_antes_y_despues |
| Postcondición l | por docstring | 5 | test_post_k_l_y_m_todo_motivo_audita_un_registro_con_su_motivo_y_sus_movimientos, test_post_l_el_asiento_entra_en_los_afectados_del_ajuste_y_su_alta_la_audita_contabilidad, test_post_k_l_y_m_un_solo_registro_con_el_stock_los_lotes_y_los_movimientos |
| Postcondición m | por docstring | 5 | test_post_m_las_alertas_creadas_van_en_los_datos_de_la_auditoria, test_post_m_sin_alertas_el_detalle_no_lleva_esas_claves, test_post_k_l_y_m_todo_motivo_audita_un_registro_con_su_motivo_y_sus_movimientos |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | ninguna | 0 |  |
| Extensión 4a | por docstring | 3 | test_regla_4a_un_insumo_que_no_esta_habilitado_en_el_invernadero_no_se_ofrece_ni_se_acepta, test_extension_4a_una_existencia_inactiva_de_una_semilla_inactiva_no_se_ajusta, test_extension_4a_un_insumo_no_habilitado_en_el_invernadero_se_rechaza_para_ofrecer_habilitarlo |
| Extensión 7a | por docstring | 2 | test_ext_7a_3b_un_vencimiento_pasado_da_error_en_su_campo, test_extension_7a_la_carga_inicial_crea_un_lote_nuevo_con_su_movimiento |
| Extensión 7a.3a | por docstring | 1 | test_extension_7a_3a_la_cantidad_con_mas_decimales_que_la_unidad_informa_cuantos_admite |
| Extensión 7a.3b | por docstring | 3 | test_ext_7a_3b_un_vencimiento_pasado_da_error_en_su_campo, test_extension_7a_3b_falta_la_fecha_de_vencimiento, test_extension_7a_3b_la_fecha_anterior_a_hoy_informa_que_lo_vencido_no_ingresa |
| Extensión 7b | por docstring | 3 | test_ext_7b_2_una_rotura_sin_lote_da_error_en_el_campo_lote, test_ext_7b_3b_una_rotura_con_mas_de_lo_disponible_da_error_con_lo_disponible, test_extension_7b_la_rotura_descuenta_del_lote_con_un_ajuste_negativo |
| Extensión 7b.3a | por docstring | 2 | test_extension_7b_3a_rotura_con_decimales_que_la_unidad_no_admite, test_extension_7b_3a_rotura_supera_lo_disponible |
| Extensión 7c | por docstring | 3 | test_ext_7c_1a_sin_lotes_vencidos_la_pantalla_lo_informa, test_ext_7c_vencimiento_solo_lista_los_lotes_vencidos_y_los_da_de_baja, test_extension_7c_da_de_baja_todo_lo_que_le_queda_a_cada_lote_vencido_indicado |
| Extensión 7c.1a | por docstring | 2 | test_ext_7c_1a_sin_lotes_vencidos_la_pantalla_lo_informa, test_extension_7c_1a_un_insumo_sin_lotes_vencidos_con_cantidad_lo_informa |
| Extensión 7c.3a | por docstring | 1 | test_extension_7c_3a_no_indico_ningun_lote |
| Extensión 7d | por docstring | 2 | test_ext_7d_3a_origen_y_destino_iguales_dan_error_en_el_destino, test_extension_7d_la_correccion_mueve_cantidad_de_un_lote_a_otro_sin_cambiar_el_total |
| Extensión 7d.3a | por docstring | 2 | test_ext_7d_3a_origen_y_destino_iguales_dan_error_en_el_destino, test_extension_7d_3a_el_destino_es_el_mismo_que_el_origen |
| Extensión 7d.3b | por docstring | 2 | test_extension_7d_3b_la_cantidad_no_es_valida_para_la_unidad, test_extension_7d_3b_la_cantidad_supera_lo_disponible_del_origen |
| Extensión 7e | por docstring | 3 | test_ext_7e_otro_exige_sentido_y_descripcion_y_cada_sentido_muestra_sus_campos, test_extension_7e_otro_que_resta_descuenta_de_un_lote_con_su_descripcion, test_extension_7e_otro_que_suma_crea_un_lote_nuevo_y_no_suma_a_uno_existente |
| Extensión 7e.1a | por docstring | 2 | test_extension_7e_1a_no_indico_la_descripcion, test_extension_7e_1a_no_indico_si_suma_o_resta |
| Extensión 10a | por docstring | 4 | test_ext_10a_contar_lo_mismo_que_lo_registrado_no_hay_nada_que_ajustar, test_extension_10a_la_cantidad_contada_con_decimales_que_la_unidad_no_admite_informa_cuantos_admite, test_extension_10a_la_cantidad_contada_negativa_se_rechaza |
| Extensión 10b | por docstring | 3 | test_ext_10b_un_lote_nuevo_vencido_y_uno_sin_cantidad_dan_error_en_la_fila_que_corresponde, test_extension_10b_se_repite_por_cada_fecha_de_vencimiento_distinta, test_paso_12_el_resumen_trae_los_lotes_nuevos_con_su_cantidad_y_su_vencimiento |
| Extensión 10c | por docstring | 2 | test_ext_10c_subir_un_lote_vencido_da_error_en_su_campo, test_extension_10c_quitar_un_lote_nuevo_lo_saca_del_resumen_y_de_la_diferencia_total |
| Extensión 12a | por docstring | 4 | test_ext_10a_contar_lo_mismo_que_lo_registrado_no_hay_nada_que_ajustar, test_extension_12a_con_faltante_sin_lote_el_recuento_si_tiene_algo_que_ajustar, test_extension_12a_un_lote_nuevo_ya_es_una_diferencia |
| Extensión 12b | por docstring | 4 | test_ext_12b_un_ajuste_que_cubre_las_reservas_no_advierte, test_ext_12b_un_ajuste_que_deja_el_stock_sin_cubrir_las_reservas_advierte_y_se_puede_confirmar, test_extension_12b_el_resumen_advierte_las_ordenes_sin_cobertura_sin_bloquear |
| Extensión 12c | ninguna | 0 |  |
| Extensión 14a | por docstring | 3 | test_ext_14a_si_cambia_el_stock_mientras_tanto_no_se_cambia_nada_y_se_muestra_lo_vigente, test_extension_14a_el_recuento_se_desactualiza_si_aparece_un_faltante_sin_lote, test_extension_14a_un_consumo_que_cambia_un_lote_indicado_desactualiza_el_ajuste_y_no_cambia_nada |
| Regla «Quién lo ejecuta» | por docstring | 1 | test_pre_a_solo_el_agronomo_activo_ajusta |
| Regla «Qué es un ajuste» | ninguna | 0 |  |
| Regla «Motivos» | por docstring | 1 | test_paso_6_los_motivos_son_los_seis_del_cu_en_el_orden_del_prototipo |
| Regla «Recuento físico» | ninguna | 0 |  |
| Regla «Carga inicial» | ninguna | 0 |  |
| Regla «Rotura o pérdida» | ninguna | 0 |  |
| Regla «Vencimiento» | solo por nombre | 1 | test_regla_vencimiento_obligatorio_si_el_insumo_lo_controla_pero_no_se_pide_si_no |
| Regla «Corrección entre lotes» | por docstring | 1 | test_post_f_la_correccion_entre_lotes_no_asienta |
| Regla «Otro» | por docstring | 1 | test_extension_7e_1a_no_indico_la_descripcion |
| Regla «Fecha y hora» | ninguna | 0 |  |
| Regla «Cantidad válida» | por docstring | 6 | test_regla_cantidad_valida_los_decimales_de_la_unidad_van_como_error_del_campo, test_paso_10_la_cantidad_contada_puede_ser_cero, test_extension_10b_2_el_lote_nuevo_tiene_cantidad_mayor_que_cero |
| Regla «Faltante sin lote» | por docstring | 2 | test_extension_7d_el_faltante_sin_lote_puede_ser_el_destino_y_se_acerca_a_cero, test_paso_12_el_faltante_sin_lote_figura_como_lo_que_queda_en_cero |
| Regla «Lote de insumo nuevo» | por docstring | 1 | test_extension_7a_el_vencimiento_de_hoy_es_valido |
| Regla «Baja por vencimiento» | por docstring | 1 | test_extension_7c_solo_se_dan_de_baja_lotes_vencidos |
| Regla «Valor del ajuste» | por docstring | 1 | test_paso_12_el_valor_es_la_diferencia_por_el_precio_de_referencia_con_dos_decimales |
| Regla «Asiento de un ajuste» | ninguna | 0 |  |
| Regla «Cobertura de reservas» | ninguna | 0 |  |
| Regla «Resolución de la alerta «stock inconsistente»» | ninguna | 0 |  |
| Regla «Regularización de un stock negativo» | ninguna | 0 |  |

### CMP-ALT-INS · Alta Insumo

Documento: `docs/casos_de_uso/inventario/insumos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_nace_activo_con_sus_datos_y_sin_habilitar_en_ningun_invernadero, test_post_b_sin_descripcion_no_figura_en_la_auditoria |
| Postcondición b | por docstring | 2 | test_post_b_audita_el_alta_con_usuario_rol_e_insumo_creado, test_post_b_sin_descripcion_no_figura_en_la_auditoria |
| Regla 1 | por docstring | 1 | test_regla_1_cualquier_agronomo_activo_da_de_alta_sin_invernadero_a_cargo |
| Regla 2 | por docstring | 13 | test_regla_2_a_5_los_errores_de_campo_vienen_todos_juntos, test_regla_2_a_5_un_error_no_crea_nada_ni_audita, test_regla_2_cuenta_tambien_un_insumo_inactivo |
| Regla 3 | por docstring | 4 | test_regla_3_la_descripcion_es_opcional_y_queda_vacia, test_regla_3_la_descripcion_se_guarda_recortada_y_admite_hasta_300, test_regla_2_se_validan_los_datos_como_en_el_alta |
| Regla 4 | por docstring | 11 | test_regla_4_el_alta_espera_a_la_baja_de_la_categoria_y_la_encuentra_inactiva, test_regla_4_la_categoria_es_obligatoria, test_regla_4_la_categoria_semillas_no_se_ofrece_y_se_rechaza |
| Regla 5 | por docstring | 9 | test_regla_5_la_unidad_es_obligatoria_y_de_la_lista_fija, test_regla_5_se_aceptan_las_ocho_unidades, test_regla_2_se_validan_los_datos_como_en_el_alta |
| Regla 6 | por docstring | 2 | test_regla_6_controla_vencimiento_se_guarda_y_por_omision_no_controla, test_regla_2_se_validan_los_datos_como_en_el_alta |
| Regla 7 | ninguna | 0 |  |

### CMP-ALT-TIN · Alta Tipo de Insumo

Documento: `docs/casos_de_uso/inventario/tipos_de_insumo.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_nace_activa_con_su_nombre_y_su_consumo_y_sin_insumos |
| Postcondición b | por docstring | 2 | test_post_b_audita_el_alta_con_usuario_rol_y_la_categoria_creada, test_post_b_el_registro_se_lee_en_la_pantalla_de_auditoria |
| Regla 1 | por docstring | 1 | test_regla_1_cualquier_agronomo_activo_da_de_alta_sin_invernadero_a_cargo |
| Regla 2 | por docstring | 14 | test_regla_2_cuenta_tambien_el_nombre_de_una_categoria_del_sistema, test_regla_2_cuenta_tambien_una_categoria_inactiva, test_regla_2_dos_altas_con_el_mismo_nombre_crean_una_sola_categoria |
| Regla 3 | por docstring | 5 | test_regla_3_el_consumo_directo_es_obligatorio, test_regla_3_el_consumo_directo_tiene_que_ser_uno_de_los_tres, test_regla_3_se_guardan_los_tres_consumos_directos |
| Regla 4 | por docstring | 5 | test_regla_4_la_categoria_creada_no_es_del_sistema, test_regla_cmp_alt_tin_4_carga_cuatro_categorias_sobre_tablas_vacias, test_regla_cmp_alt_tin_4_migrar_carga_las_cuatro_y_volver_atras_las_borra |

### CMP-BAJ-INS · Baja Insumo

Documento: `docs/casos_de_uso/inventario/insumos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 3 | test_post_a_el_insumo_dado_de_baja_solo_ofrece_reactivar, test_post_a_el_insumo_queda_inactivo_y_conserva_sus_datos_lotes_y_movimientos, test_pre_d_el_ajuste_espera_a_la_baja_y_no_deja_stock_en_un_insumo_inactivo |
| Postcondición b | por docstring | 4 | test_post_b_la_baja_del_insumo_contra_la_baja_del_invernadero_no_se_traba_y_deja_todo_inactivo, test_post_b_la_baja_del_invernadero_va_primera_y_la_baja_del_insumo_termina_igual, test_post_b_todas_las_habilitaciones_quedan_inactivas_en_todos_los_invernaderos |
| Postcondición c | por docstring | 3 | test_post_c_audita_la_baja_del_insumo_y_una_por_cada_invernadero_donde_se_deshabilito, test_post_c_resuelve_la_alerta_bajo_el_minimo_de_cada_habilitacion_y_la_registra, test_post_c_sin_alerta_no_hay_datos_de_alertas_en_el_registro |
| Regla 1 | por docstring | 2 | test_post_a_el_insumo_queda_inactivo_y_conserva_sus_datos_lotes_y_movimientos, test_regla_1_dos_bajas_a_la_vez_la_segunda_encuentra_el_insumo_inactivo |
| Regla 2 | por docstring | 9 | test_pre_d_con_stock_no_se_da_de_baja_y_dice_donde_y_como_resolverlo, test_pre_d_el_stock_negativo_tambien_impide_la_baja, test_regla_2_impedimentos_de_baja_exige_el_mismo_permiso_que_la_baja |
| Regla 3 | por docstring | 1 | test_pre_c_una_semilla_se_da_de_baja_junto_con_su_variedad_y_no_aca |
| Regla 4 | por docstring | 1 | test_regla_4_se_reactiva_con_modificar_insumo_y_no_vuelve_a_habilitar |

### CMP-BAJ-TIN · Baja Tipo de Insumo

Documento: `docs/casos_de_uso/inventario/tipos_de_insumo.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_la_categoria_dada_de_baja_solo_ofrece_reactivar |
| Postcondición b | por docstring | 1 | test_post_b_audita_la_baja_con_el_cambio_de_estado |
| Regla 1 | por docstring | 1 | test_regla_1_la_baja_es_logica_y_conserva_los_insumos_inactivos_y_el_nombre |
| Regla 2 | por docstring | 4 | test_pre_c_con_insumos_activos_no_se_da_de_baja_y_dice_cuantos_son, test_regla_2_los_insumos_de_otra_categoria_no_cuentan, test_regla_2_los_insumos_inactivos_no_impiden_la_baja |
| Regla 3 | por docstring | 2 | test_regla_3_se_reactiva_con_modificar_tipo_de_insumo, test_regla_3_baja_tin_con_insumos_activos_informa_cuantos_y_sin_ellos_pasa_a_inactiva_y_se_reactiva |

### CMP-CNS-IIN · Consultar Existencias de Insumos

Documento: `docs/casos_de_uso/inventario/insumo_invernadero.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | ninguna | 0 |  |
| Regla 1 | por docstring | 6 | test_regla_1_el_gerente_y_los_demas_roles_no_consultan_existencias, test_regla_1_los_insumos_deshabilitados_no_aparecen, test_regla_1_se_ordena_por_invernadero_y_por_nombre_de_insumo |
| Regla 2 | por docstring | 7 | test_regla_2_bajo_el_minimo_deja_solo_los_que_estan_bajo_el_minimo, test_regla_2_con_vencimientos_deja_los_que_tienen_lotes_vencidos_o_por_vencer, test_regla_2_filtra_por_categoria |
| Regla 3 | por docstring | 9 | test_regla_3_marca_bajo_el_minimo, test_regla_3_marca_no_cubre_las_reservas, test_regla_3_marca_stock_negativo |
| Regla 4 | por docstring | 4 | test_regla_4_cada_fila_trae_sus_lotes_con_su_estado, test_regla_4_un_lote_de_un_insumo_que_no_vence_es_sin_vencimiento, test_flujo_principal_cada_fila_muestra_stock_minimo_vencimiento_y_lotes |
| Regla 5 | por docstring | 2 | test_regla_5_las_acciones_de_cada_fila_son_las_del_agronomo_a_cargo, test_regla_5_un_agronomo_ajeno_recibe_403_en_las_ventanas_de_una_existencia_ajena |
| Regla 6 | por docstring | 2 | test_regla_6_la_consulta_no_audita, test_regla_6_consultar_no_audita |

### CMP-CNS-INS · Consultar Insumo

Documento: `docs/casos_de_uso/inventario/insumos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_regla_5_y_post_a_la_consulta_no_cambia_nada_ni_audita |
| Regla 1 | por docstring | 3 | test_regla_1_consulta_todo_el_catalogo_activos_inactivos_y_semillas, test_regla_1_los_activos_van_primero_y_cada_grupo_por_nombre_sin_distinguir_mayusculas, test_regla_1_sin_insumos_la_lista_viene_vacia |
| Regla 2 | por docstring | 5 | test_regla_2_cada_insumo_trae_sus_datos_la_categoria_y_la_marca_del_sistema, test_regla_2_habilitado_en_lista_los_invernaderos_que_lo_usan_o_ninguno, test_regla_2_la_consulta_no_hace_una_consulta_por_insumo |
| Regla 3 | por docstring | 12 | test_regla_3_invernaderos_que_usan_el_insumo_son_los_activos_con_habilitacion_activa_por_nombre, test_regla_3_las_semillas_no_tienen_estas_acciones, test_regla_3_puede_gestionar_si_nadie_lo_usa_o_si_es_el_agronomo_de_un_invernadero_que_lo_usa |
| Regla 4 | por docstring | 1 | test_pre_a_el_gerente_no_consulta_el_catalogo |
| Regla 5 | por docstring | 1 | test_regla_5_y_post_a_la_consulta_no_cambia_nada_ni_audita |

### CMP-CNS-TIN · Consultar Tipo de Insumo

Documento: `docs/casos_de_uso/inventario/tipos_de_insumo.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_regla_6_y_post_a_la_consulta_no_cambia_nada_ni_audita |
| Regla 1 | por docstring | 2 | test_regla_1_consulta_todas_activas_e_inactivas_con_las_cuatro_del_sistema, test_regla_1_las_activas_van_primero_y_cada_grupo_por_nombre_sin_distinguir_mayusculas |
| Regla 2 | por docstring | 4 | test_regla_2_cada_categoria_trae_su_nombre_marca_consumo_cantidad_de_insumos_y_estado, test_regla_2_la_cantidad_de_insumos_cuenta_activos_e_inactivos_del_catalogo, test_regla_2_la_consulta_no_hace_una_consulta_por_categoria |
| Regla 3 | ninguna | 0 |  |
| Regla 4 | por docstring | 3 | test_regla_4_las_del_sistema_no_tienen_acciones, test_regla_4_una_categoria_comun_activa_ofrece_modificar_y_dar_de_baja, test_regla_4_una_categoria_inactiva_solo_ofrece_reactivar |
| Regla 5 | por docstring | 3 | test_pre_a_el_gerente_no_consulta_categorias, test_regla_5_quien_no_es_agronomo_activo_no_tiene_acciones, test_flujo_principal_otros_roles_reciben_403_en_todas_las_rutas |
| Regla 6 | por docstring | 1 | test_regla_6_y_post_a_la_consulta_no_cambia_nada_ni_audita |

### CMP-DSH-IIN · Deshabilitar Insumo en Invernadero

Documento: `docs/casos_de_uso/inventario/insumo_invernadero.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_con_lotes_agotados_si_se_deshabilita, test_post_a_con_stock_cero_queda_inactivo |
| Postcondición b | por docstring | 1 | test_post_b_la_alerta_bajo_el_minimo_activa_se_resuelve_y_va_en_los_datos |
| Postcondición c | por docstring | 2 | test_post_c_conserva_los_lotes_y_los_movimientos, test_post_c_audita_el_cambio_de_estado |
| Regla 1 | por docstring | 2 | test_post_c_conserva_los_lotes_y_los_movimientos, test_regla_1_conserva_sus_lotes_y_movimientos |
| Regla 2 | por docstring | 10 | test_deshabilitar_el_insumo_con_un_pedido_en_curso_se_rechaza_con_el_codigo, test_deshabilitar_el_insumo_con_una_orden_pendiente_se_rechaza_con_el_codigo, test_pre_d_con_stock_positivo_no_se_deshabilita_y_dice_como_resolverlo |
| Regla 3 | por docstring | 1 | test_regla_3_volver_a_habilitar_reactiva_el_mismo_registro |

### CMP-HAB-IIN · Habilitar Insumo en Invernadero

Documento: `docs/casos_de_uso/inventario/insumo_invernadero.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_crea_el_registro_activo_con_stock_cero_y_sin_lotes |
| Postcondición b | por docstring | 3 | test_post_b_reactivar_audita_el_cambio_de_estado, test_post_b_un_par_deshabilitado_se_reactiva_con_el_mismo_registro_y_su_historial, test_regla_5_dos_reactivaciones_del_mismo_par_dejan_el_mismo_registro |
| Postcondición c | por docstring | 4 | test_post_c_con_minimo_mayor_que_cero_genera_la_alerta_bajo_el_minimo_para_el_agronomo, test_post_c_el_transito_que_alcanza_el_minimo_evita_la_alerta, test_post_c_y_d_la_alerta_creada_va_en_los_datos_del_registro |
| Postcondición d | por docstring | 2 | test_post_b_reactivar_audita_el_cambio_de_estado, test_post_d_audita_con_usuario_afectados_y_los_decimales_como_texto |
| Regla 1 | por docstring | 2 | test_pre_a_gerente_capataz_y_administrador_no_habilitan, test_regla_1_de_8_4_habilitar_un_insumo_en_dos_invernaderos_crea_un_registro_por_par |
| Regla 2 | por docstring | 5 | test_regla_2_se_incluyen_las_semillas, test_regla_2_habilitar_sin_parametros_habilita_una_semilla_elegida_en_la_lista, test_regla_2_la_lista_de_insumos_ofrece_las_semillas_activas_pero_no_los_inactivos_y_la_de_invernaderos_solo_los_propios |
| Regla 3 | por docstring | 8 | test_regla_3_el_minimo_cero_es_valido_y_no_genera_alerta, test_regla_3_el_minimo_es_obligatorio, test_regla_3_el_minimo_no_puede_ser_negativo |
| Regla 4 | por docstring | 5 | test_regla_4_el_precio_admite_a_lo_sumo_dos_decimales, test_regla_4_el_precio_es_obligatorio, test_regla_4_el_precio_tiene_que_ser_mayor_que_cero |
| Regla 5 | por docstring | 3 | test_post_b_un_par_deshabilitado_se_reactiva_con_el_mismo_registro_y_su_historial, test_regla_5_dos_habilitaciones_del_mismo_par_dejan_un_solo_registro, test_regla_5_dos_reactivaciones_del_mismo_par_dejan_el_mismo_registro |
| Regla 6 | por docstring | 1 | test_post_a_crea_el_registro_activo_con_stock_cero_y_sin_lotes |
| Regla 7 | ninguna | 0 |  |
| Regla 8 | ninguna | 0 |  |

### CMP-MOD-IIN · Modificar Insumo en Invernadero

Documento: `docs/casos_de_uso/inventario/insumo_invernadero.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_actualiza_el_minimo_el_precio_o_los_dos |
| Postcondición b | por docstring | 5 | test_post_b_bajar_el_minimo_resuelve_la_alerta_activa, test_post_b_cambiar_solo_el_precio_no_reevalua_las_alertas, test_post_b_no_duplica_una_alerta_activa |
| Postcondición c | por docstring | 3 | test_post_c_audita_antes_y_despues_con_los_decimales_como_texto, test_post_c_dos_modificaciones_simultaneas_el_antes_de_la_segunda_es_el_despues_de_la_primera, test_post_c_solo_figura_lo_que_cambio |
| Regla 1 | por docstring | 3 | test_regla_1_se_validan_el_minimo_y_el_precio_como_en_la_habilitacion, test_regla_1_un_error_no_cambia_nada, test_regla_1_los_errores_van_por_campo_y_no_se_guarda |
| Regla 2 | por docstring | 1 | test_regla_2_el_precio_nuevo_no_cambia_lo_ya_registrado |
| Regla 3 | por docstring | 1 | test_regla_stock_1_el_transito_cuenta_para_el_minimo |
| Regla 4 | por docstring | 1 | test_pre_c_y_regla_4_un_insumo_deshabilitado_no_se_modifica |

### CMP-MOD-INS · Modificar Insumo

Documento: `docs/casos_de_uso/inventario/insumos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_se_actualizan_los_datos_indicados |
| Postcondición b | por docstring | 3 | test_post_b_los_agronomos_de_otros_invernaderos_reciben_un_aviso_con_el_cambio, test_post_b_no_avisa_a_un_agronomo_inactivo_ni_de_invernaderos_que_no_lo_usan, test_post_b_un_agronomo_con_dos_invernaderos_recibe_un_solo_aviso_y_el_actor_ninguno |
| Postcondición c | por docstring | 1 | test_regla_6_reactivar_deja_el_insumo_activo_y_sin_habilitar_en_ningun_invernadero |
| Postcondición d | por docstring | 2 | test_post_d_audita_la_reactivacion_con_su_propia_accion, test_post_d_audita_solo_lo_que_cambio_con_antes_y_despues |
| Regla 1 | por docstring | 8 | test_pre_b_quien_no_gestiona_el_insumo_no_lo_da_de_baja, test_regla_3_invernaderos_que_usan_el_insumo_son_los_activos_con_habilitacion_activa_por_nombre, test_regla_3_puede_gestionar_si_nadie_lo_usa_o_si_es_el_agronomo_de_un_invernadero_que_lo_usa |
| Regla 2 | por docstring | 2 | test_regla_2_se_validan_los_datos_como_en_el_alta, test_regla_3_no_se_puede_pasar_a_una_categoria_inactiva_ni_inexistente |
| Regla 3 | por docstring | 19 | test_regla_3_cada_campo_bloqueado_da_su_propio_error_y_los_demas_se_validan_juntos, test_regla_3_con_reservas_no_se_pasa_a_una_categoria_con_otro_consumo_directo, test_regla_3_con_reservas_si_se_pasa_a_una_categoria_con_el_mismo_consumo_directo |
| Regla 4 | por docstring | 2 | test_pre_c_una_semilla_no_se_modifica_desde_este_caso_de_uso, test_regla_4_una_semilla_indica_que_viene_de_su_variedad_y_no_tiene_botones |
| Regla 5 | por docstring | 5 | test_post_b_un_agronomo_con_dos_invernaderos_recibe_un_solo_aviso_y_el_actor_ninguno, test_regla_5_a_quienes_avisara_informa_los_invernaderos_antes_de_confirmar_y_no_cambia_nada, test_regla_5_el_aviso_no_bloquea_el_cambio |
| Regla 6 | por docstring | 5 | test_regla_6_reactivar_deja_el_insumo_activo_y_sin_habilitar_en_ningun_invernadero, test_regla_6_reactivar_exige_la_categoria_activa, test_regla_6_reactivar_un_insumo_activo_o_una_semilla_se_rechaza_y_exige_agronomo |

### CMP-MOD-TIN · Modificar Tipo de Insumo

Documento: `docs/casos_de_uso/inventario/tipos_de_insumo.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_se_actualizan_el_nombre_y_el_consumo_directo |
| Postcondición b | por docstring | 1 | test_regla_6_reactivar_no_valida_nada_y_queda_activa |
| Postcondición c | por docstring | 3 | test_post_c_audita_el_cambio_de_nombre, test_post_c_audita_la_reactivacion_con_su_propia_accion, test_post_c_audita_solo_lo_que_cambio_con_antes_y_despues |
| Regla 1 | por docstring | 1 | test_regla_1_cualquier_agronomo_activo_modifica_sin_invernadero_a_cargo |
| Regla 2 | por docstring | 3 | test_regla_2_dos_modificaciones_del_mismo_nombre_a_valores_distintos_gana_el_ultimo, test_regla_2_se_validan_el_nombre_y_el_consumo_como_en_el_alta, test_regla_2_un_error_no_cambia_nada |
| Regla 3 | por docstring | 7 | test_pre_b_ninguna_de_las_cuatro_del_sistema_se_modifica_ni_se_reactiva, test_pre_b_una_categoria_del_sistema_no_se_modifica_aunque_se_pida, test_regla_cmp_mod_tin_3_no_se_pueden_dar_de_baja_desde_la_base |
| Regla 4 | por docstring | 6 | test_regla_4_con_reservas_dejar_el_mismo_consumo_directo_no_es_un_cambio, test_regla_4_con_reservas_el_consumo_directo_no_cambia_y_el_error_dice_insumos_y_ordenes, test_regla_4_con_reservas_el_nombre_si_se_puede_cambiar |
| Regla 5 | por docstring | 1 | test_regla_5_el_cambio_de_consumo_directo_rige_desde_ese_momento_y_no_toca_los_insumos |
| Regla 6 | por docstring | 3 | test_regla_6_reactivar_no_valida_nada_y_queda_activa, test_regla_6_reactivar_una_categoria_activa_se_rechaza, test_regla_6_una_categoria_inactiva_no_se_modifica_solo_se_reactiva |

### CMP-REV-VNC · Revisar Vencimientos de Insumos

Documento: `docs/casos_de_uso/inventario/vencimientos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_la_descripcion_identifica_insumo_lote_cantidad_y_fecha, test_post_a_un_lote_por_vencer_genera_una_alerta_para_el_agronomo |
| Postcondición b | por docstring | 3 | test_post_b_el_lote_que_pasa_de_por_vencer_a_vencido_resuelve_la_primera_y_crea_la_segunda, test_post_b_un_lote_vencido_genera_la_alerta_de_vencido_critica, test_post_d_la_por_vencer_que_se_resuelve_al_vencer_va_en_el_mismo_registro |
| Postcondición c | por docstring | 2 | test_post_c_las_alertas_de_vencimiento_de_un_lote_agotado_pasan_a_resueltas, test_post_c_un_lote_agotado_en_un_invernadero_sin_otros_lotes_a_revisar_tambien_se_resuelve |
| Postcondición d | por docstring | 3 | test_post_d_cada_alerta_creada_deja_un_registro_con_origen_sistema, test_post_d_la_por_vencer_que_se_resuelve_al_vencer_va_en_el_mismo_registro, test_post_e_la_alerta_bajo_el_minimo_tambien_deja_su_registro_de_auditoria |
| Postcondición e | por docstring | 2 | test_post_e_la_alerta_bajo_el_minimo_tambien_deja_su_registro_de_auditoria, test_post_e_un_insumo_con_lote_vencido_que_queda_bajo_el_minimo_genera_la_alerta |
| Regla 1 | por docstring | 6 | test_regla_1_correrlo_dos_veces_el_mismo_dia_no_duplica_nada, test_regla_1_un_dia_salteado_alerta_lo_que_corresponde_a_esa_fecha_sin_repetir_lo_ya_alertado, test_regla_1_un_lote_que_nunca_se_alerto_y_ya_esta_vencido_se_alerta_como_vencido_directo |
| Regla 2 | por docstring | 2 | test_regla_2_no_se_revisan_los_lotes_sin_vencimiento_ni_el_faltante_ni_los_agotados, test_regla_2_un_invernadero_inactivo_o_un_insumo_deshabilitado_no_se_revisan |
| Regla 3 | por docstring | 3 | test_post_a_un_lote_por_vencer_genera_una_alerta_para_el_agronomo, test_regla_3_el_borde_de_los_quince_dias_cuenta_y_el_dia_dieciseis_no, test_regla_3_y_4_el_dia_del_vencimiento_esta_por_vencer_y_todavia_no_vencido |
| Regla 4 | por docstring | 2 | test_post_b_un_lote_vencido_genera_la_alerta_de_vencido_critica, test_regla_stock_1_el_dia_del_vencimiento_el_lote_todavia_es_vigente |
| Regla 5 | por docstring | 1 | test_regla_5_si_ya_hay_una_alerta_activa_del_lote_no_se_crea_otra |
| Regla 6 | por docstring | 4 | test_regla_11_sin_agronomo_no_se_genera_la_alerta_bajo_el_minimo, test_regla_6_al_asignar_un_agronomo_la_proxima_corrida_genera_la_que_corresponde, test_regla_6_sin_agronomo_no_se_genera_ninguna_alerta_ni_va_al_gerente |
| Regla 7 | por docstring | 4 | test_la_revision_primero_y_un_consumo_despues_dejan_la_alerta_resuelta, test_post_c_las_alertas_de_vencimiento_de_un_lote_agotado_pasan_a_resueltas, test_regla_7_un_lote_con_stock_conserva_su_alerta |
| Regla 8 | por docstring | 1 | test_regla_8_y_9_no_modifica_el_stock_ni_escribe_movimientos |
| Regla 9 | ninguna | 0 |  |
| Regla 10 | por docstring | 2 | test_regla_10_achicar_el_aviso_no_resuelve_una_alerta_ya_generada, test_regla_10_un_cambio_de_dias_aviso_rige_desde_la_proxima_corrida |
| Regla 11 | por docstring | 9 | test_post_e_la_alerta_bajo_el_minimo_tambien_deja_su_registro_de_auditoria, test_post_e_un_insumo_con_lote_vencido_que_queda_bajo_el_minimo_genera_la_alerta, test_regla_11_con_minimo_cero_no_alerta |

### PROD-ALT-VAR · Alta Variedad

Documento: `docs/casos_de_uso/inventario/variedades.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_la_variedad_queda_activa_con_sus_datos |
| Postcondición b | por docstring | 1 | test_post_b_se_crea_el_ciclo_con_una_etapa_por_tipo_incluido |
| Postcondición c | por docstring | 7 | test_post_c_crea_la_semilla_con_su_nombre_categoria_unidad_y_vencimiento, test_post_c_el_alta_no_toca_existencias_ni_invernaderos, test_post_c_el_estado_de_la_semilla_es_el_de_su_variedad |
| Postcondición d | por docstring | 6 | test_d36_el_gerente_ve_cada_accion_nueva_en_auditoria, test_post_d_los_cambios_llevan_los_datos_nuevos_con_antes_nulo_y_los_rangos_como_texto, test_post_d_los_datos_llevan_el_cultivo_las_etapas_y_el_nombre_de_la_semilla |
| Regla 1 | por docstring | 2 | test_flujo_principal_crea_todo_y_devuelve_la_variedad, test_regla_1_cualquier_agronomo_activo_da_de_alta |
| Regla 2 | por docstring | 16 | test_regla_alt_var_2_espacios_al_borde_los_recorta_el_servicio_no_la_base, test_regla_alt_var_2_la_baja_no_libera_el_nombre, test_regla_alt_var_2_mismo_nombre_en_otro_cultivo_no_viola |
| Regla 3 | por docstring | 3 | test_regla_3_el_perfil_es_obligatorio_y_del_catalogo, test_regla_3_los_seis_perfiles_son_validos, test_errores_por_campo_al_revisar_sin_completar_nada |
| Regla 4 | por docstring | 13 | test_api_etapas_en_el_orden_del_catalogo_aunque_se_hayan_creado_al_reves, test_regla_4_crecimiento_es_optativa, test_regla_4_floracion_solo_para_frutos_grandes_pequenos_y_flores |
| Regla 5 | por docstring | 7 | test_regla_alt_var_5_con_etapas_intermedias_suma_todas_las_anteriores_a_maduracion, test_regla_alt_var_5_la_duracion_de_maduracion_no_cuenta, test_regla_alt_var_5_la_duracion_es_la_suma_de_sus_etapas |
| Regla 6 | por docstring | 9 | test_regla_alt_var_6_minimo_igual_al_maximo_no_viola, test_regla_alt_var_6_minimo_mayor_que_maximo_viola_en_cada_rango, test_regla_6_admite_decimales_con_coma_o_punto_y_hasta_dos |
| Regla 7 | por docstring | 6 | test_regla_alt_var_7_peso_cero_viola_y_uno_no, test_regla_alt_var_7_postcosecha_1_y_60_no_viola, test_regla_alt_var_7_postcosecha_fuera_de_1_a_60_viola |
| Regla 8 | por docstring | 6 | test_regla_8_el_resumen_exige_un_agronomo_activo_y_un_cultivo_activo, test_regla_8_el_resumen_trae_los_datos_el_ciclo_y_el_nombre_de_la_semilla_sin_escribir, test_regla_8_el_resumen_valida_lo_mismo_que_el_alta |
| Regla 9 | por docstring | 2 | test_post_c_el_alta_no_toca_existencias_ni_invernaderos, test_flujo_principal_formulario_resumen_alta_y_que_sigue |
| Regla 10 | solo por nombre | 2 | test_regla_10_el_choque_entre_cultivo_y_variedad_con_el_mismo_texto_se_rechaza, test_regla_10_el_nombre_de_la_semilla_ya_usado_por_un_insumo_se_rechaza_en_el_campo_nombre |

### PROD-BAJ-VAR · Baja Variedad

Documento: `docs/casos_de_uso/inventario/variedades.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_la_variedad_queda_inactiva_y_conserva_su_ciclo_y_etapas, test_api_solo_variedades_activas |
| Postcondición b | por docstring | 3 | test_post_b_la_alerta_bajo_el_minimo_se_resuelve_porque_el_insumo_queda_inactivo, test_post_b_la_semilla_queda_inactiva, test_post_b_una_habilitacion_que_espera_a_la_baja_ve_la_semilla_inactiva |
| Postcondición c | por docstring | 5 | test_post_c_las_alertas_resueltas_van_en_los_datos_de_la_auditoria, test_post_c_si_falla_la_auditoria_no_queda_inactiva_ni_la_variedad_ni_la_semilla, test_post_c_sin_alertas_no_hay_datos |
| Regla 1 | por docstring | 1 | test_post_a_la_variedad_queda_inactiva_y_conserva_su_ciclo_y_etapas |
| Regla 2 | por docstring | 7 | test_regla_baj_var_2_junta_los_de_todos_sin_quedarse_con_el_primero, test_regla_2_los_impedimentos_salen_todos_juntos_con_su_texto_y_como_resolverlos, test_regla_2_sin_gestora_ya_inactiva_y_con_lotes_salen_las_tres_cosas |
| Regla 3 | por docstring | 9 | test_regla_3_de_baj_var_el_stock_que_queda_se_descarta_con_un_ajuste, test_regla_3_dice_donde_esta_habilitada_la_semilla_y_cuanto_stock_queda_por_invernadero, test_regla_3_el_informe_no_bloquea_ni_escribe |
| Regla 4 | ninguna | 0 |  |

### PROD-CNS-VAR · Consultar Variedad

Documento: `docs/casos_de_uso/inventario/variedades.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | ninguna | 0 |  |
| Regla 1 | por docstring | 2 | test_regla_1_cns_se_ven_las_variedades_inactivas_con_su_reactivar, test_regla_2_cns_un_cultivo_sin_variedades_lo_dice |
| Regla 2 | por docstring | 3 | test_regla_2_cns_la_semilla_habilitada_muestra_sus_invernaderos, test_regla_2_cns_la_tabla_muestra_perfil_ciclo_semilla_y_estado, test_regla_2_cns_un_cultivo_sin_variedades_lo_dice |
| Regla 3 | por docstring | 1 | test_regla_3_cns_el_formulario_muestra_todos_los_datos |
| Regla 4 | por docstring | 10 | test_regla_cns_var_4_inactiva_con_cultivo_inactivo_no_se_puede_reactivar_y_dice_por_que, test_regla_cns_var_4_sin_permiso_las_acciones_quedan_deshabilitadas_con_el_nombre_de_quien_la_usa, test_regla_cns_var_4_variedad_activa_y_gestora_ofrece_modificar_y_dar_de_baja |
| Regla 5 | por docstring | 2 | test_el_gerente_no_ve_la_pestana_de_cultivos, test_regla_5_cns_el_gerente_recibe_404_en_toda_ruta_de_variedades |
| Regla 6 | ninguna | 0 |  |

### PROD-MOD-VAR · Modificar Variedad

Documento: `docs/casos_de_uso/inventario/variedades.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_se_actualizan_los_datos_el_ciclo_y_las_etapas, test_regla_2_guardar_aplica_los_cambios_y_vuelve_a_cultivos |
| Postcondición b | por docstring | 4 | test_post_b_el_cambio_de_nombre_renombra_la_semilla, test_post_b_el_renombre_no_toca_las_existencias_de_la_semilla, test_post_b_si_el_nombre_no_cambia_la_semilla_no_se_toca |
| Postcondición c | por docstring | 1 | test_post_c_cambiar_el_nombre_avisa_al_agronomo_del_otro_invernadero_y_no_al_actor |
| Postcondición d | por docstring | 1 | test_post_d_reactiva_la_variedad_y_su_semilla |
| Postcondición e | por docstring | 7 | test_post_e_las_etapas_van_como_lista_de_textos_antes_y_despues, test_post_e_los_afectados_son_la_variedad_y_lo_que_se_modifico, test_post_e_un_registro_por_modificacion |
| Regla 1 | por docstring | 20 | test_pre_b_el_agronomo_de_un_invernadero_que_la_usa_si_puede, test_pre_b_sin_gestora_no_se_da_de_baja_y_dice_quienes_la_usan, test_pre_b_la_modifica_el_agronomo_de_un_invernadero_que_la_usa |
| Regla 2 | por docstring | 6 | test_pre_c_el_nombre_nuevo_no_puede_ser_de_otra_variedad_del_cultivo, test_regla_2_germinacion_y_maduracion_siguen_siendo_obligatorias, test_regla_2_las_reglas_del_alta_se_aplican_a_la_modificacion |
| Regla 3 | por docstring | 6 | test_regla_3_con_lotes_las_duraciones_si_se_cambian, test_regla_3_con_lotes_no_se_agregan_etapas, test_regla_3_con_lotes_no_se_quitan_etapas |
| Regla 4 | por docstring | 9 | test_regla_4_agregar_una_etapa_no_permitida_sin_cambiar_el_perfil_da_error_en_etapas, test_regla_4_con_lotes_activos_no_se_cambia_el_perfil, test_regla_4_con_lotes_activos_reenviar_el_mismo_perfil_no_molesta |
| Regla 5 | por docstring | 17 | test_regla_mod_var_5_cada_variable_se_compara_por_separado, test_regla_mod_var_5_informa_cada_invernadero_afectado_en_orden_de_id, test_regla_mod_var_5_la_propia_variedad_no_cuenta_como_otra |
| Regla 6 | por docstring | 5 | test_post_b_el_cambio_de_nombre_renombra_la_semilla, test_regla_6_el_resumen_informa_el_nombre_nuevo_de_la_semilla, test_regla_6_si_el_nombre_de_la_semilla_ya_lo_usa_otro_insumo_es_un_error_del_campo_nombre |
| Regla 7 | por docstring | 10 | test_post_c_cambiar_el_nombre_avisa_al_agronomo_del_otro_invernadero_y_no_al_actor, test_regla_7_cada_cambio_que_corresponde_avisa, test_regla_7_el_aviso_va_dentro_de_la_transaccion |
| Regla 8 | por docstring | 8 | test_regla_5_el_resumen_trae_las_advertencias_sin_lanzar, test_regla_6_el_resumen_informa_el_nombre_nuevo_de_la_semilla, test_regla_8_el_resumen_dice_a_quienes_se_notificara_y_no_notifica |
| Regla 9 | por docstring | 8 | test_regla_9_una_variedad_inactiva_no_se_modifica, test_regla_9_exige_el_cultivo_activo, test_regla_9_no_toca_las_existencias_de_la_semilla |

### IOT-ACT-SIS · Activar Sistema IoT

Documento: `docs/casos_de_uso/iot/sistema_iot.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_el_sistema_queda_activo_con_su_nodo_su_hardware_y_sus_reglas_sin_cambios, test_post_a_activar_es_un_post_directo_y_deja_el_sistema_activo |
| Postcondición b | por docstring | 1 | test_post_b_audita_el_cambio_de_estado |
| Regla 1 | por docstring | 2 | test_regla_1_el_gerente_no_activa_con_agronomo_activo_y_si_sin_el, test_regla_1_otros_roles_reciben_403_y_un_sistema_ajeno_o_inexistente_da_404 |
| Regla 2 | por docstring | 1 | test_regla_2_la_api_vuelve_a_aceptar_los_mensajes_del_nodo |
| Regla 3 | por docstring | 1 | test_conectividad_en_linea_si_la_ultima_comunicacion_es_mas_reciente_que_el_plazo |
| Regla 4 | por docstring | 2 | test_regla_4_la_regla_se_dispara_con_las_lecturas_de_confirmacion_que_llegan_despues, test_regla_4_las_reglas_activas_vuelven_a_sin_evaluar_con_la_confirmacion_desde_cero |

### IOT-ALT-HDW · Alta Hardware

Documento: `docs/casos_de_uso/iot/hardware.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_crea_el_equipo_activo_asociado_al_sistema_al_insumo_y_al_sector |
| Postcondición b | por docstring | 4 | test_post_b_el_sensor_queda_con_su_variable_y_su_calibracion, test_postcondicion_b_el_nombre_del_sensor_es_opcional_y_hasta_60, test_regla_5_el_nivel_de_la_solucion_no_lleva_calibracion |
| Postcondición c | por docstring | 2 | test_postcondicion_c_el_actuador_queda_con_su_descripcion_y_su_tipo, test_regla_7_un_sensor_ignora_el_tipo_de_actuador_y_un_actuador_la_variable |
| Postcondición d | por docstring | 1 | test_post_d_resuelve_la_alerta_de_dispositivo_no_registrado_con_ese_identificador |
| Postcondición e | por docstring | 3 | test_post_e_audita_el_equipo_y_la_alerta_resuelta, test_post_e_el_registro_se_puede_leer_en_la_pantalla_de_auditoria, test_post_e_un_alta_rechazada_no_audita_ni_crea_nada |
| Regla 1 | por docstring | 2 | test_regla_1_el_agronomo_da_de_alta_en_su_invernadero_y_no_en_el_de_otro, test_regla_1_el_gerente_opera_solo_donde_no_hay_agronomo_activo |
| Regla 2 | por docstring | 10 | test_regla_14_la_comparacion_del_identificador_no_distingue_mayusculas, test_regla_2_dos_altas_con_el_mismo_identificador_crean_un_solo_equipo, test_el_identificador_repetido_da_error_en_el_campo_y_conserva_lo_escrito |
| Regla 3 | por docstring | 3 | test_regla_3_el_sector_es_opcional_y_del_mismo_invernadero, test_regla_3_un_sector_inactivo_o_de_otro_invernadero_se_rechaza, test_regla_2_el_sector_se_puede_quitar_y_sigue_las_reglas_del_alta |
| Regla 4 | por docstring | 2 | test_regla_4_la_unidad_la_fija_la_variable, test_regla_4_la_variable_se_elige_de_la_lista_fija |
| Regla 5 | por docstring | 5 | test_calibracion_aparece_al_elegir_una_variable_que_la_tiene_y_no_con_el_nivel, test_regla_5_el_nivel_de_la_solucion_no_lleva_calibracion, test_regla_5_la_calibracion_es_obligatoria_y_el_minimo_menor_que_el_maximo |
| Regla 6 | ninguna | 0 |  |
| Regla 7 | por docstring | 5 | test_refrescar_dibuja_los_campos_del_actuador_con_el_texto_para_el_agronomo, test_regla_7_el_alta_de_un_actuador_bloquea_el_tipo_antes_de_crearlo, test_regla_7_el_tipo_de_actuador_se_elige_entre_los_activos |
| Regla 8 | por docstring | 3 | test_regla_8_el_alta_no_habilita_ni_consume_stock_del_insumo, test_regla_8_el_insumo_es_de_repuestos_de_hardware_y_activo, test_regla_datos_del_nodo_el_insumo_tiene_que_ser_de_repuestos_de_hardware |
| Regla 9 | por docstring | 2 | test_regla_9_la_fecha_de_instalacion_es_obligatoria_y_no_posterior_a_hoy, test_regla_datos_del_nodo_la_fecha_de_instalacion_no_es_posterior_a_hoy |
| Regla 10 | ninguna | 0 |  |
| Regla 11 | por docstring | 1 | test_regla_11_con_el_sistema_desconectado_el_equipo_queda_registrado |
| Regla 12 | por docstring | 7 | test_regla_enlaces_no_registrado_de_otro_identificador_lleva_al_alta_a_quien_opera, test_regla_enlaces_un_identificador_en_uso_por_un_equipo_vigente_no_cuenta_como_dado_de_baja, test_regla_12_desde_una_alerta_carga_el_identificador_con_su_texto |
| Regla 13 | por docstring | 1 | test_regla_13_el_numero_de_serie_es_opcional_y_no_es_unico |
| Regla 14 | por docstring | 20 | test_regla_14_con_comandos_que_faltan_queda_incompatible_con_sus_acciones_y_su_alerta, test_regla_14_con_todos_los_comandos_anunciados_queda_compatible, test_regla_14_la_alerta_se_resuelve_si_el_nodo_deja_de_anunciar_el_equipo |

### IOT-ALT-RGL · Alta Regla de Actuación

Documento: `docs/casos_de_uso/iot/reglas_de_actuacion.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 3 | test_post_a_crea_la_regla_activa_con_sus_datos_y_sin_evaluar, test_post_a_guarda_el_valor_a_aplicar_de_una_accion_con_valor, test_flujo_principal_crea_la_regla_y_vuelve_a_la_lista |
| Postcondición b | por docstring | 2 | test_post_b_audita_el_alta_con_el_usuario_la_regla_y_sus_datos, test_flujo_principal_crea_la_regla_y_vuelve_a_la_lista |
| Regla 1 | por docstring | 3 | test_regla_1_el_gerente_no_crea_con_agronomo_activo_y_si_sin_el, test_regla_1_otros_roles_reciben_403, test_regla_1_un_agronomo_de_otro_invernadero_da_404 |
| Regla 2 | por docstring | 5 | test_regla_2_el_sensor_y_el_actuador_son_obligatorios, test_regla_2_un_actuador_de_otro_invernadero_o_no_activo_no_se_acepta, test_regla_2_un_sensor_de_otro_invernadero_o_no_activo_no_se_acepta |
| Regla 3 | por docstring | 1 | test_regla_3_la_condicion_es_una_de_las_tres |
| Regla 4 | por docstring | 6 | test_regla_4_el_valor_es_obligatorio_entero_y_dentro_del_rango_de_la_accion, test_regla_4_la_accion_tiene_que_ser_activa_del_tipo_del_actuador, test_regla_4_todos_los_errores_llegan_juntos |
| Regla 5 | por docstring | 3 | test_regla_5_humedad_e_intensidad_luminica_si_admiten_reglas, test_regla_5_un_sensor_de_la_solucion_o_de_nivel_no_admite_reglas, test_el_formulario_ofrece_solo_sensores_que_admiten_reglas_y_actuadores_activos |
| Regla 6 | por docstring | 5 | test_regla_6_distinta_condicion_actuador_o_sensor_no_es_igual, test_regla_6_no_puede_haber_dos_reglas_activas_iguales, test_regla_6_si_la_base_rechaza_la_regla_igual_el_error_es_el_mismo_y_no_un_500 |
| Regla 7 | por docstring | 3 | test_regla_7_con_umbral_efectivo_no_hay_advertencia, test_regla_7_sin_umbral_efectivo_se_advierte_y_se_guarda, test_el_formulario_ofrece_solo_sensores_que_admiten_reglas_y_actuadores_activos |
| Regla 8 | ninguna | 0 |  |
| Regla 9 | por docstring | 2 | test_regla_9_con_el_sistema_desconectado_se_crea_igual, test_regla_9_con_el_sistema_desconectado_se_crea_igual_y_lo_avisa |
| Regla 10 | ninguna | 0 |  |

### IOT-ALT-TAC · Alta Tipo de Actuador

Documento: `docs/casos_de_uso/iot/tipos_de_actuador.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 3 | test_flujo_principal_crea_el_tipo_activo_con_sus_acciones, test_post_a_cada_accion_guarda_su_comando_unidad_y_rango, test_flujo_principal_crea_el_tipo_y_avisa |
| Postcondición b | por docstring | 4 | test_post_b_audita_el_tipo_y_cada_accion_creada, test_post_b_el_detalle_solo_tiene_cambios_y_datos, test_post_b_el_registro_se_puede_leer_en_la_pantalla_de_auditoria |
| Regla 1 | por docstring | 2 | test_regla_1_de_iot_alt_tac_los_tipos_los_administra_solo_el_gerente, test_regla_1_la_alta_no_tiene_alcance_por_invernadero |
| Regla 2 | por docstring | 13 | test_regla_2_el_nombre_es_obligatorio, test_regla_2_el_nombre_es_unico_sin_distinguir_mayusculas_ni_espacios, test_regla_2_el_nombre_es_unico_tambien_frente_a_los_inactivos_y_a_los_iniciales |
| Regla 3 | por docstring | 9 | test_regla_3_cada_accion_necesita_un_comando_del_catalogo, test_regla_3_cada_accion_necesita_un_nombre, test_regla_3_dos_acciones_del_tipo_no_usan_el_mismo_comando |
| Regla 4 | por docstring | 8 | test_d80_con_unidad_porcentaje_el_rango_va_de_0_a_100, test_regla_4_el_rango_puede_ser_negativo_y_viene_como_texto_del_formulario, test_regla_4_un_comando_con_valor_necesita_minimo_y_maximo_enteros_con_minimo_menor |
| Regla 5 | por docstring | 2 | test_los_tipos_iniciales_no_pisan_un_tipo_con_el_mismo_nombre, test_regla_5_los_seis_tipos_iniciales_con_sus_acciones |
| Regla 6 | por docstring | 1 | test_pre_a_un_agronomo_no_da_de_alta |
| Regla 7 | por docstring | 3 | test_regla_7_de_iot_alt_tac_el_catalogo_se_muestra_con_comandos_y_unidades, test_regla_7_el_catalogo_tiene_tres_capacidades_y_seis_comandos, test_regla_7_de_iot_alt_tac_el_catalogo_se_ve_debajo_en_solo_lectura |
| Regla 8 | por docstring | 2 | test_regla_8_si_la_accion_lleva_valor_se_deduce_de_su_comando, test_regla_8_solo_los_comandos_de_nivel_y_posicion_llevan_valor |
| Regla 9 | por docstring | 3 | test_regla_9_el_tiempo_minimo_es_un_entero_de_cero_en_adelante, test_regla_9_el_tiempo_minimo_no_es_negativo, test_regla_9_el_tiempo_invalido_marca_su_campo |
| Regla 10 | por docstring | 1 | test_regla_10_la_unidad_se_elige_de_la_lista_cerrada_del_comando |

### IOT-BAJ-HDW · Baja Hardware

Documento: `docs/casos_de_uso/iot/hardware.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_da_de_baja_audita_y_vuelve_a_la_ficha, test_post_a_el_equipo_queda_inactivo_con_su_fecha_y_conserva_su_historial |
| Postcondición b | por docstring | 1 | test_post_b_resuelve_las_alertas_del_equipo_y_solo_las_suyas |
| Postcondición c | por docstring | 2 | test_post_a_da_de_baja_audita_y_vuelve_a_la_ficha, test_post_c_audita_la_baja_con_el_cambio_de_estado_y_cada_alerta_resuelta |
| Regla 1 | por docstring | 3 | test_pre_a_los_demas_roles_reciben_403_y_un_equipo_ajeno_da_404, test_regla_1_el_gerente_no_da_de_baja_con_agronomo_activo_y_si_sin_el, test_regla_1_otros_roles_reciben_403_y_un_equipo_ajeno_inexistente_o_el_nodo_dan_404 |
| Regla 2 | por docstring | 8 | test_regla_2_con_un_comando_pendiente_la_ventana_dice_que_espere_o_cancele, test_regla_2_con_una_regla_activa_la_ventana_no_deja_confirmar_y_explica_como_resolverlo, test_precondicion_c_un_actuador_con_un_comando_pendiente_no_se_da_de_baja |
| Regla 3 | por docstring | 2 | test_regla_1_otros_roles_reciben_403_y_un_equipo_ajeno_inexistente_o_el_nodo_dan_404, test_regla_3_la_baja_del_sistema_no_pasa_por_este_caso_de_uso_y_baja_todo_el_hardware |
| Regla 4 | por docstring | 1 | test_un_equipo_fuera_de_servicio_si_impide_la_baja |
| Regla 5 | por docstring | 1 | test_regla_5_se_reactiva_con_iot_mod_hdw |
| Regla 6 | por docstring | 1 | test_regla_6_el_identificador_queda_libre_para_un_equipo_de_reemplazo |
| Regla 7 | por docstring | 5 | test_la_ventana_explica_la_baja_y_la_de_un_actuador_advierte_su_ultimo_estado, test_regla_7_si_el_nodo_nunca_informo_el_estado_se_advierte_desconocido, test_regla_7_un_actuador_advierte_su_ultimo_estado_informado_y_la_advertencia_no_impide_la_baja |
| Regla 8 | por docstring | 1 | test_regla_8_sus_mensajes_se_rechazan_y_generan_dispositivo_no_registrado_que_dice_de_que_equipo_era |

### IOT-BAJ-RGL · Baja Regla de Actuación

Documento: `docs/casos_de_uso/iot/reglas_de_actuacion.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_la_regla_queda_inactiva_y_conserva_su_historial, test_regla_2_dar_de_baja_deja_seguir_los_comandos_pendientes_y_lo_dice |
| Postcondición b | por docstring | 1 | test_post_b_audita_la_baja_con_el_cambio_de_estado |
| Regla 1 | por docstring | 2 | test_regla_1_el_gerente_no_da_de_baja_con_agronomo_activo_y_si_sin_el, test_regla_1_otros_roles_reciben_403_y_una_regla_ajena_da_404 |
| Regla 2 | por docstring | 2 | test_regla_2_los_comandos_pendientes_de_la_regla_siguen_su_curso, test_regla_2_dar_de_baja_deja_seguir_los_comandos_pendientes_y_lo_dice |
| Regla 3 | ninguna | 0 |  |
| Regla 4 | por docstring | 1 | test_regla_4_se_reactiva_con_modificar_y_vuelve_a_poder_darse_de_baja |

### IOT-BAJ-SIS · Baja Sistema IoT

Documento: `docs/casos_de_uso/iot/sistema_iot.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_todo_queda_inactivo_con_su_fecha_de_baja_y_se_conserva_el_historial, test_post_a_la_baja_deja_todo_inactivo_sin_token_y_vuelve_a_la_ficha |
| Postcondición b | por docstring | 2 | test_post_b_las_reglas_activas_quedan_inactivas, test_post_a_la_baja_deja_todo_inactivo_sin_token_y_vuelve_a_la_ficha |
| Postcondición c | por docstring | 2 | test_post_c_el_token_deja_de_servir_y_la_api_responde_401, test_post_a_la_baja_deja_todo_inactivo_sin_token_y_vuelve_a_la_ficha |
| Postcondición d | por docstring | 1 | test_post_d_resuelve_las_alertas_del_sistema_y_la_del_tecnico_del_invernadero |
| Postcondición e | por docstring | 1 | test_post_e_audita_un_solo_registro_con_todo_lo_que_cambio |
| Regla 1 | por docstring | 2 | test_regla_1_el_gerente_no_da_de_baja_con_agronomo_activo_y_si_sin_el, test_regla_1_otros_roles_reciben_403_y_un_sistema_ajeno_o_inexistente_da_404 |
| Regla 2 | por docstring | 2 | test_regla_9_no_se_reactiva_si_su_sistema_esta_dado_de_baja, test_regla_6_un_sistema_dado_de_baja_no_se_modifica |
| Regla 3 | por docstring | 1 | test_regla_3_se_puede_registrar_un_sistema_nuevo_con_los_mismos_identificadores |
| Regla 4 | por docstring | 10 | test_precondicion_c_con_un_comando_pendiente_no_deja_confirmar_y_explica_como_resolverlo, test_precondicion_d_el_texto_nombra_las_ordenes_y_dice_como_cancelarlas, test_regla_8_la_ventana_con_pendientes_trae_el_impedimento_con_como_resolverlo |
| Regla 5 | por docstring | 1 | test_precondicion_b_se_da_de_baja_un_sistema_activo_o_desconectado_pero_no_dos_veces |
| Regla 6 | por docstring | 2 | test_regla_6_el_invernadero_ya_se_puede_dar_de_baja_en_datos_maestros, test_un_sistema_desconectado_tambien_impide_la_baja |
| Regla 7 | por docstring | 1 | test_post_d_resuelve_las_alertas_del_sistema_y_la_del_tecnico_del_invernadero |
| Regla 8 | por docstring | 5 | test_regla_8_la_ventana_con_pendientes_trae_el_impedimento_con_como_resolverlo, test_regla_8_la_ventana_muestra_el_nodo_los_equipos_con_su_estado_las_reglas_activas_y_nada_que_impida, test_regla_8_la_ventana_muestra_el_ultimo_estado_informado_de_cada_actuador |

### IOT-BAJ-TAC · Baja Tipo de Actuador

Documento: `docs/casos_de_uso/iot/tipos_de_actuador.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_el_tipo_queda_inactivo, test_flujo_principal_confirmar_da_de_baja_y_avisa |
| Postcondición b | por docstring | 2 | test_post_b_audita_el_cambio_de_estado, test_post_b_una_baja_rechazada_no_audita |
| Regla 1 | por docstring | 1 | test_regla_1_la_baja_es_logica_y_conserva_sus_acciones |
| Regla 2 | por docstring | 4 | test_pre_c_con_tres_invernaderos_los_separa_con_comas, test_pre_c_el_mensaje_cuenta_los_equipos_y_nombra_los_invernaderos, test_pre_c_un_tipo_con_equipos_no_se_da_de_baja |
| Regla 3 | por docstring | 1 | test_regla_3_un_tipo_dado_de_baja_se_reactiva_con_iot_mod_tac |

### IOT-CNC-MNT · Concretar Mantenimiento Técnico

Documento: `docs/casos_de_uso/iot/mantenimiento_manual.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_el_resultado_trae_lo_creado, test_post_a_la_orden_queda_concretada_con_la_fecha_de_resolucion_de_hoy |
| Postcondición b | por docstring | 7 | test_la_bitacora_lista_el_registro_y_su_filtro_tiene_mantenimiento_tecnico, test_post_b_crea_un_registro_de_bitacora_de_tipo_mantenimiento_enlazado_con_la_orden, test_post_b_el_nodo_se_nombra_con_su_nombre_como_en_el_resto_del_iot |
| Postcondición c | por docstring | 2 | test_post_c_un_equipo_funcionando_que_estaba_activo_sigue_igual, test_post_c_un_equipo_funcionando_que_estaba_fuera_de_servicio_pasa_a_activo_y_resuelve_sus_dos_alertas |
| Postcondición d | por docstring | 3 | test_post_d_el_nodo_no_cambia_de_estado_con_ningun_resultado, test_post_d_un_equipo_sin_reparar_que_estaba_activo_pasa_a_fuera_de_servicio, test_post_d_un_equipo_sin_reparar_que_ya_estaba_fuera_de_servicio_sigue_asi_con_sus_alertas_activas |
| Postcondición e | por docstring | 4 | test_ext_5b_lo_que_los_lotes_no_cubren_sale_como_faltante_sin_lote_y_no_impide_concretar, test_post_e_crea_un_consumo_de_la_orden_por_repuesto_usado_con_su_monto_al_precio_de_referencia, test_post_e_el_monto_redondea_la_mitad_hacia_arriba_a_dos_decimales |
| Postcondición f | por docstring | 4 | test_post_f_ninguna_reserva_de_una_orden_concretada_queda_activa, test_post_f_usado_cero_cancela_la_reserva_sin_consumo, test_post_f_usado_igual_a_lo_reservado_cierra_la_reserva_consumida_sin_devolver |
| Postcondición g | por docstring | 4 | test_post_g_el_asiento_es_debe_gastos_de_mantenimiento_haber_insumos_en_stock_por_el_monto_con_la_fecha_del_hecho, test_post_g_sin_asiento_si_el_monto_es_cero_con_cero_centavos, test_post_g_sin_repuestos_ningun_asiento |
| Postcondición h | por docstring | 2 | test_post_h_se_reevaluan_las_alertas_de_stock_de_cada_repuesto_tocado, test_post_h_una_reserva_cancelada_libera_la_inconsistencia_y_resuelve_la_alerta |
| Postcondición i | por docstring | 5 | test_post_i_el_agronomo_recibe_el_aviso_con_el_resultado, test_post_i_si_un_equipo_no_se_pudo_reparar_el_aviso_dice_los_dos_caminos, test_post_i_sin_agronomo_activo_el_aviso_va_a_los_gerentes_activos |
| Postcondición j | por docstring | 5 | test_post_j_cada_clave_del_registro_tiene_su_etiqueta_y_sin_cambios_de_estado_no_hay_clave, test_post_j_el_nodo_quedo_funcionando_figura_en_la_auditoria_y_en_la_ficha, test_post_j_el_nodo_sin_reparar_figura_en_la_auditoria_y_en_la_ficha_aunque_no_este_en_el_resultado |
| Extensión *a | ninguna | 0 |  |
| Extensión 1a | por docstring | 9 | test_ext_1a_el_mensaje_de_una_orden_que_nunca_fue_del_tecnico_tampoco_revela_datos, test_ext_1a_el_mensaje_de_una_orden_reasignada_no_revela_datos_de_la_orden, test_ext_1a_si_la_cancelaron_entre_el_resumen_y_la_confirmacion_vuelve_al_inicio_con_el_aviso |
| Extensión 5a | por docstring | 2 | test_ext_5a_el_resumen_rechaza_con_las_mismas_validaciones_y_todos_los_errores_juntos, test_ext_5a_todos_los_errores_de_campo_vienen_juntos |
| Extensión 5b | por docstring | 2 | test_ext_5b_lo_que_los_lotes_no_cubren_sale_como_faltante_sin_lote_y_no_impide_concretar, test_paso_5_el_resumen_dice_lo_usado_lo_devuelto_y_el_faltante |
| Extensión 5c | por docstring | 2 | test_ext_5c_un_actuador_activo_sin_reparar_con_un_comando_pendiente_espera_su_resultado, test_ext_5c_un_actuador_que_ya_estaba_fuera_de_servicio_y_no_se_pudo_reparar_no_cambia_ni_da_comando_pendiente |
| Extensión 7a | por docstring | 9 | test_ext_7a_con_el_ejercicio_iniciado_se_concreta_con_su_asiento, test_ext_7a_con_htmx_el_tecnico_ve_la_ventana_sin_boton_y_no_se_registra_nada, test_ext_7a_con_repuestos_con_precio_y_sin_ejercicio_no_se_concreta |
| Extensión 7b | por docstring | 8 | test_ext_7b_falta_una_reserva_en_los_datos_tambien_es_ordenes_cambiaron, test_ext_7b_la_orden_cancelada_entre_el_resumen_y_la_confirmacion_no_se_concreta, test_ext_7b_las_reservas_que_ya_no_son_las_del_resumen_se_rechazan_y_no_se_consume_nada |
| Regla 1 | por docstring | 6 | test_post_g_un_asiento_por_consumo, test_regla_1_el_agronomo_el_gerente_y_otros_roles_no_concretan, test_regla_1_el_tecnico_asignado_con_la_cuenta_activa_concreta |
| Regla 2 | por docstring | 1 | test_regla_2_la_fecha_va_desde_la_creacion_de_la_orden_hasta_hoy |
| Regla 3 | por docstring | 4 | test_post_h_una_reserva_cancelada_libera_la_inconsistencia_y_resuelve_la_alerta, test_regla_3_el_trabajo_es_obligatorio_de_1_a_300_caracteres_sin_espacios_al_borde, test_regla_3_la_ficha_de_una_concretada_muestra_trabajo_resultado_repuestos_y_consumos |
| Regla 4 | por docstring | 6 | test_post_d_el_nodo_no_cambia_de_estado_con_ningun_resultado, test_regla_4_el_agronomo_y_el_gerente_no_ven_concretar, test_regla_4_el_inicio_del_tecnico_lleva_a_la_ficha_con_ver_y_concretar |
| Regla 5 | por docstring | 7 | test_paso_2_los_agregables_son_los_habilitados_activos_de_la_categoria_con_lote_y_sin_reservar, test_regla_5_las_cantidades_usadas_son_cero_o_mas_con_los_decimales_de_la_unidad, test_regla_5_un_agregado_es_de_la_categoria_habilitado_y_activo_en_el_invernadero |
| Regla 6 | por docstring | 1 | test_post_e_el_monto_redondea_la_mitad_hacia_arriba_a_dos_decimales |
| Regla 7 | por docstring | 1 | test_regla_7_un_equipo_que_no_se_pudo_reparar_no_se_da_de_baja_ni_mueve_stock_ni_asienta |
| Regla 8 | por docstring | 3 | test_regla_8_la_alerta_de_la_automatica_sigue_activa_si_el_actuador_no_se_pudo_reparar, test_regla_8_una_automatica_puede_declarar_repuestos_no_reservados, test_regla_8_una_orden_automatica_se_concreta_y_su_alerta_se_resuelve_si_el_actuador_quedo_funcionando |

### IOT-CNL-CMD · Cancelar Comando

Documento: `docs/casos_de_uso/iot/cancelar_comando.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_el_comando_queda_cancelado_con_su_momento_de_resolucion |
| Postcondición b | por docstring | 1 | test_post_b_crea_el_registro_de_bitacora_de_la_cancelacion |
| Postcondición c | por docstring | 1 | test_post_c_audita_la_cancelacion_con_el_cambio_de_estado |
| Regla 1 | por docstring | 3 | test_regla_1_el_gerente_no_cancela_con_agronomo_activo_y_si_sin_el, test_regla_1_otros_roles_reciben_403, test_regla_1_un_agronomo_de_otro_invernadero_y_un_comando_inexistente_dan_404 |
| Regla 2 | por docstring | 5 | test_regla_2_dentro_de_la_espera_no_se_cancela_y_dice_cuanto_falta, test_regla_2_el_intervalo_es_el_de_la_configuracion_operativa, test_regla_2_justo_al_vencer_el_intento_ya_se_cancela |
| Regla 3 | por docstring | 1 | test_regla_3_se_cancelan_tambien_los_comandos_de_una_regla_de_actuacion |
| Regla 4 | por docstring | 4 | test_regla_4_el_actuador_queda_libre_para_otro_comando, test_regla_4_un_cancelado_no_genera_alertas_ni_cambia_el_actuador, test_regla_4_un_resultado_posterior_del_nodo_es_ya_resuelto_y_no_cambia_nada |
| Regla 5 | por docstring | 3 | test_regla_5_si_el_retiro_va_primero_la_cancelacion_se_niega_con_el_texto_de_la_regla_5, test_regla_5_si_la_cancelacion_va_primero_el_retiro_ya_no_lo_entrega, test_regla_5_si_el_nodo_acaba_de_retirarlo_no_se_cancela_y_se_informa |
| Regla 6 | ninguna | 0 |  |

### IOT-CNS-HDW · Consultar Hardware

Documento: `docs/casos_de_uso/iot/hardware.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | ninguna | 0 |  |
| Regla 1 | por docstring | 4 | test_un_equipo_o_un_invernadero_fuera_del_alcance_da_404, test_la_lista_es_solo_del_sistema_elegido, test_regla_1_el_agronomo_consulta_los_invernaderos_a_su_cargo_y_el_gerente_todos |
| Regla 2 | por docstring | 2 | test_flujo_principal_la_lista_muestra_el_nodo_y_los_equipos_en_orden, test_la_ficha_muestra_el_nodo_la_conectividad_y_los_botones_de_quien_opera |
| Regla 3 | por docstring | 5 | test_flujo_principal_la_lista_muestra_el_nodo_y_los_equipos_en_orden, test_regla_3_de_iot_mod_hdw_la_variable_no_se_cambia_si_la_api_guardo_lecturas, test_regla_3_el_actuador_cambiado_en_el_invernadero_lo_dice |
| Regla 4 | por docstring | 7 | test_regla_4_el_estado_informado_de_un_actuador_y_su_marca, test_regla_4_fuera_de_servicio_configuracion_incompatible_y_comando_pendiente, test_regla_4_fuera_de_umbral_y_fuera_de_rango_tienen_su_texto |
| Regla 5 | por docstring | 6 | test_regla_5_los_filtros_se_aplican_con_get, test_regla_5_busca_por_identificador_nombre_tipo_variable_y_serie, test_regla_5_filtra_por_estado |
| Regla 6 | por docstring | 22 | test_la_ficha_muestra_las_alertas_activas_del_equipo, test_la_ficha_muestra_los_datos_de_un_actuador, test_la_ficha_muestra_los_datos_de_un_sensor |
| Regla 7 | por docstring | 3 | test_regla_7_quien_opera_ve_las_acciones_de_cada_estado_y_quien_consulta_no_ve_ninguna, test_regla_7_un_gerente_sin_agronomo_activo_opera, test_regla_7_un_sistema_dado_de_baja_no_tiene_acciones_sobre_sus_equipos |
| Regla 8 | por docstring | 4 | test_la_consulta_no_audita, test_regla_8_el_resumen_usa_dos_consultas_con_tres_equipos, test_regla_8_la_consulta_no_se_audita |

### IOT-CNS-LEC · Consultar Lecturas

Documento: `docs/casos_de_uso/iot/consultar_lecturas.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_regla_12_el_panel_no_escribe_ni_audita |
| Regla 1 | por docstring | 10 | test_regla_1_el_agronomo_consulta_su_invernadero_y_lo_opera, test_regla_1_el_gerente_consulta_todos_y_opera_solo_los_sin_agronomo, test_regla_1_los_otros_roles_reciben_403 |
| Regla 2 | por docstring | 4 | test_regla_2_el_modo_local_avisa_que_infoponia_no_evalua_reglas_ni_entrega_comandos, test_regla_2_muestra_el_sistema_la_conectividad_el_modo_y_la_ultima_comunicacion, test_regla_2_un_nodo_que_nunca_se_comunico_lo_avisa_distinto_que_uno_sin_senal |
| Regla 3 | por docstring | 16 | test_regla_3_el_fotoperiodo_sin_umbral_efectivo_dice_sin_umbral, test_regla_3_fila_1_un_sensor_del_que_nunca_llego_un_mensaje_esta_sin_confirmar, test_regla_3_fila_2_un_sensor_fuera_de_servicio_lo_dice_en_rojo |
| Regla 4 | por docstring | 24 | test_regla_4_con_franja_dibuja_la_banda_y_sus_dos_valores_a_la_derecha, test_regla_4_el_texto_se_escapa, test_regla_4_el_ultimo_valor_fuera_de_la_franja_se_dibuja_en_color_de_peligro |
| Regla 5 | por docstring | 3 | test_regla_5_el_actuador_muestra_el_estado_que_informo_el_nodo_desde_cuando_y_si_cambio_en_el_invernadero, test_regla_5_la_situacion_del_actuador_en_su_orden, test_regla_5_los_indicadores_de_actuadores_cuentan_los_operativos_sobre_los_que_no_estan_dados_de_baja |
| Regla 6 | por docstring | 7 | test_regla_6_el_rango_de_la_solucion_del_sistema_se_muestra_si_esta_definido, test_regla_6_el_subtitulo_de_cada_grupo_dice_el_umbral_o_el_rango_que_lo_compara, test_regla_6_el_umbral_trae_cada_limite_con_la_variedad_que_lo_fija_y_las_que_lo_componen |
| Regla 7 | por docstring | 8 | test_regla_7_cada_alerta_trae_su_enlace_y_si_se_notifico_por_correo, test_regla_7_el_aviso_de_quien_recibe_las_alertas_no_aparece_si_el_actor_las_recibe, test_regla_7_el_gerente_que_no_opera_ve_quien_recibe_las_alertas_del_invernadero |
| Regla 8 | por docstring | 2 | test_regla_8_un_sensor_ambiental_de_un_sector_fuera_de_servicio_no_se_compara, test_regla_8_un_sensor_de_la_solucion_en_un_sector_fuera_de_servicio_se_sigue_comparando |
| Regla 9 | por docstring | 12 | test_regla_9_abrir_o_refrescar_el_panel_no_escribe_nada, test_regla_9_con_htmx_el_formulario_reemplaza_el_panel_sin_recargar, test_regla_9_el_boton_actualizar_pide_lo_mismo_a_mano_y_sin_javascript_recarga |
| Regla 10 | por docstring | 2 | test_regla_10_abrir_el_panel_no_dispara_la_revision_periodica, test_regla_9_abrir_o_refrescar_el_panel_no_escribe_nada |
| Regla 11 | por docstring | 4 | test_regla_11_el_agronomo_que_opera_ve_las_acciones_y_todos_los_enlaces_dan_200, test_regla_11_el_gerente_que_opera_un_invernadero_sin_agronomo_tiene_las_mismas_acciones, test_regla_11_el_gerente_que_solo_consulta_no_ve_acciones_de_operacion_y_sus_enlaces_dan_200 |
| Regla 12 | por docstring | 2 | test_regla_12_el_panel_no_escribe_ni_audita, test_regla_12_la_cantidad_de_consultas_es_la_misma_con_uno_y_con_cinco_sensores |

### IOT-CNS-MNT · Consultar Mantenimientos

Documento: `docs/casos_de_uso/iot/mantenimiento_manual.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Regla 1 | solo por nombre | 30 | test_regla_1_el_agronomo_a_cargo_las_lee, test_regla_1_el_agronomo_a_cargo_ve_la_lista_de_su_invernadero, test_regla_1_el_agronomo_a_cargo_y_el_gerente_abren_la_ficha |
| Regla 2 | solo por nombre | 20 | test_regla_2_cada_celda_de_datos_lleva_su_rotulo_para_el_celular, test_regla_2_cada_fila_trae_sus_equipos, test_regla_2_con_htmx_el_filtro_y_la_pagina_reemplazan_solo_la_tabla |
| Regla 3 | solo por nombre | 16 | test_regla_3_el_cruce_de_alerta_y_agronomo, test_regla_3_el_registro_de_otra_orden_no_cuenta, test_regla_3_la_automatica_manda_aunque_tenga_registro_de_auditoria |
| Regla 4 | por docstring | 26 | test_regla_1_el_tecnico_ve_concretar_y_no_cancelar_en_su_ficha, test_regla_1_la_ficha_del_tecnico_tiene_concretar_y_no_cancelar_ni_el_marco_del_iot, test_regla_4_cada_fila_trae_clase_identificador_nombre_estado_y_sector |
| Regla 5 | solo por nombre | 4 | test_regla_5_el_codigo_de_la_ficha_del_equipo_enlaza_a_la_ficha_de_la_orden, test_regla_5_la_ficha_del_equipo_no_hace_consultas_de_mas_con_el_boton, test_regla_5_planificar_aparece_si_el_equipo_se_puede_incluir_y_lleva_el_equipo |

### IOT-CNS-RGL · Consultar Regla de Actuación

Documento: `docs/casos_de_uso/iot/reglas_de_actuacion.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_la_consulta_no_cambia_nada_y_no_se_audita |
| Regla 1 | por docstring | 3 | test_regla_1_el_gerente_consulta_todos_los_invernaderos, test_regla_1_otros_roles_reciben_403_y_otro_invernadero_da_404, test_regla_1_una_regla_o_un_invernadero_fuera_del_alcance_da_404 |
| Regla 2 | por docstring | 14 | test_regla_2_el_ultimo_disparo_es_el_ultimo_comando_de_la_regla, test_regla_2_la_evaluacion_se_muestra_como_el_prototipo, test_regla_2_los_motivos_se_suman |
| Regla 3 | por docstring | 5 | test_regla_3_orden_por_id, test_regla_3_se_filtra_por_estado_sensor_y_actuador, test_regla_3_solo_las_del_invernadero_elegido |
| Regla 4 | por docstring | 4 | test_regla_4_la_ficha_de_una_regla_inactiva_tambien_se_ve, test_regla_4_la_ficha_trae_el_historial_de_comandos_de_la_regla, test_regla_4_la_ficha_muestra_el_historial_de_comandos_de_la_regla |
| Regla 5 | por docstring | 5 | test_regla_5_quien_opera_ve_modificar_y_baja_y_quien_solo_consulta_ninguna, test_regla_5_una_regla_inactiva_solo_ofrece_reactivar_y_con_el_sistema_dado_de_baja_nada, test_recorrido_del_gerente_en_un_invernadero_sin_agronomo |
| Regla 6 | por docstring | 2 | test_post_a_la_consulta_no_cambia_nada_y_no_se_audita, test_regla_5_una_regla_inactiva_solo_ofrece_reactivar_y_con_el_sistema_dado_de_baja_nada |

### IOT-CNS-TAC · Consultar Tipo de Actuador

Documento: `docs/casos_de_uso/iot/tipos_de_actuador.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_la_consulta_no_cambia_nada |
| Regla 1 | por docstring | 6 | test_regla_1_de_iot_cns_tac_los_tipos_los_consultan_el_gerente_y_el_agronomo, test_pre_a_el_gerente_y_el_agronomo_consultan, test_regla_1_se_consultan_todos_los_tipos_sin_alcance_por_invernadero |
| Regla 2 | por docstring | 11 | test_regla_2_de_cada_tipo_se_ven_nombre_tiempo_estado_y_codigo, test_regla_2_el_listado_hace_pocas_consultas, test_regla_2_hasta_iot_05_e_iot_06_ninguna_accion_esta_en_uso |
| Regla 3 | por docstring | 9 | test_regla_3_de_un_tipo_inactivo_el_gerente_solo_puede_reactivar, test_regla_3_el_agronomo_solo_consulta_y_no_ve_botones, test_regla_3_el_gerente_modifica_y_da_de_baja_un_tipo_activo |
| Regla 4 | por docstring | 2 | test_regla_4_la_consulta_no_se_audita, test_regla_4_ver_la_lista_no_audita |

### IOT-DSC-SIS · Desactivar Sistema IoT

Documento: `docs/casos_de_uso/iot/sistema_iot.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_el_sistema_queda_desconectado_y_su_nodo_su_hardware_y_sus_reglas_no_cambian, test_post_b_desconectar_abre_la_ventana_sin_cambiar_y_el_post_desconecta_cancelando_los_pendientes |
| Postcondición b | por docstring | 2 | test_post_b_los_comandos_pendientes_pasan_a_cancelado_con_su_bitacora, test_post_b_desconectar_abre_la_ventana_sin_cambiar_y_el_post_desconecta_cancelando_los_pendientes |
| Postcondición c | por docstring | 1 | test_post_c_resuelve_las_alertas_activas_del_sistema_y_solo_esas |
| Postcondición d | por docstring | 1 | test_post_d_audita_un_registro_con_el_cambio_de_estado_los_comandos_y_las_alertas |
| Regla 1 | por docstring | 2 | test_regla_1_el_gerente_no_desactiva_con_agronomo_activo_y_si_sin_el, test_regla_1_otros_roles_reciben_403_y_un_sistema_ajeno_o_inexistente_da_404 |
| Regla 2 | por docstring | 2 | test_regla_2_la_api_responde_403_y_no_registra_la_comunicacion, test_regla_2_no_se_emiten_comandos_ni_se_generan_alertas_del_sistema_y_la_revision_lo_saltea |
| Regla 3 | por docstring | 1 | test_regla_3_los_comandos_cancelados_no_se_reintentan_ni_generan_alertas |
| Regla 4 | ninguna | 0 |  |
| Regla 5 | por docstring | 2 | test_post_a_el_sistema_queda_desconectado_y_su_nodo_su_hardware_y_sus_reglas_no_cambian, test_regla_5_no_cancela_las_ordenes_de_mantenimiento_a_realizar |
| Regla 6 | ninguna | 0 |  |

### IOT-EMT-CMD · Emitir Comando

Documento: `docs/casos_de_uso/iot/emitir_comando.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 3 | test_post_a_crea_un_comando_pendiente_con_sus_datos, test_post_a_una_accion_sin_valor_queda_sin_valor_y_sin_descripcion, test_regla_4_de_mod_tac_una_accion_con_historial_pero_sin_pendientes_queda_inactiva_al_quitarla |
| Postcondición b | por docstring | 2 | test_post_b_crea_el_registro_de_bitacora_de_tipo_comando, test_post_b_la_fecha_y_la_hora_del_registro_salen_del_ahora_recibido |
| Postcondición c | por docstring | 1 | test_post_c_audita_la_emision_con_el_usuario_el_comando_y_el_registro |
| Extensión *a | ninguna | 0 |  |
| Extensión 1a | por docstring | 3 | test_ext_1a_el_gerente_emite_en_un_invernadero_sin_agronomo, test_ext_1a_el_gerente_emite_si_el_agronomo_asignado_esta_inactivo, test_ext_1a_el_gerente_no_emite_en_un_invernadero_con_agronomo_activo |
| Extensión 1b | por docstring | 3 | test_ext_1b_desde_la_ficha_el_actuador_ya_esta_elegido, test_ext_1b_un_actuador_de_otro_invernadero_es_404, test_ext_1b_un_actuador_fuera_de_servicio_viene_elegido_con_su_motivo_y_sin_acciones |
| Extensión 3a | por docstring | 4 | test_ext_3a_el_resumen_tampoco_deja_seguir, test_ext_3a_un_actuador_con_comando_pendiente_no_recibe_otro, test_ext_3a_un_comando_resuelto_no_impide_emitir |
| Extensión 4a | por docstring | 2 | test_ext_4a_una_accion_incompatible_con_el_nodo_no_se_emite, test_paso_4_ofrece_solo_las_acciones_activas_y_compatibles_del_tipo |
| Extensión 6a | por docstring | 6 | test_ext_6a_el_resumen_valida_antes_de_mostrarse, test_ext_6a_el_valor_es_obligatorio_si_la_accion_lo_lleva, test_ext_6a_el_valor_tiene_que_estar_en_el_rango_e_informa_el_rango |
| Extensión 6b | por docstring | 3 | test_ext_6b_el_resumen_advierte_que_el_comando_puede_contradecir_las_reglas, test_ext_6b_advierte_de_las_reglas_activas, test_ext_6b_con_un_doble_de_prueba_de_las_reglas_activas |
| Extensión 6c | por docstring | 3 | test_ext_6c_advierte_si_el_actuador_ya_esta_en_ese_estado, test_ext_6c_compara_tambien_los_estados_con_valor, test_ext_6c_no_aplica_si_el_estado_es_desconocido |
| Extensión 6d | por docstring | 1 | test_ext_6d_advierte_si_el_actuador_esta_sin_confirmar |
| Extensión 6e | por docstring | 2 | test_ext_6e_advierte_si_el_nodo_esta_sin_senal, test_ext_6e_un_nodo_que_nunca_se_comunico_esta_sin_senal |
| Extensión 6f | por docstring | 3 | test_ext_6f_advierte_si_el_ultimo_ejecutado_es_mas_reciente_que_el_tiempo_minimo, test_ext_6f_se_mide_desde_el_ultimo_comando_ejecutado_y_no_desde_otros, test_ext_6f_usa_el_tiempo_minimo_del_tipo |
| Extensión 6g | por docstring | 1 | test_ext_6g_advierte_si_el_nodo_esta_en_modo_local |
| Extensión 7a | ninguna | 0 |  |
| Extensión 7b | ninguna | 0 |  |
| Extensión 8a | por docstring | 3 | test_ext_8a_dos_emisiones_a_la_vez_sobre_el_mismo_actuador_una_gana_y_la_otra_recibe_8a, test_ext_8a_dos_emisiones_seguidas_la_segunda_recibe_el_pendiente_y_no_registra_nada, test_ext_8a_el_indice_unico_de_la_base_se_traduce_al_mismo_error_y_no_a_un_500 |
| Extensión 8b | por docstring | 9 | test_ext_8b_accion_desactivada_informa_su_motivo_y_no_deja_registros, test_ext_8b_accion_incompatible_informa_su_motivo_y_no_deja_registros, test_ext_8b_actuador_no_activo_informa_su_motivo_y_no_deja_registros |
| Regla «Alcance» | por docstring | 5 | test_ext_1a_el_gerente_emite_si_el_agronomo_asignado_esta_inactivo, test_ext_1a_el_gerente_no_emite_en_un_invernadero_con_agronomo_activo, test_regla_alcance_otros_roles_reciben_403 |
| Regla «Actuador elegible» | por docstring | 3 | test_regla_actuador_elegible_un_actuador_dado_de_baja_no_recibe_comandos, test_regla_actuador_elegible_un_actuador_fuera_de_servicio_no_recibe_comandos, test_regla_actuador_elegible_un_sistema_desconectado_no_recibe_comandos |
| Regla «Un comando pendiente por actuador» | por docstring | 2 | test_ext_3a_un_actuador_con_comando_pendiente_no_recibe_otro, test_ext_3a_un_comando_resuelto_no_impide_emitir |
| Regla «Comando válido» | por docstring | 4 | test_ext_4a_una_accion_incompatible_con_el_nodo_no_se_emite, test_ext_6a_una_accion_sin_valor_no_admite_valor_de_mas, test_ext_8b_la_accion_es_de_otro_tipo |
| Regla «Descripción» | por docstring | 1 | test_regla_descripcion_es_opcional_se_recorta_y_tiene_hasta_300_caracteres |
| Regla «Estado inicial e intentos» | ninguna | 0 |  |
| Regla «Tiempo mínimo entre comandos» | por docstring | 1 | test_ext_6f_usa_el_tiempo_minimo_del_tipo |
| Regla «Advertencias que no bloquean» | por docstring | 2 | test_regla_advertencias_el_orden_6b_a_6g_con_6b_simulada, test_regla_advertencias_no_bloquean_y_salen_en_el_orden_6b_a_6g |
| Regla «Estado actual de un actuador» | por docstring | 1 | test_ext_6c_no_aplica_si_el_estado_es_desconocido |
| Regla «Bitácora» | por docstring | 1 | test_regla_bitacora_todo_comando_deja_un_registro_y_las_advertencias_no_cambian_lo_que_se_registra |
| Regla «Quién lo emitió» | por docstring | 1 | test_regla_quien_lo_emitio_el_comando_del_gerente_queda_sin_agronomo_y_la_persona_va_en_la_auditoria |
| Regla «Desconexión del sistema» | ninguna | 0 |  |

### IOT-ENT-INF · Entregar Información

Documento: `docs/casos_de_uso/iot/entregar_informacion.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_la_comunicacion_actualiza_ultima_comunicacion_y_deja_al_nodo_en_linea, test_post_a_la_comunicacion_resuelve_la_alerta_nodo_sin_comunicacion |
| Postcondición b | por docstring | 5 | test_post_b_en_el_nivel_se_guarda_el_estado_sin_valor_ni_unidad_ni_marca, test_post_b_guarda_la_telemetria_con_valor_unidad_fecha_y_marca_valida, test_post_b_la_lectura_deja_al_sensor_de_estar_sin_confirmar |
| Postcondición d | por docstring | 2 | test_post_d_una_lectura_fuera_de_calibracion_es_invalida_y_genera_la_alerta, test_post_d_una_segunda_lectura_invalida_no_genera_otra_alerta |
| Postcondición e | por docstring | 1 | test_post_e_una_lectura_valida_resuelve_la_alerta_lectura_invalida |
| Postcondición j | por docstring | 3 | test_ext_6a_al_completar_la_confirmacion_emite_el_comando_automatico, test_post_j_el_valor_a_aplicar_de_la_regla_pasa_al_comando, test_post_j_la_descripcion_indica_la_regla_que_lo_disparo |
| Postcondición m | por docstring | 1 | test_post_m_en_linea_resuelve_la_alerta_sin_actividad |
| Postcondición r | por docstring | 1 | test_post_r_quedan_registrados_los_equipos_anunciados_con_sus_comandos |
| Postcondición t | por docstring | 2 | test_post_t_un_equipo_no_registrado_genera_la_alerta_con_el_estado_en_la_descripcion, test_ext_3a_un_identificador_desconocido_se_rechaza_y_genera_la_alerta_no_registrado |
| Postcondición u | por docstring | 2 | test_ext_bstar_1_un_minuto_despues_del_plazo_genera_la_alerta_con_su_descripcion_y_su_origen, test_ext_bstar_2_un_minuto_despues_del_plazo_genera_la_alerta_sin_hardware_ni_telemetria |
| Postcondición y | ninguna | 0 |  |
| Extensión *a | por docstring | 5 | test_ext_astar_un_sistema_desconectado_no_registra_el_anuncio, test_ext_astar_a_un_sistema_desconectado_no_se_le_registra_el_modo, test_ext_astar_un_sistema_desconectado_rechaza_el_estado_sin_escribir |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | por docstring | 2 | test_ext_1a_cualquier_estado_aceptado_actualiza_el_ultimo_mensaje_del_equipo, test_post_o_en_falla_de_un_equipo_ya_fuera_de_servicio_no_cambia_su_estado |
| Extensión 1b | solo por nombre | 3 | test_ext_1b_repetir_el_modo_devuelve_cambio_falso_y_no_escribe_ni_audita, test_ext_1b_3_al_volver_a_remoto_se_reinician_todas_las_reglas_activas_del_sistema, test_ext_1b_3_pasar_a_local_no_reinicia_nada |
| Extensión 1c | solo por nombre | 8 | test_ext_1c_cada_anuncio_reemplaza_al_anterior, test_ext_1c_el_anuncio_no_cambia_el_ultimo_mensaje_de_los_equipos, test_ext_1c_el_anuncio_vacio_deja_todo_sin_verificar |
| Extensión 3a | por docstring | 9 | test_regla_8_sus_mensajes_se_rechazan_y_generan_dispositivo_no_registrado_que_dice_de_que_equipo_era, test_ext_3a_un_equipo_dado_de_baja_se_rechaza_equipo_dado_de_baja, test_post_t_un_equipo_no_registrado_genera_la_alerta_con_el_estado_en_la_descripcion |
| Extensión 3b | por docstring | 1 | test_ext_3b_una_lectura_de_un_actuador_se_rechaza_no_es_sensor_sin_alertas |
| Extensión 3c | por docstring | 1 | test_ext_3c_un_sensor_fuera_de_servicio_registra_la_lectura_pero_no_la_compara |
| Extensión 3d | por docstring | 1 | test_ext_3d_una_fecha_de_mas_de_5_minutos_adelantada_se_rechaza_fecha_futura |
| Extensión 3e | por docstring | 1 | test_ext_3e_sin_fecha_de_medicion_se_usa_la_de_recepcion |
| Extensión 3f | por docstring | 4 | test_ext_3f_una_lectura_atrasada_no_evalua_reglas, test_ext_3f_una_lectura_atrasada_resuelve_sin_actividad_pero_no_las_otras_alertas, test_ext_3f_una_lectura_atrasada_se_guarda_y_lo_dice_pero_no_genera_alertas |
| Extensión 4a | por docstring | 2 | test_ext_4a_la_lectura_invalida_no_se_compara_ni_dispara_reglas, test_post_d_una_lectura_fuera_de_calibracion_es_invalida_y_genera_la_alerta |
| Extensión 4b | por docstring | 1 | test_post_e_una_lectura_valida_resuelve_la_alerta_lectura_invalida |
| Extensión 4c | por docstring | 1 | test_ext_4c_un_valor_de_nivel_que_no_es_normal_ni_bajo_se_rechaza_valor_invalido |
| Extensión 5a | por docstring | 2 | test_ext_5a_una_lectura_comparada_evalua_las_reglas_de_actuacion, test_post_f_fuera_del_umbral_genera_la_alerta_con_origen_en_la_telemetria |
| Extensión 5b | por docstring | 1 | test_regla_histeresis_entre_el_maximo_y_el_maximo_menos_h_sigue_activa_y_a_mas_de_h_se_resuelve |
| Extensión 5c | por docstring | 2 | test_ext_5c_sin_umbral_efectivo_no_se_compara_ni_se_evalua, test_ext_5c_sin_umbral_efectivo_reinicia_las_reglas_activas_del_sensor |
| Extensión 5d | por docstring | 2 | test_ext_5d_en_un_sector_fuera_de_servicio_el_nivel_bajo_y_la_lectura_invalida_si_generan_alertas, test_ext_5d_un_sensor_en_un_sector_fuera_de_servicio_no_compara_la_temperatura |
| Extensión 5e | por docstring | 2 | test_ext_5e_la_luz_dentro_del_horario_si_se_compara_y_el_limite_de_las_18_ya_no, test_ext_5e_una_lectura_de_luz_fuera_del_horario_no_se_compara_pero_se_guarda |
| Extensión 5f | por docstring | 3 | test_ext_5f_el_minimo_de_la_solucion_dice_minimo_de_la_solucion, test_ext_5f_la_temperatura_de_la_solucion_se_compara_con_el_rango_del_sistema, test_ext_5f_sin_rango_en_el_sistema_no_se_compara_y_no_evalua_reglas |
| Extensión 5g | por docstring | 2 | test_ext_5g_el_nivel_bajo_genera_la_alerta_critica_y_normal_la_resuelve, test_ext_5g_el_nivel_no_evalua_reglas |
| Extensión 6a | por docstring | 9 | test_ext_6a_1a_con_el_actuador_fuera_de_servicio_no_emite, test_ext_6a_1a_con_la_accion_incompatible_con_el_nodo_no_emite, test_ext_6a_1a_con_un_comando_pendiente_no_emite_y_vuelve_a_intentar_con_la_lectura_siguiente |
| Extensión 6a.1a | por docstring | 5 | test_ext_6a_1a_con_el_actuador_fuera_de_servicio_no_emite, test_ext_6a_1a_con_la_accion_incompatible_con_el_nodo_no_emite, test_ext_6a_1a_con_un_comando_pendiente_no_emite_y_vuelve_a_intentar_con_la_lectura_siguiente |
| Extensión 6b | por docstring | 1 | test_ext_6b_no_repite_el_comando_mientras_la_condicion_sigue_cumpliendose |
| Extensión 6c | por docstring | 1 | test_ext_6c_la_condicion_se_cumple_pero_falta_confirmar_suma_uno_sin_emitir |
| Extensión 6d | por docstring | 2 | test_ext_1b_3_pasar_a_local_no_reinicia_nada, test_ext_6d_en_modo_local_no_se_evaluan_las_reglas_pero_la_lectura_se_guarda |
| Regla «Origen de los mensajes» | ninguna | 0 |  |
| Regla «Formato unificado» | ninguna | 0 |  |
| Regla «Fecha y hora de la lectura» | ninguna | 0 |  |
| Regla «Lectura atrasada» | ninguna | 0 |  |
| Regla «Lectura válida» | ninguna | 0 |  |
| Regla «Umbral efectivo» | ninguna | 0 |  |
| Regla «Rango de la solución» | ninguna | 0 |  |
| Regla «Histéresis» | por docstring | 5 | test_regla_histeresis_con_un_umbral_angosto_usa_la_mitad_del_ancho, test_regla_histeresis_con_un_umbral_de_un_solo_valor_se_resuelve_con_ese_valor, test_regla_histeresis_en_el_limite_inferior_es_simetrica |
| Regla «Cuándo no se evalúa una lectura» | por docstring | 1 | test_regla_una_lectura_atrasada_invalida_o_de_un_sensor_fuera_de_servicio_no_evalua_reglas |
| Regla «Alertas» | por docstring | 5 | test_regla_correos_solo_salen_las_criticas_activas_de_cualquier_origen, test_regla_correos_una_alerta_resuelta_antes_de_mandarse_no_se_manda, test_regla_correos_una_critica_sin_correo_se_manda_una_vez_y_la_segunda_corrida_no_la_repite |
| Regla «Disparo de una regla» | ninguna | 0 |  |
| Regla «Actuador ocupado» | solo por nombre | 1 | test_regla_actuador_ocupado_dos_reglas_sobre_el_mismo_actuador_una_emite_y_la_otra_espera |
| Regla «Comando automático» | ninguna | 0 |  |
| Regla «Estados de los equipos» | ninguna | 0 |  |
| Regla «Modo del nodo» | ninguna | 0 |  |
| Regla «Anuncio de equipos» | ninguna | 0 |  |
| Regla «Inactividad» | por docstring | 2 | test_ext_bstar_1_los_sensores_sin_confirmar_no_generan_la_alerta, test_ext_bstar_2_un_nodo_que_nunca_se_comunico_no_genera_la_alerta |
| Regla «Fotoperíodo» | por docstring | 22 | test_regla_fotoperiodo_calcula_todos_los_dias_que_faltan_y_no_toca_los_ya_calculados, test_regla_fotoperiodo_compara_los_dias_en_orden_y_queda_el_ultimo, test_regla_fotoperiodo_con_el_fotoperiodo_del_umbral_vacio_no_genera_alerta |
| Regla «Resúmenes horarios» | por docstring | 3 | test_regla_resumenes_la_hora_en_curso_se_calcula_con_minimo_promedio_y_maximo, test_regla_resumenes_solo_las_validas_entran_en_el_minimo_el_promedio_y_el_maximo, test_regla_retencion_nunca_borra_resumenes_ni_fotoperiodos |
| Regla «Retención» | por docstring | 6 | test_regla_retencion_borra_las_lecturas_anteriores_a_la_medianoche_de_hoy_menos_los_dias_de_retencion, test_regla_retencion_conserva_las_lecturas_que_dispararon_una_regla, test_regla_retencion_conserva_las_lecturas_que_originaron_una_alerta |
| Regla «Estado actual de un equipo» | por docstring | 2 | test_ext_1a_cualquier_estado_aceptado_actualiza_el_ultimo_mensaje_del_equipo, test_post_b_la_lectura_deja_al_sensor_de_estar_sin_confirmar |

### IOT-MOD-HDW · Modificar Hardware

Documento: `docs/casos_de_uso/iot/hardware.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_y_e_audita_el_antes_y_el_despues_de_lo_que_cambio |
| Postcondición b | por docstring | 9 | test_volver_a_activar_pasa_el_equipo_a_activo_y_resuelve_sus_alertas, test_post_b_volver_a_activar_pasa_el_equipo_a_activo_y_resuelve_sus_alertas_de_falla, test_post_b_cancelar_una_y_mantener_otra |
| Postcondición c | por docstring | 5 | test_la_ventana_de_reactivar_ofrece_confirmar, test_reactivar_pasa_el_equipo_a_activo_con_su_historial, test_post_c_reactivar_deja_el_equipo_activo_con_su_historial_y_sin_fecha_de_baja |
| Postcondición d | por docstring | 4 | test_regla_14_con_comandos_que_faltan_queda_incompatible_con_sus_acciones_y_su_alerta, test_regla_14_la_alerta_se_resuelve_cuando_vuelve_a_ser_compatible, test_regla_10_al_cambiar_el_tipo_se_recalcula_la_compatibilidad |
| Postcondición e | por docstring | 6 | test_post_a_y_e_audita_el_antes_y_el_despues_de_lo_que_cambio, test_post_e_el_registro_se_puede_leer_en_la_pantalla_de_auditoria, test_post_e_reactivar_audita_como_reactivacion_desde_inactivo |
| Regla 1 | por docstring | 1 | test_regla_1_el_alcance_es_el_de_iot_dsc_sis |
| Regla 2 | por docstring | 8 | test_el_formulario_de_modificar_trae_los_datos_y_no_pide_fecha_ni_insumo, test_modificar_con_errores_los_muestra_por_campo, test_modificar_guarda_avisa_y_vuelve_a_la_ficha |
| Regla 3 | por docstring | 13 | test_d82_modificar_un_tipo_a_la_vez_que_se_cambia_el_tipo_de_un_actuador_no_se_cruzan, test_regla_3_el_tipo_con_comandos_se_muestra_deshabilitado_y_el_sin_historial_se_puede_cambiar, test_regla_3_la_variable_con_lecturas_se_muestra_deshabilitada_con_su_motivo |
| Regla 4 | por docstring | 5 | test_regla_4_el_identificador_de_un_equipo_que_reporto_no_se_corrige, test_regla_4_corregir_el_identificador_resuelve_la_alerta_de_dispositivo_no_registrado, test_regla_4_el_identificador_nuevo_sigue_la_regla_2_del_alta |
| Regla 5 | por docstring | 1 | test_pre_c_y_regla_5_un_equipo_con_comando_pendiente_no_se_modifica |
| Regla 6 | por docstring | 1 | test_regla_6_el_cambio_de_calibracion_no_toca_las_lecturas_anteriores |
| Regla 7 | por docstring | 4 | test_la_ventana_de_volver_a_activar_no_cambia_nada_al_abrirse, test_post_c_un_equipo_funcionando_que_estaba_fuera_de_servicio_pasa_a_activo_y_resuelve_sus_dos_alertas, test_post_b_volver_a_activar_pasa_el_equipo_a_activo_y_resuelve_sus_alertas_de_falla |
| Regla 8 | por docstring | 27 | test_regla_8_las_ordenes_de_mantenimiento_se_completan_en_iot_07, test_regla_8_cada_orden_a_realizar_del_equipo_es_cancelable_si_no_hay_otros_fuera_de_servicio, test_regla_8_con_ordenes_y_sin_decisiones_se_rechaza_y_no_cambia_nada |
| Regla 9 | por docstring | 8 | test_regla_9_reactivar_un_equipo_mientras_otro_toma_su_identificador, test_la_ventana_de_reactivar_dice_que_no_se_puede_si_otro_equipo_usa_el_identificador, test_un_equipo_dado_de_baja_no_se_modifica_y_vuelve_a_la_ficha |
| Regla 10 | por docstring | 4 | test_regla_10_calcular_avisa_antes_de_guardar_sin_escribir_nada, test_la_ventana_de_reactivar_un_actuador_avisa_si_queda_incompatible, test_regla_10_al_cambiar_el_tipo_se_recalcula_la_compatibilidad |

### IOT-MOD-RGL · Modificar Regla de Actuación

Documento: `docs/casos_de_uso/iot/reglas_de_actuacion.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_actualiza_la_condicion_la_accion_y_el_valor |
| Postcondición b | por docstring | 2 | test_post_b_reactivar_deja_la_regla_activa, test_regla_6_reactivar_deja_la_regla_activa_y_sin_evaluar |
| Postcondición c | por docstring | 3 | test_post_c_audita_los_cambios_con_antes_y_despues, test_post_c_reactivar_audita_el_cambio_de_estado_con_datos_reactivada, test_regla_4_modificar_reinicia_la_evaluacion_y_audita |
| Regla 1 | por docstring | 2 | test_regla_1_el_gerente_no_modifica_con_agronomo_activo_y_si_sin_el, test_regla_1_otros_roles_reciben_403_y_una_regla_ajena_da_404 |
| Regla 2 | por docstring | 1 | test_regla_2_la_condicion_la_accion_y_el_valor_siguen_las_reglas_del_alta |
| Regla 3 | por docstring | 3 | test_regla_2_la_condicion_la_accion_y_el_valor_siguen_las_reglas_del_alta, test_regla_3_el_sensor_y_el_actuador_no_se_cambian, test_regla_3_el_formulario_muestra_deshabilitados_el_sensor_y_el_actuador |
| Regla 4 | por docstring | 5 | test_regla_2_la_condicion_la_accion_y_el_valor_siguen_las_reglas_del_alta, test_regla_4_los_comandos_ya_emitidos_no_cambian, test_regla_4_modificar_reinicia_la_evaluacion_y_el_contador |
| Regla 5 | por docstring | 3 | test_regla_2_la_condicion_la_accion_y_el_valor_siguen_las_reglas_del_alta, test_regla_5_no_puede_quedar_igual_a_otra_regla_activa, test_regla_5_si_la_base_rechaza_el_cambio_el_error_es_el_mismo_y_no_un_500 |
| Regla 6 | por docstring | 10 | test_regla_6_reactivar_con_el_sistema_dado_de_baja_no_se_puede, test_regla_6_reactivar_exige_el_sensor_y_el_actuador_activos, test_regla_6_reactivar_exige_que_no_haya_otra_regla_activa_igual |

### IOT-MOD-SIS · Modificar Sistema IoT

Documento: `docs/casos_de_uso/iot/sistema_iot.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | ninguna | 0 |  |
| Postcondición b | por docstring | 5 | test_post_b_dos_regeneraciones_dan_tokens_distintos, test_post_b_el_token_anterior_deja_de_servir, test_post_b_regenerar_devuelve_un_token_nuevo_y_guarda_solo_su_resumen |
| Postcondición c | por docstring | 6 | test_post_c_audita_el_antes_y_el_despues_del_nodo_y_del_rango, test_post_c_el_registro_se_puede_leer_en_la_pantalla_de_auditoria, test_post_c_regenerar_audita_sin_ningun_token |
| Regla 1 | por docstring | 4 | test_post_c_una_regeneracion_rechazada_no_cambia_el_token, test_regla_1_el_agronomo_de_otro_invernadero_no_modifica, test_regla_1_el_gerente_solo_consulta_si_hay_agronomo_activo |
| Regla 2 | por docstring | 8 | test_regla_2_cambia_el_nombre_el_modelo_y_el_numero_de_serie_del_nodo, test_regla_2_el_numero_de_serie_se_puede_quitar, test_regla_2_las_mismas_validaciones_del_registro |
| Regla 3 | por docstring | 2 | test_post_b_regenerar_no_cambia_nada_mas, test_la_ventana_de_regenerar_advierte_y_no_cambia_nada |
| Regla 4 | por docstring | 2 | test_post_b_regenerar_devuelve_un_token_nuevo_y_guarda_solo_su_resumen, test_regla_4_dos_regeneraciones_a_la_vez_se_ponen_en_fila |
| Regla 5 | por docstring | 2 | test_post_b_regenerar_no_cambia_nada_mas, test_regla_5_no_cambia_el_estado_del_sistema |
| Regla 6 | por docstring | 3 | test_regla_6_un_sistema_dado_de_baja_no_se_modifica, test_acciones_permitidas_un_sistema_dado_de_baja_no_tiene_acciones, test_un_sistema_dado_de_baja_no_se_modifica_y_da_404 |
| Regla 7 | por docstring | 4 | test_regla_7_define_cambia_y_quita_el_rango_de_la_solucion, test_regla_7_el_rango_sigue_las_mismas_reglas_que_el_registro, test_regla_7_el_rango_de_la_solucion_son_los_dos_o_ninguno_con_minimo_menor |

### IOT-MOD-TAC · Modificar Tipo de Actuador

Documento: `docs/casos_de_uso/iot/tipos_de_actuador.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 4 | test_post_a_una_accion_quitada_sin_historial_se_borra, test_regla_3_se_cambian_el_nombre_el_tiempo_y_se_agregan_acciones, test_regla_8_una_accion_quitada_con_historial_queda_inactiva |
| Postcondición b | por docstring | 5 | test_post_b_reactiva_el_tipo_y_conserva_sus_acciones, test_regla_2_el_nombre_no_puede_ser_el_de_otro_tipo, test_post_b_reactivar_con_get_no_cambia_nada |
| Postcondición c | por docstring | 4 | test_post_c_de_mod_tac_los_actuadores_dados_de_baja_del_tipo_no_se_recalculan, test_post_c_de_mod_tac_modificar_las_acciones_de_un_tipo_recalcula_a_sus_actuadores, test_regla_14_recalcular_varios_actuadores_de_varios_invernaderos |
| Postcondición d | por docstring | 9 | test_post_d_audita_los_cambios_del_tipo_y_cada_accion, test_post_d_el_registro_se_puede_leer_en_la_pantalla_de_auditoria, test_post_d_la_pantalla_de_auditoria_muestra_los_cambios_de_las_acciones |
| Regla 1 | por docstring | 3 | test_pre_a_solo_el_gerente_activo_reactiva, test_pre_a_un_agronomo_no_modifica, test_regla_1_el_tipo_se_modifica_sin_alcance_por_invernadero |
| Regla 2 | por docstring | 7 | test_regla_2_el_nombre_no_puede_ser_el_de_otro_tipo, test_regla_2_el_nombre_y_el_tiempo_siguen_las_reglas_del_alta, test_regla_2_el_tipo_puede_cambiar_la_capitalizacion_de_su_propio_nombre |
| Regla 3 | por docstring | 5 | test_regla_3_dos_acciones_pueden_intercambiar_sus_nombres_y_sus_comandos, test_regla_3_se_amplia_el_rango_de_una_accion_sin_restricciones, test_regla_3_se_cambia_la_unidad_y_el_comando_de_una_accion_que_no_esta_en_uso_ni_tiene_historial |
| Regla 4 | por docstring | 19 | test_regla_4_de_mod_tac_acciones_con_historial_son_las_que_tuvieron_algun_comando, test_regla_4_de_mod_tac_los_comandos_resueltos_no_ponen_la_accion_en_uso, test_regla_4_de_mod_tac_no_se_quita_una_accion_con_un_comando_pendiente |
| Regla 5 | por docstring | 2 | test_regla_5_el_tipo_conserva_al_menos_una_accion_activa, test_regla_5_sin_acciones_se_rechaza_con_el_mensaje |
| Regla 6 | por docstring | 3 | test_post_c_de_mod_tac_los_actuadores_dados_de_baja_del_tipo_no_se_recalculan, test_regla_6_informa_cuantos_equipos_usan_el_tipo_y_de_que_invernaderos, test_regla_6_sin_equipos_no_se_muestra_el_aviso |
| Regla 7 | por docstring | 5 | test_regla_7_despues_de_reactivar_se_modifica_como_cualquier_otro, test_regla_7_un_tipo_activo_no_se_reactiva, test_regla_7_un_tipo_inactivo_no_se_modifica |
| Regla 8 | por docstring | 4 | test_regla_4_de_mod_tac_una_accion_con_historial_pero_sin_pendientes_queda_inactiva_al_quitarla, test_regla_8_se_puede_volver_a_crear_una_accion_igual_a_una_inactiva, test_regla_8_una_accion_inactiva_no_se_ofrece_ni_se_toca_en_la_modificacion |
| Regla 9 | por docstring | 1 | test_post_c_de_mod_tac_modificar_las_acciones_de_un_tipo_recalcula_a_sus_actuadores |

### IOT-PNF-MNT · Planificar Mantenimiento Técnico

Documento: `docs/casos_de_uso/iot/mantenimiento_manual.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 9 | test_post_a_con_el_sistema_desconectado_se_planifica, test_post_a_crea_la_orden_con_todos_sus_campos, test_post_a_el_numero_es_correlativo_y_el_codigo_tiene_formato |
| Postcondición b | solo por nombre | 3 | test_post_b_el_libre_baja_con_la_reserva, test_post_b_reserva_cada_repuesto_activa_con_su_cantidad_y_la_fecha_de_hoy, test_post_b_sin_repuestos_no_se_crea_ninguna_reserva |
| Postcondición c | solo por nombre | 3 | test_post_c_los_que_ya_estaban_fuera_de_servicio_y_el_nodo_no_cambian, test_post_c_sacar_de_servicio_pasa_los_activos_a_fuera_de_servicio, test_post_c_sin_marcar_no_cambia_el_estado |
| Postcondición d | solo por nombre | 3 | test_post_d_el_aviso_no_pasa_de_500_caracteres, test_post_d_el_tecnico_recibe_la_orden, test_post_d_nadie_mas_recibe_un_aviso |
| Postcondición e | solo por nombre | 3 | test_post_e_los_textos_de_la_auditoria_son_legibles, test_post_e_sin_repuestos_ni_cambios_de_estado_el_registro_es_corto, test_post_e_un_solo_registro_con_la_orden_las_reservas_y_los_equipos_que_cambiaron |
| Extensión *a | ninguna | 0 |  |
| Extensión 2a | solo por nombre | 3 | test_ext_2a_el_resumen_sin_tecnico_se_rechaza, test_ext_2a_sin_tecnico_asignado_no_se_planifica, test_ext_2a_sin_tecnico_informa_el_camino_y_no_ofrece_el_formulario |
| Extensión 2b | por docstring | 3 | test_ext_2b_con_la_cuenta_del_tecnico_inactiva_el_formulario_lo_avisa_y_deja_planificar, test_ext_2b_con_la_cuenta_del_tecnico_inactiva_se_planifica_sin_avisar, test_ext_2b_el_resumen_avisa_que_la_cuenta_del_tecnico_esta_inactiva |
| Extensión 2c | solo por nombre | 1 | test_ext_2c_sin_equipos_que_incluir_informa_el_camino_y_no_ofrece_el_formulario |
| Extensión 5a | solo por nombre | 10 | test_ext_5a_cada_error_va_junto_a_su_campo_el_primero_lleva_la_vista_y_se_conserva_lo_cargado, test_ext_5a_el_resumen_junta_todos_los_errores, test_ext_5a_regla_2_descripcion_de_hasta_500_caracteres |
| Extensión 5b | solo por nombre | 6 | test_ext_5b_5c_y_5d_tambien_se_ven_en_el_resumen, test_ext_5b_lo_ya_reservado_por_otra_orden_no_esta_libre, test_ext_5b_se_puede_reservar_exactamente_el_libre |
| Extensión 5c | solo por nombre | 4 | test_ext_5c_5d_un_equipo_ocupado_y_un_comando_pendiente_se_ven_en_el_formulario, test_ext_5c_la_orden_automatica_tambien_ocupa_al_equipo, test_ext_5c_un_equipo_en_otra_orden_a_realizar_informa_su_codigo |
| Extensión 5d | por docstring | 1 | test_regla_7_con_un_actuador_con_comando_pendiente_no_se_puede_sacar_de_servicio |
| Extensión 7a | solo por nombre | 13 | test_ext_7a_con_el_tecnico_del_resumen_se_planifica, test_ext_7a_el_actor_dejo_de_operar_el_iot_del_invernadero, test_ext_7a_el_actor_quedo_inactivo_entre_el_resumen_y_la_confirmacion |
| Regla 1 | solo por nombre | 10 | test_regla_1_el_agronomo_de_otro_invernadero_recibe_404, test_regla_1_el_agronomo_de_otro_invernadero_recibe_404_y_el_metodo_no_permitido_405, test_regla_1_el_gerente_con_agronomo_activo_solo_consulta |
| Regla 2 | por docstring | 1 | test_regla_2_no_hay_maximo_de_anticipacion_para_la_fecha_programada |
| Regla 3 | ninguna | 0 |  |
| Regla 4 | solo por nombre | 3 | test_regla_4_un_equipo_dado_de_baja_no_se_puede_incluir, test_regla_4_un_equipo_de_otro_invernadero_o_que_no_existe_no_se_puede_incluir, test_regla_4_un_equipo_repetido_se_incluye_una_sola_vez |
| Regla 5 | solo por nombre | 2 | test_regla_5_la_calibracion_con_un_actuador_o_el_nodo_se_rechaza, test_regla_5_la_calibracion_incluye_solo_sensores |
| Regla 6 | solo por nombre | 18 | test_regla_6_cantidades_distintas_de_filas_nunca_dan_un_error_inesperado, test_regla_6_con_reemplazo_el_servidor_carga_la_propuesta_de_un_repuesto_por_equipo, test_regla_6_el_libre_del_resumen_es_el_de_la_fecha_programada |
| Regla 7 | solo por nombre | 5 | test_regla_7_con_un_actuador_con_comando_pendiente_no_se_puede_sacar_de_servicio, test_regla_7_el_resumen_lista_solo_los_que_pasarian_a_fuera_de_servicio, test_regla_7_la_casilla_desmarcada_es_falso |
| Regla 8 | ninguna | 0 |  |
| Regla 9 | solo por nombre | 2 | test_regla_9_la_fecha_en_otro_formato_no_es_iso, test_regla_9_una_orden_para_ayer_se_rechaza_y_para_hoy_se_acepta_en_el_resumen |

### IOT-REG-SIS · Registrar Sistema IoT

Documento: `docs/casos_de_uso/iot/sistema_iot.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_crea_el_sistema_activo_asociado_al_invernadero, test_regla_rango_con_los_dos_valores_se_guarda |
| Postcondición b | por docstring | 2 | test_post_b_crea_el_nodo_central_activo_con_sus_datos, test_regla_datos_del_nodo_el_nodo_no_tiene_sector_ni_identificador |
| Postcondición c | por docstring | 3 | test_post_c_dos_registros_dan_tokens_distintos, test_post_c_el_token_no_esta_en_ninguna_columna_de_la_base, test_post_c_genera_el_token_y_guarda_solo_su_resumen |
| Postcondición d | por docstring | 1 | test_post_d_la_conectividad_nace_sin_senal |
| Postcondición e | por docstring | 7 | test_post_e_con_el_tecnico_inactivo_si_crea_la_alerta, test_post_e_con_tecnico_activo_no_crea_la_alerta, test_post_e_si_la_alerta_ya_existia_no_se_duplica |
| Postcondición f | por docstring | 4 | test_post_f_audita_con_el_sistema_el_nodo_y_la_alerta_y_sin_el_token, test_post_f_el_registro_se_puede_leer_en_la_pantalla_de_auditoria, test_post_f_el_token_y_su_resumen_no_estan_en_ningun_registro_de_auditoria |
| Extensión *a | ninguna | 0 |  |
| Extensión 1a | por docstring | 5 | test_ext_1a_el_gerente_no_registra_en_un_invernadero_con_agronomo_activo, test_ext_1a_el_gerente_registra_en_un_invernadero_sin_agronomo, test_ext_1a_el_gerente_registra_si_el_agronomo_asignado_esta_inactivo |
| Extensión 3a | por docstring | 3 | test_ext_3a_el_resumen_informa_que_el_invernadero_tuvo_un_sistema_dado_de_baja, test_ext_3a_un_invernadero_con_el_sistema_dado_de_baja_registra_uno_nuevo, test_paso_2_un_sistema_dado_de_baja_no_saca_al_invernadero_de_la_lista |
| Extensión 6a | por docstring | 5 | test_ext_6a_el_minimo_tiene_que_ser_menor_que_el_maximo, test_ext_6a_el_rango_se_indica_completo_o_no_se_indica, test_ext_6a_faltan_datos_obligatorios_y_se_marcan_todos_juntos |
| Extensión 6b | por docstring | 3 | test_ext_6b_el_resumen_avisa_si_el_invernadero_no_tiene_tecnico_activo, test_paso_2_un_tecnico_inactivo_se_marca_como_sin_tecnico, test_ext_6b_el_resumen_avisa_de_la_alerta_del_tecnico_si_no_hay_tecnico_activo |
| Extensión 7a | por docstring | 1 | test_ext_7a_cambiar_datos_vuelve_al_formulario_con_lo_escrito |
| Extensión 8a | por docstring | 5 | test_ext_8a_otro_actor_registro_el_sistema_antes, test_regla_invernadero_elegible_un_sistema_no_dado_de_baja_por_invernadero, test_garantia_dos_registros_a_la_vez_en_el_mismo_invernadero_crean_un_solo_sistema |
| Extensión 8b | por docstring | 7 | test_ext_8b_el_agronomo_que_deja_de_estar_a_cargo_entre_el_resumen_y_la_confirmacion, test_ext_8b_el_gerente_que_deja_de_poder_operar_porque_se_asigno_un_agronomo, test_ext_8b_el_invernadero_paso_a_inactivo_entre_el_resumen_y_la_confirmacion |
| Extensión 9a | ninguna | 0 |  |
| Regla «Alcance» | por docstring | 6 | test_ext_1a_el_gerente_no_registra_en_un_invernadero_con_agronomo_activo, test_ext_1a_el_gerente_registra_si_el_agronomo_asignado_esta_inactivo, test_ext_8b_el_agronomo_que_deja_de_estar_a_cargo_entre_el_resumen_y_la_confirmacion |
| Regla «Invernadero elegible» | por docstring | 2 | test_ext_3a_un_invernadero_con_el_sistema_dado_de_baja_registra_uno_nuevo, test_regla_invernadero_elegible_un_sistema_no_dado_de_baja_por_invernadero |
| Regla «Estado inicial, conectividad y modo» | por docstring | 1 | test_post_d_la_conectividad_nace_sin_senal |
| Regla «Datos del nodo central» | por docstring | 8 | test_regla_datos_del_nodo_el_insumo_es_obligatorio, test_regla_datos_del_nodo_el_insumo_no_necesita_estar_habilitado_ni_tener_stock, test_regla_datos_del_nodo_el_insumo_tiene_que_ser_de_repuestos_de_hardware |
| Regla «Rango de temperatura de la solución» | por docstring | 1 | test_regla_rango_es_opcional |
| Regla «Token» | ninguna | 0 |  |
| Regla «Guía de integración del nodo» | ninguna | 0 |  |
| Regla «Técnico» | por docstring | 1 | test_post_e_sin_tecnico_activo_crea_la_alerta_del_gerente |
| Regla «Hardware» | ninguna | 0 |  |

### IOT-RSV-CMD · Resolver Comando

Documento: `docs/casos_de_uso/iot/resolver_comando.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_el_retiro_registra_la_comunicacion_del_nodo, test_post_a_el_retiro_resuelve_nodo_sin_comunicacion |
| Postcondición c | por docstring | 5 | test_post_c_ejecutado_pasa_a_ejecutado_con_el_resultado_y_la_recepcion, test_post_c_el_estado_que_informa_el_resultado_pasa_a_ser_el_estado_informado, test_post_c_el_resultado_carga_el_ultimo_mensaje_del_actuador_y_la_comunicacion_del_nodo |
| Postcondición f | por docstring | 1 | test_ext_4a_un_fallo_con_intentos_restantes_deja_el_comando_pendiente |
| Postcondición h | por docstring | 1 | test_ext_4b_el_ultimo_intento_fallido_pasa_el_comando_a_fallido_y_el_actuador_a_fuera_de_servicio |
| Postcondición n | por docstring | 1 | test_ext_4f_un_rechazo_pasa_el_comando_a_fallido_sin_reintentos_y_el_actuador_sigue_activo |
| Postcondición q | por docstring | 5 | test_ext_2c_se_audita_con_actor_none_origen_nodo_central_y_se_sigue_con_los_demas, test_ext_4b_deja_el_registro_fallido_y_audita_con_la_alerta_y_el_actuador, test_ext_4f_deja_el_registro_rechazado_y_audita |
| Extensión *a | por docstring | 2 | test_ext_asterisco_a_un_resultado_con_el_sistema_desconectado_se_rechaza, test_ext_asterisco_a_un_sistema_desconectado_no_entrega_ni_registra |
| Extensión 2a | por docstring | 11 | test_ext_2a_1a_el_descuento_no_deja_bitacora_ni_alerta_ni_cambia_al_actuador, test_ext_2a_1a_el_umbral_es_la_configuracion_operativa, test_ext_2a_1a_un_intento_respondido_con_fallo_no_se_descuenta_aunque_el_nodo_haya_estado_sin_senal |
| Extensión 2a.1a | por docstring | 2 | test_ext_2a_1a_un_intento_respondido_con_fallo_no_se_descuenta_aunque_el_nodo_haya_estado_sin_senal, test_ext_2a_1a_un_intento_vencido_con_el_nodo_sin_senal_se_descuenta |
| Extensión 2b | por docstring | 1 | test_ext_2b_sin_comandos_responde_la_lista_vacia |
| Extensión 2c | por docstring | 2 | test_ext_2c_el_comando_de_un_actuador_que_no_esta_activo_se_cancela_y_no_se_entrega, test_ext_2c_se_audita_con_actor_none_origen_nodo_central_y_se_sigue_con_los_demas |
| Extensión 2d | por docstring | 3 | test_ext_2d_al_volver_a_remoto_se_entrega_con_el_intento_uno, test_ext_2d_en_modo_local_no_entrega_ni_consume_intentos_pero_registra_la_comunicacion, test_ext_2d_en_modo_local_no_revisa_vencimientos |
| Extensión 4a | por docstring | 6 | test_ext_2a_un_intento_que_el_nodo_respondio_con_fallo_no_se_da_por_sin_respuesta_al_vencer, test_ext_4a_cada_intento_fallido_deja_su_registro_con_su_numero, test_ext_4a_el_detalle_largo_se_recorta_a_300 |
| Extensión 4b | por docstring | 13 | test_ext_4b_4a_sin_tecnico_no_se_crea_la_orden_y_la_alerta_lo_dice, test_ext_4b_con_el_ultimo_resultado_sin_respuesta_el_texto_dice_sin_respuesta, test_ext_4b_deja_el_registro_fallido_y_audita_con_la_alerta_y_el_actuador |
| Extensión 4b.4a | por docstring | 2 | test_ext_4b_4a_sin_tecnico_no_se_crea_la_orden_y_la_alerta_lo_dice, test_ext_4b_4a_sin_tecnico_no_se_crea_la_orden_y_la_alerta_lo_dice |
| Extensión 4b.4b | por docstring | 2 | test_ext_4b_4b_con_una_orden_a_realizar_no_se_crea_otra_y_la_alerta_la_nombra, test_ext_4b_4b_si_la_cancelacion_va_primero_el_escalamiento_crea_una_orden_nueva |
| Extensión 4c | por docstring | 1 | test_ext_4c_un_resultado_tardio_de_un_comando_todavia_pendiente_se_acepta |
| Extensión 4d | por docstring | 5 | test_ext_4d_dos_resultados_iguales_a_la_vez_uno_es_aceptado_y_el_otro_ya_resuelto, test_regla_4_un_resultado_posterior_del_nodo_es_ya_resuelto_y_no_cambia_nada, test_ext_4d_un_resultado_de_un_comando_fallido_o_cancelado_es_ya_resuelto |
| Extensión 4e | por docstring | 2 | test_ext_4e_un_comando_de_otro_sistema_se_rechaza_como_inexistente, test_ext_4e_un_comando_que_no_existe_se_rechaza_sin_registrar_nada |
| Extensión 4f | por docstring | 9 | test_ext_4f_deja_el_registro_rechazado_y_audita, test_ext_4f_genera_la_alerta_configuracion_incompatible_con_el_texto_del_estudiante, test_ext_4f_la_accion_incompatible_deja_de_ofrecerse |
| Regla «Intentos» | por docstring | 1 | test_ext_2a_con_un_solo_reintento_configurado_el_segundo_intento_es_el_ultimo |
| Regla «Intervalo de reintento» | ninguna | 0 |  |
| Regla «Comando disponible» | por docstring | 4 | test_regla_comando_disponible_dos_retiros_a_la_vez_entregan_cada_comando_una_sola_vez, test_regla_comando_disponible_dos_retiros_seguidos_lo_entregan_una_sola_vez, test_regla_comando_disponible_el_nodo_solo_retira_los_de_su_sistema |
| Regla «Intento fallido» | ninguna | 0 |  |
| Regla «Revisión de vencimientos» | por docstring | 1 | test_ext_2a_1a_el_descuento_no_deja_bitacora_ni_alerta_ni_cambia_al_actuador |
| Regla «Respuesta tardía o repetida» | ninguna | 0 |  |
| Regla «Comando repetido en el nodo» | ninguna | 0 |  |
| Regla «Escalamiento» | por docstring | 1 | test_post_k_el_escalamiento_por_sin_respuesta_tambien_crea_la_orden |
| Regla «Rechazo» | por docstring | 2 | test_ext_4f_la_accion_incompatible_deja_de_ofrecerse, test_ext_4f_un_rechazo_no_crea_ninguna_orden |
| Regla «Orden de mantenimiento automática» | por docstring | 2 | test_post_k_crea_la_orden_con_cada_campo_de_la_regla, test_post_l_con_el_tecnico_inactivo_se_crea_la_orden_pero_no_se_avisa |
| Regla «Alerta «comando fallido»» | por docstring | 1 | test_ext_4b_la_alerta_es_para_el_agronomo_o_el_gerente_sin_agronomo_activo |
| Regla «Ejecución» | ninguna | 0 |  |
| Regla «Bitácora» | por docstring | 2 | test_regla_bitacora_la_descripcion_lleva_tipo_identificador_accion_valor_y_que_paso, test_regla_el_retiro_no_se_registra_en_la_bitacora_ni_se_audita |
| Regla «Conectividad» | ninguna | 0 |  |
| Regla «Sistema desconectado» | ninguna | 0 |  |

### ADM-MOD-CFG · Modificar Configuración Operativa

Documento: `docs/casos_de_uso/maestros/configuracion.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_actualiza_solo_los_parametros_indicados |
| Postcondición b | por docstring | 3 | test_post_b_audita_con_el_antes_y_el_despues_de_cada_parametro, test_post_b_la_auditoria_trae_antes_y_despues_con_las_histeresis_como_texto, test_post_b_los_parametros_del_iot_junto_con_los_de_produccion_van_en_un_solo_registro |
| Regla 1 | por docstring | 5 | test_pre_a_solo_un_gerente_activo_modifica, test_regla_1_obtener_crea_la_fila_si_faltara, test_regla_1_obtener_devuelve_la_fila_unica_con_los_valores_actuales |
| Regla 2 | por docstring | 4 | test_regla_3_el_parametro_de_faltante_es_un_parametro_mas, test_regla_2b_se_modifican_los_catorce_parametros_con_su_antes_y_su_despues, test_flujo_principal_muestra_los_quince_parametros_y_ninguno_del_logo |
| Regla 3 | por docstring | 13 | test_regla_3_acepta_enteros_escritos_como_texto, test_regla_3_dominios, test_regla_3_el_parametro_de_faltante_es_un_parametro_mas |
| Regla 4 | por docstring | 10 | test_regla_4_anticipacion_del_suministro_mayor_que_la_pre_reserva_se_rechaza, test_regla_4_igual_a_la_pre_reserva_se_acepta, test_regla_4_se_compara_con_la_pre_reserva_guardada_si_no_se_envia_la_otra |
| Regla 5 | por docstring | 12 | test_d28_la_advertencia_se_devuelve_aunque_no_haya_cambios, test_regla_5_advertencias_de_calcula_sin_guardar, test_regla_5_horizonte_menor_que_la_pre_reserva_advierte_y_guarda |
| Regla 6 | por docstring | 7 | test_regla_6_dos_modificaciones_a_la_vez_gana_la_ultima_y_audita_contra_lo_releido, test_regla_6_un_campo_desconocido_se_rechaza, test_regla_6_un_valor_invalido_no_guarda_ninguno_y_marca_todos_los_campos_con_error |
| Regla 7 | por docstring | 4 | test_regla_6_los_catorce_parametros_iot_en_solo_lectura_con_su_valor_vigente, test_regla_retencion_rige_el_parametro_vigente_de_la_configuracion_operativa, test_regla_1_obtener_devuelve_la_fila_unica_con_los_valores_actuales |
| Regla «Los campos ya existen» | ninguna | 0 |  |
| Regla «Mensajes de error por campo» | ninguna | 0 |  |
| Regla «Los consumidores leen el valor vigente con `obtener()` en cada uso» | ninguna | 0 |  |

### ADM-MOD-ORG · Modificar Perfil de la Organización

Documento: `docs/casos_de_uso/maestros/configuracion.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_actualiza_solo_los_datos_indicados |
| Postcondición b | por docstring | 7 | test_post_b_audita_con_el_antes_y_el_despues_de_cada_dato, test_post_b_con_logo_a_logo_nuevo, test_post_b_con_logo_a_sin_logo |
| Regla 1 | por docstring | 7 | test_d28_guardar_sin_logo_nuevo_conserva_el_que_hay, test_pre_a_solo_el_gerente_modifica_el_logo_y_no_se_guarda_nada, test_pre_a_solo_un_gerente_activo_modifica |
| Regla 2 | por docstring | 7 | test_regla_2_el_nombre_es_obligatorio, test_regla_2_el_nombre_se_recorta_y_tiene_un_maximo, test_regla_2_el_perfil_tiene_un_logo_opcional |
| Regla 3 | por docstring | 6 | test_regla_3_cuit_con_digito_verificador_incorrecto_se_rechaza, test_regla_3_cuit_con_formato_incorrecto_se_rechaza, test_regla_3_cuit_con_o_sin_guiones_se_guarda_sin_guiones |
| Regla 4 | por docstring | 10 | test_regla_4_el_lado_menor_se_redondea_al_entero_mas_cercano, test_regla_4_el_nombre_es_logos_uuid4_webp_y_no_el_del_archivo, test_regla_4_jpg_png_y_webp_se_aceptan |
| Regla 5 | por docstring | 7 | test_regla_5_colores_con_formato_rrggbb, test_regla_5_cuatro_colores_en_orden_se_guardan_en_mayusculas, test_regla_5_los_colores_se_cargan_en_orden |
| Regla 6 | por docstring | 1 | test_d48_el_nombre_del_perfil_cambia_el_contexto_y_las_pantallas |
| Regla 7 | por docstring | 11 | test_regla_7_dos_modificaciones_a_la_vez_gana_la_ultima_y_audita_contra_lo_releido, test_regla_7_elegir_un_logo_y_quitar_el_logo_a_la_vez_es_un_error, test_regla_7_los_errores_del_logo_y_de_otros_campos_vienen_juntos |

### PROD-ALT-CLT · Alta Cultivo

Documento: `docs/casos_de_uso/maestros/cultivos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_crea_un_cultivo_activo_con_su_nombre_y_sin_variedades |
| Postcondición b | por docstring | 2 | test_post_b_crea_un_log_con_usuario_rol_y_el_cultivo_creado, test_post_b_un_alta_rechazada_no_deja_registro_ni_cultivo |
| Regla 1 | por docstring | 2 | test_regla_1_cualquier_agronomo_activo_registra_cultivos_sin_tener_invernadero, test_regla_1_cualquier_agronomo_ve_los_mismos_cultivos |
| Regla 2 | por docstring | 13 | test_pre_b_dos_altas_con_el_mismo_nombre_crean_un_solo_cultivo, test_regla_2_el_nombre_repetido_muestra_el_error_en_el_campo_y_conserva_lo_escrito, test_regla_2_sin_nombre_muestra_el_error_en_el_campo |
| Regla 3 | por docstring | 1 | test_post_a_crea_un_cultivo_activo_con_su_nombre_y_sin_variedades |

### PROD-ALT-INV · Alta Invernadero

Documento: `docs/casos_de_uso/maestros/invernaderos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_crea_el_invernadero_activo_y_sin_iot |
| Postcondición b | por docstring | 1 | test_post_b_crea_la_direccion_en_la_localidad_elegida |
| Postcondición c | por docstring | 2 | test_post_c_asigna_solo_los_roles_indicados, test_post_c_asocia_al_personal_asignado |
| Postcondición d | por docstring | 5 | test_post_d_con_el_personal_completo_no_crea_alertas, test_post_d_por_cada_rol_sin_asignar_queda_una_alerta_activa_para_el_gerente, test_post_d_solo_alerta_los_roles_que_quedaron_sin_asignar |
| Postcondición e | por docstring | 9 | test_post_e_cada_persona_asignada_recibe_una_notificacion_de_que_quedo_a_cargo, test_post_e_el_titulo_lleva_el_nombre_guardado_y_no_el_id, test_post_e_las_notificaciones_son_independientes_de_las_alertas |
| Postcondición f | por docstring | 8 | test_post_f_audita_el_alta, test_post_f_el_detalle_de_una_rural, test_post_f_el_detalle_tiene_los_datos_cargados_con_antes_nulo |
| Regla 1 | por docstring | 11 | test_post_e_el_titulo_lleva_el_nombre_guardado_y_no_el_id, test_regla_1_nombre_acepta_cualquier_texto_con_una_letra_o_un_numero, test_regla_1_nombre_exige_una_letra_o_un_numero |
| Regla 2 | por docstring | 32 | test_regla_6_los_errores_de_una_direccion_van_por_campo_con_su_posicion, test_regla_2_de_prod_alt_inv_cada_obligatorio_de_la_rural, test_regla_2_de_prod_alt_inv_cada_obligatorio_de_la_urbana |
| Regla 3 | por docstring | 13 | test_regla_6_los_errores_de_una_direccion_van_por_campo_con_su_posicion, test_regla_3_de_prod_alt_inv_la_localidad_tiene_que_existir, test_regla_3_actualizar_arma_las_listas_sin_guardar |
| Regla 4 | por docstring | 7 | test_post_e_sin_personal_no_notifica_a_nadie, test_post_e_solo_avisa_a_los_roles_que_se_asignaron, test_regla_4_el_formulario_ofrece_solo_cuentas_activas |
| Regla 5 | por docstring | 5 | test_regla_8_22_3_crea_una_alerta_por_cada_rol_sin_asignar_para_el_gerente, test_regla_5_el_tecnico_no_es_obligatorio, test_regla_5_sin_sistema_iot_no_crea_la_alerta_de_tecnico |
| Regla 6 | ninguna | 0 |  |
| Regla 7 | por docstring | 2 | test_regla_7_el_alta_no_crea_sectores, test_regla_2_marca_los_invernaderos_sin_sectores |
| Regla 8 | ninguna | 0 |  |

### PROD-ALT-SCT · Alta Sector

Documento: `docs/casos_de_uso/maestros/sectores.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_crea_un_sector_activo_con_sus_datos_y_asociaciones |
| Postcondición b | por docstring | 4 | test_post_b_la_marca_sin_sectores_deja_de_mostrarse, test_post_b_con_un_sector_activo_es_verdadero, test_post_b_sin_sectores_es_falso |
| Postcondición c | por docstring | 2 | test_post_c_crea_un_log_con_usuario_rol_y_el_sector_creado, test_post_c_un_alta_rechazada_no_deja_registro_ni_sector |
| Regla 1 | por docstring | 2 | test_pre_b_el_agronomo_de_otro_invernadero_no_da_de_alta, test_un_agronomo_ajeno_recibe_403_en_todas_las_ventanas |
| Regla 2 | por docstring | 16 | test_regla_2_dos_invernaderos_pueden_tener_sectores_con_el_mismo_nombre, test_regla_2_el_nombre_es_obligatorio, test_regla_2_el_nombre_repetido_cuenta_tambien_entre_los_dados_de_baja |
| Regla 3 | por docstring | 4 | test_regla_3_acepta_cada_uno_de_los_cinco_tipos, test_regla_3_el_tipo_de_etapa_es_obligatorio, test_regla_3_un_tipo_de_etapa_que_no_existe_se_rechaza |
| Regla 4 | por docstring | 6 | test_regla_4_acepta_un_entero_o_un_texto_con_un_entero, test_regla_4_la_cantidad_tiene_que_ser_un_entero_mayor_que_cero, test_regla_4_todos_los_errores_de_campo_vuelven_juntos |
| Regla 5 | por docstring | 2 | test_regla_5_un_sector_nuevo_tiene_todos_sus_agujeros_libres, test_regla_3_los_agujeros_libres_son_el_total_menos_ocupados_y_comprometidos |
| Regla 6 | por docstring | 1 | test_regla_6_el_sector_no_tiene_ubicacion_ni_densidad |

### PROD-BAJ-CLT · Baja Cultivo

Documento: `docs/casos_de_uso/maestros/cultivos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_el_cultivo_dado_de_baja_deja_de_ofrecerse_para_variedades, test_post_a_el_cultivo_queda_inactivo_y_conserva_su_nombre |
| Postcondición b | por docstring | 1 | test_post_b_audita_la_baja_con_el_cambio_de_estado |
| Regla 1 | por docstring | 2 | test_post_a_el_cultivo_queda_inactivo_y_conserva_su_nombre, test_regla_2_las_variedades_inactivas_no_impiden_la_baja_y_no_se_tocan |
| Regla 2 | por docstring | 5 | test_pre_c_la_baja_espera_a_quien_crea_una_variedad_y_se_rechaza, test_pre_c_con_variedades_activas_la_ventana_dice_cuantas_son_y_no_ofrece_confirmar, test_pre_c_con_variedades_activas_no_se_da_de_baja_y_dice_cuantas_son |
| Regla 3 | por docstring | 1 | test_regla_3_cualquier_agronomo_da_de_baja_un_cultivo_sin_variedades_activas |
| Regla 4 | por docstring | 1 | test_regla_4_se_reactiva_con_modificar_cultivo |

### PROD-BAJ-INV · Baja Invernadero

Documento: `docs/casos_de_uso/maestros/invernaderos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_el_invernadero_queda_inactivo |
| Postcondición b | por docstring | 7 | test_post_c_baja_invernadero_con_todo_en_cero_pasa_los_insumos_a_inactivos, test_post_b_y_c_los_efectos_corren_despues_de_verificar_los_impedimentos, test_post_b_y_c_los_efectos_corren_una_vez_con_el_actor_y_el_invernadero |
| Postcondición c | por docstring | 11 | test_post_c_audita_un_baja_insumo_invernadero_por_cada_insumo_en_orden_de_id, test_post_c_baja_invernadero_con_todo_en_cero_pasa_los_insumos_a_inactivos, test_post_c_baja_invernadero_deja_los_insumos_de_otros_invernaderos_como_estaban |
| Postcondición d | por docstring | 1 | test_post_d_el_personal_asignado_se_conserva_como_historial |
| Postcondición e | por docstring | 9 | test_post_e_bloquear_para_alertas_no_rechaza_un_invernadero_inactivo, test_post_e_resolver_alertas_activas_resuelve_de_estado_y_de_evento_y_devuelve_las_que_cambio, test_post_e_sincronizar_un_invernadero_inactivo_no_crea_alertas |
| Postcondición f | por docstring | 7 | test_post_f_audita_la_baja_con_el_cambio_de_estado, test_post_f_un_solo_registro_con_las_alertas_resueltas_en_datos, test_post_f_un_solo_registro_por_baja |
| Regla 1 | por docstring | 2 | test_regla_1_la_baja_es_logica_y_conserva_el_nombre_y_la_direccion, test_post_e_conserva_el_nombre_la_direccion_y_el_personal |
| Regla 2 | por docstring | 24 | test_pre_f_baja_invernadero_informa_todos_los_impedimentos_juntos, test_pre_f_se_juntan_los_impedimentos_de_todos_los_insumos_en_orden_de_id, test_post_b_y_c_los_efectos_corren_despues_de_verificar_los_impedimentos |
| Regla 3 | por docstring | 3 | test_pre_g_un_transportista_inactivo_no_impide_la_baja_y_la_fila_queda_como_historial, test_regla_2_impedimentos_para_baja_no_cuenta_a_los_inactivos, test_d55_la_baja_del_invernadero_espera_al_agregado_y_ve_al_transportista |
| Regla 4 | por docstring | 9 | test_regla_invernadero_inactivo_no_se_planifica_nada, test_ext_3a_un_retiro_en_un_invernadero_inactivo_no_cubre_nada, test_regla_un_invernadero_inactivo_nunca_se_considera |
| Regla 5 | por docstring | 4 | test_regla_5_habilitar_de_nuevo_reactiva_el_mismo_registro_despues_de_la_baja_y_la_reactivacion, test_regla_5_la_ficha_de_uno_dado_de_baja_ofrece_reactivar, test_regla_5_se_reactiva_con_modificar |

### PROD-BAJ-SCT · Baja Sector

Documento: `docs/casos_de_uso/maestros/sectores.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_el_sector_deja_de_contar_como_capacidad |
| Postcondición b | por docstring | 5 | test_ext_efecto_de_baja_de_sector_llama_a_todos_una_vez, test_post_b_si_el_efecto_falla_no_queda_nada, test_post_b_si_estaba_fuera_de_servicio_se_llama_al_efecto_de_baja_dentro_de_la_transaccion |
| Postcondición c | por docstring | 2 | test_post_c_audita_la_baja_con_el_cambio_de_estado, test_post_c_la_baja_de_un_sector_fuera_de_servicio_audita_el_estado_anterior |
| Regla 1 | por docstring | 1 | test_regla_1_la_baja_es_logica_y_conserva_el_sector |
| Regla 2 | por docstring | 12 | test_ext_impedimentos_de_sector_se_juntan_los_de_todos, test_pre_d_con_agujeros_ocupados_no_se_da_de_baja, test_regla_2_el_mensaje_dice_que_pasa_y_como_resolverlo |
| Regla 3 | por docstring | 6 | test_ext_impedimentos_de_sector_se_juntan_los_de_todos, test_pre_e_con_hardware_activo_no_se_da_de_baja, test_regla_2_se_informan_todos_los_impedimentos_juntos |
| Regla 4 | por docstring | 11 | test_regla_4_con_la_advertencia_confirmada_se_da_de_baja, test_regla_4_con_otro_sector_activo_del_tipo_no_hay_avisos, test_regla_4_dar_de_baja_el_ultimo_sector_activo_del_tipo_pide_confirmar |
| Regla 5 | por docstring | 1 | test_post_a_el_sector_deja_de_contar_como_capacidad |
| Regla 6 | solo por nombre | 1 | test_regla_6_reactivar_el_invernadero_no_reactiva_sus_sectores |

### PROD-CNS-CLT · Consultar Cultivo

Documento: `docs/casos_de_uso/maestros/cultivos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | ninguna | 0 |  |
| Regla 1 | por docstring | 2 | test_regla_1_cualquier_agronomo_ve_los_mismos_cultivos, test_regla_1_el_agronomo_consulta_todos_los_cultivos_activos_primero_y_por_nombre |
| Regla 2 | por docstring | 7 | test_regla_2_cada_cultivo_dice_cuantas_variedades_activas_tiene, test_regla_2_con_el_registrante_de_inventario_usa_su_cabecera_y_su_cuerpo, test_regla_2_las_variedades_cargadas_a_mano_se_listan_con_sus_nombres_escapados |
| Regla 3 | por docstring | 3 | test_regla_3_un_cultivo_activo_ofrece_renombrar_y_baja_y_uno_inactivo_solo_reactivar, test_regla_3_un_cultivo_activo_ofrece_modificar_y_baja, test_regla_3_un_cultivo_inactivo_solo_se_reactiva |
| Regla 4 | por docstring | 6 | test_regla_4_el_gerente_no_ve_la_pestana_de_cultivos, test_regla_4_el_gerente_recibe_404_en_todas_las_rutas_de_cultivos_sin_javascript, test_regla_4_el_gerente_recibe_404_tambien_con_htmx |
| Regla 5 | por docstring | 2 | test_regla_5_consultar_no_audita, test_regla_5_la_consulta_no_audita |

### PROD-CNS-INV · Consultar Invernadero

Documento: `docs/casos_de_uso/maestros/invernaderos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | ninguna | 0 |  |
| Regla 1 | por docstring | 9 | test_flujo_principal_el_gerente_ve_la_lista_completa, test_pre_a_otros_roles_no_consultan, test_regla_1_el_agronomo_ve_solo_los_activos_a_su_cargo |
| Regla 2 | por docstring | 9 | test_regla_2_con_todo_el_personal_activo_no_falta_nadie, test_regla_2_la_ficha_marca_sin_sectores, test_regla_2_la_lista_marca_al_personal_inactivo |
| Regla 3 | por docstring | 9 | test_ext_la_ficha_del_invernadero_muestra_vehiculo_situacion_y_entregas, test_regla_3_la_ficha_muestra_ubicacion_y_equipo, test_regla_3_de_cns_inv_la_capacidad_por_tipo_cuenta_activos_y_fuera_de_servicio |
| Regla 4 | por docstring | 4 | test_regla_2_marca_el_personal_por_asignar, test_regla_4_la_ficha_avisa_el_personal_faltante, test_regla_4_la_ficha_avisa_si_el_asignado_esta_inactivo |
| Regla 5 | por docstring | 25 | test_d43_el_inicio_incluye_las_secciones_registradas, test_regla_5_con_un_transportista_sin_invernadero_no_dice_que_esta_todo_asignado, test_regla_5_el_contador_suma_invernaderos_y_transportistas |
| Regla 6 | por docstring | 4 | test_regla_6_el_agronomo_no_ve_acciones_del_invernadero, test_regla_6_la_ficha_ofrece_al_gerente_modificar_y_dar_de_baja_o_reactivar, test_d30_el_gerente_modifica_y_da_de_baja_un_invernadero_activo |
| Regla 7 | por docstring | 4 | test_regla_7_el_inicio_no_audita, test_regla_7_la_consulta_del_inicio_no_audita, test_regla_7_la_consulta_no_audita |

### PROD-CNS-SCT · Consultar Sector

Documento: `docs/casos_de_uso/maestros/sectores.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | ninguna | 0 |  |
| Regla 1 | por docstring | 13 | test_regla_1_el_agronomo_a_cargo_consulta_los_sectores_de_su_invernadero, test_regla_1_el_agronomo_de_otro_invernadero_recibe_403, test_regla_1_el_alcance_vive_en_el_queryset |
| Regla 2 | por docstring | 3 | test_regla_2_los_dados_de_baja_van_en_un_grupo_aparte, test_regla_2_los_sectores_se_agrupan_por_tipo_de_etapa_en_el_orden_de_las_etapas, test_regla_2_los_sectores_se_agrupan_por_etapa_con_sus_cantidades |
| Regla 3 | por docstring | 9 | test_la_tarjeta_del_sector_muestra_el_equipo_con_su_enlace, test_ext_contenido_junta_lotes_y_hardware_de_distintos_registrantes, test_regla_3_de_cns_inv_la_capacidad_por_tipo_cuenta_activos_y_fuera_de_servicio |
| Regla 4 | por docstring | 1 | test_regla_4_un_sector_fuera_de_servicio_y_uno_dado_de_baja_se_distinguen |
| Regla 5 | por docstring | 4 | test_regla_5_el_agronomo_a_cargo_puede_agregar_sectores, test_regla_5_un_invernadero_sin_sectores_devuelve_una_lista_vacia_y_la_marca, test_regla_5_el_gerente_ve_el_aviso_sin_el_boton_de_agregar |
| Regla 6 | por docstring | 3 | test_regla_6_con_el_invernadero_inactivo_no_hay_acciones, test_regla_6_el_agronomo_a_cargo_ve_las_acciones_segun_el_estado, test_regla_6_el_menu_ofrece_las_acciones_segun_el_estado |
| Regla 7 | por docstring | 2 | test_regla_7_la_consulta_no_audita, test_regla_7_consultar_no_audita |

### PROD-MOD-CLT · Modificar Cultivo

Documento: `docs/casos_de_uso/maestros/cultivos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 7 | test_post_a_el_nombre_de_la_semilla_nunca_pasa_de_100_caracteres, test_post_a_el_renombre_del_cultivo_renombra_las_semillas_de_sus_variedades, test_post_a_no_cambia_el_estado_ni_las_existencias_de_las_semillas |
| Postcondición b | por docstring | 3 | test_post_b_avisa_al_agronomo_de_cada_invernadero_que_usa_el_cultivo_menos_al_actor, test_post_b_la_notificacion_no_se_audita, test_post_b_se_notifica_al_agronomo_de_cada_invernadero_que_usa_el_cultivo |
| Postcondición c | por docstring | 3 | test_post_c_reactivar_deja_el_cultivo_activo_y_no_toca_sus_variedades, test_post_c_reactivar_audita_la_reactivacion_con_el_cambio_de_estado, test_regla_6_reactivar_deja_el_cultivo_activo_sin_validaciones |
| Postcondición d | por docstring | 7 | test_post_d_un_registro_del_cultivo_y_uno_por_semilla, test_post_d_un_registro_modificacion_semilla_por_semilla_renombrada, test_post_d_una_semilla_que_ya_tiene_el_nombre_no_cuenta_ni_se_audita |
| Regla 1 | por docstring | 2 | test_pre_b_el_nombre_nuevo_no_puede_repetirse, test_regla_1_el_nombre_tiene_las_mismas_reglas_que_en_el_alta |
| Regla 2 | por docstring | 3 | test_regla_2_dos_renombres_de_cultivos_distintos_al_mismo_nombre_dejan_uno_solo, test_regla_2_cualquier_agronomo_modifica_cualquier_cultivo, test_regla_2_reactivar_lo_hace_cualquier_agronomo_activo_y_no_el_gerente |
| Regla 3 | por docstring | 17 | test_post_a_no_toca_las_semillas_de_otros_cultivos, test_post_a_renombra_la_semilla_de_cada_variedad_activa_o_inactiva_y_devuelve_cuantas, test_regla_3_cuenta_las_semillas_de_todas_las_variedades_activas_o_inactivas |
| Regla 4 | por docstring | 16 | test_post_b_avisa_al_agronomo_de_cada_invernadero_que_usa_el_cultivo_menos_al_actor, test_regla_4_la_semilla_deshabilitada_y_el_invernadero_inactivo_no_cuentan, test_regla_4_la_semilla_habilitada_de_cualquier_variedad_cuenta |
| Regla 5 | por docstring | 3 | test_regla_5_un_cultivo_inactivo_no_se_renombra_y_vuelve_a_la_pagina_con_el_motivo, test_regla_4_un_agronomo_con_dos_invernaderos_recibe_una_sola_notificacion, test_regla_5_un_cultivo_inactivo_no_se_modifica |
| Regla 6 | por docstring | 4 | test_post_c_reactivar_deja_el_cultivo_activo_y_no_toca_sus_variedades, test_regla_6_reactivar_deja_el_cultivo_activo_sin_validaciones, test_regla_6_reactivar_no_reactiva_sus_variedades |

### PROD-MOD-INV · Modificar Invernadero

Documento: `docs/casos_de_uso/maestros/invernaderos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 11 | test_post_a_actualiza_el_nombre, test_post_a_actualiza_el_personal, test_post_a_actualiza_la_direccion_del_mismo_tipo_en_el_lugar |
| Postcondición b | por docstring | 16 | test_post_b_con_el_rol_vacio_y_despues_un_tecnico_nuevo_las_recibe_el_nuevo, test_post_b_el_cambio_de_capataz_no_las_toca, test_post_b_las_canceladas_y_las_concretadas_no_pasan |
| Postcondición c | por docstring | 18 | test_ext_el_aviso_de_personal_cuenta_las_compra_ventas_que_recibe_el_vendedor_nuevo, test_post_c_el_aviso_al_tecnico_nuevo_dice_los_mantenimientos_que_recibe, test_regla_2_el_aviso_no_llega_a_la_notificacion_de_quien_entra |
| Postcondición d | por docstring | 4 | test_post_d_conservar_una_persona_inactiva_mantiene_la_alerta, test_post_d_dejar_un_rol_sin_asignar_crea_su_alerta, test_post_d_la_del_tecnico_solo_con_sistema_iot |
| Postcondición e | por docstring | 6 | test_post_e_conserva_el_nombre_la_direccion_y_el_personal, test_post_e_reactiva_el_invernadero, test_post_e_reactivar_con_el_personal_completo_no_crea_alertas |
| Postcondición f | por docstring | 16 | test_post_f_la_orden_queda_entre_los_afectados_de_modificacion_invernadero, test_post_f_audita_la_modificacion_con_el_invernadero_como_afectado, test_post_f_audita_la_reactivacion_con_el_cambio_de_estado |
| Postcondición g | por docstring | 12 | test_post_g_agregar_a_uno_con_otros_deja_la_lista_completa_en_el_registro, test_post_g_agregar_a_uno_sin_invernadero_crea_la_fila_con_desde, test_post_g_agregar_audita_un_registro_con_el_antes_y_el_despues |
| Regla 1 | por docstring | 11 | test_regla_1_de_urbana_a_rural_desde_la_pantalla, test_regla_1_el_nombre_ajeno_no_distingue_mayusculas_ni_espacios, test_regla_1_el_nombre_es_unico_tambien_entre_inactivos |
| Regla 2 | por docstring | 30 | test_ext_el_aviso_de_personal_cuenta_las_compra_ventas_que_recibe_el_vendedor_nuevo, test_regla_2_el_aviso_de_lo_que_se_cancela_no_incluye_a_los_mantenimientos, test_regla_2_la_ventana_de_confirmacion_informa_lo_que_recibe_el_tecnico_nuevo |
| Regla 3 | por docstring | 10 | test_regla_3_si_el_traspaso_va_primero_la_cancelacion_recibe_cambio_simultaneo, test_regla_3_si_la_cancelacion_va_primero_el_traspaso_no_toca_la_orden_cancelada, test_regla_3_sin_entrante_las_de_agronomo_o_gerente_quedan_para_el_gerente |
| Regla 4 | por docstring | 9 | test_post_d_conservar_una_persona_inactiva_mantiene_la_alerta, test_regla_4_asignar_una_cuenta_que_se_da_de_baja_a_la_vez_se_rechaza, test_regla_4_de_cns_la_ficha_ofrece_asignar_personal |
| Regla 5 | por docstring | 18 | test_d30_el_gerente_solo_reactiva_un_invernadero_inactivo, test_regla_5_despues_de_reactivarlo_se_modifica_como_cualquier_otro, test_regla_5_dos_reactivaciones_a_la_vez_reactivan_una_sola_vez |
| Regla 6 | por docstring | 2 | test_flujo_principal_reactiva_y_avisa_que_los_sectores_siguen_inactivos, test_regla_6_la_reactivacion_no_corre_efectos_ni_traspasos_ni_impedimentos |
| Regla 7 | por docstring | 3 | test_regla_7_no_recibe_nada_del_sistema_iot, test_regla_7_reactivar_solo_acepta_post, test_regla_7_ver_el_formulario_no_audita_ni_cambia_nada |
| Regla 8 | por docstring | 28 | test_regla_8_si_la_cancelacion_va_primero_mantener_una_orden_ya_cancelada_recibe_ordenes_cambiaron, test_regla_8_si_volver_a_activar_manteniendo_va_primero_la_cancelacion_tambien_se_hace, test_regla_8_si_volver_a_activar_va_primero_la_cancelacion_recibe_orden_no_pendiente |
| Regla 9 | por docstring | 17 | test_ext_en_ruta_con_datos_dice_desde_hoy_con_cuantas_entregas_y_como_resolverlo, test_ext_esta_registrado_y_quitar_al_transportista_se_rechaza, test_ext_transportistas_junta_los_impedimentos_de_todos_los_registrantes |
| Regla 10 | por docstring | 10 | test_ext_en_ruta_con_datos_dice_desde_hoy_con_cuantas_entregas_y_como_resolverlo, test_ext_transportistas_junta_los_impedimentos_de_todos_los_registrantes, test_regla_10_quitar_a_quien_esta_en_ruta_se_rechaza_y_no_cambia_nada |
| Regla 11 | por docstring | 1 | test_regla_11_agregar_no_toca_nada_mas |
| Regla «Un invernadero inactivo no se modifica (regla 5)» | ninguna | 0 |  |

### PROD-MOD-SCT · Modificar Sector

Documento: `docs/casos_de_uso/maestros/sectores.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_se_actualizan_los_datos_indicados |
| Postcondición b | por docstring | 6 | test_ext_vuelta_a_servicio_llama_a_todos_con_actor_y_sector, test_post_b_si_un_registrante_falla_el_sector_sigue_fuera_de_servicio, test_post_b_volver_a_servicio_llama_a_los_registrantes_dentro_de_la_transaccion |
| Postcondición c | por docstring | 3 | test_post_c_reactivar_deja_el_sector_activo_y_audita_la_reactivacion, test_regla_5_reactivar_un_sector_dado_de_baja_no_tiene_validaciones, test_post_c_reactivar_pide_confirmar_y_despues_deja_el_sector_activo |
| Postcondición d | por docstring | 4 | test_post_c_reactivar_deja_el_sector_activo_y_audita_la_reactivacion, test_post_d_el_cambio_de_tipo_se_audita_con_referencias, test_post_d_modificar_audita_solo_los_campos_que_cambiaron |
| Regla 1 | por docstring | 15 | test_pre_c_el_nombre_nuevo_no_puede_repetirse_en_el_invernadero, test_pre_c_el_nombre_repetido_cuenta_tambien_entre_los_dados_de_baja, test_regla_1_con_agujeros_ocupados_se_puede_guardar_si_el_tipo_no_cambia |
| Regla 2 | por docstring | 2 | test_regla_2_modificar_un_sector_activo_lo_deja_activo, test_regla_2_un_sector_fuera_de_servicio_se_modifica_y_sigue_fuera_de_servicio |
| Regla 3 | por docstring | 3 | test_regla_3_reactivar_exige_el_invernadero_activo, test_regla_3_un_sector_dado_de_baja_no_se_modifica, test_regla_3_un_sector_dado_de_baja_no_se_modifica_y_vuelve_a_la_ficha_con_el_motivo |
| Regla 4 | por docstring | 17 | test_ext_avisos_de_cambio_de_tipo_se_juntan_los_de_todos, test_regla_4_dar_de_baja_el_ultimo_sector_activo_del_tipo_pide_confirmar, test_regla_4_cambiar_el_tipo_del_ultimo_sector_de_la_etapa_pide_confirmar |
| Regla 5 | por docstring | 6 | test_regla_5_el_gerente_y_el_agronomo_ajeno_no_reactivan_ni_vuelven_a_servicio, test_regla_5_reactivar_solo_vale_para_un_sector_dado_de_baja, test_regla_5_reactivar_un_sector_dado_de_baja_no_tiene_validaciones |
| Regla 6 | por docstring | 1 | test_regla_2_modificar_un_sector_activo_lo_deja_activo |

### PROD-ASG-CAM · Asignar Stock de Cámara

Documento: `docs/casos_de_uso/produccion/camara.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_crea_una_reserva_lista_para_entrega_con_sus_fechas |
| Postcondición b | por docstring | 1 | test_post_b_una_sola_linea_con_el_minimo_entre_el_stock_libre_y_lo_sin_cubrir |
| Postcondición c | por docstring | 1 | test_post_c_asigna_en_el_orden_de_prioridad_hasta_agotar_el_stock_libre |
| Postcondición d | por docstring | 3 | test_flujo_principal_cubre_el_detalle_pendiente_y_lo_pasa_a_abierto, test_post_d_con_otro_detalle_pendiente_la_venta_no_vuelve_a_abierta_y_el_enlace_sigue, test_post_d_el_enlace_de_la_venta_que_vuelve_a_abierta_se_anula |
| Postcondición e | solo por nombre | 1 | test_post_e_paso_9_la_venta_que_queda_lista_programa_su_entrega_despues_de_confirmar |
| Postcondición f | por docstring | 1 | test_post_f_avisa_al_vendedor_y_al_agronomo |
| Postcondición g | por docstring | 1 | test_post_g_manda_el_correo_al_cliente_cuando_el_detalle_deja_de_estar_pendiente |
| Postcondición h | por docstring | 1 | test_post_h_un_registro_de_auditoria_con_origen_infoponia |
| Postcondición i | por docstring | 1 | test_post_i_sin_candidatos_no_cambia_nada_ni_audita_ni_avisa |
| Extensión *a | por docstring | 1 | test_ext_a_si_una_partida_falla_se_registra_y_las_demas_siguen |
| Extensión 1a | por docstring | 2 | test_ext_1a_varias_partidas_de_la_que_vence_antes_a_la_que_vence_despues, test_ext_a_si_una_partida_falla_se_registra_y_las_demas_siguen |
| Extensión 1b | ninguna | 0 |  |
| Extensión 2a | por docstring | 2 | test_ext_2a_el_dia_de_la_fecha_limite_todavia_es_asignable, test_ext_2a_una_partida_vencida_o_agotada_o_sin_stock_libre_no_se_asigna |
| Extensión 3a | por docstring | 1 | test_post_i_sin_candidatos_no_cambia_nada_ni_audita_ni_avisa |
| Extensión 4a | por docstring | 3 | test_ext_4a_con_la_misma_fecha_gana_el_periodo_de_suministro, test_ext_4a_con_la_misma_fecha_primero_los_periodos, test_ext_4a_despues_el_contrato_realizado_antes_y_por_ultimo_la_menor_clave |
| Extensión 5a | por docstring | 2 | test_ext_5a_cobertura_parcial_toma_todo_lo_libre_y_deja_el_resto_sin_cubrir, test_ext_5a_un_pendiente_cubierto_en_parte_mantiene_el_enlace_vigente |
| Extensión 6a | por docstring | 1 | test_ext_6a_el_stock_que_sobra_queda_libre |
| Extensión 7a | por docstring | 1 | test_ext_7a_un_detalle_abierto_no_cambia_de_estado_ni_manda_correo |
| Extensión 7b | por docstring | 1 | test_ext_7b_si_la_venta_conserva_otro_detalle_pendiente_sigue_pendiente |
| Extensión 8a | ninguna | 0 |  |
| Extensión 9a | ninguna | 0 |  |
| Extensión 10a | por docstring | 1 | test_ext_10a_varios_contratos_un_aviso_por_vendedor_de_cada_contrato_y_uno_solo_al_agronomo |
| Extensión 10b | por docstring | 1 | test_ext_10b_sin_agronomo_se_avisa_solo_a_los_vendedores |
| Extensión 11a | por docstring | 1 | test_ext_11a_cliente_sin_correo_el_vendedor_recibe_el_aviso_de_que_se_lo_informe |
| Regla «Qué es» | ninguna | 0 |  |
| Regla «Cuándo se ejecuta» | ninguna | 0 |  |
| Regla «Partida asignable» | por docstring | 1 | test_ext_2a_el_dia_de_la_fecha_limite_todavia_es_asignable |
| Regla «Candidato» | por docstring | 13 | test_candidato_con_entrega_posterior_a_la_fecha_limite_no_se_considera, test_candidato_con_envio_solo_si_el_vendedor_del_contrato_es_el_del_invernadero, test_candidato_con_retiro_solo_si_es_el_invernadero_de_retiro |
| Regla «Cantidad sin cubrir» | ninguna | 0 |  |
| Regla «Orden de prioridad» | por docstring | 2 | test_post_c_asigna_en_el_orden_de_prioridad_hasta_agotar_el_stock_libre, test_regla_orden_de_candidatos_por_fecha_de_entrega |
| Regla «Cantidad a reservar» | ninguna | 0 |  |
| Regla «Reserva creada» | ninguna | 0 |  |
| Regla «Sin cosecha ni descuento de stock» | ninguna | 0 |  |
| Regla «Fecha de entrega pasada» | por docstring | 1 | test_candidato_un_periodo_anterior_a_hoy_sigue_siendo_candidato |
| Regla «Detalle que deja de estar pendiente» | ninguna | 0 |  |
| Regla «Detalle pendiente cubierto en parte» | ninguna | 0 |  |
| Regla «Planificación de la entrega» | ninguna | 0 |  |
| Regla «Avisos» | ninguna | 0 |  |

### PROD-ASG-STK · Asignar Stock Maduro

Documento: `docs/casos_de_uso/produccion/stock_maduro.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_b_c_d_una_reserva_activa_con_su_cosecha_para_cada_invernadero_con_lotes |
| Postcondición b | por docstring | 1 | test_post_a_b_c_d_una_reserva_activa_con_su_cosecha_para_cada_invernadero_con_lotes |
| Postcondición c | por docstring | 2 | test_post_a_b_c_d_una_reserva_activa_con_su_cosecha_para_cada_invernadero_con_lotes, test_post_c_una_reserva_solo_de_camara_queda_lista_para_entrega_sin_cosecha |
| Postcondición d | por docstring | 2 | test_post_a_b_c_d_una_reserva_activa_con_su_cosecha_para_cada_invernadero_con_lotes, test_post_d_la_reserva_de_un_periodo_lleva_el_detalle_y_la_fecha_del_periodo |
| Postcondición e | por docstring | 2 | test_post_e_la_cantidad_total_reservada_es_la_menor_entre_lo_pedido_y_el_stock_libre, test_post_e_un_periodo_con_lotes_programa_su_cosecha_con_el_capataz_del_invernadero |
| Postcondición f | solo por nombre | 1 | test_post_f_un_periodo_cubierto_solo_con_camara_queda_lista_para_entrega_sin_cosecha |
| Postcondición g | ninguna | 0 |  |
| Postcondición h | por docstring | 3 | test_post_h_cada_cosecha_se_notifica_al_capataz_y_al_agronomo_con_sus_textos, test_post_h_la_notificacion_al_agronomo_nombra_el_suministro_y_la_fecha_del_periodo, test_post_h_sin_agronomo_activo_se_notifica_solo_al_capataz |
| Postcondición i | ninguna | 0 |  |
| Extensión 2a | por docstring | 2 | test_ext_2a_sin_cantidad_sin_cubrir_no_crea_nada, test_regla_un_periodo_totalmente_cubierto_no_crea_nada |
| Extensión 3a | por docstring | 2 | test_ext_3a_con_retiro_solo_el_invernadero_de_retiro, test_ext_3a_un_retiro_en_un_invernadero_inactivo_no_cubre_nada |
| Extensión 3b | por docstring | 2 | test_ext_3b_con_parametro_de_suministro_se_usa_su_anticipacion, test_ext_3b_un_periodo_usa_la_anticipacion_de_suministro |
| Extensión 4a | por docstring | 1 | test_post_c_una_reserva_solo_de_camara_queda_lista_para_entrega_sin_cosecha |
| Extensión 5a | por docstring | 5 | test_ext_5a_genera_la_alerta_si_faltaba_y_no_la_duplica_si_ya_estaba_activa, test_ext_5a_los_lotes_de_un_invernadero_sin_capataz_no_se_asignan_pero_sus_partidas_si, test_ext_5a_sin_lotes_que_pudieran_asignarse_no_genera_alerta |
| Extensión 5b | por docstring | 1 | test_ext_5b_el_stock_de_varios_invernaderos_crea_una_reserva_y_una_cosecha_por_invernadero |
| Extensión 5c | por docstring | 1 | test_ext_5c_cobertura_parcial_reserva_todo_lo_disponible_y_devuelve_lo_que_falta |
| Extensión 5d | por docstring | 1 | test_ext_5d_sin_stock_no_crea_nada_y_devuelve_todo_como_sin_cubrir |
| Extensión 8a | ninguna | 0 |  |
| Extensión 9a | por docstring | 2 | test_ext_9a_la_alerta_permanece_si_el_caso_de_uso_base_se_revierte, test_ext_9a_si_el_caso_de_uso_base_se_revierte_no_queda_ninguna_notificacion |
| Extensión 10a | ninguna | 0 |  |
| Regla «Cantidad a reservar» | por docstring | 2 | test_regla_la_cantidad_reservada_es_la_menor_entre_la_indicada_y_la_sin_cubrir, test_regla_un_periodo_ya_cubierto_en_parte_reserva_solo_lo_que_falta |
| Regla «Invernaderos considerados» | por docstring | 4 | test_regla_el_stock_de_otro_vendedor_no_se_considera, test_regla_en_un_envio_se_consideran_los_invernaderos_activos_del_vendedor, test_regla_invernaderos_considerados_son_los_del_vendedor_actual_del_contrato |
| Regla «Partida elegible» | por docstring | 2 | test_regla_partida_elegible_solo_disponible_vigente_con_stock_libre_de_la_variedad_y_del_invernadero, test_regla_una_partida_de_otra_variedad_o_de_otro_vendedor_no_se_considera |
| Regla «Lote elegible» | por docstring | 2 | test_regla_lote_elegible_solo_activo_en_maduracion_con_stock_libre, test_regla_lote_finalizado_no_es_elegible |
| Regla «Orden de asignación» | ninguna | 0 |  |
| Regla «Cosechas automáticas» | ninguna | 0 |  |
| Regla «Una reserva por invernadero» | ninguna | 0 |  |
| Regla «Una cosecha por reserva con lotes» | por docstring | 1 | test_regla_8_8_2_una_cosecha_abarca_varios_lotes_de_un_solo_invernadero |
| Regla «Estado inicial de la reserva» | ninguna | 0 |  |
| Regla «Sin descuento de stock» | por docstring | 1 | test_regla_reservar_no_descuenta_stock |
| Regla «Cobertura parcial» | ninguna | 0 |  |
| Regla «Alerta por invernadero sin Capataz activo» | ninguna | 0 |  |
| Regla «Faltante y entrega» | ninguna | 0 |  |
| Regla «Avisos» | ninguna | 0 |  |

### PROD-CNC-CSC · Concretar Cosecha

Documento: `docs/casos_de_uso/produccion/cosecha.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_la_orden_pasa_a_concretada_con_la_fecha_de_resolucion_y_la_de_cosecha, test_post_a_pasa_la_cosecha_a_concretada_con_las_dos_fechas |
| Postcondición b | solo por nombre | 1 | test_post_b_la_linea_de_reserva_queda_con_su_cantidad_cosechada |
| Postcondición c | por docstring | 5 | test_post_c_baja_la_cantidad_y_el_costo_del_lote_con_el_costo_por_planta_de_antes, test_post_c_un_lote_que_llega_a_cero_queda_finalizado, test_post_c_baja_la_cantidad_y_el_costo_del_lote_y_devuelve_lo_cosechado |
| Postcondición d | por docstring | 2 | test_post_d_libera_los_agujeros_de_cada_sector_cosechado, test_post_d_baja_los_agujeros_ocupados_de_cada_ocupacion_vigente |
| Postcondición e | por docstring | 2 | test_post_e_registra_la_salida_por_cosecha_con_la_cosecha_como_origen, test_post_e_crea_el_movimiento_salida_por_cosecha_con_el_costo_de_antes |
| Postcondición f | solo por nombre | 6 | test_post_f_con_dos_lotes_hay_un_asiento_por_cada_movimiento, test_post_f_el_importe_se_redondea_a_dos_decimales_half_up, test_post_f_la_fecha_del_asiento_es_la_fecha_efectiva_de_la_cosecha |
| Postcondición g | por docstring | 2 | test_post_g_un_registro_de_bitacora_por_lote_tambien_el_que_rindio_cero, test_post_g_crea_la_bitacora_de_cosecha_con_la_fecha_efectiva_y_el_responsable |
| Postcondición h | solo por nombre | 2 | test_post_h_con_contrato_la_reserva_pasa_a_lista_para_entrega, test_post_h_si_no_se_cosecho_nada_la_reserva_se_libera_y_todo_es_faltante |
| Postcondición i | por docstring | 2 | test_post_i_con_contrato_el_excedente_ingresa_a_la_camara_con_el_costo_de_antes, test_post_i_crea_la_partida_disponible_con_ingreso_igual_a_disponible_y_su_fecha_limite |
| Postcondición j | por docstring | 3 | test_post_j_sin_contrato_todo_lo_cosechado_ingresa_a_la_camara_y_la_reserva_se_libera, test_post_j_un_lote_que_rindio_cero_no_deja_partida, test_post_i_crea_la_partida_disponible_con_ingreso_igual_a_disponible_y_su_fecha_limite |
| Postcondición k | solo por nombre | 3 | test_post_k_el_excedente_programa_la_asignacion_de_camara_despues_de_confirmar, test_post_k_si_la_asignacion_falla_no_rompe_la_concrecion, test_post_k_sin_producto_en_la_camara_no_programa_nada |
| Postcondición l | ninguna | 0 |  |
| Postcondición m | solo por nombre | 1 | test_post_m_las_plantas_perdidas_son_merma_del_lote_y_las_no_declaradas_quedan_libres |
| Postcondición n | por docstring | 1 | test_post_n_concretar_la_cosecha_programa_la_entrega_despues_de_confirmar |
| Postcondición o | solo por nombre | 2 | test_post_o_con_contrato_y_faltante_o_excedente_se_avisa_tambien_al_vendedor, test_post_o_se_avisa_al_agronomo_con_lo_reservado_lo_cosechado_y_lo_perdido |
| Postcondición p | solo por nombre | 1 | test_post_p_q_y_r_un_solo_registro_de_auditoria_con_todo_lo_tocado |
| Postcondición q | ninguna | 0 |  |
| Postcondición r | solo por nombre | 1 | test_post_r_el_registro_de_auditoria_nombra_los_asientos |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 4a | solo por nombre | 1 | test_ext_4a_sin_contrato_el_resumen_dice_que_todo_ingresa_a_la_camara |
| Extensión 6a | solo por nombre | 1 | test_ext_6a_una_fecha_efectiva_posterior_a_hoy_se_rechaza |
| Extensión 6b | solo por nombre | 1 | test_ext_6b_una_fecha_anterior_a_la_creacion_de_la_orden_se_rechaza_con_esa_fecha |
| Extensión 8a | por docstring | 3 | test_ext_8a_un_sector_que_supera_los_agujeros_del_lote_en_el_se_rechaza, test_ext_8a_un_sector_donde_el_lote_no_ocupa_nada_se_rechaza, test_ext_8a_un_sector_que_se_pasa_de_sus_agujeros_ocupados_se_rechaza |
| Extensión 8b | solo por nombre | 1 | test_ext_8b_el_total_del_lote_no_puede_tomar_plantas_reservadas_por_otras_ordenes |
| Extensión 10a | solo por nombre | 4 | test_ext_10a_3a_las_perdidas_por_sector_se_validan_contra_lo_que_queda_despues_de_la_cosecha, test_ext_10a_3a_las_plantas_perdidas_no_pueden_superar_las_no_cosechadas, test_ext_10a_3b_las_plantas_perdidas_sin_causa_se_rechazan |
| Extensión 10a.3a | ninguna | 0 |  |
| Extensión 10a.3b | ninguna | 0 |  |
| Extensión 10b | ninguna | 0 |  |
| Extensión 12a | solo por nombre | 1 | test_ext_12a_el_resumen_permite_corregir_y_no_escribe |
| Extensión 13a | solo por nombre | 6 | test_ext_13a_con_cobertura_nula_todo_el_faltante_va_al_camino, test_ext_13a_con_cobertura_parcial_la_venta_queda_pendiente_de_decision_del_cliente, test_ext_13a_con_cobertura_total_no_hay_enlace |
| Extensión 13b | por docstring | 2 | test_ext_13b_una_orden_que_ya_no_esta_a_realizar_no_se_concreta, test_ext_13b_una_orden_que_ya_no_esta_a_realizar_se_rechaza |
| Extensión 13c | solo por nombre | 1 | test_ext_13c_si_cambio_el_stock_libre_el_nuevo_maximo_se_informa |
| Extensión 14a | ninguna | 0 |  |
| Regla «Valores propuestos» | ninguna | 0 |  |
| Regla «Fecha efectiva válida» | ninguna | 0 |  |
| Regla «Cantidad cosechada válida» | ninguna | 0 |  |
| Regla «Stock libre de un lote» | ninguna | 0 |  |
| Regla «Excedente de un lote» | ninguna | 0 |  |
| Regla «Plantas no cosechadas» | ninguna | 0 |  |
| Regla «Cantidad cubierta de una línea de lote cosechada» | ninguna | 0 |  |
| Regla «Resolución de la reserva» | ninguna | 0 |  |
| Regla «Faltante» | ninguna | 0 |  |
| Regla «Costo por planta de un lote» | ninguna | 0 |  |
| Regla «Liberación de agujeros» | ninguna | 0 |  |
| Regla «Fin del lote» | ninguna | 0 |  |
| Regla «Partida de cámara» | por docstring | 1 | test_regla_la_partida_tiene_el_costo_de_antes_de_la_cosecha_no_el_del_lote_de_despues |

### PROD-CNC-SMB · Concretar Siembra

Documento: `docs/casos_de_uso/produccion/siembra.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_ext_9a_si_se_sembro_menos_queda_el_motivo_y_la_cantidad_planificada_no_cambia, test_post_a_la_orden_queda_concretada_con_su_fecha_de_resolucion_y_de_siembra |
| Postcondición b | por docstring | 2 | test_post_b_el_costo_es_la_suma_de_los_montos_ya_redondeados, test_post_b_el_lote_nace_en_germinacion_con_lo_sembrado_y_la_suma_de_los_montos_como_costo |
| Postcondición c | por docstring | 1 | test_post_c_las_ocupaciones_guardan_lo_sembrado_y_solo_las_que_sembraron_van_al_lote |
| Postcondición d | por docstring | 1 | test_post_d_los_agujeros_comprometidos_se_liberan_y_los_ocupados_son_los_sembrados |
| Postcondición e | por docstring | 1 | test_post_e_la_semilla_queda_con_utilizada_igual_al_total_y_consumida |
| Postcondición f | por docstring | 2 | test_post_f_un_adicional_con_utilizada_y_devuelta_propuestas_queda_consumido, test_post_f_un_adicional_usado_en_parte_devuelve_el_sobrante |
| Postcondición g | por docstring | 3 | test_ext_19b_si_los_lotes_no_cubren_el_resto_sale_del_faltante_sin_lote_y_se_activa_la_alerta, test_post_g_i_el_stock_sale_de_los_lotes_con_fefo_un_movimiento_por_lote_con_la_fecha_efectiva, test_ext_19b_el_lote_que_queda_justo_en_cero_con_faltante_lleva_el_resto_y_no_se_toca_otro_lote_vencido |
| Postcondición h | por docstring | 1 | test_post_h_un_consumo_por_reserva_consumida_con_su_monto_y_su_bitacora |
| Postcondición i | por docstring | 2 | test_post_g_i_el_stock_sale_de_los_lotes_con_fefo_un_movimiento_por_lote_con_la_fecha_efectiva, test_ext_19b_el_lote_que_queda_justo_en_cero_con_faltante_lleva_el_resto_y_no_se_toca_otro_lote_vencido |
| Postcondición j | por docstring | 5 | test_post_j_la_descripcion_del_asiento_es_la_del_consumo, test_post_j_la_fecha_del_asiento_es_la_efectiva_de_la_siembra_no_la_de_hoy, test_post_j_la_ficha_del_asiento_muestra_el_consumo_de_la_siembra_sin_enlace |
| Postcondición k | por docstring | 2 | test_post_k_el_agronomo_que_planifico_recibe_las_diferencias_y_el_motivo, test_post_k_si_planifico_infoponia_no_se_notifica_a_nadie |
| Postcondición l | por docstring | 1 | test_post_l_m_n_o_un_solo_registro_con_todo_lo_tocado_y_los_cambios_de_la_orden |
| Postcondición m | por docstring | 1 | test_post_l_m_n_o_un_solo_registro_con_todo_lo_tocado_y_los_cambios_de_la_orden |
| Postcondición n | por docstring | 1 | test_post_l_m_n_o_un_solo_registro_con_todo_lo_tocado_y_los_cambios_de_la_orden |
| Postcondición o | por docstring | 2 | test_post_l_m_n_o_un_solo_registro_con_todo_lo_tocado_y_los_cambios_de_la_orden, test_post_o_los_asientos_van_entre_los_afectados_del_registro_de_auditoria_y_en_sus_datos |
| Postcondición p | por docstring | 1 | test_ext_19b_si_los_lotes_no_cubren_el_resto_sale_del_faltante_sin_lote_y_se_activa_la_alerta |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 6a | por docstring | 1 | test_ext_6a_y_6b_la_fecha_efectiva_va_de_la_creacion_de_la_orden_a_hoy_ambas_inclusive |
| Extensión 6b | por docstring | 1 | test_ext_6a_y_6b_la_fecha_efectiva_va_de_la_creacion_de_la_orden_a_hoy_ambas_inclusive |
| Extensión 8a | por docstring | 1 | test_ext_8a_lo_sembrado_en_un_sector_no_supera_lo_planificado |
| Extensión 9a | por docstring | 2 | test_ext_9a_el_motivo_se_guarda_solo_si_hubo_diferencia_y_pasa_de_300_se_rechaza, test_ext_9a_si_se_sembro_menos_queda_el_motivo_y_la_cantidad_planificada_no_cambia |
| Extensión 10a | por docstring | 1 | test_ext_10a_el_total_sembrado_en_cero_se_rechaza_y_la_orden_sigue_a_realizar |
| Extensión 11a | ninguna | 0 |  |
| Extensión 12a | por docstring | 1 | test_ext_12a_un_adicional_no_utilizado_con_todo_devuelto_cancela_su_reserva_y_no_deja_consumo |
| Extensión 13a | por docstring | 1 | test_ext_13a_la_utilizada_de_un_adicional_no_supera_la_reservada |
| Extensión 15a | por docstring | 1 | test_ext_15a_la_devuelta_no_supera_la_reservada_menos_la_utilizada |
| Extensión 17a | ninguna | 0 |  |
| Extensión 17b | por docstring | 4 | test_ext_17b_el_capataz_puede_elegir_los_lotes_de_los_que_sale, test_ext_17b_la_cantidad_de_un_lote_no_supera_su_disponible_ni_el_total_la_consumida, test_ext_17b_lo_que_los_lotes_elegidos_no_cubren_sale_del_faltante_sin_lote |
| Extensión 19a | por docstring | 2 | test_garantia_cancelar_primero_la_concrecion_espera_y_ve_la_orden_cancelada, test_ext_19a_una_orden_que_ya_no_esta_a_realizar_informa_su_estado_y_no_cambia_nada |
| Extensión 19b | por docstring | 3 | test_ext_19b_si_los_lotes_no_cubren_el_resto_sale_del_faltante_sin_lote_y_se_activa_la_alerta, test_ext_19b_un_faltante_sin_ningun_lote_con_stock_igual_se_concreta, test_ext_19b_el_lote_que_queda_justo_en_cero_con_faltante_lleva_el_resto_y_no_se_toca_otro_lote_vencido |
| Extensión 20a | ninguna | 0 |  |
| Regla «Valores propuestos» | por docstring | 2 | test_paso_4_el_sistema_propone_hoy_las_cantidades_planificadas_y_las_cantidades_de_cada_reserva, test_regla_la_fecha_efectiva_por_defecto_es_hoy |
| Regla «Fecha efectiva válida» | por docstring | 1 | test_ext_6a_y_6b_la_fecha_efectiva_va_de_la_creacion_de_la_orden_a_hoy_ambas_inclusive |
| Regla «Cantidad sembrada válida» | por docstring | 1 | test_regla_no_se_admiten_sectores_fuera_de_la_distribucion_planificada |
| Regla «Semilla utilizada» | ninguna | 0 |  |
| Regla «Cantidad devuelta» | por docstring | 1 | test_regla_cantidad_devuelta_el_capataz_puede_reducirla_si_algo_se_daño |
| Regla «Cantidad consumida» | ninguna | 0 |  |
| Regla «Resolución de reservas» | por docstring | 2 | test_ext_12a_un_adicional_no_utilizado_con_todo_devuelto_cancela_su_reserva_y_no_deja_consumo, test_regla_ninguna_reserva_de_una_orden_concretada_queda_activa |
| Regla «Monto de consumo» | ninguna | 0 |  |
| Regla «Lotes de salida» | por docstring | 1 | test_post_g_i_el_stock_sale_de_los_lotes_con_fefo_un_movimiento_por_lote_con_la_fecha_efectiva |
| Regla «Costo del lote» | por docstring | 1 | test_post_b_el_costo_es_la_suma_de_los_montos_ya_redondeados |
| Regla «Liberación de agujeros» | por docstring | 1 | test_post_d_los_agujeros_comprometidos_se_liberan_y_los_ocupados_son_los_sembrados |
| Regla «Etapa inicial del lote» | ninguna | 0 |  |
| Regla «Stock que no cubre el consumo» | ninguna | 0 |  |

### PROD-CNC-TRN · Concretar Transición

Documento: `docs/casos_de_uso/produccion/transicion.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_la_orden_pasa_a_concretada_con_su_fecha_efectiva_y_su_cantidad_transferida |
| Postcondición b | por docstring | 1 | test_post_b_el_lote_pasa_a_la_etapa_destino_y_sigue_activo_con_la_cantidad_ubicada |
| Postcondición c | por docstring | 2 | test_post_c_desde_la_transicion_no_toca_ocupaciones_ni_sectores, test_post_c_las_ocupaciones_destino_cargan_los_ocupados_y_se_asocian_al_lote_las_que_tienen_plantas |
| Postcondición d | por docstring | 1 | test_post_d_las_ocupaciones_de_origen_quedan_en_cero_y_conservan_su_lote |
| Postcondición e | por docstring | 5 | test_post_e_f_los_agujeros_de_cada_sector_se_actualizan, test_post_e_la_fecha_del_asiento_es_la_efectiva_de_la_transicion_no_la_de_hoy, test_post_e_la_merma_de_la_transicion_asienta_perdidas_por_mermas_contra_productos_en_proceso |
| Postcondición f | por docstring | 1 | test_post_e_f_los_agujeros_de_cada_sector_se_actualizan |
| Postcondición g | por docstring | 1 | test_post_g_registra_en_la_bitacora_un_evento_de_transicion_enlazado_a_la_orden |
| Postcondición h | por docstring | 3 | test_post_h_la_merma_baja_el_costo_del_lote_como_el_patron_y_el_costo_por_planta_no_cambia, test_post_h_la_transicion_no_puede_dejar_el_lote_en_cero, test_post_h_las_plantas_sin_trasladar_se_registran_como_merma_en_la_etapa_de_origen_con_la_fecha_efectiva |
| Postcondición i | por docstring | 3 | test_post_i_desde_la_transicion_no_se_dispara_la_condicion_2_de_plantas_comprometidas, test_post_i_el_descarte_por_seleccion_no_crea_la_alerta_de_umbral, test_post_i_la_merma_que_cruza_el_umbral_crea_la_alerta_para_el_agronomo_y_el_gerente |
| Postcondición j | por docstring | 3 | test_post_j_avisa_si_la_fecha_efectiva_es_anterior_a_la_creacion_de_la_orden, test_post_j_se_notifica_al_agronomo_con_lo_planificado_lo_realizado_la_merma_y_las_fechas, test_post_j_sin_la_diferencia_no_hay_aviso_de_fecha_anterior |
| Postcondición k | por docstring | 3 | test_post_k_l_m_el_asiento_va_entre_los_afectados_y_en_los_datos_del_registro_de_la_concrecion, test_post_k_l_m_sin_merma_el_registro_no_trae_asiento, test_post_k_l_m_un_solo_registro_de_auditoria_con_todo_lo_modificado_y_creado |
| Postcondición l | por docstring | 1 | test_post_k_l_m_un_solo_registro_de_auditoria_con_todo_lo_modificado_y_creado |
| Postcondición m | por docstring | 1 | test_post_k_l_m_un_solo_registro_de_auditoria_con_todo_lo_modificado_y_creado |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 4a | por docstring | 1 | test_ext_4a_un_lote_sin_plantas_no_se_puede_concretar |
| Extensión 6a | por docstring | 1 | test_ext_6a_la_fecha_efectiva_posterior_a_hoy_se_rechaza |
| Extensión 6b | por docstring | 1 | test_ext_6b_la_fecha_anterior_a_la_minima_se_rechaza_e_informa_de_donde_viene |
| Extensión 8a | por docstring | 1 | test_ext_8a_una_cantidad_mayor_que_la_planificada_para_el_sector_se_rechaza |
| Extensión 10a | por docstring | 3 | test_ext_10a_con_el_total_completo_no_hay_merma_y_la_causa_se_ignora, test_ext_10a_si_faltan_plantas_la_causa_es_obligatoria, test_ui06_el_primer_error_lleva_la_vista |
| Extensión 10a.3a | por docstring | 1 | test_ext_10a_si_faltan_plantas_la_causa_es_obligatoria |
| Extensión 10b | por docstring | 1 | test_ext_10b_el_total_ubicado_en_cero_se_rechaza |
| Extensión 10c | por docstring | 1 | test_ext_10c_el_total_ubicado_no_puede_superar_la_cantidad_actual_del_lote |
| Extensión 11a | por docstring | 1 | test_ext_11a_con_maduracion_vencida_advierte_que_no_contara_como_stock_maduro_libre |
| Extensión 12a | por docstring | 1 | test_ext_12a_el_resumen_se_puede_volver_a_pedir_con_las_cantidades_corregidas |
| Extensión 13a | por docstring | 1 | test_ext_13a_el_lote_cambio_de_etapa_mientras_el_capataz_cargaba_los_datos |
| Extensión 13b | por docstring | 1 | test_pre_b_la_orden_tiene_que_estar_a_realizar_y_el_invernadero_activo |
| Extensión 13c | por docstring | 3 | test_ext_10d_una_merma_contra_concretar_la_transicion_la_merma_primera_hace_que_la_concrecion_pida_volver_a_cargar, test_ext_13c_cambio_la_cantidad_actual_y_se_vuelve_a_proponer_el_reparto, test_ext_13c_sin_dato_visto_no_compara_y_usa_la_cantidad_actual |
| Extensión 14a | ninguna | 0 |  |
| Regla «Valores propuestos» | solo por nombre | 1 | test_regla_valores_propuestos_los_sectores_que_no_se_indican_toman_la_cantidad_propuesta |
| Regla «Reparto proporcional» | solo por nombre | 8 | test_regla_reparto_proporcional_si_el_lote_perdio_plantas_la_propuesta_se_reparte, test_regla_reparto_proporcional_cantidad_en_cero_y_total_completo, test_regla_reparto_proporcional_empate_gana_el_de_mas_agujeros_planificados |
| Regla «Fecha mínima» | solo por nombre | 1 | test_regla_fecha_minima_la_mayor_entre_la_entrada_y_el_ultimo_registro_de_bitacora |
| Regla «Fecha efectiva válida» | ninguna | 0 |  |
| Regla «Fecha de entrada a la etapa actual» | ninguna | 0 |  |
| Regla «Cantidad ubicada válida» | ninguna | 0 |  |
| Regla «Total ubicado válido» | ninguna | 0 |  |
| Regla «Plantas sin trasladar» | ninguna | 0 |  |
| Regla «Merma de la transición» | ninguna | 0 |  |
| Regla «Liberación de agujeros de origen» | ninguna | 0 |  |
| Regla «Agujeros de destino» | ninguna | 0 |  |
| Regla «Ocupaciones sin plantas» | ninguna | 0 |  |
| Regla «Etapa del lote» | ninguna | 0 |  |
| Regla «Fecha máxima de cosecha estimada» | ninguna | 0 |  |
| Regla «Sin insumos ni asientos, y con prioridad opcional» | ninguna | 0 |  |

### PROD-CNL-ORD · Cancelar Orden

Documento: `docs/casos_de_uso/produccion/cancelar_orden.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 3 | test_post_a_la_orden_queda_cancelada_con_la_fecha_de_hoy_y_el_motivo, test_post_a_la_orden_queda_cancelada_con_la_fecha_de_hoy_y_el_motivo, test_post_a_la_transicion_queda_cancelada_con_la_fecha_de_hoy_y_el_motivo |
| Postcondición b | por docstring | 2 | test_post_b_cada_reserva_activa_queda_cancelada_sin_cantidades_y_deja_de_restar_del_stock_libre, test_post_b_la_transicion_no_tiene_reservas_ni_toca_el_stock |
| Postcondición c | por docstring | 1 | test_post_c_la_alerta_de_stock_inconsistente_que_queda_cubierta_se_resuelve |
| Postcondición d | por docstring | 2 | test_post_d_las_ocupaciones_se_conservan_sin_lote_y_los_agujeros_dejan_de_estar_comprometidos, test_post_d_las_ocupaciones_se_conservan_y_los_agujeros_dejan_de_estar_comprometidos |
| Postcondición e | por docstring | 1 | test_post_e_el_lote_conserva_su_etapa_su_fecha_de_entrada_y_sus_plantas_y_puede_recibir_otra_transicion |
| Postcondición f | solo por nombre | 2 | test_post_f_la_cosecha_queda_cancelada_y_su_reserva_liberada_sin_cantidades_cosechadas, test_post_f_las_lineas_de_partida_quedan_sin_cambios |
| Postcondición g | solo por nombre | 5 | test_post_g_8c_lo_que_no_se_cubre_deja_un_enlace_vigente_para_el_cliente, test_post_g_con_camara_se_cubre_del_todo_sin_cosecha_nueva, test_post_g_con_contrato_el_detalle_se_vuelve_a_cubrir_sin_los_lotes_de_la_cosecha_cancelada |
| Postcondición h | solo por nombre | 3 | test_post_h_la_cancelacion_incluida_tambien_programa_la_asignacion, test_post_h_las_lineas_de_camara_que_se_liberan_programan_la_asignacion_de_camara, test_post_h_una_cosecha_sin_lineas_de_camara_no_programa_nada |
| Postcondición i | por docstring | 2 | test_post_i_si_las_reservas_nuevas_dejan_lista_la_venta_se_programa_su_entrega, test_post_i_sin_stock_listo_no_se_planifica_nada |
| Postcondición j | por docstring | 1 | test_post_j_el_equipo_conserva_su_estado_y_la_alerta_sigue_activa |
| Postcondición k | por docstring | 9 | test_post_k_se_avisa_al_capataz_con_el_motivo, test_post_k_sin_capataz_activo_no_se_avisa_a_nadie, test_post_k_avisa_al_tecnico_activo_con_el_motivo |
| Postcondición l | solo por nombre | 1 | test_post_l_con_contrato_se_avisa_al_vendedor_con_lo_que_se_cubrio_y_lo_que_no |
| Postcondición m | por docstring | 6 | test_post_m_y_n_un_registro_de_auditoria_y_sin_bitacora_ni_movimientos_de_stock, test_post_m_los_equipos_de_una_orden_con_varios_equipos_van_todos_en_datos, test_post_m_un_fallo_al_avisar_deshace_todo |
| Postcondición n | por docstring | 2 | test_post_m_n_un_solo_registro_con_la_orden_las_reservas_los_sectores_y_las_alertas, test_post_m_n_un_solo_registro_con_la_transicion_el_lote_y_los_sectores |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 2a | ninguna | 0 |  |
| Extensión 4a | por docstring | 2 | test_ext_4a_el_resumen_de_una_siembra_no_trae_lote_ni_etapas, test_ext_4a_el_resumen_presenta_el_lote_sus_etapas_y_los_sectores_destino_sin_reservas |
| Extensión 4b | solo por nombre | 2 | test_ext_4b_sin_contrato_el_resumen_dice_que_el_stock_vuelve_a_estar_libre, test_ext_4b_sin_contrato_no_hay_asignacion_ni_camino_de_faltante |
| Extensión 4c | solo por nombre | 1 | test_ext_4c_con_contrato_el_resumen_trae_lotes_y_partidas_el_contrato_y_lo_cubierto |
| Extensión 4d | solo por nombre | 6 | test_ext_4d_el_resumen_avisa_que_la_alerta_sigue_activa, test_ext_4d_el_resumen_no_escribe_ni_audita, test_ext_4d_el_resumen_respeta_el_alcance |
| Extensión 6a | por docstring | 8 | test_ext_6a_el_motivo_es_obligatorio_y_de_hasta_300_caracteres, test_ext_6a_el_motivo_vacio_o_solo_espacios_se_rechaza, test_ext_6a_los_espacios_al_borde_no_cuentan_y_no_se_guardan |
| Extensión 6b | solo por nombre | 3 | test_ext_6b_la_estimacion_coincide_con_lo_que_despues_hace_el_paso_8, test_ext_6b_la_estimacion_con_camara_no_hace_falta_cosechar, test_ext_6b_la_estimacion_dice_si_se_vuelve_a_cubrir_con_otros_lotes_o_con_camara |
| Extensión 6c | solo por nombre | 1 | test_ext_6c_un_detalle_que_ya_espera_la_decision_del_cliente_no_se_vuelve_a_cubrir |
| Extensión 8a | por docstring | 9 | test_ext_8a_una_cosecha_que_ya_no_esta_a_realizar_no_se_cancela, test_ext_8a_una_entrega_que_ya_no_esta_a_realizar_se_rechaza, test_ext_8a_una_orden_concretada_tampoco |
| Extensión 8b | por docstring | 2 | test_ext_8b_si_cambiaron_la_reserva_o_el_detalle_desde_el_resumen_no_se_cancela, test_ext_8b_si_las_reservas_cambiaron_mientras_tanto_no_se_cancela_nada |
| Extensión 8c | ninguna | 0 |  |
| Extensión 8d | solo por nombre | 3 | test_ext_8d_un_detalle_que_ya_esperaba_solo_cambia_la_fecha_de_pendiente, test_ext_8d_el_enlace_nuevo_reemplaza_al_vigente_con_el_plazo_desde_la_fecha_nueva, test_ext_8d_un_detalle_que_ya_esperaba_no_llama_a_asignar_y_actualiza_la_fecha |
| Extensión 8e | ninguna | 0 |  |
| Extensión 9a | por docstring | 4 | test_ext_9a_con_el_tecnico_inactivo_se_cancela_pero_no_se_avisa, test_ext_9a_sin_capataz_activo_no_avisa_y_cancela_igual, test_ext_9a_sin_capataz_activo_no_avisa_y_cancela_igual |
| Extensión 9b | ninguna | 0 |  |
| Regla «Quién lo ejecuta» | ninguna | 0 |  |
| Regla «Órdenes que cancela el Agrónomo» | ninguna | 0 |  |
| Regla «Estados» | ninguna | 0 |  |
| Regla «Motivo y fecha» | ninguna | 0 |  |
| Regla «Reservas de insumo» | ninguna | 0 |  |
| Regla «Agujeros comprometidos» | ninguna | 0 |  |
| Regla «Transición cancelada» | ninguna | 0 |  |
| Regla «Cosecha cancelada» | ninguna | 0 |  |
| Regla «Recobertura del contrato» | ninguna | 0 |  |
| Regla «Lotes excluidos» | ninguna | 0 |  |
| Regla «Camino de faltante» | ninguna | 0 |  |
| Regla «Detalle que espera la decisión del cliente» | ninguna | 0 |  |
| Regla «Sin contabilidad ni bitácora» | ninguna | 0 |  |
| Regla «Alerta «stock inconsistente»» | ninguna | 0 |  |
| Regla «Mantenimiento cancelado» | ninguna | 0 |  |
| Regla «Orden de presentación» | ninguna | 0 |  |
| Regla «Avisos» | ninguna | 0 |  |

### PROD-CNS-BIT · Consultar Bitácora

Documento: `docs/casos_de_uso/produccion/bitacora.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Regla 1 | por docstring | 3 | test_regla_1_el_agronomo_ve_solo_los_invernaderos_a_su_cargo_y_el_gerente_todos, test_regla_1_los_registros_de_otro_invernadero_no_aparecen, test_regla_1_un_agronomo_no_consulta_un_invernadero_ajeno_y_uno_inexistente_es_404 |
| Regla 2 | por docstring | 2 | test_la_pestana_de_un_invernadero_dado_de_baja_sigue_mostrando_el_historial_sin_botones, test_regla_2_tambien_se_consultan_los_invernaderos_dados_de_baja |
| Regla 3 | por docstring | 2 | test_regla_3_de_a_50_por_pagina, test_regla_3_orden_del_mas_reciente_al_mas_antiguo_por_fecha_hora_e_id_y_agrupado_por_dia |
| Regla 4 | por docstring | 3 | test_regla_4_cada_registro_muestra_fecha_hora_tipo_lote_sectores_descripcion_y_quien_lo_registro, test_regla_4_lo_que_genero_el_sistema_dice_infoponia, test_regla_4_un_registro_sin_lote_ni_sectores_los_muestra_vacios |
| Regla 5 | por docstring | 5 | test_regla_5_el_consumo_de_una_siembra_se_lista_como_un_registro_de_siembra, test_regla_5_el_consumo_interno_de_una_aplicacion_no_se_lista_pero_se_muestra_dentro_de_su_aplicacion, test_regla_5_prd_05_la_carga_inicial_se_lista_con_su_texto_su_lote_y_sus_sectores_y_se_filtra_por_tipo |
| Regla 6 | por docstring | 7 | test_regla_6_el_filtro_por_sector_encuentra_los_registros_que_lo_tienen_entre_los_suyos, test_regla_6_el_rango_de_fechas_es_inclusivo_y_puede_ser_abierto, test_regla_6_filtra_por_lote |
| Regla 7 | por docstring | 2 | test_regla_7_una_aplicacion_en_varios_sectores_los_trae_todos_en_su_propio_registro, test_regla_7_una_consulta_por_pagina_sin_consultas_por_fila_con_1_o_con_50_registros |
| Regla 8 | por docstring | 2 | test_regla_8_con_filtros_sin_coincidencias_informa_el_total_cero_y_que_hay_filtros, test_regla_8_sin_registros_informa_total_cero |
| Regla 9 | por docstring | 1 | test_regla_9_la_consulta_no_genera_auditoria |

### PROD-MOD-CSC · Modificar Cosecha

Documento: `docs/casos_de_uso/produccion/cosecha.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | solo por nombre | 1 | test_post_a_la_fecha_la_prioridad_y_la_descripcion_cambian |
| Postcondición b | solo por nombre | 1 | test_post_b_las_lineas_cambian_se_borran_las_quitadas_y_se_crean_las_agregadas |
| Postcondición c | solo por nombre | 1 | test_post_c_la_fecha_de_entrega_de_la_reserva_no_cambia_aunque_se_atrase_la_cosecha |
| Postcondición d | solo por nombre | 1 | test_post_d_se_avisa_al_capataz |
| Postcondición e | por docstring | 3 | test_ext_6c_la_fecha_posterior_a_la_entrega_advierte_retraso_y_deja_modificar, test_post_e_en_un_suministro_el_aviso_nombra_la_posible_indemnizacion, test_post_e_si_la_fecha_atrasa_la_entrega_se_avisa_al_vendedor |
| Postcondición f | solo por nombre | 1 | test_post_f_un_registro_de_auditoria_con_cada_cambio_antes_y_despues |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 2a | ninguna | 0 |  |
| Extensión 5a | por docstring | 1 | test_post_a_la_fecha_la_prioridad_y_la_descripcion_cambian |
| Extensión 5b | solo por nombre | 3 | test_ext_5b_4a_el_total_asignado_debe_coincidir_con_el_reservado, test_ext_5b_4b_la_cantidad_que_supera_el_stock_libre_del_lote_se_rechaza, test_ext_5b_4c_si_los_lotes_no_alcanzan_se_avisa_que_hay_que_cancelar_la_orden |
| Extensión 5c | solo por nombre | 1 | test_ext_5c_variedad_invernadero_contrato_o_cantidad_total_no_se_modifican |
| Extensión 6a | solo por nombre | 1 | test_ext_6a_la_fecha_pasada_se_rechaza |
| Extensión 6b | solo por nombre | 2 | test_ext_6b_con_contrato_el_producto_no_puede_vencer_antes_de_la_entrega, test_ext_6b_sin_contrato_no_hay_validacion_de_vencimiento |
| Extensión 6c | solo por nombre | 1 | test_ext_6c_la_fecha_posterior_a_la_entrega_advierte_retraso_y_deja_modificar |
| Extensión 6d | solo por nombre | 1 | test_ext_6d_un_lote_que_supera_su_fecha_maxima_advierte_con_los_dias_de_exceso |
| Extensión 7a | solo por nombre | 1 | test_ext_7a_sin_cambios_no_se_registra_nada |
| Extensión 10a | solo por nombre | 2 | test_ext_10a_la_huella_cambiada_se_rechaza_con_cosecha_cambio, test_ext_10a_si_la_cosecha_ya_se_concreto_o_cancelo_no_se_registra_nada |
| Extensión 10b | solo por nombre | 1 | test_ext_10b_si_otra_operacion_reservo_el_stock_del_lote_no_se_registra_nada |
| Extensión 11a | ninguna | 0 |  |
| Regla «Quién modifica» | por docstring | 1 | test_regla_solo_el_agronomo_a_cargo_modifica_y_ve_las_cosechas |
| Regla «Cosecha modificable» | por docstring | 1 | test_regla_cosechas_modificables_son_las_a_realizar_de_cualquier_origen_por_fecha |
| Regla «Datos modificables» | ninguna | 0 |  |
| Regla «Lotes» | ninguna | 0 |  |
| Regla «Validaciones de fecha» | ninguna | 0 |  |
| Regla «Fecha prometida» | ninguna | 0 |  |
| Regla «Avisos» | ninguna | 0 |  |

### PROD-PNF-CSC · Planificar Cosecha

Documento: `docs/casos_de_uso/produccion/cosecha.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | solo por nombre | 1 | test_post_a_la_orden_nace_a_realizar_manual_con_el_agronomo_y_el_capataz_del_invernadero |
| Postcondición b | solo por nombre | 1 | test_post_b_y_c_una_reserva_activa_con_una_linea_por_lote_sin_cantidad_cosechada |
| Postcondición c | ninguna | 0 |  |
| Postcondición d | solo por nombre | 1 | test_post_d_con_un_detalle_de_compra_venta_la_reserva_lleva_la_fecha_pactada |
| Postcondición e | solo por nombre | 1 | test_post_e_con_un_periodo_la_reserva_lleva_el_detalle_de_suministro_y_la_fecha_del_periodo |
| Postcondición f | solo por nombre | 1 | test_post_f_sin_contrato_la_reserva_no_tiene_detalle_ni_fecha_de_entrega |
| Postcondición g | solo por nombre | 1 | test_post_g_se_avisa_al_capataz |
| Postcondición h | solo por nombre | 1 | test_post_h_con_contrato_se_avisa_al_vendedor_con_lo_que_queda_sin_cubrir |
| Postcondición i | solo por nombre | 1 | test_post_i_y_j_un_solo_registro_de_auditoria_con_la_orden_la_reserva_y_las_lineas |
| Postcondición j | ninguna | 0 |  |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 3a | solo por nombre | 1 | test_ext_3a_un_invernadero_sin_capataz_activo_no_planifica |
| Extensión 3b | solo por nombre | 1 | test_ext_3b_un_invernadero_sin_lotes_maduros_con_stock_libre_no_planifica |
| Extensión 4a | solo por nombre | 3 | test_ext_4a_las_variedades_sin_contrato_son_las_que_tienen_lotes_maduros_con_stock_libre, test_ext_4a_sin_contrato_el_total_solo_se_verifica_contra_el_stock_libre, test_ext_4a_sin_contrato_la_fecha_solo_verifica_que_no_sea_pasada |
| Extensión 4b | solo por nombre | 1 | test_ext_4b_sin_detalles_que_cubrir_la_lista_es_vacia |
| Extensión 6a | solo por nombre | 1 | test_ext_6a_un_detalle_sin_lotes_de_su_variedad_no_puede_cubrirse_desde_el_invernadero |
| Extensión 8a | solo por nombre | 1 | test_ext_8a_la_fecha_pasada_se_rechaza |
| Extensión 8b | solo por nombre | 1 | test_ext_8b_la_fecha_que_vence_antes_de_la_entrega_se_rechaza_con_la_primera_admitida |
| Extensión 8c | solo por nombre | 2 | test_ext_8c_el_retraso_de_un_suministro_advierte_ademas_la_posible_indemnizacion, test_ext_8c_una_fecha_posterior_a_la_entrega_es_una_advertencia_y_deja_planificar |
| Extensión 11a | solo por nombre | 1 | test_ext_11a_la_cantidad_que_supera_el_stock_libre_del_lote_se_rechaza |
| Extensión 11b | solo por nombre | 1 | test_ext_11b_la_cantidad_que_supera_lo_que_el_detalle_tiene_sin_cubrir_se_rechaza |
| Extensión 11c | solo por nombre | 1 | test_ext_11c_un_lote_que_supera_su_fecha_maxima_advierte_con_los_dias_de_exceso_y_no_bloquea |
| Extensión 12b | solo por nombre | 1 | test_ext_12b_sin_lotes_o_con_cantidad_cero_no_se_planifica |
| Extensión 14a | ninguna | 0 |  |
| Extensión 15a | solo por nombre | 2 | test_ext_15a_con_otra_cantidad_otra_fecha_o_ya_concretada_no_es_duplicada, test_ext_15a_una_orden_igual_a_otra_a_realizar_se_rechaza_con_su_codigo |
| Extensión 15b | solo por nombre | 3 | test_ext_15b_el_detalle_deja_de_poder_cubrirse, test_ext_15b_el_stock_libre_o_lo_sin_cubrir_cambian_antes_de_registrar, test_ext_15b_un_lote_que_deja_de_estar_activo_se_rechaza |
| Extensión 16a | ninguna | 0 |  |
| Extensión 16b | ninguna | 0 |  |
| Regla «Alcance de la orden» | ninguna | 0 |  |
| Regla «Capataz del invernadero» | ninguna | 0 |  |
| Regla «Lote cosechable» | por docstring | 2 | test_regla_lotes_cosechables_con_su_stock_libre_y_su_fecha_maxima, test_regla_un_lote_que_no_es_cosechable_se_rechaza |
| Regla «Stock libre de un lote» | ninguna | 0 |  |
| Regla «Fecha máxima de cosecha» | ninguna | 0 |  |
| Regla «Detalle cubrible» | por docstring | 8 | test_regla_detalle_cubrible_con_envio_solo_si_el_vendedor_es_el_del_invernadero, test_regla_detalle_cubrible_con_retiro_solo_desde_el_invernadero_de_retiro, test_regla_detalle_cubrible_lo_ya_cubierto_se_descuenta_y_lo_totalmente_cubierto_no_aparece |
| Regla «Horizonte de planificación de cosecha» | ninguna | 0 |  |
| Regla «Cantidad cubierta de una línea de reserva» | ninguna | 0 |  |
| Regla «Cantidad sin cubrir de un detalle» | ninguna | 0 |  |
| Regla «Validación de vencimiento» | ninguna | 0 |  |
| Regla «Advertencia de retraso» | ninguna | 0 |  |
| Regla «Cantidad a cosechar» | ninguna | 0 |  |

### PROD-PNF-ENV · Planificar Envasado

Documento: `docs/casos_de_uso/produccion/envasado.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 3 | test_paso_9_a_11_confirmar_registra_avisa_y_vuelve_a_la_lista, test_post_a_crea_reservas_activas_con_cantidad_y_fecha_de_hoy_sin_utilizada_ni_devuelta, test_post_a_reservar_crea_una_reserva_activa_con_cantidad_y_fecha |
| Postcondición b | por docstring | 4 | test_regla_quitar_todo_y_confirmar_cancela_las_reservas, test_post_b_cambia_la_cantidad_conserva_la_fecha_y_cancela_el_quitado, test_post_b_cambiar_cantidad_conserva_la_fecha_de_reserva |
| Postcondición c | por docstring | 2 | test_post_c_el_stock_libre_baja_y_sube_pero_el_stock_actual_y_los_lotes_no_cambian, test_regla_cancelar_libera_el_stock_libre |
| Postcondición d | por docstring | 1 | test_post_d_la_entrega_no_cambia_ni_se_notifica_a_nadie |
| Postcondición e | por docstring | 1 | test_post_e_audita_un_registro_con_las_reservas_creadas |
| Postcondición f | por docstring | 1 | test_post_f_audita_los_cambios_de_cantidad_y_de_estado |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | ninguna | 0 |  |
| Extensión 2a | por docstring | 2 | test_paso_2_el_texto_explicativo_y_el_vacio, test_ext_2a_sin_entregas_a_realizar_la_lista_esta_vacia |
| Extensión 3a | por docstring | 5 | test_ext_3a_el_resumen_de_una_modificacion_muestra_anterior_y_nueva_y_los_quitados, test_ext_3a_una_entrega_con_envasado_abre_con_sus_reservas_y_lo_disponible_incluye_lo_propio, test_ext_3a_la_modificacion_muestra_lo_reservado_y_el_resumen_anterior_y_nueva |
| Extensión 3b | por docstring | 4 | test_ext_3b_confirmar_una_entrega_en_curso_no_registra, test_ext_3b_una_entrega_en_curso_dice_en_curso_sin_boton, test_ext_3b_una_entrega_en_curso_informa_y_no_ofrece_el_formulario |
| Extensión 4a | por docstring | 1 | test_ext_4a_sin_envases_habilitados_lo_informa_y_ofrece_habilitarlos |
| Extensión 4b | por docstring | 3 | test_ext_4b_una_entrega_atrasada_dice_atrasada, test_ext_4b_una_entrega_atrasada_lo_indica, test_ext_4b_la_fecha_de_referencia_de_una_entrega_atrasada_es_hoy |
| Extensión 6a | por docstring | 2 | test_ext_6a_una_cantidad_invalida_marca_el_error_en_su_fila, test_ext_6a_cantidad_cero_negativa_o_vacia_se_rechaza_con_el_texto_de_la_unidad |
| Extensión 6b | por docstring | 3 | test_ext_6b_el_resumen_con_errores_vuelve_a_la_carga, test_ext_6b_una_cantidad_que_supera_lo_disponible_lo_informa_con_la_ayuda, test_ext_6b_supera_lo_disponible_informa_lo_que_queda_y_la_ayuda |
| Extensión 6c | por docstring | 2 | test_ext_6c_agregar_un_envase_que_ya_esta_reemplaza_su_cantidad_con_aviso, test_ext_6c_indicar_otra_vez_un_envase_reemplaza_la_cantidad_con_aviso |
| Extensión 8a | por docstring | 2 | test_ext_8a_sin_envases_vuelve_a_la_carga_con_el_mensaje, test_ext_8a_sin_ningun_envase_y_sin_envasado_previo_pide_al_menos_uno |
| Extensión 8b | por docstring | 2 | test_ext_8b_todos_quitados_avisa_y_deja_confirmar, test_ext_8b_quitar_todos_los_envases_reservados_avisa_y_se_puede_confirmar |
| Extensión 8c | por docstring | 2 | test_ext_8c_sin_cambios_lo_informa, test_ext_8c_sin_cambios_informa_que_no_hay_nada_para_registrar |
| Extensión 8d | ninguna | 0 |  |
| Extensión 10a | por docstring | 7 | test_ext_10a_un_envasado_primero_y_la_cancelacion_cancela_las_reservas_de_los_envases, test_ext_10a_una_cancelacion_primero_y_el_envasado_ve_la_entrega_cancelada, test_ext_10a_confirmar_una_entrega_que_se_concreto_no_registra_y_lo_informa |
| Extensión 10b | por docstring | 2 | test_ext_10b_lo_disponible_bajo_conserva_los_datos_y_vuelve_a_la_carga, test_ext_10b_otra_operacion_redujo_lo_disponible_no_registra_nada_y_conserva_la_carga |
| Extensión 10c | por docstring | 3 | test_ext_10c_otro_cambio_en_la_misma_entrega_vuelve_al_paso_4_con_las_reservas_vigentes, test_ext_10c_otra_persona_cambio_el_envasado_no_registra_nada_y_vuelve_con_lo_vigente, test_ext_10c_una_carga_sin_huella_se_rechaza |
| Regla «Quién lo ejecuta» | por docstring | 4 | test_regla_solo_el_agronomo_a_cargo_entra_a_la_lista_y_a_la_carga, test_regla_quien_lo_ejecuta_el_agronomo_a_cargo_planifica, test_regla_quien_lo_ejecuta_rechaza_a_otro_agronomo_al_gerente_al_capataz_y_a_una_cuenta_inactiva |
| Regla «Invernadero de origen» | ninguna | 0 |  |
| Regla «Envase» | por docstring | 4 | test_regla_envase_de_otro_invernadero_no_se_puede_reservar, test_regla_envase_se_identifica_por_la_categoria_y_no_por_el_nombre, test_regla_envase_solo_los_de_la_categoria_envases_activos_y_habilitados |
| Regla «Disponible para planificar» | por docstring | 2 | test_regla_disponible_cuenta_el_lote_que_todavia_no_vence_en_la_fecha_de_referencia, test_regla_disponible_no_cuenta_los_lotes_que_estaran_vencidos_en_la_fecha_de_referencia |
| Regla «Fecha de referencia» | por docstring | 1 | test_ext_4b_la_fecha_de_referencia_de_una_entrega_atrasada_es_hoy |
| Regla «Disponible al modificar» | por docstring | 1 | test_regla_disponible_al_modificar_suma_la_propia_reserva |
| Regla «Cantidad válida» | por docstring | 1 | test_regla_cantidad_valida_admite_los_decimales_de_cada_unidad_con_coma_o_punto |
| Regla «Una reserva por envase» | por docstring | 1 | test_regla_una_reserva_por_envase_quitar_y_volver_a_agregar_deja_una_cancelada_y_una_activa |
| Regla «Reservar no descuenta stock» | por docstring | 1 | test_regla_reservar_no_descuenta_stock_ni_crea_movimientos_ni_consumos |
| Regla «Modificación» | ninguna | 0 |  |
| Regla «Entrega en curso» | por docstring | 2 | test_ext_3b_una_entrega_en_curso_no_se_modifica, test_regla_un_vehiculo_que_no_salio_no_pone_la_entrega_en_curso |
| Regla «Entrega sin envasado» | ninguna | 0 |  |
| Regla «Sin cantidad sugerida» | ninguna | 0 |  |
| Regla «Planificador de la entrega» | ninguna | 0 |  |
| Regla «Invernadero sin Agrónomo» | por docstring | 2 | test_regla_invernadero_sin_agronomo_activo_no_se_avisa_el_envasado, test_regla_invernadero_sin_agronomo_nadie_planifica_y_el_que_se_asigne_ve_las_entregas |

### PROD-PNF-SMB · Planificar Siembra

Documento: `docs/casos_de_uso/produccion/siembra.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_la_orden_nace_a_realizar_con_todos_sus_datos |
| Postcondición b | por docstring | 1 | test_post_b_la_distribucion_en_varios_sectores_crea_una_ocupacion_por_sector |
| Postcondición c | por docstring | 1 | test_post_c_los_agujeros_comprometidos_del_sector_aumentan_y_los_ocupados_no |
| Postcondición d | por docstring | 1 | test_post_d_la_semilla_se_reserva_por_la_cantidad_de_plantines |
| Postcondición e | por docstring | 1 | test_post_e_los_insumos_adicionales_se_reservan_con_la_cantidad_indicada |
| Postcondición f | por docstring | 1 | test_post_f_se_notifica_al_capataz_con_el_codigo_de_la_orden |
| Postcondición g | por docstring | 1 | test_post_g_h_i_un_solo_registro_de_auditoria_con_todo_lo_creado_y_el_cambio_de_los_sectores |
| Postcondición h | por docstring | 1 | test_post_g_h_i_un_solo_registro_de_auditoria_con_todo_lo_creado_y_el_cambio_de_los_sectores |
| Postcondición i | por docstring | 1 | test_post_g_h_i_un_solo_registro_de_auditoria_con_todo_lo_creado_y_el_cambio_de_los_sectores |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 3a | por docstring | 2 | test_ext_3a_sin_capataz_activo_no_se_planifica, test_ext_3a_un_invernadero_sin_capataz_activo_aparece_deshabilitado_con_su_motivo |
| Extensión 3b | por docstring | 1 | test_ext_3b_un_invernadero_sin_espacio_de_germinacion_aparece_deshabilitado_con_su_motivo |
| Extensión 4a | por docstring | 2 | test_ext_4a_sin_lotes_ni_ordenes_todas_las_variedades_son_compatibles, test_regla_umbral_efectivo_sin_lotes_ni_ordenes_cualquier_variedad_es_compatible |
| Extensión 4b | ninguna | 0 |  |
| Extensión 5a | por docstring | 2 | test_paso_4_y_ext_5a_una_variedad_no_compatible_dice_que_variables_y_con_que_lotes_u_ordenes, test_regla_umbral_efectivo_con_un_lote_activo_rechaza_una_variedad_con_rangos_que_no_se_superponen |
| Extensión 5b | por docstring | 1 | test_ext_5b_sin_sectores_de_germinacion_con_lugar_se_rechaza_la_variedad |
| Extensión 5c | por docstring | 2 | test_ext_5c_falta_un_sector_activo_o_fuera_de_servicio_de_una_etapa_del_ciclo, test_ext_5c_una_variedad_a_la_que_le_faltan_sectores_de_una_etapa_viene_deshabilitada |
| Extensión 8a | por docstring | 1 | test_ext_8a_la_fecha_pasada_se_rechaza_y_hoy_se_acepta |
| Extensión 8b | por docstring | 3 | test_ext_8b_el_error_lleva_la_semilla_y_el_invernadero_para_enlazar_a_habilitarla, test_ext_8b_la_semilla_sin_habilitar_se_rechaza_y_habilitada_al_vuelo_el_caso_continua, test_ext_8b_la_semilla_sin_habilitar_enlaza_a_habilitarla_con_el_insumo_y_el_invernadero_elegidos |
| Extensión 8c | por docstring | 1 | test_ext_8c_stock_libre_justo_pasa_y_uno_menos_se_rechaza |
| Extensión 8d | por docstring | 1 | test_ext_8d_la_cantidad_supera_los_agujeros_de_una_etapa_y_el_mensaje_dice_el_maximo |
| Extensión 8e | por docstring | 1 | test_ext_8e_la_cantidad_supera_la_capacidad_libre_total_de_germinacion |
| Extensión 11a | por docstring | 1 | test_ext_11a_la_cantidad_de_un_sector_supera_su_capacidad_libre |
| Extensión 11b | por docstring | 1 | test_ext_11b_y_paso_11_la_distribucion_tiene_que_sumar_exactamente_la_cantidad |
| Extensión 13a | por docstring | 1 | test_ext_13a_sin_insumos_adicionales_se_reserva_solo_la_semilla |
| Extensión 14a | por docstring | 1 | test_ext_14a_un_insumo_adicional_que_supera_su_stock_libre_se_rechaza |
| Extensión 17a | ninguna | 0 |  |
| Extensión 18a | por docstring | 2 | test_ext_18a_con_otra_prioridad_ya_no_es_un_duplicado, test_ext_18a_una_orden_identica_se_rechaza_e_informa_la_existente |
| Extensión 18b | por docstring | 2 | test_ext_18b_planificar_repite_las_verificaciones_aunque_el_resumen_haya_pasado, test_ext_18b_planificar_vuelve_a_verificar_la_compatibilidad_y_la_capacidad |
| Extensión 19a | ninguna | 0 |  |
| Regla «Stock libre» | por docstring | 4 | test_ext_14a_un_insumo_adicional_que_supera_su_stock_libre_se_rechaza, test_ext_8c_stock_libre_justo_pasa_y_uno_menos_se_rechaza, test_regla_stock_libre_descuenta_las_reservas_activas |
| Regla «Capacidad libre de un sector» | ninguna | 0 |  |
| Regla «Capacidad por etapa» | por docstring | 2 | test_ext_5c_falta_un_sector_activo_o_fuera_de_servicio_de_una_etapa_del_ciclo, test_ext_8d_la_cantidad_supera_los_agujeros_de_una_etapa_y_el_mensaje_dice_el_maximo |
| Regla «Compatibilidad por perfil familiar» | por docstring | 2 | test_regla_perfil_familiar_un_sector_con_ordenes_del_mismo_perfil_si_es_compatible, test_regla_perfil_familiar_un_sector_con_otro_perfil_no_es_compatible |
| Regla «Umbral efectivo» | por docstring | 4 | test_regla_umbral_efectivo_con_un_lote_activo_rechaza_una_variedad_con_rangos_que_no_se_superponen, test_regla_umbral_efectivo_cuenta_tambien_las_ordenes_de_siembra_a_realizar, test_regla_umbral_efectivo_sin_lotes_ni_ordenes_cualquier_variedad_es_compatible |
| Regla «Fecha estimada de cosecha» | por docstring | 1 | test_paso_16_el_resumen_trae_la_fecha_estimada_de_cosecha_la_distribucion_el_capataz_y_las_reservas |
| Regla «Semilla de la variedad» | ninguna | 0 |  |
| Regla «Insumos adicionales» | por docstring | 1 | test_regla_insumos_adicionales_no_pueden_ser_de_las_categorias_del_sistema_ni_inactivos |
| Regla «Capataz del invernadero» | ninguna | 0 |  |
| Regla «Prioridad» | solo por nombre | 1 | test_regla_prioridad_y_descripcion_se_validan |

### PROD-PNF-TRN · Planificar Transición

Documento: `docs/casos_de_uso/produccion/transicion.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_la_orden_nace_a_realizar_con_todos_sus_datos |
| Postcondición b | por docstring | 1 | test_post_b_una_ocupacion_por_sector_destino_con_los_agujeros_planificados_y_ocupados_en_cero |
| Postcondición c | por docstring | 1 | test_post_c_los_agujeros_comprometidos_del_sector_destino_aumentan_y_los_ocupados_no |
| Postcondición d | por docstring | 1 | test_post_d_se_notifica_al_capataz_con_el_codigo_de_la_orden |
| Postcondición e | por docstring | 1 | test_post_e_f_g_un_solo_registro_de_auditoria_con_la_orden_las_ocupaciones_y_los_sectores |
| Postcondición f | por docstring | 1 | test_post_e_f_g_un_solo_registro_de_auditoria_con_la_orden_las_ocupaciones_y_los_sectores |
| Postcondición g | por docstring | 1 | test_post_e_f_g_un_solo_registro_de_auditoria_con_la_orden_las_ocupaciones_y_los_sectores |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 3a | por docstring | 4 | test_ext_3a_el_lote_con_otra_transicion_a_realizar_no_se_elige_e_informa_cual, test_ext_3a_un_lote_con_otra_transicion_a_realizar_no_se_planifica, test_ext_3a_una_transicion_cancelada_o_concretada_no_impide_planificar_otra |
| Extensión 3b | por docstring | 3 | test_ext_3b_el_invernadero_sin_capataz_activo_no_se_elige, test_ext_3b_sin_capataz_activo_no_se_planifica, test_paso_2_ofrece_los_lotes_del_agronomo_con_su_motivo_si_no_se_pueden_elegir |
| Extensión 3c | por docstring | 3 | test_ext_3c_sin_capacidad_libre_suficiente_informa_la_capacidad_frente_a_la_cantidad, test_ext_3c_sin_capacidad_libre_suficiente_no_se_planifica, test_ext_3c_sin_sectores_elegibles_nombra_los_incompatibles_con_sus_lotes |
| Extensión 4a | por docstring | 1 | test_ext_4a_con_la_fecha_estimada_vencida_propone_hoy_e_informa_los_dias_de_atraso |
| Extensión 6a | por docstring | 1 | test_ext_6a_la_fecha_anterior_a_hoy_se_rechaza_y_hoy_se_acepta |
| Extensión 6b | por docstring | 2 | test_ext_6b_una_fecha_distinta_de_la_estimada_informa_la_diferencia_en_dias_sin_bloquear, test_ext_6b_una_fecha_distinta_de_la_estimada_no_bloquea_e_informa_la_diferencia_en_el_resumen |
| Extensión 9a | por docstring | 1 | test_ext_9a_la_cantidad_de_un_sector_supera_su_capacidad_libre |
| Extensión 9b | por docstring | 1 | test_ext_9b_la_cantidad_indicada_supera_lo_que_resta_por_distribuir |
| Extensión 10a | por docstring | 1 | test_ext_10a_terminar_con_cantidad_por_distribuir_mayor_que_cero_se_rechaza |
| Extensión 11a | ninguna | 0 |  |
| Extensión 13a | por docstring | 2 | test_ext_13a_el_lote_cambio_de_etapa_o_dejo_de_estar_activo, test_ext_13a_otra_transicion_a_realizar_apareció_entre_el_resumen_y_la_confirmacion |
| Extensión 13b | por docstring | 1 | test_ext_13b_cambio_la_cantidad_actual_del_lote |
| Extensión 13c | por docstring | 1 | test_ext_13c_el_espacio_o_la_compatibilidad_de_un_sector_destino_cambiaron |
| Extensión 13d | por docstring | 1 | test_ext_13d_el_capataz_dejo_de_estar_activo_al_registrar |
| Extensión 14a | ninguna | 0 |  |
| Regla «Lote trasladable (Pasos 2 y 3, y extensiones 3a y 13a)» | ninguna | 0 |  |
| Regla «Etapa destino (Paso 4)» | ninguna | 0 |  |
| Regla «Lote completo (Pasos 4 y 13)» | ninguna | 0 |  |
| Regla «Sectores de origen (Pasos 2 y 11)» | ninguna | 0 |  |
| Regla «Sector elegible (Pasos 7 a 9, y extensión 3c)» | ninguna | 0 |  |
| Regla «Capacidad libre de un sector (Pasos 7 y 9)» | ninguna | 0 |  |
| Regla «Agujeros comprometidos (Paso 13)» | ninguna | 0 |  |
| Regla «Compatibilidad por perfil familiar (Paso 7 y extensiones 3c y 13c)» | ninguna | 0 |  |
| Regla «Umbral ambiental (Paso 7)» | ninguna | 0 |  |
| Regla «Fecha de entrada a la etapa actual (Paso 2)» | ninguna | 0 |  |
| Regla «Fecha programada propuesta (Pasos 4 a 6, y extensiones 4a, 6a y 6b)» | ninguna | 0 |  |
| Regla «Ejemplo» | ninguna | 0 |  |
| Regla «Fecha máxima de cosecha estimada (Pasos 7 y 11)» | ninguna | 0 |  |
| Regla «Distribución (Pasos 8 a 10, y extensiones 9a, 9b y 10a)» | ninguna | 0 |  |
| Regla «Capataz del invernadero (Pasos 4 y 13)» | ninguna | 0 |  |
| Regla «Sin insumos y con prioridad opcional» | ninguna | 0 |  |
| Regla «Merma posterior a la planificación» | ninguna | 0 |  |

### PROD-PNR-FDS · Poner Sector Fuera de Servicio

Documento: `docs/casos_de_uso/produccion/sector_fuera_de_servicio.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_el_sector_pasa_a_fuera_de_servicio |
| Postcondición b | por docstring | 1 | test_post_b_el_registro_fuera_de_servicio |
| Postcondición c | por docstring | 4 | test_post_c_ni_la_etapa_ni_la_fecha_de_entrada_ni_la_cantidad_del_lote_cambian, test_post_c_una_reubicacion_por_lote_con_una_ocupacion_nueva_por_destino, test_post_c_varios_lotes_a_un_mismo_destino_una_reubicacion_por_lote |
| Postcondición d | por docstring | 1 | test_post_d_la_ocupacion_de_origen_queda_en_cero_y_conserva_el_lote |
| Postcondición e | por docstring | 10 | test_post_e_el_agujero_de_la_ocupacion_de_origen_lo_libera_este_caso_de_uso_no_la_merma, test_post_e_el_umbral_de_merma_se_aplica_normalmente_y_la_merma_suma_a_la_acumulada, test_post_e_la_descripcion_del_asiento_es_la_de_la_merma |
| Postcondición f | por docstring | 3 | test_post_f_el_motivo_compuesto_se_recorta_a_300_con_puntos_suspensivos_y_el_completo_queda_en_el_registro, test_post_f_las_ordenes_con_agujeros_comprometidos_se_cancelan_con_su_motivo_y_se_liberan_sus_reservas, test_post_f_se_cancela_tambien_una_transicion_con_agujeros_en_el_sector |
| Postcondición g | por docstring | 1 | test_post_g_el_sector_queda_sin_agujeros_ocupados_ni_comprometidos |
| Postcondición h | por docstring | 1 | test_post_h_una_sola_notificacion_al_capataz_con_el_sector_la_fecha_el_motivo_y_las_ordenes_canceladas |
| Postcondición i | por docstring | 3 | test_post_i_j_k_un_solo_registro_de_auditoria_con_todo_lo_tocado, test_post_i_los_asientos_van_entre_los_afectados_del_registro_de_auditoria_y_en_sus_datos, test_post_i_sin_mermas_el_registro_no_trae_asientos |
| Postcondición j | por docstring | 2 | test_post_i_j_k_un_solo_registro_de_auditoria_con_todo_lo_tocado, test_post_j_ninguna_otra_accion_de_auditoria_ni_una_por_orden |
| Postcondición k | por docstring | 1 | test_post_i_j_k_un_solo_registro_de_auditoria_con_todo_lo_tocado |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 4a | por docstring | 3 | test_ext_4a_con_otro_sector_activo_del_tipo_no_hay_avisos, test_ext_4a_el_ultimo_sector_activo_de_su_tipo_advierte_sin_bloquear, test_ext_4a_el_resumen_trae_el_aviso_del_ultimo_sector_de_su_tipo |
| Extensión 6a | por docstring | 1 | test_ext_6a_el_motivo_es_obligatorio |
| Extensión 6b | por docstring | 2 | test_ext_6b_la_fecha_es_obligatoria, test_ext_6b_la_fecha_posterior_a_hoy_se_rechaza |
| Extensión 6c | por docstring | 1 | test_ext_6c_la_fecha_anterior_a_la_minima_informa_la_minima_y_de_donde_sale |
| Extensión 6d | por docstring | 3 | test_ext_6d_sector_sin_plantas_ni_ordenes, test_un_sector_vacio_solo_cambia_de_estado, test_ext_6d_un_sector_sin_plantas_ni_ordenes_solo_cambia_de_estado |
| Extensión 6e | por docstring | 2 | test_ext_6e_un_lote_sin_destinos_elegibles_devuelve_lista_vacia, test_ext_6e_un_lote_sin_destinos_elegibles_se_registra_entero_como_merma |
| Extensión 8a | por docstring | 2 | test_ext_8a_una_transicion_que_ya_no_esta_a_realizar_lanza_orden_no_pendiente, test_ext_8a_la_cantidad_debe_ser_un_entero_mayor_o_igual_que_cero |
| Extensión 8b | por docstring | 2 | test_ext_8b_cuenta_lo_ya_asignado_al_mismo_destino_desde_otros_lotes, test_ext_8b_la_cantidad_no_supera_los_agujeros_libres_del_destino_e_informa_cuantos_quedan |
| Extensión 8c | por docstring | 1 | test_ext_8c_el_total_reubicado_no_supera_las_plantas_del_lote_en_el_sector |
| Extensión 8d | por docstring | 1 | test_ext_8d_todas_reubicadas_no_registra_ninguna_merma |
| Extensión 12a | por docstring | 1 | test_ext_12a_un_lote_con_plantas_sin_reubicar_necesita_causa |
| Extensión 12b | ninguna | 0 |  |
| Extensión 14a | por docstring | 3 | test_ext_14a_la_planificacion_primero_si_la_persona_vio_otras_ordenes_pide_volver_a_cargar, test_extension_14a_si_cambio_lo_que_vio_vuelve_con_lo_vigente_y_no_escribe, test_ext_14a_si_cambiaron_las_plantas_del_lote_los_libres_o_las_ordenes_vuelve_con_lo_vigente |
| Extensión 15a | por docstring | 2 | test_ext_15a_sin_capataz_activo_no_se_notifica_y_la_operacion_sigue, test_ext_15a_un_capataz_dado_de_baja_tampoco_recibe_la_notificacion |
| Extensión 15b | ninguna | 0 |  |
| Regla «Quién lo ejecuta» | por docstring | 5 | test_regla_quien_lo_ejecuta_no_ofrece_invernaderos_de_otro_agronomo_ni_inactivos, test_regla_quien_lo_ejecuta_ofrece_los_sectores_activos_agrupados_por_tipo_de_etapa, test_regla_quien_lo_ejecuta_rechaza_al_capataz_y_a_nadie |
| Regla «Sector que se puede poner fuera de servicio» | por docstring | 3 | test_regla_sector_que_se_puede_poner_fuera_de_servicio_rechaza_el_que_no_esta_activo, test_regla_sector_que_se_puede_poner_fuera_de_servicio_solo_los_activos, test_regla_sector_que_se_puede_poner_fuera_de_servicio_solo_uno_activo |
| Regla «Fecha efectiva válida» | por docstring | 1 | test_regla_fecha_efectiva_valida_la_minima_y_hoy_se_aceptan_y_la_hora_es_la_actual |
| Regla «Fecha mínima» | por docstring | 8 | test_regla_fecha_minima_es_la_ultima_activacion_derivada_de_la_auditoria, test_regla_fecha_minima_incluye_el_fecha_fin_del_ultimo_registro_fuera_de_servicio, test_regla_fecha_minima_incluye_el_ultimo_registro_de_bitacora_del_lote |
| Regla «Sector de destino elegible» | por docstring | 4 | test_regla_destino_elegible_exige_agujeros_libres, test_regla_destino_elegible_exige_perfil_familiar_compatible, test_regla_destino_elegible_mismo_invernadero_tipo_de_etapa_y_activo_distinto_del_origen |
| Regla «Agujeros libres de un sector» | ninguna | 0 |  |
| Regla «Cantidad a reubicar válida» | ninguna | 0 |  |
| Regla «Plantas sin reubicar» | ninguna | 0 |  |
| Regla «Causa de la merma» | por docstring | 1 | test_regla_causa_de_la_merma_sin_descarte_por_seleccion_y_de_la_lista |
| Regla «Valor de la merma» | ninguna | 0 |  |
| Regla «Reubicación» | ninguna | 0 |  |
| Regla «Órdenes afectadas» | por docstring | 2 | test_paso_4_las_ordenes_son_las_a_realizar_con_agujeros_comprometidos_en_el_sector, test_post_f_las_ordenes_con_agujeros_comprometidos_se_cancelan_con_su_motivo_y_se_liberan_sus_reservas |
| Regla «Último sector de su tipo» | ninguna | 0 |  |
| Regla «Notificación al Capataz» | por docstring | 1 | test_post_h_una_sola_notificacion_al_capataz_con_el_sector_la_fecha_el_motivo_y_las_ordenes_canceladas |
| Regla «Un sector fuera de servicio» | ninguna | 0 |  |
| Regla «Fin del período fuera de servicio» | ninguna | 0 |  |
| Regla «Hardware» | ninguna | 0 |  |

### PROD-PRR-SUM · Pre-reservar Período de Suministro

Documento: `docs/casos_de_uso/produccion/pre_reserva.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_la_reserva_lleva_la_fecha_del_periodo_su_detalle_y_su_linea |
| Postcondición b | por docstring | 2 | test_post_b_con_lineas_de_lote_se_crea_la_cosecha_con_prioridad_media, test_post_b_si_todo_sale_de_camara_la_reserva_queda_lista_para_entrega_sin_cosecha |
| Postcondición c | por docstring | 4 | test_ext_3a_la_alerta_es_del_tipo_registrado_para_el_agronomo_activo, test_ext_3a_reserva_lo_disponible_y_genera_la_alerta_con_lo_que_falta, test_post_c_se_notifica_al_vendedor_del_contrato_con_lo_que_falta |
| Postcondición d | por docstring | 2 | test_ext_3b_con_stock_nuevo_se_reserva_la_cantidad_sin_cubrir_en_una_reserva_adicional_y_se_resuelve_la_alerta, test_post_d_la_alerta_se_resuelve_sola_al_pasar_la_fecha_del_periodo |
| Postcondición e | por docstring | 1 | test_post_e_se_notifica_cada_cosecha_al_capataz_y_al_agronomo |
| Postcondición f | por docstring | 1 | test_post_f_un_registro_de_auditoria_por_periodo_con_origen_infoponia |
| Extensión *a | por docstring | 1 | test_ext_asterisco_a_un_periodo_que_falla_no_deja_nada_y_los_demas_siguen |
| Extensión 2a | por docstring | 1 | test_ext_2a_sin_periodos_a_pre_reservar_no_cambia_nada |
| Extensión 3a | por docstring | 3 | test_ext_3a_la_alerta_es_del_tipo_registrado_para_el_agronomo_activo, test_ext_3a_reserva_lo_disponible_y_genera_la_alerta_con_lo_que_falta, test_ext_3a_sin_ninguna_planta_disponible_no_crea_reserva_y_genera_la_misma_alerta |
| Extensión 3b | por docstring | 2 | test_ext_3b_con_stock_nuevo_se_reserva_la_cantidad_sin_cubrir_en_una_reserva_adicional_y_se_resuelve_la_alerta, test_ext_3b_si_sigue_sin_alcanzar_la_alerta_sigue_activa_con_la_cantidad_actualizada |
| Extensión 4a | ninguna | 0 |  |
| Extensión 5a | ninguna | 0 |  |
| Regla «Período a pre-reservar» | por docstring | 6 | test_flujo_principal_reserva_los_periodos_de_la_ventana_y_solo_esos, test_regla_la_fecha_de_fin_del_detalle_corta_el_calendario, test_regla_no_pasa_de_la_fecha_de_fin_del_contrato |
| Regla «Cliente inactivo» | por docstring | 1 | test_regla_cliente_inactivo_su_contrato_vigente_se_sigue_pre_reservando |
| Regla «Asignación» | ninguna | 0 |  |
| Regla «Cosecha» | por docstring | 1 | test_post_b_con_lineas_de_lote_se_crea_la_cosecha_con_prioridad_media |
| Regla «Cobertura incompleta» | ninguna | 0 |  |
| Regla «Alerta «período sin cobertura completa»» | ninguna | 0 |  |
| Regla «Orden de la ejecución diaria» | ninguna | 0 |  |

### PROD-REG-APL · Registrar Aplicación de Insumos

Documento: `docs/casos_de_uso/produccion/aplicacion_de_insumos.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 3 | test_post_a_la_aplicacion_queda_en_la_bitacora_con_fecha_hora_descripcion_responsable_e_invernadero, test_post_a_todo_el_invernadero_deja_los_sectores_vacios_y_sin_descripcion_arma_una_legible, test_regla_la_descripcion_admite_hasta_500_caracteres |
| Postcondición b | por docstring | 1 | test_post_b_un_consumo_por_insumo_originado_en_la_aplicacion_con_su_cantidad_monto_y_fecha |
| Postcondición c | por docstring | 4 | test_ext_8b_lo_que_supera_los_lotes_sale_del_faltante_sin_lote_y_alerta_solo_al_agronomo, test_post_c_con_vencimiento_el_reparto_fefo_o_el_corregido_se_aplica_por_lote, test_post_c_el_reparto_corregido_por_la_persona_se_aplica |
| Postcondición d | por docstring | 2 | test_ext_8b_lo_que_supera_los_lotes_sale_del_faltante_sin_lote_y_alerta_solo_al_agronomo, test_post_c_y_d_baja_el_lote_de_insumo_y_un_movimiento_de_salida_por_consumo_originado_en_el_consumo |
| Postcondición e | por docstring | 6 | test_post_e_como_costo_de_los_lotes_imputa_a_cada_lote_con_plantas_y_sube_su_costo_acumulado, test_post_e_como_gasto_no_imputa_ni_cambia_el_costo_de_los_lotes, test_post_e_la_suma_de_las_imputaciones_es_exactamente_el_monto_del_consumo |
| Postcondición f | por docstring | 6 | test_post_f_la_ficha_del_asiento_muestra_el_consumo_de_la_aplicacion_con_su_fecha_sin_enlace, test_post_f_sin_lotes_de_plantas_en_el_alcance_un_insumo_de_costo_de_lotes_asienta_a_gasto, test_post_f_un_asiento_por_consumo_con_importes_distintos |
| Postcondición g | por docstring | 2 | test_ext_8b_lo_que_supera_los_lotes_sale_del_faltante_sin_lote_y_alerta_solo_al_agronomo, test_post_g_se_reevalua_la_alerta_de_stock_bajo_el_minimo |
| Postcondición h | por docstring | 2 | test_post_h_los_asientos_van_entre_los_afectados_del_registro_de_auditoria_y_en_sus_datos, test_post_h_un_solo_registro_de_auditoria_con_la_aplicacion_los_consumos_movimientos_imputaciones_lotes_y_alertas |
| Postcondición i | por docstring | 1 | test_post_h_un_solo_registro_de_auditoria_con_la_aplicacion_los_consumos_movimientos_imputaciones_lotes_y_alertas |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 1a | ninguna | 0 |  |
| Extensión 4a | por docstring | 2 | test_ext_4a_un_invernadero_sin_sectores_activos_solo_admite_todo_el_invernadero, test_ext_4a_y_paso_4_ofrece_solo_los_sectores_activos_agrupados_por_tipo_de_etapa |
| Extensión 6a | por docstring | 1 | test_ext_6a_algunos_sectores_sin_marcar_ninguno_se_rechaza |
| Extensión 6b | por docstring | 1 | test_ext_6b_sin_insumos_que_admitan_consumo_directo_devuelve_la_lista_vacia |
| Extensión 8a | por docstring | 1 | test_ext_8a_la_cantidad_debe_ser_mayor_que_cero_y_con_los_decimales_de_la_unidad |
| Extensión 8b | por docstring | 2 | test_ext_8b_agronomo_ve_la_cantidad_sin_lote_y_se_registra_igual, test_ext_8b_lo_que_supera_los_lotes_sale_del_faltante_sin_lote_y_alerta_solo_al_agronomo |
| Extensión 8c | por docstring | 3 | test_ext_8c_2a_un_lote_con_mas_de_lo_disponible_se_rechaza_con_la_cantidad_disponible, test_ext_8c_el_reparto_corregido_de_un_insumo_con_vencimiento_se_respeta, test_post_c_el_reparto_corregido_por_la_persona_se_aplica |
| Extensión 8c.2a | por docstring | 1 | test_ext_8c_2a_un_lote_con_mas_de_lo_disponible_se_rechaza_con_la_cantidad_disponible |
| Extensión 8d | ninguna | 0 |  |
| Extensión 10a | por docstring | 1 | test_ext_10a_sin_ningun_insumo_se_rechaza |
| Extensión 10b | por docstring | 2 | test_ext_10b_con_mas_de_lo_disponible_el_reparto_debe_sumar_lo_disponible, test_ext_10b_un_reparto_que_no_suma_la_cantidad_usada_se_rechaza_con_cuanto_debe_sumar |
| Extensión 10c | por docstring | 3 | test_ext_10c_con_costo_de_los_lotes_pero_sin_lotes_de_plantas_va_a_gasto_y_avisa_al_agronomo, test_post_e_sin_lotes_de_plantas_en_el_alcance_el_costo_va_a_gasto_sin_imputaciones, test_post_f_sin_lotes_de_plantas_en_el_alcance_un_insumo_de_costo_de_lotes_asienta_a_gasto |
| Extensión 10d | ninguna | 0 |  |
| Extensión 12a | por docstring | 5 | test_ext_12a_con_lo_visto_vigente_registra_normalmente, test_ext_12a_devuelve_las_plantas_de_cada_lote_en_los_sectores_del_alcance, test_ext_12a_las_plantas_de_los_lotes_del_alcance_que_cambiaron_piden_volver_al_paso_6 |
| Regla «Qué es una aplicación de insumos» | ninguna | 0 |  |
| Regla «Quién lo registra» | por docstring | 2 | test_regla_quien_registra_un_capataz_ajeno_un_gerente_una_cuenta_inactiva_o_un_invernadero_inactivo_se_rechazan, test_regla_quien_registra_un_invernadero_ajeno_o_un_gerente_se_rechaza |
| Regla «Fecha y hora» | ninguna | 0 |  |
| Regla «Alcance» | por docstring | 4 | test_ext_4a_y_paso_4_ofrece_solo_los_sectores_activos_agrupados_por_tipo_de_etapa, test_post_a_todo_el_invernadero_deja_los_sectores_vacios_y_sin_descripcion_arma_una_legible, test_regla_alcance_solo_reparte_entre_los_lotes_con_plantas_en_los_sectores_elegidos |
| Regla «Insumos que se ofrecen» | por docstring | 3 | test_paso_6_no_ofrece_un_insumo_deshabilitado_ni_el_de_otro_invernadero, test_paso_6_ofrece_los_insumos_habilitados_con_consumo_directo_y_su_stock_libre, test_regla_insumos_que_se_ofrecen_un_insumo_no_aplicable_o_repetido_se_rechaza |
| Regla «Cantidad válida» | por docstring | 1 | test_ext_8a_la_cantidad_debe_ser_mayor_que_cero_y_con_los_decimales_de_la_unidad |
| Regla «Reparto entre los lotes de insumo» | por docstring | 2 | test_regla_en_un_insumo_sin_vencimiento_el_reparto_enviado_se_ignora_y_sale_fefo, test_regla_reparto_fefo_propone_primero_el_lote_que_vence_antes |
| Regla «Stock insuficiente» | ninguna | 0 |  |
| Regla «Valor del consumo» | por docstring | 2 | test_paso_10_agronomo_ve_valor_destino_y_reparto_entre_los_lotes_de_plantas, test_regla_el_valor_se_fija_al_registrar_con_el_precio_de_referencia_de_ese_momento |
| Regla «Destino del costo» | por docstring | 2 | test_paso_10_un_insumo_como_gasto_no_se_reparte_y_suma_al_total_a_gasto, test_post_e_como_gasto_no_imputa_ni_cambia_el_costo_de_los_lotes |
| Regla ««como gasto»» | ninguna | 0 |  |
| Regla ««como costo de los lotes»» | ninguna | 0 |  |
| Regla «Lotes de plantas del alcance» | por docstring | 2 | test_post_e_las_plantas_del_alcance_son_las_de_los_sectores_elegidos, test_regla_alcance_solo_reparte_entre_los_lotes_con_plantas_en_los_sectores_elegidos |
| Regla «Reparto del costo entre los lotes de plantas» | ninguna | 0 |  |
| Regla «se trabaja en centavos» | ninguna | 0 |  |
| Regla «Imputación de costo» | ninguna | 0 |  |
| Regla «Costo por planta de un lote (promedio ponderado móvil)» | ninguna | 0 |  |
| Regla «Asientos» | ninguna | 0 |  |
| Regla «Qué ve cada rol» | por docstring | 4 | test_regla_el_capataz_no_recibe_valores_destinos_reparto_ni_avisos_de_stock, test_regla_que_ve_cada_rol_el_agronomo_recibe_valores_reparto_y_faltante_y_el_capataz_nada, test_regla_que_ve_cada_rol_el_agronomo_ve_precio_y_destino_y_el_capataz_no |
| Regla «Sin notificación» | por docstring | 1 | test_regla_sin_notificacion_al_registrar_el_capataz_no_se_avisa_al_agronomo |

### PROD-REG-EVT · Registrar Evento

Documento: `docs/casos_de_uso/produccion/bitacora.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_post_a_el_agronomo_tambien_registra_y_queda_como_responsable, test_post_a_el_evento_es_de_tipo_otro_evento_con_fecha_hora_descripcion_y_responsable_actuales |
| Postcondición b | por docstring | 2 | test_post_b_la_lectura_no_audita, test_post_b_un_solo_registro_de_auditoria_con_quien_actuo_y_el_identificador_del_registro |
| Regla 1 | por docstring | 5 | test_regla_1_con_un_solo_invernadero_viene_elegido, test_regla_1_con_varios_invernaderos_no_se_elige_ninguno_hasta_que_se_pide, test_regla_1_invernadero_ajeno_inactivo_o_inexistente_y_cuentas_sin_acceso |
| Regla 2 | por docstring | 2 | test_regla_2_la_descripcion_admite_hasta_500_caracteres, test_regla_2_la_descripcion_es_obligatoria |
| Regla 3 | por docstring | 5 | test_regla_3_con_lote_y_sector_opcionales_y_sin_exigir_que_el_lote_este_en_el_sector, test_regla_3_ofrece_los_lotes_activos_y_los_sectores_no_inactivos_incluidos_los_fuera_de_servicio, test_regla_3_un_lote_finalizado_o_de_otro_invernadero_se_rechaza |
| Regla 4 | por docstring | 1 | test_post_a_el_evento_es_de_tipo_otro_evento_con_fecha_hora_descripcion_y_responsable_actuales |
| Regla 5 | por docstring | 1 | test_regla_5_un_registro_de_bitacora_no_se_modifica_ni_se_elimina_no_hay_servicio_ni_vista_que_lo_haga |
| Regla 6 | por docstring | 1 | test_regla_6_no_genera_alertas_ni_notificaciones |
| Regla 7 | ninguna | 0 |  |

### PROD-REG-LTE · Registrar Lote Existente

Documento: `docs/casos_de_uso/produccion/lote_existente.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 1 | test_post_a_siembra_concretada_de_carga_inicial_sin_capataz_reservas_ni_consumos |
| Postcondición b | por docstring | 2 | test_post_b_entrada_de_bitacora_carga_inicial_con_etapa_y_fecha_de_ingreso, test_post_b_lote_con_la_cantidad_la_etapa_y_el_costo_indicados |
| Postcondición c | por docstring | 1 | test_post_c_una_ocupacion_por_sector_y_los_agujeros_libres_bajan |
| Postcondición d | por docstring | 3 | test_post_d_asiento_productos_en_proceso_contra_capital_inicial_con_la_fecha_actual, test_post_d_con_costo_cero_no_hay_asiento_y_no_falla, test_post_d_la_fecha_de_siembra_pasada_no_cae_en_el_caso_fecha_anterior_de_con_02 |
| Postcondición e | por docstring | 2 | test_post_e_sin_asiento_el_registro_de_auditoria_no_lo_nombra, test_post_e_un_registro_de_auditoria_con_todo_lo_creado_entre_los_afectados |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 2a | por docstring | 5 | test_ext_2a_con_una_siembra_normal_concretada_no_se_puede_cargar, test_ext_2a_una_siembra_normal_a_realizar_o_cancelada_no_impide_cargar, test_paso_2_invernaderos_disponibles_son_los_activos_a_cargo_sin_siembras_normales |
| Extensión 5a | por docstring | 5 | test_ext_5a_fecha_de_siembra_futura_se_rechaza, test_ext_5a_fechas_faltantes_se_rechazan, test_ext_5a_ingreso_anterior_a_la_siembra_o_posterior_a_hoy_se_rechaza |
| Extensión 5b | por docstring | 3 | test_ext_5b_cantidad_cero_negativa_o_no_entera_se_rechaza, test_ext_5_los_errores_van_debajo_de_su_campo, test_ext_5b_una_cantidad_en_un_sector_que_no_es_un_entero_se_rechaza |
| Extensión 5c | por docstring | 4 | test_ext_5c_costo_con_dos_decimales_o_con_ceros_de_mas_es_valido, test_ext_5c_costo_mayor_que_lo_que_entra_en_el_campo_se_rechaza, test_ext_5c_costo_negativo_con_tres_decimales_o_no_decimal_se_rechaza |
| Extensión 7a | por docstring | 4 | test_ext_7a_cantidad_en_un_sector_mayor_que_sus_agujeros_libres_informa_los_libres, test_ext_7a_los_agujeros_ocupados_por_otro_lote_no_estan_libres, test_regla_dos_cargas_sobre_el_mismo_sector_una_gana_y_la_otra_se_rechaza_con_los_libres_que_ve |
| Extensión 7b | por docstring | 2 | test_ext_7b_la_suma_de_la_distribucion_distinta_de_la_cantidad_senala_la_diferencia, test_ext_7_los_errores_de_la_distribucion_se_muestran_con_los_libres |
| Extensión 7c | por docstring | 1 | test_ext_7c_repartir_en_mas_de_un_sector_se_repite_por_cada_uno |
| Extensión 7d | por docstring | 3 | test_ext_7d_sectores_llenos_tampoco_son_donde_ubicar_el_lote, test_ext_7d_sin_sectores_compatibles_con_la_etapa_informa_que_no_hay_donde_ubicar_el_lote, test_ext_7d_sin_sectores_compatibles_informa_que_no_hay_donde_ubicar_el_lote |
| Extensión 10a | por docstring | 3 | test_ext_10a_si_los_agujeros_libres_cambiaron_mientras_se_bloquea_no_se_registra_nada, test_ext_10a_si_se_concreta_una_siembra_normal_mientras_se_bloquea_no_se_registra_nada, test_regla_concretar_una_siembra_normal_primero_la_carga_espera_y_se_rechaza_porque_ve_la_siembra |
| Regla «Quién registra» | por docstring | 2 | test_paso_2_quien_no_es_agronomo_no_tiene_invernaderos_disponibles, test_regla_rol_solo_el_agronomo_a_cargo_registra |
| Regla «Cuándo» | por docstring | 3 | test_ext_2a_una_siembra_normal_a_realizar_o_cancelada_no_impide_cargar, test_paso_2_la_carga_inicial_previa_no_saca_al_invernadero_de_la_lista, test_regla_dos_cargas_en_el_mismo_invernadero_son_validas |
| Regla «Siembra de carga inicial» | por docstring | 2 | test_post_a_siembra_concretada_de_carga_inicial_sin_capataz_reservas_ni_consumos, test_regla_despues_de_cargado_el_lote_se_puede_cancelar_nada_porque_ya_esta_concretada |
| Regla «Etapa actual» | por docstring | 1 | test_regla_un_lote_en_otra_etapa_ocupa_sectores_de_ese_tipo |
| Regla «Costo estimado» | ninguna | 0 |  |
| Regla «Asiento» | ninguna | 0 |  |
| Regla «Sectores» | por docstring | 1 | test_post_c_una_ocupacion_por_sector_y_los_agujeros_libres_bajan |
| Regla «Sin otras cargas previas» | ninguna | 0 |  |
| Regla «Después de cargado» | solo por nombre | 1 | test_regla_despues_de_cargado_el_lote_se_puede_cancelar_nada_porque_ya_esta_concretada |
| Regla «Aplicación de Insumos sobre lotes previos» | ninguna | 0 |  |

### PROD-REG-MRM · Registrar Merma

Documento: `docs/casos_de_uso/produccion/merma.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 6 | test_post_a_crea_la_bitacora_de_tipo_merma_en_la_etapa_de_origen_con_la_fecha_efectiva_y_la_hora_actual, test_post_a_la_descripcion_del_evento_es_legible_y_suma_la_descripcion_del_capataz, test_post_a_los_sectores_de_la_bitacora_son_los_que_pasa_el_llamador |
| Postcondición b | por docstring | 6 | test_post_b_baja_la_cantidad_actual_y_el_costo_acumulado_como_el_patron, test_post_b_el_costo_redondea_como_el_patron_y_actualiza_la_instancia_del_llamador, test_post_b_si_se_pierde_el_lote_entero_queda_finalizado_con_costo_cero_y_con_el_costo_completo |
| Postcondición c | por docstring | 4 | test_post_c_con_por_sector_baja_los_agujeros_ocupados_de_cada_ocupacion_afectada, test_post_c_lo_perdido_por_sector_suma_la_cantidad_y_no_supera_lo_que_ocupa, test_post_c_si_el_lote_se_pierde_entero_las_ocupaciones_quedan_en_cero_y_conservan_su_lote |
| Postcondición d | por docstring | 3 | test_post_c_si_el_lote_se_pierde_entero_las_ocupaciones_quedan_en_cero_y_conservan_su_lote, test_post_d_no_hay_movimiento_de_stock_en_la_ronda, test_post_d_la_merma_de_un_lote_en_pie_crea_el_movimiento_salida_por_merma |
| Postcondición e | por docstring | 7 | test_ext_10a_la_merma_de_la_cosecha_asienta_perdidas_contra_productos_en_proceso, test_post_e_asiento_perdidas_por_mermas_contra_productos_en_proceso_por_el_costo_de_las_plantas, test_post_e_el_costo_se_redondea_a_dos_decimales_half_up |
| Postcondición f | por docstring | 1 | test_post_f_registra_una_merma_sin_etapa_con_el_lote_de_origen_y_el_responsable |
| Postcondición g | por docstring | 1 | test_post_g_baja_la_disponible_y_la_deja_agotada_si_llega_a_cero |
| Postcondición h | por docstring | 1 | test_post_h_crea_el_movimiento_merma_en_camara_con_el_costo_de_la_partida |
| Postcondición i | solo por nombre | 4 | test_post_i_con_recorte_de_reservas_el_asiento_es_por_lo_perdido_no_por_lo_recortado, test_post_i_el_importe_se_redondea_a_dos_decimales_half_up, test_post_i_la_merma_en_camara_asienta_perdidas_contra_productos_terminados_por_la_cantidad_por_el_costo_de_la_partida |
| Postcondición j | por docstring | 1 | test_post_j_deja_un_registro_de_auditoria_registro_merma_del_actor |
| Postcondición k | por docstring | 4 | test_post_k_cruza_el_umbral_y_alerta_al_agronomo_y_al_gerente_enlazada_a_la_merma, test_post_k_con_el_porcentaje_maximo_en_el_borde_no_alerta_y_con_una_planta_mas_si, test_post_k_con_el_porcentaje_maximo_en_uno_una_planta_de_cincuenta_ya_lo_supera |
| Postcondición l | por docstring | 3 | test_post_l_la_transicion_a_realizar_queda_con_menos_plantas_que_las_planificadas_y_alerta_al_agronomo, test_post_l_sin_transicion_a_realizar_no_hay_alerta_de_plantas_comprometidas, test_post_l_una_transicion_a_realizar_ajena_queda_sin_cobertura_y_alerta_al_agronomo |
| Postcondición m | por docstring | 5 | test_post_m_el_registro_de_auditoria_nombra_el_asiento, test_m_n_devuelve_lo_creado_para_el_registro_de_auditoria_del_llamador, test_post_m_el_asiento_va_entre_los_afectados_del_registro_de_auditoria_y_en_sus_datos |
| Postcondición n | por docstring | 3 | test_m_n_devuelve_lo_creado_para_el_registro_de_auditoria_del_llamador, test_post_m_n_un_lote_que_se_finaliza_deja_su_cambio_de_estado_en_la_auditoria, test_post_m_n_un_solo_registro_de_auditoria_con_la_merma_el_lote_las_ocupaciones_los_sectores_y_las_alertas |
| Postcondición o | ninguna | 0 |  |
| Extensión *a | ninguna | 0 |  |
| Extensión *b | ninguna | 0 |  |
| Extensión 4a | por docstring | 4 | test_ext_4a_4a_la_cantidad_tiene_que_ser_un_entero_entre_1_y_la_disponible, test_ext_4a_4b_la_causa_es_obligatoria, test_ext_4a_4b_solo_se_ofrece_danio_en_camara |
| Extensión 4a.4a | por docstring | 1 | test_ext_4a_4a_la_cantidad_tiene_que_ser_un_entero_entre_1_y_la_disponible |
| Extensión 4a.4b | por docstring | 2 | test_ext_4a_4b_la_causa_es_obligatoria, test_ext_4a_4b_solo_se_ofrece_danio_en_camara |
| Extensión 4b | por docstring | 3 | test_ext_4b_un_invernadero_sin_lotes_activos_pero_con_partidas_ofrece_la_merma_en_camara, test_ext_4b_sin_lotes_activos_devuelve_la_lista_vacia, test_regla_ambito_lote_ajeno_sin_permiso_inexistente_404_y_finalizado_se_rechaza |
| Extensión 8a | por docstring | 2 | test_ext_8a_un_sector_donde_el_lote_no_tiene_plantas_o_una_cantidad_negativa_se_rechazan, test_ext_8a_una_cantidad_mayor_a_lo_ocupado_en_el_sector_se_rechaza_con_los_agujeros_ocupados |
| Extensión 8b | por docstring | 1 | test_ext_8b_un_total_de_cero_plantas_se_rechaza |
| Extensión 8c | por docstring | 1 | test_ext_8c_sin_causa_se_rechaza |
| Extensión 9a | ninguna | 0 |  |
| Extensión 10a | por docstring | 4 | test_regla_la_orden_excluida_no_cuenta_para_la_condicion_2, test_post_i_desde_la_transicion_no_se_dispara_la_condicion_2_de_plantas_comprometidas, test_post_e_la_merma_pasa_las_ordenes_que_se_cancelan_como_excluidas |
| Extensión 10b | por docstring | 2 | test_post_k_cruza_el_umbral_y_alerta_al_agronomo_y_al_gerente_enlazada_a_la_merma, test_post_k_cruzar_el_umbral_alerta_una_sola_vez_al_agronomo_y_al_gerente_enlazada_a_la_merma |
| Extensión 10c | por docstring | 14 | test_ext_10c_dentro_del_stock_libre_no_recorta_ni_avisa, test_ext_10c_el_cliente_con_correo_recibe_el_enlace_y_el_confirmado_uno_nuevo, test_ext_10c_el_detalle_afectado_se_vuelve_a_cubrir_con_otra_partida |
| Extensión 10d | por docstring | 4 | test_ext_10d_si_la_disponible_cambio_desde_el_resumen_rechaza_con_la_vigente, test_ext_10d_con_lo_visto_vigente_registra_normalmente, test_ext_10d_si_cambiaron_los_agujeros_ocupados_de_un_sector_informa_los_vigentes |
| Extensión 11a | ninguna | 0 |  |
| Regla «Ámbito del actor» | por docstring | 6 | test_regla_ambito_el_capataz_ve_solo_sus_invernaderos_activos_y_el_agronomo_los_que_tiene_a_cargo, test_regla_ambito_el_gerente_y_las_cuentas_inactivas_no_tienen_invernaderos_para_registrar, test_regla_ambito_lote_ajeno_sin_permiso_inexistente_404_y_finalizado_se_rechaza |
| Regla «Valores propuestos» | por docstring | 1 | test_post_a_solo_los_sectores_con_perdidas_quedan_en_la_bitacora |
| Regla «Cantidad válida en un lote» | ninguna | 0 |  |
| Regla «Cantidad válida en una partida» | ninguna | 0 |  |
| Regla «Causa» | por docstring | 4 | test_regla_causa_obligatoria_y_dentro_de_la_lista_del_lote_en_pie, test_regla_causa_el_descarte_por_seleccion_se_acepta_baja_plantas_y_costo_y_no_suma_a_la_merma_acumulada, test_regla_causa_ofrece_las_del_lote_en_pie_incluido_el_descarte_por_seleccion |
| Regla «Costo por planta de un lote» | ninguna | 0 |  |
| Regla «Valorización de la merma» | ninguna | 0 |  |
| Regla «Liberación de agujeros» | ninguna | 0 |  |
| Regla «Fin del lote y de la partida» | ninguna | 0 |  |
| Regla «Stock libre de una partida» | ninguna | 0 |  |
| Regla «Recorte de reservas de cámara» | ninguna | 0 |  |
| Regla «Merma acumulada de un lote» | por docstring | 1 | test_regla_merma_acumulada_es_el_porcentaje_sobre_la_cantidad_inicial_sin_descarte_por_seleccion |
| Regla «Umbral de merma» | por docstring | 4 | test_regla_umbral_exactamente_en_el_porcentaje_no_alerta_y_una_planta_mas_si, test_regla_umbral_se_cruza_una_sola_vez_por_lote, test_post_k_con_el_porcentaje_maximo_en_el_borde_no_alerta_y_con_una_planta_mas_si |
| Regla «Plantas comprometidas de un lote» | ninguna | 0 |  |
| Regla 1 | ninguna | 0 |  |
| Regla 2 | ninguna | 0 |  |

### PROD-VNC-CAM · Vencer Partidas en Cámara

Documento: `docs/casos_de_uso/produccion/camara.md`

| Elemento | Cobertura | Pruebas | Primeras tres |
|---|---|---|---|
| Postcondición a | por docstring | 2 | test_flujo_principal_vence_la_partida_sin_producto_reservado, test_post_a_la_merma_es_por_vencimiento_sin_responsable_y_con_su_movimiento |
| Postcondición b | solo por nombre | 4 | test_post_b_con_producto_reservado_el_asiento_es_por_toda_la_disponible, test_post_b_el_actor_es_infoponia_en_los_registros_del_asiento, test_post_b_la_merma_por_vencimiento_asienta_perdidas_contra_productos_terminados |
| Postcondición c | por docstring | 1 | test_flujo_principal_vence_la_partida_sin_producto_reservado |
| Postcondición d | por docstring | 4 | test_post_d_3a_la_entrega_que_conserva_otra_reserva_no_se_cancela, test_post_d_3a_la_entrega_que_queda_vacia_se_cancela_y_se_avisa_al_transportista, test_post_d_alerta_de_merma_con_producto_reservado_y_aviso_al_vendedor |
| Postcondición e | por docstring | 1 | test_post_e_al_vencer_la_alerta_de_partida_por_vencer_queda_resuelta |
| Postcondición f | por docstring | 3 | test_post_f_avisa_una_sola_vez_una_partida_que_entra_en_el_plazo, test_post_f_el_ultimo_dia_de_la_fecha_limite_tambien_entra_en_el_plazo, test_post_f_una_partida_sin_stock_libre_no_se_avisa |
| Postcondición g | por docstring | 2 | test_post_g_el_registro_de_auditoria_de_la_partida_nombra_el_asiento, test_post_g_un_registro_de_auditoria_por_partida_con_origen_infoponia |
| Extensión *a | por docstring | 1 | test_ext_a_si_una_partida_falla_se_registra_y_las_demas_siguen |
| Extensión 2a | por docstring | 1 | test_ext_2a_sin_partidas_vencidas_no_hace_nada |
| Extensión 3a | por docstring | 8 | test_ext_3a_2a_el_cliente_con_correo_recibe_el_enlace_nuevo_y_va_a_la_auditoria, test_ext_3a_2a_sin_stock_el_detalle_abierto_pasa_a_pendiente_de_decision_sin_enlace, test_ext_3a_un_detalle_abierto_se_vuelve_a_cubrir_con_otra_partida |
| Extensión 3b | por docstring | 7 | test_ext_3b_con_producto_en_una_entrega_en_curso_no_se_vence_y_se_alerta_al_gerente, test_ext_3b_cuando_la_entrega_deja_de_estar_en_curso_la_partida_se_vence_y_la_alerta_se_resuelve, test_ext_3b_el_enlace_de_la_alerta_lleva_a_la_pestana_camara_para_el_gerente |
| Extensión 4a | por docstring | 1 | test_ext_4a_con_cero_dias_de_aviso_no_se_generan_avisos |
| Extensión 5a | ninguna | 0 |  |
| Regla «Partida vencida» | por docstring | 1 | test_regla_el_dia_de_la_fecha_limite_no_vence |
| Regla «Merma por vencimiento» | por docstring | 1 | test_post_a_la_merma_es_por_vencimiento_sin_responsable_y_con_su_movimiento |
| Regla «Asiento» | ninguna | 0 |  |
| Regla «Producto reservado» | ninguna | 0 |  |
| Regla «Aviso previo» | por docstring | 1 | test_post_f_el_ultimo_dia_de_la_fecha_limite_tambien_entra_en_el_plazo |
| Regla «Orden» | ninguna | 0 |  |
