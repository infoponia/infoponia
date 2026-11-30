# QA-02b · El orden alfabético de los nombres no depende de la base

Estado: pendiente | App: maestros (servicios) y core (un ayudante) | Rama: feature/qa-02b-orden-de-nombres | Ronda: «QA 1» (D-NN-qa)

Depende de: **comprobación A del estudiante** (`PASOS_manuales.md`: Neon ofrece la colación `und-x-icu`). Si no la hiciste, frená y pedila (L9). **Va antes de QA-02.**

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo que necesitás no está en «Leer», frená (L9).

**Qué resuelve.** Hallazgo H-01 del informe. Neon crea las bases con orden `C.UTF-8`: ahí las letras con acento van después de todas las ASCII y «Ana Álvarez» queda después de «Marcos vera». Dos pruebas fallaron en una base con ese orden:

- `test_regla_5_los_transportistas_van_por_apellido_y_nombre` (`maestros/tests/test_prod_cns_inv.py`; servicio `maestros/servicios/invernaderos.py`, `seccion_de_inicio`).
- `test_regla_8_ofrece_los_activos_sin_invernadero_y_los_de_otros_con_su_invernadero` (`maestros/tests/test_prod_mod_inv_transportistas.py`; servicio `maestros/servicios/transportistas.py`, `candidatos`).

No es solo un problema del CI: **en producción las listas ya salen así**. El código ordena con `Lower(...)` en la base («el orden lo hace la base», comentario de `candidatos`), y `Lower` no cambia el orden entre acentuadas y no acentuadas bajo `C.UTF-8`.

## Casos de uso incluidos

| Código | Caso de uso | Extracto | Marcas |
|---|---|---|---|
| PROD-CNS-INV | Consultar invernaderos (regla 5, transportistas) | docs/casos_de_uso/maestros/ | — |
| PROD-MOD-INV | Modificar invernadero (regla 8, candidatos) | docs/casos_de_uso/maestros/ | — |

(Buscá el archivo exacto con Grep por el código; si el extracto no está, frená, L9.)

## Leer

- Hallazgo: `docs/informes/informe_qa_2026-11-27.md` (H-01) y D-NN-qa (puntos 3 y 4).
- Código a leer: `maestros/servicios/transportistas.py` (`candidatos`), `maestros/servicios/invernaderos.py` (`seccion_de_inicio` y `Invernadero.transportistas`), las dos pruebas de arriba y `docs/patrones/` solo si algo de ahí aplica.
- Reglas: .claude/rules/pruebas.md.

## Límites

- Crea modelos: ninguno. Migraciones: **ninguna** (la colación `und-x-icu` ya viene con PostgreSQL con ICU; no se crea).
- Archivo nuevo: `core/orden.py` con un ayudante, por ejemplo `por_texto(campo)`, que devuelve `Collate(campo, "und-x-icu")` (`django.db.models.functions.Collate`). Docstring con el motivo y la cita a D-NN-qa punto 4.
- Permitido tocar: los dos servicios de arriba (solo el `order_by`), el ayudante, y las pruebas de abajo.
- Dependencias nuevas: ninguna.
- Fuera de alcance: las demás ordenaciones por nombre del sistema (unas 44 `order_by` con `Lower`): **no se cambian**; se inventarían en el paso 3. No cambiar CI (eso es QA-02).

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Pruebas primero (`.claude/rules/pruebas.md`, «Orden en servicios»).** Un archivo nuevo `maestros/tests/test_qa_orden_de_nombres.py` con pruebas del ayudante y de las dos listas, con los nombres de las dos pruebas existentes más casos nuevos: «Álvarez» entre «Alonso» y «Benítez»; «Ñandú» después de «Núñez» y antes de «Ortiz»; mayúsculas y minúsculas mezcladas («vera» y «Vera»); el desempate por `pk`. Corrélas y mostrá cuáles fallan hoy; esperá la revisión del estudiante. **Las pruebas existentes no se tocan.** Mientras tu base de pruebas local use otro orden (por ejemplo `es_AR` o `en_US`), las nuevas pueden pasar antes del cambio: decilo en el informe, no lo escondas; el CI de QA-02 es la prueba real.
2. **Ayudante y servicios.** Creá `core/orden.py` y usalo en `candidatos` y en la lista de transportistas de `seccion_de_inicio` (y en `Invernadero.transportistas` si es lo que arma esa lista), sin cambiar nada más del orden (sin invernadero primero, después por invernadero, apellido, nombre y `pk`). — pruebas: las dos existentes y las nuevas.
3. **Inventario (solo informar).** Listá en el «Cierre» las demás `order_by` por nombre (apellido, nombre, razón social, nombre de insumo, etc.) y cuáles tienen una prueba que fijaría un orden con acentos. Proponé para `docs/temas_abiertos.md` una entrada «Orden de nombres con acentos fuera de transportistas». No las cambies.
4. **Si la colación no existe.** Si al correr la consulta de `PASOS_manuales.md` el estudiante te dijo que `und-x-icu` **no** está en Neon, frená: el plan B de D-NN-qa (punto 4) es una clave de ordenamiento en Python (sin acentos, `casefold()`), solo para las listas de transportistas; pedí confirmación antes de hacerlo.

## Hecho cuando

- Las dos pruebas de transportistas pasan sin cambios en ellas, y las nuevas también.
- Un único ayudante `core/orden.py`, usado solo en las dos listas.
- Sin migraciones ni dependencias nuevas.
- Comando de pruebas: `python manage.py test maestros.tests core.tests.test_menu --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`.

## Verificación a mano (la completa Claude Code al cerrar)

Incluí un paso para el estudiante en Neon/Render solo después de QA-02: ver la lista de transportistas del Gerente en la demo, con un transportista de apellido con tilde.

## Cierre (la completa Claude Code al cerrar)

Incluí en «No pude verificar»: «El orden `C.UTF-8` del CI llega recién con QA-02».
