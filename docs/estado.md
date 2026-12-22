# Estado — InfoPonia

Actualizado: 22/12/2026 (lotes 0 a 3 de la ronda «Rediseño 1» en `main`; UI-11 a UI-14 mergeadas, #129 a #132; UI-15 hecha en su rama). Máx. 2 KB; detalle en `docs/historial.md`; los pasos a mano, en `docs/revisiones_pendientes.md`.

## En curso

- **Ronda «Rediseño 1»** (D-01-ui; versión 0.5.0; plan en `docs/tareas/ronda_redisenio_1.md`): lotes 0 a 3 de documentación aprobados (M6). UI-11 a UI-14 mergeadas; UI-15 hecha en la rama `feature/ui-15-componentes`, a la espera del PR y de la revisión a mano; las demás, sin empezar. Reemplaza a UI-08.
- **Mergeadas, con revisión a mano pendiente:** UI-02 a UI-07, UI-09 y UI-10 (#107 a #126), IOT-08a e IOT-08b (#113, #115 y #116), QA-01 a QA-06 y QA-02b (#117 a #123), DAT-03 (#125) y CON-05 (#106). La cantidad de pasos de cada una está abajo.
- **QA-04, en Neon:** `/salud/base/` no se carga en Render ni en un monitor cada 5 minutos o menos.
- **DAT-03:** la revisión a mano se hace en una rama de Neon de ensayo.
- **CON-05, antes de operar en producción:** `eliminar_ejercicio_sin_apertura` (con respaldo en Neon), iniciar la contabilidad desde la alerta y reanudar el cron (D-107, D-108). Hasta entonces, cron diario suspendido y nada que genere asientos.
- **Navegador real:** falta el de COM-05a1 a EST-03 (y `URL_DEL_SITIO` en Render) y el de USR-07 (con R2 real).
- «Comercial 1»: C0 a C8 validados (D-57 a D-69, D-94). IoT: I0 validado; I1 a I4, a validar.

## Siguiente

- **UI-16** (ronda «Rediseño 1»; depende de UI-13 a UI-15). En paralelo, si no tocan la misma app que una subtarea de UI-17: CMP-08 (que suma unificar el redondeo de `texto_de_pesos`) y PRD-06.
- QA-07 (QA-08, bloqueada). USR-09b y AUD-02. Retirar `eliminar_ejercicio_sin_apertura` después de correrlo en producción.
- Rondas A0 aprobadas: Contabilidad 1–2, Compras 1, Estadísticas 1 (D-84 a D-93). Orden: `docs/tareas/orden_de_implementacion.md`.
- Procesos: `proceso_diario` (D-56; pasos 5, 10, 20, 25, 27, 30, 33, 35, 40, 50, 60–63) en el cron `infoponia-proceso-diario` (6:00) y `revision_iot` (D-71) en `infoponia-revision-iot` (cada 5 min, suspendido salvo presentaciones); dos crons (D-108).
- Al cerrar la ronda «Rediseño 1», los estudiantes crean las etiquetas `v0.1.0` a `v0.4.0` y `v0.5.0` (plan, sección 4).

## Revisiones a mano pendientes (`docs/revisiones_pendientes.md`; D-96)

- UI-15: 21 · UI-14: 18 · UI-13: 28 · UI-12: 19 · UI-11: 20 · UI-04: 19 · UI-09: 25 · DAT-03: 15 · QA-04: 7 · QA-06: 8 · QA-02: 7 · QA-05: 6 · QA-02b: 4 · QA-03: 6 · QA-01: 5 · UX: 8 · USR-09a: 15 (en Render, tras despliegue) · USR-08: 5 · USR-08b: 6 · AUD-01: 6 · CFG: 1 · MAE-02b: 14 · UI-01: 6 · NOT-01: 7 · UI-02: 16 · UI-03: 13 · UI-05: 17 · UI-06: 16 · UI-10: 18 · UI-07: 21
- MAE-03: 12 · MAE-04: 10 · CON-01: 6 · DIA-01: 3 · MAE-02c: 12 · MAE-02d: 7 · CON-03a: 28 · CON-04b: 17 · CON-03b: 41 · CON-04a: 17 · EST-01: 22 · CON-04c: 16 · EST-02: 21 · COM-08c: 15 · CON-04d: 16 · EST-03: 16
- Con migración (tras despliegue): INV-01: 14 · INV-02: 16 · MAE-05: 10 · INV-03: 14 · IOT-01: 11 · PRD-01: 15 · PRD-02: 10 · IOT-02: 15 · PRD-03: 12 · PRD-04: 11 · IOT-04: 13 · COM-01: 11 · CMP-01: 17 · CMP-02a: 19 · IOT-05: 17 · COM-03a: 13 · IOT-06: 37 · CMP-02b: 21 · COM-03b: 14 · IOT-07: 11 · COM-04a: 18 · USR-11: 15 · CMP-03: 31 · COM-04b: 16 · CON-02: 16 · COM-04c: 14 · COM-05a1: 10 · CMP-04: 44 · COM-05a2: 14 · COM-05b: 22 · COM-06a: 15 · CMP-05: 24 · PRD-05: 28 · CMP-06: 27 · COM-06b: 14 · COM-07a: 19 · COM-07b: 17 · COM-08a: 18 · CMP-07: 15 · COM-08b: 16 · USR-07: 41 · CON-05: 28 · IOT-08a: 20 · IOT-08b: 26

## Esperas y bloqueos

- UI-22 (Ayuda y Política de privacidad): bloqueada hasta que el equipo escriba el contenido.
- QA-08: bloqueada (lista por archivo del experimento, paso 0).
