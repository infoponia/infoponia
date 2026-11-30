# QA-02b · El orden alfabético de los nombres no depende de la base

Estado: pendiente | App: maestros (servicios) y core (un ayudante) | Rama: feature/qa-02b-orden-de-nombres | Ronda: «QA 1» (D-NN-qa)

Depende de: **comprobación A del estudiante** (`PASOS_manuales.md`: Neon ofrece la colación `es-x-icu`). Si no la hiciste, frená y pedila (L9). **Va antes de QA-02.**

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

- Crea modelos: ninguno. Migraciones: **ninguna** (la colación `es-x-icu` ya viene con PostgreSQL con ICU; no se crea).
- Archivo nuevo: `core/orden.py` con un ayudante, por ejemplo `por_texto(campo)`, que devuelve `Lower(Collate(campo, "es-x-icu"))` (`django.db.models.functions.Collate`). Docstring con el motivo y la cita a D-NN-qa punto 4.
- Permitido tocar: los dos servicios de arriba (solo el `order_by`), el ayudante, y las pruebas de abajo.
- Dependencias nuevas: ninguna.
- Fuera de alcance: las demás ordenaciones por nombre del sistema (unas 44 `order_by` con `Lower`): **no se cambian**; se inventarían en el paso 3. No cambiar CI (eso es QA-02).

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Pruebas primero (`.claude/rules/pruebas.md`, «Orden en servicios»).** Un archivo nuevo `maestros/tests/test_qa_orden_de_nombres.py` con pruebas del ayudante y de las dos listas, con los nombres de las dos pruebas existentes más casos nuevos: «Álvarez» entre «Alonso» y «Benítez»; «Ñandú» después de «Núñez» y antes de «Ortiz»; mayúsculas y minúsculas mezcladas («vera» y «Vera»); el desempate por `pk`. Corrélas y mostrá cuáles fallan hoy; esperá la revisión del estudiante. **Las pruebas existentes no se tocan.** Mientras tu base de pruebas local use otro orden (por ejemplo `es_AR` o `en_US`), las nuevas pueden pasar antes del cambio: decilo en el informe, no lo escondas; el CI de QA-02 es la prueba real.
2. **Ayudante y servicios.** Creá `core/orden.py` y usalo en `candidatos` y en la lista de transportistas de `seccion_de_inicio` (y en `Invernadero.transportistas` si es lo que arma esa lista), sin cambiar nada más del orden (sin invernadero primero, después por invernadero, apellido, nombre y `pk`). — pruebas: las dos existentes y las nuevas.
3. **Inventario (solo informar).** Listá en el «Cierre» las demás `order_by` por nombre (apellido, nombre, razón social, nombre de insumo, etc.) y cuáles tienen una prueba que fijaría un orden con acentos. Proponé para `docs/temas_abiertos.md` una entrada «Orden de nombres con acentos fuera de transportistas». No las cambies.
4. **Si la colación no existe.** Si al correr la consulta de `PASOS_manuales.md` el estudiante te dijo que `es-x-icu` **no** está en Neon, frená: el plan B de D-NN-qa (punto 4) es una clave de ordenamiento en Python (sin acentos, `casefold()`), solo para las listas de transportistas; pedí confirmación antes de hacerlo.

## Hecho cuando

- Las dos pruebas de transportistas pasan sin cambios en ellas, y las nuevas también.
- Un único ayudante `core/orden.py`, usado solo en las dos listas.
- Sin migraciones ni dependencias nuevas.
- Comando de pruebas: `python manage.py test maestros.tests core.tests.test_menu --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`.

## Verificación a mano

Sin migración y sin pantallas nuevas: solo cambia el orden de dos listas. No hay formulario nuevo ni pantalla pública, así que no hace falta el paso de «navegador real» (D-96).

**Precondiciones.** Base de desarrollo local (`localhost:5433`) con `runserver`; un Gerente activo. No hace falta cargar nada especial: creá los datos a mano.

**Paso 1 · Datos (como Gerente, en «Usuarios»).** Creá seis transportistas activos, sin invernadero: «Rosa Ortiz», «Luis Ñandú», «Pía Núñez», «Eva Benítez», «Ana Álvarez» e «Iván Alonso». Creá además un transportista «Zoe vera» y otro «Óscar Vera».
**Paso 2 · Inicio.** Entrá al Inicio del Gerente, sección «Personal por asignar». Tienen que verse en este orden: Iván Alonso, Ana Álvarez, Eva Benítez, Pía Núñez, Luis Ñandú, Rosa Ortiz, Óscar Vera, Zoe vera. «Álvarez» no puede quedar al final; «Ñandú» va después de «Núñez» y antes de «Ortiz».
**Paso 3 · Ventana de agregar.** Creá dos invernaderos, «Ápice» y «Bosque», y un tercero, «Destino». Asigná a «Bosque» un transportista «Beto Zúñiga» y a «Ápice» uno «Alba Zapata». En la ficha de «Destino», en «Logística», abrí «Agregar transportista». Arriba tienen que estar los ocho sin invernadero, en el mismo orden del paso 2; después «Alba Zapata» (Ápice) y «Beto Zúñiga» (Bosque). «Ápice» va antes que «Bosque».
**Paso 4 · Otros roles.** Entrá como Agrónomo y abrí la misma URL de agregar transportista: da 403 (lo cubre una prueba).

Qué cubre ya una prueba: todo el orden de los pasos 2 y 3 (`maestros/tests/test_qa_orden_de_nombres.py` y `test_recorrido_orden_de_nombres.py`) y el 403 del paso 4. Lo que **no** cubre ninguna prueba local es el orden `C.UTF-8` de Neon: ese paso queda para **después de QA-02**, cuando el CI cree la base con ese orden; entonces, en la demo de Render, repetí los pasos 2 y 3 con un transportista de apellido con tilde.

## Cierre

**Qué se hizo.**
- `core/orden.py` (nuevo): `por_texto(campo)` devuelve `Lower(Collate(campo, "es-x-icu"))`.
- `maestros/servicios/invernaderos.py` (`transportistas_sin_invernadero`) y `maestros/servicios/transportistas.py` (`candidatos`): solo el `order_by` (más el import y un comentario). `Invernadero.transportistas` (`maestros/models.py`) no se tocó: es un modelo ya mergeado.
- Pruebas nuevas: `maestros/tests/test_qa_orden_de_nombres.py` (18) y `maestros/tests/test_recorrido_orden_de_nombres.py` (2). Las dos pruebas existentes no se modificaron.
- Sin migraciones (`makemigrations --check`: «No changes detected») y sin dependencias nuevas.

**Pruebas.** `python manage.py test maestros.tests core.tests.test_menu --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`: 1296 pruebas, OK. Antes del cambio, de las 18 pruebas nuevas, 6 daban error (faltaba `core/orden.py`), 2 fallaban (el SQL no pedía `es-x-icu`) y 10 pasaban, porque la base local usa el orden de Windows.

**Desviaciones respecto de lo escrito (para `docs/temas_abiertos.md`).**
1. **Colación `es-x-icu`, no `und-x-icu`.** D-NN-qa punto 4 y esta tarea dicen `und-x-icu`, pero con esa colación «Ñandú» va antes de «Núñez» (trata la ñ como una n con tilde), y la tarea pide que vaya después. Se usó `es-x-icu` (el estudiante lo confirmó el 30/11/2026; Neon ofrece las dos, PostgreSQL 17.12). Corregir el punto 4 de D-NN-qa y la mención de `und-x-icu` en «Límites» y en `.claude/rules/pruebas.md` si corresponde.
2. **El ayudante lleva `Lower`.** La tarea habla de `Collate(campo, ...)` solo; se usó `Lower(Collate(...))` para que «vera» y «Vera» sigan empatando y desempate el `pk`, como antes (el estudiante lo confirmó).
3. **Nombre de la función.** La tarea dice que `seccion_de_inicio` ordena la lista; en realidad es `transportistas_sin_invernadero`, que `seccion_de_inicio` llama.

**Inventario de las demás ordenaciones por nombre (paso 3; no se cambiaron).**
- 44 `order_by` con `Lower(...)` y 39 por campos de nombre sin `Lower` (apellido, nombre, razón social, nombre de invernadero, sector, cultivo, variedad, insumo o tipo de insumo), más 5 `ordering` en `Meta` de modelos ya mergeados y unos 15 `sorted(...)` en Python con `.lower()`. Dos ejemplos de cada grupo (el listado completo sale del Grep de `order_by` y `Lower(` por app):
  - Maestros: `Invernadero.transportistas` (`maestros/models.py`, `Lower("last_name")`, modelo mergeado), `maestros/servicios/invernaderos.py` (nombre de invernadero, 3 `order_by`), `cultivos.py`, `sectores.py`.
  - Compras: `pedidos.py`, `views_pedidos.py`, `views_ordenes.py` (invernaderos, proveedores, agrónomos, insumos).
  - Inventario: `insumos.py`, `insumos_invernadero.py`, `tipos_de_insumo.py`, `variedades.py`, `views_existencias.py`.
  - IoT: `hardware.py`, `sistemas.py`, `tipos_actuador.py`, `comandos.py`.
  - Producción, Comercial, Estadísticas y `core/servicios.py` (cuentas por apellido y nombre).
- Pruebas que fijarían un orden con acentos: hay nombres con tilde en pruebas de `inventario` (`test_variedades_lectura.py`, 6 ocurrencias), `core` (`test_usr_mod_usr.py`, `test_usr_cns_usr.py`, `test_aud_cns_reg.py`) y `maestros`; ninguna se revisó una por una (no se pidió) para saber si compara el orden. Bajo `C.UTF-8` (QA-02) pueden fallar las que sí lo comparen.
- Propuesta para `docs/temas_abiertos.md`: **«Orden de nombres con acentos fuera de transportistas»**: unas 44 + 39 ordenaciones por nombre del sistema salen en producción con las letras con acento al final (Neon, `C.UTF-8`). Decidir si se extiende `core.orden.por_texto` a las listas visibles al usuario y empezar por `Invernadero.transportistas` (modelo mergeado: necesita permiso).

**Verifiqué.**
- El recorrido `maestros/tests/test_recorrido_orden_de_nombres.py`: Gerente en el Inicio y en la ventana de agregar, con tilde, ñ y mayúsculas; Agrónomo, 403.
- `makemigrations --check`: sin cambios. No hay migración nueva, así que no hay `sqlmigrate`.
- El comando de pruebas de la tarea: 1296 OK.

**Lo cubre una prueba.** El orden de las dos listas con tilde, ñ y mayúsculas, el desempate por nombre y `pk`, que el SQL pide `es-x-icu`, y el 403 del Agrónomo.

**No pude verificar.**
- **El orden `C.UTF-8` del CI llega con QA-02.** Mi base local usa `Spanish_Argentina` (orden de Windows), que ordena bien los acentos aunque no se use ICU; por eso las pruebas de orden pasaban antes del cambio.
- Que la consulta funcione en Neon (PostgreSQL 17.12): lo confirmaste con la comprobación A, pero no la corrí contra Neon (no trabajo contra Neon).
- El paso de la demo en Render, que va después de QA-02.
