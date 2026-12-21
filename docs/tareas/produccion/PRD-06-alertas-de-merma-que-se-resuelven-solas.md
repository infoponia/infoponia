# PRD-06 · Alertas de merma que se resuelven solas (plantas comprometidas y umbral de merma)

Estado: pendiente | App: produccion (y las llamadas de comercial que reevalúan la alerta) | Rama: feature/prd-06-alertas-de-merma | Ronda: «Rediseño 1» (D-01-ui)

Depende de: el lote 0 en `main` (PROD-REG-MRM actualizado y MD-114 en `docs/modelo/maestros.md`). No depende de las tareas de interfaz;
no va en paralelo con UI-17d ni UI-17f (tocan las mismas apps).

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo
que necesitás no está en «Leer», frená (L9).

**Cambio rojo aprobado** (D-01-ui, punto 11; decidido por el estudiante el 12/12/2026): toca servicios, reglas y el registro de un tipo de
alerta, más una migración de datos. Sigue el «Orden en servicios» de `.claude/rules/pruebas.md`: primero todas las pruebas de las reglas,
que fallan, y frená para que el estudiante las revise.

**Qué resuelve.** Hallazgo 17 de la línea de base del rediseño. Las dos alertas que crea Registrar Merma son alertas de evento
(`produccion/servicios/mermas.py`, `_alerta_de_umbral` y `_alerta_por_reservas_de_cosecha`, con `crear_alerta_de_evento`), y nada las
resuelve: `resolver_alerta` solo se llama desde reclamos, resoluciones, atención de quejas y solicitudes, y la ficha de la alerta no tiene
botón. Quedan activas para siempre en la campana. En la demo, «L-2 tiene 50 plantas y 170 reservadas para cosechas: OT-0011, OT-0014,
OT-0015» siguió activa después de concretar OT-0014 y OT-0015.

## Casos de uso incluidos

| Código | Caso de uso | Extracto | Qué cambia |
|---|---|---|---|
| PROD-REG-MRM | Registrar Merma | docs/casos_de_uso/produccion/merma.md | Postcondiciones k y l, extensiones 10a y 10b (lote 0) |
| PROD-CNC-CSC, PROD-MOD-CSC | Concretar y Modificar Cosecha | docs/casos_de_uso/produccion/cosecha.md | Postcondición nueva: se reevalúa la alerta (sección «Actualización del 17/12/2026» al final del archivo) |
| PROD-CNL-ORD | Cancelar Orden (también la cancelación de una cosecha) | docs/casos_de_uso/produccion/cancelar_orden.md | Ídem |
| PROD-CNC-TRN | Concretar Transición | docs/casos_de_uso/produccion/transicion.md | Ídem |
| COM-DCD-FLT | Decidir Faltante | docs/casos_de_uso/comercial/faltante.md | Ídem |

## Leer

- Decisiones: **D-01-ui** (punto 11), D-40 (orden de los bloqueos de las alertas), D-41, D-42, D-43, D-59, D-62 (orígenes de alertas), D-92.
- Modelo: `docs/modelo/maestros.md` («Resolución automática» y «Alertas de la merma (MD-114)»), `docs/modelo/produccion.md` (`Lote`,
  `AlertaDeMerma`).
- Casos de uso: los de la tabla, solo las partes nombradas, y en `merma.md` la regla 15 de 8.8, sus dos condiciones y la extensión 10a.
- API y patrones: `docs/api/alertas.md` (alertas de estado: `asegurar_alerta_de_estado`, `resolver_alerta_de_estado` y la clave),
  `docs/patrones/bloqueos.md` y `docs/patrones/datos_de_migracion.md`.
- Código a leer:
  - `produccion/servicios/mermas.py` (las dos alertas, `_alertas_de_plantas_comprometidas` y donde el lote pasa a «finalizado»);
  - `produccion/apps.py` (el registro de los tipos `produccion_merma_umbral` y `produccion_plantas_comprometidas`, con su `Clase`);
  - `maestros/alertas.py` (`Clase`, `TipoAlerta`) y `maestros/servicios/alertas.py`;
  - los servicios de los casos de uso: `produccion/servicios/cosechas.py` (`concretar_orden`, donde el lote también puede finalizar),
    `comercial/servicios/cosechas.py` (`planificar_cosecha`, `modificar_cosecha`, `concretar_cosecha`, `cancelar_cosecha` y
    `cancelar_cosecha_incluida`), `produccion/servicios/transiciones.py` (`concretar_transicion`), `produccion/servicios/ordenes.py`
    (`cancelar_orden` y `cancelar_orden_incluida`) y el servicio de Decidir Faltante en `comercial/servicios/faltantes.py`;
  - las pruebas de la merma (`produccion/tests/test_prod_reg_mrm.py`) y de cada uno de esos servicios.

## Límites

- Crea modelos: ninguno.
- Migraciones: **una de datos** en `produccion` (paso 5), sin cambios de esquema.
- Permitido fuera de `produccion`: en `comercial`, una sola llamada a la reevaluación en cada servicio de la tabla; las pruebas de esos
  servicios; `docs/api/alertas.md` y `docs/api/produccion.md` (lo nuevo de la API).
- **Comando nuevo:** `reevaluar_alertas_de_merma` (paso 6), que se corre una vez en cada base después del despliegue.
- Dependencias nuevas: ninguna.
- Fuera de alcance: un atributo nuevo en `Alerta` (MD-114 lo deja a revisar: alcanzan las reglas y las alertas de estado que ya existen) y
  la pantalla de la alerta (UI-17b).

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Pruebas de las reglas** (primero; frená para que el estudiante las revise). En `produccion/tests/test_prd06_alertas_de_merma.py`:
   - **Plantas comprometidas, condición 1:** una merma que deja lo reservado por encima de las plantas crea la alerta; una segunda merma del
     mismo lote **no** crea otra (hay una sola activa por lote) y actualiza su descripción.
   - **Condición 2:** una transición a realizar que planifica más plantas que las del lote crea la alerta.
   - **Se resuelve sola** cuando ninguna de las dos condiciones se cumple, después de cada una de estas operaciones:
     - concretar una cosecha;
     - cancelar una cosecha;
     - modificar una cosecha para reservar menos;
     - decidir un faltante;
     - concretar la transición;
     - cancelar la orden de transición;
     - registrar otra merma que no cambia nada (la alerta sigue).
   - **No se resuelve** si después de concretar una cosecha las demás siguen sin cubrir.
   - **Umbral de merma:** sigue siendo de evento; se resuelve sola cuando el lote pasa a «finalizado», tanto por una merma como por concretar
     la última cosecha. Si el lote sigue activo, la alerta sigue vigente.
   - **Bordes** (QA-05): lo reservado **igual** a las plantas no alerta; una planta más, sí; una menos, no.
   - **Resolver es siempre posible:** un invernadero inactivo no crea alertas (como hoy) pero sí deja resolverlas.
2. **El tipo pasa a alerta de estado** (`produccion/apps.py`). `produccion_plantas_comprometidas` se registra con `Clase.ESTADO`;
   `produccion_merma_umbral` sigue con `Clase.EVENTO`. Los destinatarios no cambian.
3. **La reevaluación** (`produccion/servicios/mermas.py`, `reevaluar_plantas_comprometidas(lote)`).
   - **Qué hace:** calcula las dos condiciones de la regla 15 de 8.8 con el código de hoy (`_alerta_por_reservas_de_cosecha` y la de la
     transición, sin crear nada).
   - **Si alguna se cumple,** llama a `asegurar_alerta_de_estado(invernadero, "produccion_plantas_comprometidas", clave=f"lote:{lote.pk}",
     descripcion=…)`. La descripción nombra lo que quedó sin cubrir, como hoy, en una sola alerta.
   - **Si ninguna se cumple,** llama a `resolver_alerta_de_estado` con la misma clave.
   - **Bloqueos:** corre dentro de la transacción de quien llama y respeta el orden de bloqueos de D-40 (el invernadero antes que la alerta).
   - **Merma:** Registrar Merma deja de usar `crear_alerta_de_evento` para esta alerta y llama a la reevaluación. El enlace `AlertaDeMerma`
     se crea solo cuando la alerta es nueva, porque es uno a uno con la alerta (R089).
   - **Docstring:** «Regla 15 de 8.8 — modelo de dominio; MD-114; PROD-REG-MRM postcondición l».
4. **Quién llama a la reevaluación y quién resuelve el umbral.**
   - **Reevaluación:** cada servicio de la tabla llama a `reevaluar_plantas_comprometidas` con cada lote cuyas reservas o plantas cambió,
     al final de su transacción:
     - `concretar_orden` y `concretar_cosecha`;
     - `modificar_cosecha`, `cancelar_cosecha` y `cancelar_cosecha_incluida`;
     - el servicio de Decidir Faltante;
     - `concretar_transicion`;
     - `cancelar_orden` y `cancelar_orden_incluida`, si la orden es una transición o una cosecha.

     `comercial` la importa de `produccion` (nivel menor: A1 lo permite).
   - **Umbral:** donde el lote pasa a «finalizado» (`mermas.py` y `produccion/servicios/cosechas.py`), se resuelven las alertas
     `produccion_merma_umbral` activas de ese lote, encontradas por `AlertaDeMerma`, con `resolver_alerta`.
   - **Docstrings:** citan la postcondición nueva de su caso de uso.
   - **Pruebas:** las del paso 1 pasan. Corré **todas** las de cada servicio tocado y las de concurrencia de la merma
     (`test_merma_concurrencia.py`, `@tag("concurrencia")`).
5. **Migración de datos** (`produccion`, sin esquema; `docs/patrones/datos_de_migracion.md`). Para las alertas que ya existen:
   - **Plantas comprometidas:** las activas que tienen `AlertaDeMerma` quedan en una sola por lote. Se toma la más nueva de cada lote, se le
     pone `clave_estado = "lote:<id>"`, y las demás de ese lote pasan a «resuelta» con la fecha de hoy.
   - **Umbral:** las activas de lotes ya «finalizados» pasan a «resuelta».
   - **Sin vuelta atrás:** la migración no tiene reversa (`RunPython.noop` y una nota).
   - **Prueba de migración** (`@tag("migracion")`): con tres alertas del mismo lote queda una activa con su clave; el umbral de un lote
     finalizado queda resuelto.
6. **Comando `reevaluar_alertas_de_merma`** (`produccion/management/commands/`).
   - **Qué hace:** recorre los lotes activos que tienen la alerta de plantas comprometidas activa y llama a la reevaluación, cada uno en su
     transacción.
   - **Para qué:** resuelve las que ya no corresponden, como la de L-2 en la demo. Se corre una vez en cada base después del despliegue y
     se anota en «Antes de operar en producción» de `docs/estado.md` (al cerrar, M3).
   - **Pruebas:** con un lote cuya condición ya no se cumple, la resuelve; con uno que sí, la deja; correrlo dos veces no cambia nada.
7. **Documentación de la API.** `docs/api/alertas.md` suma que `produccion_plantas_comprometidas` es de estado, con clave `lote:<id>`, y quién
   la reevalúa. `docs/api/produccion.md` suma `reevaluar_plantas_comprometidas` y quién la llama.
8. **Recorrido** (`produccion/tests/test_recorrido_prd06.py`, D-96), con la demo:
   - el Capataz registra una merma en L-2 que deja cosechas sin cubrir y el Agrónomo ve la alerta;
   - se concreta una cosecha y la alerta sigue (faltan otras);
   - se cancela la última que no se cubría y la alerta pasa a resuelta;
   - una merma que deja L-1 sin plantas resuelve su alerta de umbral.
9. Red de pantallas entera, comando de pruebas y M1 a M4 (con la decisión «sin número» si hiciera falta: no debería).

## Hecho cuando

- La alerta de plantas comprometidas es de estado, hay una sola por lote, se reevalúa después de cada operación de la tabla y se resuelve sola.
- La alerta de umbral se resuelve sola cuando el lote termina.
- Las alertas viejas quedan ordenadas por la migración y por el comando.
- Pruebas: `produccion/tests/test_prd06_alertas_de_merma.py`, la de la migración, la del comando, las de cada servicio (corridas) y
  `produccion/tests/test_recorrido_prd06.py`.
- Comando de pruebas: `python manage.py test produccion.tests comercial.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`,
  más `python manage.py test produccion.tests.test_merma_concurrencia --tag concurrencia` y la de migración con `--tag migracion`.

## Verificación a mano (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code escribe los pasos para el estudiante, con mucho detalle (D-96): con la demo, provocar la alerta de L-2 (valores
concretos), mirarla en la campana, concretar y cancelar cosechas y verla resolverse; correr `reevaluar_alertas_de_merma` contra la base de la
demo y ver qué cambia; después del despliegue, correrlo en producción (cómo, desde la máquina del estudiante, D-108). Antes de los pasos van
las tres listas: Verifiqué, Lo cubre una prueba y No pude verificar. -->

## Cierre (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code suma los servicios que llaman a la reevaluación, las pruebas actualizadas y lo que quedó distinto. -->
