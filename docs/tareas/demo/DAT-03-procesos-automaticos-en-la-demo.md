# DAT-03 · Procesos automáticos en la demo: escenas precargadas, `estado_demo` y guía

Estado: hecha, a verificar a mano | App: demo | Rama: feature/dat-03-procesos-automaticos | Ronda: —

Depende de: DAT-02 (mergeada con DAT-01 en la PR #98; si no está en `main`, frená)

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso, **con una
excepción explícita: en los pasos 3 y 4 frená con las pruebas escritas y fallando, y esperá que el estudiante las revise** (`.claude/rules/pruebas.md`,
«Orden en servicios»). Si algo que necesitás no está en «Leer», frená (L9).

Rige la misma excepción y las mismas prohibiciones de DAT-01 y DAT-02 (decisión de la demo, hoy `docs/decisiones/D-01-demo.md`): no corrés
`cargar_demo` contra ninguna base real, no pedís ni usás la cadena de Neon y no imprimís la contraseña ni el token.

## Paso 0 (hecho el 30/11/2026, aprobado por el estudiante)

Auditoría de los 14 pasos del proceso diario y de `revision_iot`: tabla en el «Cierre». Decisiones: escena de cámara con LS-2 (se ajusta
`test_carga_lotes.py`, que contaba exactamente 3 lotes); sin escena del paso 35; la pieza CON-04d de `estado_demo` se corrige.

## Casos de uso incluidos

Ninguno nuevo. La carga llama a servicios existentes: PRD-05 `registrar_lote_existente`; PROD-PNF-CSC `planificar_cosecha` (sin contrato, 4a);
PROD-CNC-CSC `concretar_cosecha`; CMP-RLZ-PED `registrar_pedido`; CMP-ENV-COT `registrar_cotizacion`.

## Leer

- Datos: `docs/demo/datos_de_la_demo.md` (todo)
- Código: `demo/carga.py`, `demo/estado.py`, `core/procesos.py`, las funciones de cada paso (tabla del Cierre) y `iot/servicios/revision.py`
- Servicios: `produccion/servicios/lotes_existentes.py`, `comercial/servicios/cosechas.py` (`planificar_cosecha`, `concretar_cosecha`),
  `comercial/servicios/camara.py` (pasos 20 y 25), `compras/servicios/pedidos.py` (`registrar_pedido`), `compras/servicios/cotizaciones.py`
  (`registrar_cotizacion`), `compras/procesos.py` (pasos 60 a 62), `compras/servicios/pedidos_automaticos.py` (paso 63),
  `comercial/servicios/asientos_comerciales.py` (`asentar_multa_de_resolucion`)
- Decisiones: D-56 (proceso diario), D-71 y D-108 (revisión IoT), D-104 (pedido automático), D-64 (cámara), D-87 punto 4 (pasos 60 a 62)
- Reglas: `.claude/rules/pruebas.md`; `docs/patrones/verificacion_a_mano.md` al cerrar

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Dependencias nuevas: ninguna.
- Permitido fuera de la app: `docs/demo/datos_de_la_demo.md` y `docs/demo/procesos_automaticos_de_la_demo.md` (nuevo).
- «D-NN» se corrige solo en el encabezado de `datos_de_la_demo.md`; DAT-01 y DAT-02 no se tocan.
- Pruebas existentes que cambian (decisión del estudiante en el Paso 0; ninguna se debilita):
  - `test_carga_lotes.py`: de «exactamente 3 lotes» a «LN-1, LN-2 y LS-1 como antes, y LS-2 aparte».
  - `test_comando.py`: 14 → 16 líneas «Cargado:».
  - `test_estado_demo.py`: 6 → 8 escenas «[lista]» y la pieza CON-04d «está».
  - `datos/pantallas_esperadas.json` (red de pantallas): se regenera con `RED_PANTALLAS_ESCRIBIR=1` y en el Cierre va la diferencia línea por
    línea y por qué. Si una pantalla nueva falla un control de la red (código interno, accesibilidad, 500), **frená**: no se arregla fuera de `demo`.
- Fuera de alcance: los colores de la organización (tras UI-09: solo una nota en el archivo de datos); escenas de los pasos 5, 27, 30, 33, 35,
  50 y de `revision_iot` (solo en vivo o no reproducibles con servicios: ver la guía); renumerar la decisión de la demo.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Bloque A: docs y código al día.** Encabezado del archivo de datos (solo ahí se corrige «D-NN»), nota de colores en la sección 1,
   «Lo que NO se carga» corregida (pasa a ser la última), docstrings de `carga.py`. Sin cambio de comportamiento. — pruebas: `demo.tests`
   completas sin cambios.
2. **Pruebas de los pasos con los datos que ya existen** (`demo/tests/test_procesos_de_la_demo.py`): paso 10 (HOY crea «por vencer»; HOY+3
   todavía no vencido; HOY+4 «vencido» y resuelve la anterior), paso 63 (HOY: un pedido de Norte con la Solución nutritiva A, 12 l, proveedor1 y
   proveedor3, fecha límite HOY+3; Sur sin pedido), paso 60 «nadie cotizó» sobre ese pedido (HOY+3 no; HOY+4 lo cancela), paso 5 («sin cambios»),
   paso 33 («0 suministros resueltos») y `revision.revisar` sin Node-RED (0 alertas).
3. **Sección 15, LS-2 y su partida.** Primero en el archivo de datos; después las pruebas (`demo/tests/test_carga_camara.py`).
   **PAUSA (excepción a «no pidas permiso paso por paso»): corré las pruebas, mostrá que fallan y esperá que el estudiante las revise antes de
   escribir `cargar_partida_en_camara`.** Pruebas: LS-2 con sus valores; la cosecha concretada; la partida de 40 libres con fecha límite HOY+5;
   LN-1, LN-2, LS-1, S-1 y S-2 sin cambios; paso 20 con `correr_proceso_diario(hoy=…, solo=…)` en HOY+1 (sin aviso), HOY+2 (aviso), HOY+5 (no
   vence) y HOY+6 (vence, con merma y asiento); paso 25 en HOY (red de seguridad: «creados 0»).
4. **Sección 16, pedido de bandejas de Sur.** Datos y pruebas (`demo/tests/test_carga_pedido.py`).
   **PAUSA (misma excepción): pruebas fallando y revisión del estudiante antes de escribir `cargar_pedido_de_sur`.** Pruebas: el pedido «en
   cotización» con su detalle, la invitación y la cotización «propuesta»; el paso 63 sigue armando solo el pedido de Norte; paso 60 en HOY+1
   (nada) y HOY+2 (aviso «Venció el pedido» a agronomo2); paso 61 en HOY+1 (nada), HOY+2 (recordatorio) y HOY+3 (nada); paso 62 en HOY+3 (no
   cancela) y HOY+4 (cancela «sin cotizaciones elegibles»).
5. **`estado_demo`.** Fechas nuevas del guion (HOY+2, HOY+4, HOY+6); escenas «Partida en cámara de LS-2» y «Pedido de bandejas de Sur»
   («[lista]» o «[falta]» con el motivo); pieza CON-04d corregida. — pruebas: `test_estado_demo.py` (las dos escenas, la base vacía y la pieza).
6. **Ajustes de pruebas existentes, recorrido y red.** Los cambios de «Límites»; `demo/tests/test_recorrido_procesos.py`
   (`RecorridoDeProcesosTests`): carga, corre los pasos con `call_command("proceso_diario", …)` y entra como agronomo1, agronomo2 y gerente1 a ver
   cada alerta o notificación; la red de pantallas con la línea de base regenerada y revisada.
7. **Guía `docs/demo/procesos_automaticos_de_la_demo.md`.** Tabla: proceso, comando exacto, fecha, qué se ve en pantalla o en el correo y qué
   hace falta antes en vivo. Solo con lo verificado en el código y en las pruebas. Tiene que:
   - **Advertir que las corridas con `--fecha` no se pueden deshacer.** Ensayar en una rama de Neon aparte o recargar la demo antes de la
     defensa; correr las fechas en orden creciente (HOY+2 antes de HOY+6 en el paso 20); usar siempre `--solo`: un `proceso_diario --fecha`
     completo corre también el paso 63 y puede armar otro pedido automático de Norte.
   - Aclarar que los HOY+N se calculan desde el **día de la carga** y que `estado_demo` imprime las fechas.
   - Anotar que **la carga envía correos** (a proveedor3 por el pedido de la sección 16 y a agronomo2 por la cotización).
   - Pasos 30 y 50: si no se puede verificar la fecha exacta (`concrecion.py:669`) o el texto del aviso de entrega atrasada, la fila dice
     «a verificar en vivo»; nunca una fecha inventada. El paso 25 figura como red de seguridad, sin prometer un resultado visible.

Si el tiempo apremia, lo último que se recorta es: el recorrido del paso 6 por rol (basta uno con agronomo2).

## Hecho cuando

- `cargar_demo` carga 16 secciones con valores del archivo de datos, en una transacción, sin cambiar LN-1, LN-2, LS-1, S-1 ni S-2.
- Cada paso con escena tiene una prueba que lo corre con `correr_proceso_diario(hoy=…, solo=…)` y comprueba el resultado y sus bordes.
- `estado_demo` informa las dos escenas nuevas y la pieza CON-04d «está».
- La guía existe y cada fila sale de una prueba o de una línea de código citada.
- Pruebas: `demo/tests/test_procesos_de_la_demo.py`, `test_carga_camara.py`, `test_carga_pedido.py`, `test_recorrido_procesos.py` y las
  existentes de `demo/tests`.
- Comando de pruebas: `python manage.py test demo.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`.

## Verificación a mano (la completa Claude Code al cerrar)

**Qué es esto:** como en DAT-01 y DAT-02, no se crean datos a mano: se corren los comandos en la Shell del servicio demo de Render (o en una rama de Neon
de ensayo) y se mira lo que cada rol ve. La guía de la defensa es `docs/demo/procesos_automaticos_de_la_demo.md`: esta verificación la recorre.

**Verifiqué** (Claude Code, solo en la base de pruebas `test_…`; nada contra una base real ni Neon):
- El recorrido `demo/tests/test_recorrido_procesos.py` (`RecorridoDeProcesosTests`): carga la demo, corre `proceso_diario --fecha … --solo …` con el comando
  real en la secuencia de la guía (HOY, HOY+2, HOY+4, HOY+6) y entra por la pantalla de ingreso como agronomo1 (alerta del fungicida y notificación
  del pedido automático), agronomo2 (alerta de la partida, «Venció el pedido», «Vence mañana una cotización» y «Se canceló el pedido») y contador1 (el
  asiento de la merma en el libro de gestión).
- Los pasos 5, 10, 20, 25, 33, 60, 61, 62 y 63 y la revisión IoT, cada uno con `correr_proceso_diario(hoy=…, solo=…)` y sus bordes (el día antes, el día
  justo y el día después de cada plazo).
- El asiento de la merma de HOY+6: Debe «Pérdidas por Mermas» (5.1.02) y Haber «Productos Terminados» (1.1.06) por $ 4.800,00 (40 plantas × 120,00 de la
  partida; regla 33 de 8.6, `asentar_merma_de_partida`), balanceado.
- La red de pantallas con la línea de base regenerada: **+4 filas, ninguna borrada ni cambiada** (la ficha y la cancelación del pedido de Sur para
  agronomo2 y la ficha para agronomo1, 403, y gerente1).
- Migraciones: ninguna (`makemigrations --check`: «No changes detected»); no hay `sqlmigrate`.
- Después de integrar UI-04 (#124): las 169 pruebas de `demo.tests` pasan.

**Lo cubre una prueba:** la carga de las secciones 15 y 16 (`test_carga_camara`, `test_carga_pedido`), cada paso y sus bordes (`test_procesos_de_la_demo`,
`test_carga_camara`, `test_carga_pedido`), que el paso 60 no cambia lo que ven el 61 y el 62 (`test_dat_03_la_secuencia_de_la_defensa_…`), las dos escenas nuevas
y la pieza CON-04d de `estado_demo` (`test_estado_demo`), las 16 líneas «Cargado:» (`test_comando`) y que LN-1, LN-2, LS-1, S-1 y S-2 no cambian.

**No pude verificar:**
- La carga real y las corridas en Render y Neon (no las corro yo).
- Que **lleguen los correos**: invitación y acuse a proveedor3, comprobantes de S-1 y S-2, correos del paso 63. En las pruebas el correo no está
  configurado y los `on_commit` no se ejecutan dentro de un `TestCase`.
- El paso 30 (fecha exacta del vencimiento del pago) y el paso 50 (fecha y texto del aviso de entrega atrasada): salen del código, no de una prueba con una
  entrega real. La guía dice «a verificar en vivo».
- La revisión IoT con Node-RED conectado (nodo sin comunicación y sensor sin actividad).
- Cómo se ve todo en un navegador (no abro navegadores, D-96).

### Antes de empezar

1. Variables de entorno y base de la demo como en DAT-01 (`INFOPONIA_DEMO=1`, `INFOPONIA_DEMO_CONTRASENA`, `INFOPONIA_DEMO_CORREO`; base `infoponia_demo`,
   recién reiniciada desde `main`). **Los valores no se escriben en ningún archivo del repo.** Para los correos, el servicio tiene que tener el correo del
   sistema y `URL_DEL_SITIO`.
2. Preferí **una rama de Neon de ensayo**: las corridas con `--fecha` no se pueden deshacer. Para repetir, reiniciá la rama `vivo` desde `main`, migrá y cargá.
3. Abrí la Shell de Render. Anotá el día de la carga: HOY. `python manage.py estado_demo` imprime las fechas ya calculadas.

### Pasos

1. **Migrar y cargar.** `python manage.py migrate` y `python manage.py cargar_demo`. Tiene que mostrar **dieciséis** líneas «Cargado: N. …» (de la 1 a la 16),
   ninguna «Salteado:», entre ellas «15. Partida en cámara (lote existente LS-2 cosechado sin contrato: una partida de 40 plantas en cámara)» y «16. Pedido de
   bandejas de Sur (pedido de 50 bandejas de Sur con una cotización de proveedor3)». Ni la contraseña ni ningún token aparecen.
2. **Correos de la carga** (opcional, si el correo está configurado). En la casilla de Gmail: la invitación a `<base>+proveedor3@gmail.com` por el pedido de
   bandejas y su acuse de recibo, y los comprobantes de S-1 y S-2. agronomo2 recibe una **notificación dentro del sistema** («Pedido … cubierto»), no un correo.
3. **Estado.** `python manage.py estado_demo`. Tiene que mostrar las fechas HOY, HOY+1, HOY+2, HOY+3, HOY+4, HOY+6 y HOY+8, **ocho** escenas «[lista]» (las
   seis de DAT-02, «Partida en cámara (LS-2, Sur): 40 plantas, vence el <HOY+5>» y «Pedido de bandejas de Sur: en cotización hasta el <HOY+1>, con 1
   cotización(es)») y, entre las piezas, «Asiento de la multa (CON-04d): **está**».
4. **Producción de Sur.** Entrá como agronomo2: LS-1 (150) y LS-2 en la lista de lotes (LS-2 sin plantas, porque se cosechó entera) y, en la cámara del
   invernadero Sur, la partida de 40 plantas de Albahaca Genovesa con fecha límite HOY+5. LN-1 sigue con 180 libres de 300 (lo cubre una prueba).
5. **Compras de Sur.** Como agronomo2: el pedido de 50 «Bandeja de cartón x 12», «en cotización», con fecha límite HOY+1 y la cotización de Ramón Ojeda
   (50 por $ 16.500,00, plazo 3 días, válida hasta HOY+3). Como agronomo1, ese pedido da «sin acceso» (403): es de otro invernadero.
6. **HOY: pasos 10 y 63.**
   a. `python manage.py proceso_diario --fecha <HOY> --solo revisar_vencimientos`: «creados 1». Como agronomo1, Alertas: la del Fungicida biológico por vencer.
   b. `python manage.py proceso_diario --fecha <HOY> --solo generar_pedidos_automaticos`: «procesados 2 · creados 1». Como agronomo1, en la campana
      (Notificaciones): «Pedido … creado automáticamente»; el pedido tiene 12 l de Solución nutritiva A, fecha límite HOY+3 e invita a proveedor1 y proveedor3.
   c. `python manage.py proceso_diario --fecha <HOY> --solo reasignar_camara`: «procesados 1 · creados 0» (red de seguridad: no hay nada visible).
7. **HOY+2: pasos 20, 60 y 61.** Con `--fecha <HOY+2>` y `--solo` cada uno: `vencer_partidas_en_camara` («creados 1»), `pedidos_vencidos` («creados 1») y
   `recordatorio_de_validez` («creados 1»). Como agronomo2: en Alertas, «partida por vencer» de la Albahaca Genovesa; en Notificaciones, «Venció el pedido …» y
   «Vence mañana una cotización del pedido …». Repetí el comando 61: «creados 0» (no duplica).
8. **HOY+4: pasos 10, 60 y 62.**
   a. `revisar_vencimientos` con `--fecha <HOY+4>`: «creados 1 · resueltos 1». Como agronomo1, el Fungicida pasó de «por vencer» a «vencido».
   b. `pedidos_vencidos` con `--fecha <HOY+4>`: cancela el pedido automático de Norte («nadie cotizó»).
   c. `pedidos_sin_cotizacion_elegible` con `--fecha <HOY+4>`: «resueltos 1». Como agronomo2, el pedido de Sur figura «cancelado» (sin cotizaciones elegibles) y
      hay una notificación «Se canceló el pedido …».
9. **HOY+6: paso 20 (vencimiento).** `vencer_partidas_en_camara` con `--fecha <HOY+6>`: «procesados 1 · resueltos 1». Como agronomo2, la partida figura vencida. Como
   contador1, en el libro de gestión: un asiento «Merma de 40 plantas …» con Debe 5.1.02 y Haber 1.1.06 por $ 4.800,00.
10. **Errores y roles.** El nombre de un paso que no existe en `--solo` da un error con la lista de códigos válidos. Una fecha mal escrita (`--fecha 30-11-2026`)
    se rechaza. Un rol sin acceso (por ejemplo, vendedor1) a las pantallas de compras, por la dirección escrita a mano, ve «sin acceso».
11. **Pasos sin escena (la guía los explica).** `--solo abrir_ejercicio` con HOY dice «sin cambios»; `--solo resolver_suministros` con HOY dice «0 suministros
    resueltos». No corras `abrir_ejercicio` con una fecha lejana: deja el ejercicio «en cierre» para el resto de la demo.
12. **Revisión IoT (a verificar en vivo).** Sin Node-RED, `python manage.py revision_iot` dice «Norte: 0 alertas generadas». Con Node-RED conectado (token regenerado
    en la pantalla) y el envío cortado, `revision_iot --ahora <hora local + 4 min>` (formato AAAA-MM-DDTHH:MM) debería generar «nodo sin comunicación» y, a los 6
    minutos, «dispositivo sin actividad». Anotá lo que ves: es lo único que esta guía no pudo probar.
13. **Pasos 30 y 50 (a verificar en vivo).** Después de concretar la entrega de S-1: `vencer_pagos` con `--fecha <día de la concreción + 11>` debería crear la alerta
    «pago en mora»; `planificar_entregas` con una fecha posterior a la fecha programada de una entrega con transportista, el aviso «Entrega atrasada: …». Si la fecha
    o el texto no coinciden con la guía, corregí la fila de la guía y avisá.
14. **Navegador real (obligatorio).** Abrí la pantalla de ingreso en una **ventana privada** (sin sesión), escribí el correo y la contraseña de agronomo2 y **enviá el
    formulario hasta el final**; mirá Alertas, la campana y el pedido de Sur. Repetí con agronomo1 y contador1. Si aparece «Prohibido (403)» o «Verificación CSRF
    fallida», o un error en la consola (F12), avisá: lo más probable es un encabezado que el cliente de Django no puede ver.
15. **Volver a empezar.** En Neon, reiniciá la rama `vivo` desde `main` y repetí desde el paso 1. Nunca se borra nada desde Django.

## Cierre (la completa Claude Code al cerrar)

**Qué se hizo.** Cuatro cosas, sin modelos ni migraciones ni dependencias:
1. **Documentación y código al día.** El docstring de `cargar` ya no dice «secciones 1 a 11»; el encabezado de `datos_de_la_demo.md` cita la decisión de la demo
   (`D-01-demo.md`) en lugar de «D-NN» (DAT-01 y DAT-02 no se tocaron); la sección 1 anota «tras UI-09, decidir si la demo fija los colores» (no se implementó nada); «Lo
   que NO se carga» pasó a ser la sección 17 y se corrigió (el token se genera y se descarta, la cosecha de LS-2 sí se carga, el pedido automático lo crea el paso 63, las
   corridas del proceso diario las hace el estudiante).
2. **Auditoría** de los 14 pasos y de `revision_iot` (tabla abajo).
3. **Dos escenas nuevas** (`demo/carga.py`): sección 15, **LS-2** (lote existente de Sur cosechado sin contrato: una partida de 40 plantas que vence en HOY+5), y sección 16,
   un **pedido de 50 bandejas de Sur** con la cotización de proveedor3. Orden de ejecución: …, 12, 15, 14, 16, 13. `estado_demo` suma las dos escenas («[lista]»/«[falta]»), las
   fechas HOY+2, HOY+4 y HOY+6 y corrige la pieza CON-04d.
4. **La guía** `docs/demo/procesos_automaticos_de_la_demo.md`, con las advertencias pedidas (las corridas con `--fecha` no se deshacen, orden creciente, siempre `--solo`, los HOY+N
   cuentan desde el día de la carga, la carga envía correos) y «a verificar en vivo» donde no se pudo probar.
Antes de cerrar se integró `main` (UI-04, #124) con avance rápido, sin conflictos; las 169 pruebas de `demo` pasan.

**Auditoría (paso 0).**

| Paso | Qué necesita para verse | ¿La demo lo genera? | Resultado |
|---|---|---|---|
| 5 abrir ejercicio | `hoy` posterior al cierre del ejercicio | No | Sin escena (cambiaría la sección 11); «sin cambios» |
| 10 vencimientos | lote que vence en ≤ 15 días | Sí (fungicida, sección 7) | Probado (HOY, HOY+3, HOY+4) |
| 20 vencer partidas | partida en cámara con fecha límite | No | **Sección 15 (LS-2)**; probado (HOY+1, +2, +5, +6) |
| 25 reasignar cámara | partida libre y un contrato que la espere | No | Red de seguridad: «creados 0», sin promesa |
| 27 enlaces vencidos | compra-venta con faltante y enlace sin respuesta | No | Sin escena (cadena larga, toca el stock del guion) |
| 30 vencer pagos | entrega de suministro concretada, sin cobro | No | Solo en vivo; fecha «a verificar» |
| 33 resolver suministros | suministro con incumplimientos > tolerados | No (se resuelve en línea) | «0 suministros resueltos» |
| 35 cerrar rescisiones | suministro rescindido con períodos conservados | No | **Descartada** (decisión del estudiante: reserva stock de LS-1) |
| 40 pre-reservar | período que entra en la ventana | Sí (S-2, DAT-02) | Ya probado en DAT-02 |
| 50 planificar entregas | entrega «a realizar» con transportista y fecha pasada | No | Solo en vivo; texto «a verificar» |
| 60 pedidos vencidos | pedido «en cotización» con la fecha límite pasada | Sí (63, «nadie cotizó») y **sección 16** (con cotización) | Probado |
| 61 recordatorio de validez | cotización que vence mañana | No | **Sección 16**; probado |
| 62 sin cotización elegible | pedido vencido con cotizaciones vencidas | No | **Sección 16**; probado |
| 63 pedido automático | insumo bajo el mínimo | Sí (Solución nutritiva A, 12 contra 20) | Probado |
| revisión IoT | `ultima_comunicacion`/`ultimo_mensaje_en` no nulos | No (nunca se comunicó) | 0 alertas sin Node-RED; en vivo «a verificar» |

**Para `docs/temas_abiertos.md` (no corregido en silencio):**
- **CON-04d:** `estado_demo` buscaba `registrar_asiento_automatico` en `resoluciones.py` y siempre decía «no está»; CON-04d ya está en `main` (la multa asienta con
  `asientos_comerciales.asentar_multa_de_resolucion`). Se corrigió (decisión del estudiante) y se actualizaron sus pruebas; sigue siendo una heurística de texto.
- **Correo a agronomo2:** el pedido de la sección 16 manda correo a proveedor3 (invitación y acuse), pero a agronomo2 le llega una **notificación dentro del sistema**, no un correo.
- **Costo de LS-2:** 4800,00 (120 por planta, igual que LS-1 y LN-2); al cosechar, el costo pasa a la partida y el lote queda en 0,00.
- **Pruebas existentes que cambiaron** (sin debilitarse): `test_carga_lotes` («los 3 de la sección 12» + LS-2), `test_comando` y `test_carga_base` (de 14 a 16 secciones),
  `test_estado_demo` (6 a 8 escenas y CON-04d «está»).
- La carga de la sección 16 usa `settings.URL_DEL_SITIO` como el paso 63: sin ella el enlace queda relativo y la invitación no sale.
- `pactar_suministro` sigue sin recibir `hoy` (DAT-02): la carga tiene que correr el mismo día que se calcula HOY.

**Pantallas: lo que se corrigió del prototipo (D-61):** no hay pantallas nuevas. La línea de base de la red de pantallas suma 4 filas (ficha y cancelación del pedido de Sur): las
pantallas ya existían; ahora la demo tiene un pedido con que mostrarlas.

**Pruebas (M1).** `.venv/Scripts/python.exe manage.py test demo.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`: **169 pruebas, OK** (incluye la
red de pantallas y las 22 de UI-04 en `demo/tests`). Nuevas de esta tarea: `test_procesos_de_la_demo` 14, `test_carga_camara` 13, `test_carga_pedido` 16, `test_recorrido_procesos` 1 y 3 más
en `test_estado_demo`. La suite completa la corre el CI en el PR.

**Pendiente de proponer (M3, sin aplicar):** ver el mensaje de la sesión.
