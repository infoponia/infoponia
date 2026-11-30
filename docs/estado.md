# Estado — InfoPonia

Actualizado: 30/11/2026 (UI-09 en rama; DAT-03 en rama; QA-04 en rama; QA-06 en rama; QA-02 en rama; QA-05 en rama; QA-02b en rama; QA-03 en rama; QA-01 mergeada, #117; IOT-08b en rama; UI-07 mergeada, #114; IOT-08a mergeada, #113; UI-10 mergeada, #112; UI-06 mergeada, #110; UI-05 mergeada, #109; UI-03 mergeada, #108; UI-02 mergeada, #107). Máx. 2 KB; detalle en `docs/historial.md`.

## En curso

- **UI-09** (los cuatro colores de la organización: papeles, contraste validado y elección con muestras; D-110; sin migración): hecha en rama `feature/ui-09-colores-de-la-organizacion`. Falta PR y revisión a mano (25 pasos, con navegador real, sin JavaScript, a 360 px y a 1366 px y un comprobante impreso a PDF). La red de pantallas pasa sin cambios. Sigue UI-08.
- **DAT-03** (demo de la defensa: partida en cámara LS-2 y pedido de bandejas de Sur precargados, pasos 10, 20, 60 a 63 con prueba, `estado_demo` al día y guía `docs/demo/procesos_automaticos_de_la_demo.md`; sin modelos ni migraciones): hecha en rama `feature/dat-03-procesos-automaticos`. Falta PR y revisión a mano (15 pasos, con navegador real, en una rama de Neon de ensayo). La red de pantallas suma 4 filas (el pedido de Sur).
- **QA-04** (ronda «QA 1», D-NN-qa; ruta de salud para Render, H-04: `/salud/` sin tocar la base y `/salud/base/` con `SELECT 1`, más `SECURE_REDIRECT_EXEMPT`; sin migración): hecha en rama `feature/qa-04-ruta-de-salud`. Falta PR y revisión a mano (7 pasos, después del despliegue en Render; sin navegador real aparte). **Neon:** `/salud/base/` no se carga en Render ni en un monitor cada 5 minutos o menos. Sigue QA-07 (QA-08, bloqueada).
- **QA-06** (ronda «QA 1», D-NN-qa; matriz de trazabilidad entre casos de uso y pruebas, H-09: comando `matriz_trazabilidad` y `docs/qa/matriz_trazabilidad.md`; solo lectura, sin migración): hecha en rama `feature/qa-06-matriz-de-trazabilidad`. Falta PR y revisión a mano (8 pasos, sin navegador real). Sigue QA-07 (QA-08, bloqueada).
- **QA-02** (ronda «QA 1», D-NN-qa; el CI crea la base con el orden de Neon, `C.UTF-8`, y corre `collectstatic`, `check --deploy` y el arranque con la configuración de producción, H-01 y H-03; solo CI y `SILENCED_SYSTEM_CHECKS`, sin migración): hecha en rama `feature/qa-02-ci-parecido-a-produccion`. Falta PR, la corrida del CI y revisión a mano (7 pasos, sin navegador real). Sigue QA-04.
- **QA-05** (ronda «QA 1», D-NN-qa; bordes de H-08 y H-11 con segunda prueba y aserciones que faltaban de H-06; solo pruebas, sin migración): hecha en rama `feature/qa-05-bordes-y-aserciones`. Falta PR y revisión a mano (6 pasos, sin navegador real). Sigue QA-02.
- **QA-02b** (ronda «QA 1», D-NN-qa; el orden de los transportistas usa la colación `es-x-icu` con `core/orden.py`, H-01; solo servicios y pruebas, sin migración): hecha en rama `feature/QA-02b-orden-de-nombres-con-acentos`. Falta PR y revisión a mano (4 pasos, sin navegador real). Sigue QA-02.
- **QA-03** (ronda «QA 1», D-NN-qa; pruebas generales de autorización por ruta, H-05; solo pruebas, sin migración): hecha en rama `feature/qa-03-autorizacion-general`. Falta PR y revisión a mano (6 pasos, sin navegador real). Sigue QA-05.
- **QA-01** (ronda «QA 1», D-NN-qa; `@tag("migracion")` en `MigracionEmailTests` y contadores `\d{4,}`; solo pruebas, sin migración): mergeada (#117). Falta revisión a mano (5 pasos, sin navegador real).
- **IOT-08b** (concretar un mantenimiento técnico, con bitácora, consumo de repuestos y asiento en la cuenta 5.1.08; D-111; migraciones `core` 0056 solo `choices`, `produccion` 0011, `iot` 0006 y `contabilidad` 0011 de datos): hecha en rama `feature/tarea-08b`. Falta PR y revisión a mano (26 pasos, con navegador real, sin JavaScript y a 360 px). La red de pantallas pasa sin cambios (la demo no tiene órdenes de mantenimiento).
- **UI-07** (portal del cliente por partes, monto de la compra-venta sin «$ 0,00» y Monitoreo por variable; D-109 tanda 3c; sin migración): mergeada (#114). Falta revisión a mano (21 pasos, con navegador real, sin JavaScript y a 360 px). La red de pantallas pasa sin cambios.
- **IOT-08a** (planificar y consultar mantenimientos técnicos; D-111; `core` 0055 solo `choices`): mergeada (#113). Falta revisión a mano (20 pasos, con navegador real, sin JavaScript y a 360 px). La red suma 35 filas (`/iot/mantenimientos/`).
- **UI-10** (cabecera de «Producción» con tres acciones, página «Nueva orden» y «volver» en la bitácora; D-112, a validar; sin migración): mergeada (#112). Falta revisión a mano (18 pasos, con navegador real). La red suma 10 filas (`/produccion/ordenes/nueva/`).
- **UI-06** (resumen y errores a la vista; obligatorios independientes juntos; D-109 tanda 3b; sin migración): hecha en rama `feature/ui-06-resumen-y-errores-a-la-vista`. Falta PR y revisión a mano (16 pasos, con teclado, Narrador y navegador real). La red de pantallas pasa sin cambios.
- **UI-05** (botón «Menú» del celular y listas como tarjetas; D-109 tanda 3a; sin migración): mergeada (#109). Falta revisión a mano (17 pasos, con navegador real). La red suma el control de `data-rotulo`.
- **UI-03** (accesibilidad; D-109 tanda 2a; sin migración): mergeada (#108). Falta revisión a mano (13 pasos, con Narrador y navegador real). La red suma cuatro controles de accesibilidad.
- **UI-02** (red de pantallas, celular, contraste, enlaces y textos): mergeada (#107). Falta revisión a mano (16 pasos). UI-04 a UI-08 corren la red (`demo/tests/test_red_de_pantallas.py`).

- **CON-05** (iniciar el ejercicio con el capital inicial; `core` 0054 solo `choices`): mergeada (#106). Falta revisión a mano (28 pasos) y navegador real. **Antes de operar en producción**: `eliminar_ejercicio_sin_apertura` (con respaldo en Neon), iniciar la contabilidad desde la alerta y reanudar el cron (D-107, D-108). Hasta entonces: cron diario suspendido y nada que genere asientos.
- USR-07 (foto de perfil y logo; migraciones `core` 0053 y `maestros` 0014): mergeada (#105). Falta R2 real y navegador real.
- Mergeadas hasta USR-07 (#80–#105; EST-03 cierra «Estadísticas 1»). Falta navegador real de COM-05a1 a EST-03 (y `URL_DEL_SITIO` en Render) al cerrar «Comercial 1».
- «Comercial 1»: C0–C8 validados (D-57–D-69, D-94). COM-08c (#102) cerró la ronda. IoT: I0 validado; I1–I4 a validar.

## Siguiente

- Rondas A0 aprobadas: Contabilidad 1–2, Compras 1, Estadísticas 1 (D-84–D-93). Orden: `docs/tareas/orden_de_implementacion.md`.
- **Mantenimiento técnico manual (D-111, aprobada el 29/11/2026):** IOT-08a (#113) hecha e IOT-08b (concretar) hecha en rama; sigue UI-08h (`docs/tareas/README.md`, ronda «IoT 2»).
- USR-09b y AUD-02. Retirar `eliminar_ejercicio_sin_apertura` después de correrlo en producción.
- Procesos: `proceso_diario` (D-56; pasos 5, 10, 20, 25, 27, 30, 33, 35, 40, 50, 60–63) en el cron `infoponia-proceso-diario` (6:00) y `revision_iot` (D-71) en `infoponia-revision-iot` (cada 5 min, suspendido salvo presentaciones); dos crons (D-108).

## Revisiones a mano pendientes (`docs/revisiones_pendientes.md`; D-96)

- UI-09: 25 · DAT-03: 15 · QA-04: 7 · QA-06: 8 · QA-02: 7 · QA-05: 6 · QA-02b: 4 · QA-03: 6 · QA-01: 5 · UX: 8 · USR-09a: 15 (en Render, tras despliegue) · USR-08: 5 · USR-08b: 6 · AUD-01: 6 · CFG: 1 · MAE-02b: 14 · UI-01: 6 · NOT-01: 7 · UI-02: 16 · UI-03: 13 · UI-05: 17 · UI-06: 16 · UI-10: 18 · UI-07: 21
- MAE-03: 12 · MAE-04: 10 · CON-01: 6 · DIA-01: 3 · MAE-02c: 12 · MAE-02d: 7 · CON-03a: 28 · CON-04b: 17 · CON-03b: 41 · CON-04a: 17 · EST-01: 22 · CON-04c: 16 · EST-02: 21 · COM-08c: 15 · CON-04d: 16 · EST-03: 16
- Con migración (tras despliegue): INV-01: 14 · INV-02: 16 · MAE-05: 10 · INV-03: 14 · IOT-01: 11 · PRD-01: 15 · PRD-02: 10 · IOT-02: 15 · PRD-03: 12 · PRD-04: 11 · IOT-04: 13 · COM-01: 11 · CMP-01: 17 · CMP-02a: 19 · IOT-05: 17 · COM-03a: 13 · IOT-06: 37 · CMP-02b: 21 · COM-03b: 14 · IOT-07: 11 · COM-04a: 18 · USR-11: 15 · CMP-03: 31 · COM-04b: 16 · CON-02: 16 · COM-04c: 14 · COM-05a1: 10 · CMP-04: 44 · COM-05a2: 14 · COM-05b: 22 · COM-06a: 15 · CMP-05: 24 · PRD-05: 28 · CMP-06: 27 · COM-06b: 14 · COM-07a: 19 · COM-07b: 17 · COM-08a: 18 · CMP-07: 15 · COM-08b: 16 · USR-07: 41 · CON-05: 28 · IOT-08a: 20 · IOT-08b: 26

## Esperas y bloqueos

- Ninguna.
