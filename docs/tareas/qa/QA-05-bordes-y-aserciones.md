# QA-05 · Bordes sin prueba, un segundo caso en dinero y stock, y aserciones que faltan

Estado: pendiente | App: contabilidad, produccion, inventario, compras, comercial, maestros (solo pruebas) | Rama: feature/qa-05-bordes-y-aserciones | Ronda: «QA 1» (D-NN-qa)

Depende de: QA-01 (para no mezclar con la etiqueta de migración). Si no está en `main`, frená.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo que necesitás no está en «Leer», frená (L9).

**Qué resuelve.** Hallazgos H-08, H-11 y H-06. Es una tarea **solo de pruebas**: si una prueba nueva encuentra un error real en el código, frená y avisá, no lo arregles acá.

- **H-08.** Dos errores introducidos a mano sobrevivieron: (1) `contabilidad/servicios/ejercicios.py` (~línea 167, función interna `necesita_apertura` de la simulación del libro): el informe cambió `hoy > abierto["cierre"]` por `>=` y ninguna prueba lo notó; la comprobación real (`_necesita_apertura`, ~línea 261) sí está probada. (2) `produccion/servicios/siembras.py` (~línea 917, `_partes_de_salida`): `cantidad >= disponibles[lote_id]` cambiado a `>` y nadie lo notó (un lote que queda exactamente en cero con faltante se descontaría de otro lote). Las líneas son del commit `ef9216d`; verificá que sigan donde dice el informe.
- **H-11.** De los 19 errores detectados, 10 los detectó una sola prueba (borde de importe negativo de −$1 en `asientos.py`, vencimiento del ejercicio en la apertura real, descuento de $1 más que el stock en `stock.py`, cantidad cero en `stock.py`, entrega ya saldada en `cobranza.py`, día límite de vencimiento en `vencimientos.py`, merma de 1 unidad de más y de cantidad cero en `mermas.py`, descuento de 1 de más en `camara.py`, máximo de sensor con igualdad en `iot/servicios/lecturas.py`).
- **H-06.** Unas 240 pruebas no tienen aserción directa; de 5 revisadas, 2 no comprueban lo que su nombre promete, por ejemplo `test_regla_4_cambiar_solo_el_nombre_no_advierte` (`maestros/tests/test_prod_mod_sct.py`).

## Casos de uso incluidos

Ninguno nuevo (se prueban reglas de casos de uso existentes: CON-ABR-EJE o el que corresponda a `ejercicios.py`, PROD-REG-… de `siembras.py`, etc.; citá el que ya figura en el docstring de las pruebas vecinas).

## Leer

- Hallazgos: `docs/informes/informe_qa_2026-11-27.md` (H-06, H-08, H-11 y la tabla «Pruebas de mutación»).
- Código a leer: los servicios nombrados y las pruebas vecinas a cada borde (para imitar nombres y fábricas).
- Reglas: .claude/rules/pruebas.md (nombres, docstring con la fuente exacta; **nunca borres ni debilites una prueba existente**).

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Dependencias nuevas: ninguna. **Código de producción: no se toca**, salvo el cambio temporal del paso 2 de cada grupo, que se revierte.
- Permitido tocar: archivos de `*/tests/` de las apps nombradas (pruebas nuevas en archivos nuevos `test_qa_bordes_<app>.py`, o agregadas al final del archivo de pruebas del caso de uso; nunca modificar una prueba existente, salvo **agregarle** una aserción en el grupo H-06).
- Fuera de alcance: los hallazgos no mencionados; reorganizar pruebas.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **H-08, una prueba por borde.** (1) El día exacto de cierre del ejercicio, en el resumen/simulación del libro: con `hoy` igual a la fecha de cierre, el ejercicio sigue abierto (no necesita apertura); con `hoy` un día después, sí. (2) El consumo exacto de un lote con faltante: el lote que queda en cero absorbe el faltante y no se descuenta de otro lote. **Demostralo:** hacé el cambio del error en el código (`>=` por `>` en el caso (2), `>` por `>=` en el (1)), corré la prueba nueva y mostrá que **falla**; revertí y mostrá con `git diff` que el código quedó igual.
2. **H-11, segundo caso.** Para los bordes de dinero y stock (asiento de −$1, descuento de $1 más que el lote, cantidad cero, entrega saldada, merma de 1 de más y cero, cámara), agregá una **segunda prueba que llegue por otro camino** (por ejemplo, por la vista en vez del servicio, o desde otro servicio que lo llama, o con otro valor límite: $0,01 de más), con nombre y docstring según `.claude/rules/pruebas.md`. Mismo método de demostración que en el paso 1, **de uno por vez y revirtiendo cada cambio**. Si un borde ya tiene dos pruebas independientes, decilo y salteálo.
3. **H-06, aserciones.** Buscá con Grep las pruebas llamadas `*no_advierte*`, `*no_hace_nada*`, `*no_bloquea*`, `*sin_efecto*` y las que no tienen ninguna aserción (un script temporal fuera del repo con `ast` que cuente `assert*` y `with self.assertRaises`; no lo subas). **Agregá** la aserción del resultado donde falte (por ejemplo, que el resultado no traiga advertencias). No cambies lo que la prueba ya comprueba. Si agregar la aserción hace fallar la prueba, frená y mostralo: puede ser un error real.
4. **Lista.** En el «Cierre», la lista de las pruebas sin aserción directa que **no** tocaste, con una línea por cada una, para que el estudiante decida.

## Hecho cuando

- Cada borde de H-08 tiene su prueba, que falla con el error introducido y pasa con el código real.
- Cada borde de dinero y stock de H-11 tiene al menos dos pruebas distintas, o está anotado por qué no.
- Las pruebas llamadas «no_advierte», «no_hace_nada», «no_bloquea» comprueban su resultado.
- El `git diff` del código de producción está vacío.
- Comando de pruebas: `python manage.py test contabilidad.tests produccion.tests inventario.tests compras.tests comercial.tests maestros.tests iot.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion` (es largo: corré primero solo los módulos tocados; esta línea la corre el CI en el PR).

## Verificación a mano

Esta tarea es **solo de pruebas**: no tiene pantallas ni formularios, así que **no lleva paso de «navegador real»** ni datos que crear a mano. No hace falta `runserver`.

**Antes de empezar.** Abrí PowerShell en la carpeta del proyecto con el entorno virtual activo (`.venv\Scripts\Activate.ps1`). Las pruebas usan la base `test_infoponia`, que Django crea y descarta sola; tu base de desarrollo no se toca. Si otra sesión está corriendo pruebas al mismo tiempo, esperá a que termine (comparten `test_infoponia`).

1. **Que no se tocó código de producción.** Corré `git status --short` y `git diff --stat`. Tiene que verse solo archivos de `*/tests/`: cuatro archivos nuevos `test_qa_bordes_<app>.py` (contabilidad, produccion, inventario, comercial) y siete modificados (`comercial/tests/test_clientes_vistas.py`, `comercial/tests/test_com_fin_rut.py`, `compras/tests/test_cmp_baj_prv.py`, `contabilidad/tests/test_con_reg_asi.py`, `iot/tests/test_iot_cnl_cmd.py`, `maestros/tests/test_extensiones_sectores.py`, `maestros/tests/test_prod_mod_sct.py`). Ninguna ruta de `*/servicios/`, `*/models.py` ni `config/`. *(No lo cubre una prueba: es lo único que lo comprueba.)*
2. **Que las pruebas pasan.** Corré `python manage.py test contabilidad.tests.test_qa_bordes_contabilidad produccion.tests.test_qa_bordes_produccion inventario.tests.test_qa_bordes_inventario comercial.tests.test_qa_bordes_comercial maestros.tests.test_prod_mod_sct maestros.tests.test_extensiones_sectores contabilidad.tests.test_con_reg_asi compras.tests.test_cmp_baj_prv comercial.tests.test_clientes_vistas comercial.tests.test_com_fin_rut iot.tests.test_iot_cnl_cmd --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`. Tiene que terminar con `Ran 254 tests` y `OK`.
3. **Repetí una demostración de H-08 con tus manos (la del ejercicio).** Abrí `contabilidad/servicios/ejercicios.py`, línea 167, y cambiá `hoy > abierto["cierre"]` por `hoy >= abierto["cierre"]`. Corré, **sin `--parallel`**, `python manage.py test contabilidad.tests.test_qa_bordes_contabilidad.ConRegAsiBordesTests --keepdb`. Tienen que **fallar dos pruebas**: `…el_dia_exacto_de_cierre_el_ejercicio_sigue_abierto_en_el_resumen` (dice que esperaba `ABIERTO` y vino `EN_CIERRE`) y `…el_resumen_del_contraasiento_va_al_ejercicio_abierto`. Las otras dos (un día antes y un día después) siguen pasando. Deshacé el cambio y confirmá con `git diff -- contabilidad/servicios/ejercicios.py`: tiene que salir vacío.
4. **Repetí la otra demostración de H-08 (el lote en cero).** En `produccion/servicios/siembras.py`, línea 917, cambiá `cantidad >= disponibles[lote_id]` por `cantidad > disponibles[lote_id]`. Corré `python manage.py test produccion.tests.test_qa_bordes_produccion.ProdCncSmbBordesTests --keepdb`. Tienen que **fallar las dos pruebas**, con un mensaje como `Decimal('0.000') != Decimal('10')` (el otro lote perdió su stock). Deshacé y confirmá con `git diff -- produccion/servicios/siembras.py`: vacío.
5. **Probá una de H-11 a elección.** Por ejemplo, en `produccion/servicios/mermas.py`, línea 78, cambiá `<= lote.cantidad_actual` por `<= lote.cantidad_actual + 1` y corré `python manage.py test produccion.tests.test_qa_bordes_produccion.MermaDeLoteBordesTests --keepdb`. Falla una prueba, como `ERROR` (no como `FAIL`: sin la barrera, la restricción de la base lanza `IntegrityError` en vez del error esperado). Deshacé y confirmá con `git diff` vacío.
6. **Revisá lo que decide el estudiante.** Leé en el «Cierre» la lista de las 20 pruebas sin aserción que no se tocaron y los bordes de H-11 que quedaron fuera, y decidí cuáles pasan a una tarea (propuesta para `docs/temas_abiertos.md`).

*Qué cubre ya una prueba:* los pasos 2 a 5 los ejecuta el CI en el PR (los de mutación no: son demostraciones). No hay roles, estados ni sin JavaScript/celular que probar.

## Cierre

**Qué se hizo.** Solo pruebas, sin tocar código de producción, modelos, migraciones ni dependencias.

- **H-08 (paso 1).** Las líneas del informe seguían donde decía (`ejercicios.py:167` y `:261`, `siembras.py:917`; ningún commit las tocó desde `ef9216d`).
  - `contabilidad/tests/test_qa_bordes_contabilidad.py`, `ConRegAsiBordesTests` (4 pruebas): el último día del ejercicio abierto en el resumen del asiento manual (límite, un día antes, un día después) y en el resumen del contraasiento.
  - `produccion/tests/test_qa_bordes_produccion.py`, `ProdCncSmbBordesTests` (2 pruebas): el lote que queda justo en cero con faltante lleva el resto y no se descuenta otro lote, por FEFO con un lote vencido (extensión 19b) y por lotes elegidos a mano (17b).
- **H-11 (paso 2).** Una segunda prueba por otro camino o con otro valor límite:

| Borde | Segunda prueba |
| --- | --- |
| Importe negativo, asiento automático (`asientos.py:40`) | `AsientoAutomaticoBordesTests`: −$0,01 en la línea del haber |
| Corrección de stock, 1 de más (`stock.py:413`) | `SalidaPorCorreccionBordesTests`: insumo en kg, lote con 7,500; 7,501 se rechaza, 7,499 y 0,001 se admiten |
| Corrección de stock, cero (`stock.py:411`) | La misma clase: 0,000 se rechaza y 0,001 se admite |
| Entrega saldada (`cobranza.py:550`) | `ComRegCbrBordesTests`: por `resumen_de_cobro` (el otro llamador) y con $ 0,01 pendiente |
| Merma de lote, 1 de más y cero (`mermas.py:78`) | `MermaDeLoteBordesTests`: lote con una merma previa (7 plantas, merma de 8) y lote de una planta (merma de 0) |
| Cámara, 1 de más (`camara.py:101` y `:181`) | `CamaraBordesTests`: partida usada en parte (6 de 10), merma de 7 y egreso de 7 |

  - **Se salteó** el importe de −$1 del asiento **manual**: ya tiene dos pruebas independientes (`test_con_reg_asi.py` y `test_con_ini_eje.py`).
  - **Quedaron fuera** el día límite de `inventario/servicios/vencimientos.py` y el máximo con igualdad de `iot/servicios/lecturas.py`, por indicación (van a `docs/temas_abiertos.md`).
  - En corrección, merma y cámara los llamadores rechazan antes de llegar a la línea del borde, así que el segundo camino es otra llamada directa al servicio con otro escenario; no se puede ir por la vista.
- **H-06 (paso 3).** Se **agregó** la aserción del resultado en 10 pruebas, sin cambiar lo que ya comprobaban:
  - `maestros/tests/test_prod_mod_sct.py`: `test_regla_4_no_advierte_si_queda_otro_sector_activo_del_tipo_anterior`, `test_regla_4_un_sector_fuera_de_servicio_que_cambia_de_tipo_no_advierte` y `test_regla_4_cambiar_solo_el_nombre_no_advierte`;
  - `maestros/tests/test_extensiones_sectores.py`: las dos `…_sin_registrantes_no_hace_nada` (devuelven `None` y no tocan el sector);
  - `contabilidad/tests/test_con_reg_asi.py`: `test_regla_el_resumen_no_bloquea_el_ejercicio` (`assert_not_called`);
  - `compras/tests/test_cmp_baj_prv.py`: `test_regla_5_tener_pedidos_en_cotizacion_no_bloquea_la_baja` (el proveedor quedó «inactivo»);
  - `comercial/tests/test_clientes_vistas.py`: `test_regla_1_con_pendientes_los_lista_y_no_bloquea` (el cliente quedó «inactivo»);
  - `comercial/tests/test_com_fin_rut.py`: `test_regla_1_la_pendiente_de_otro_transportista_no_impide_finalizar` (la ruta quedó finalizada);
  - `iot/tests/test_iot_cnl_cmd.py`: `test_regla_2_justo_al_vencer_el_intento_ya_se_cancela` (0 s para cancelar y comando «cancelado»), agregada por indicación del estudiante.
  - Ninguna aserción nueva hizo fallar su prueba: no apareció ningún error real.
  - Las demás pruebas con «no_advierte», «no_hace_nada», «no_bloquea» o «sin_efecto» en el nombre ya comprobaban su resultado y no se tocaron.
  - Archivos de pruebas existentes tocados: solo se **agregaron** líneas, salvo que en las dos de `test_extensiones_sectores.py` y en la de `test_con_reg_asi.py` se cambió la línea de la llamada para guardar el resultado (`resultado = …`, `… as bloquear`); lo que comprobaban sigue igual.

**Comando de pruebas (M1).** Corrí solo los módulos tocados, como pide `.claude/rules/pruebas.md` (la línea larga de la tarea la corre el CI en el PR):

```
python manage.py test contabilidad.tests.test_qa_bordes_contabilidad produccion.tests.test_qa_bordes_produccion inventario.tests.test_qa_bordes_inventario comercial.tests.test_qa_bordes_comercial maestros.tests.test_prod_mod_sct maestros.tests.test_extensiones_sectores contabilidad.tests.test_con_reg_asi compras.tests.test_cmp_baj_prv comercial.tests.test_clientes_vistas comercial.tests.test_com_fin_rut iot.tests.test_iot_cnl_cmd --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion
Ran 254 tests in 12.154s — OK
```

**Decisiones.** Ninguna nueva: rige D-NN-qa (puntos 8 y 1). **Pantallas: lo que se corrigió del prototipo:** no hay pantallas. **Base local de desarrollo:** no se borró ni se tocó nada; solo se usó `test_infoponia` con `--keepdb`.

**Verifiqué:**
- Las 10 demostraciones de mutación, de a una, con su diff vacío al revertir (las 2 de H-08 y las 8 de H-11). Con el error puesto: `ejercicios.py:167` (`>` por `>=`) falla 2 pruebas; `siembras.py:917` (`>=` por `>`) falla 2; `asientos.py:40` (`< 0` por `< -1`) falla 1; `stock.py:413` (`+ 1`) 1; `stock.py:411` (`< 0`) 1; `cobranza.py:550` (`< 0`) 1; `mermas.py:78` (`+ 1`) 1 y (`0 <=`) 1; `camara.py:101` (`+ 1`) 1 y `:181` (`+ 1`) 1. Un `git diff` de cada archivo de producción quedó vacío después de cada una; el `git diff --stat` final solo muestra archivos de `*/tests/`.
- Las 254 pruebas de los módulos tocados pasan con el código real.
- El conteo con `ast` (script temporal fuera del repo): pruebas sin aserción ni siquiera a través de un ayudante, **28 antes, 20 después**.
- No hay recorrido, migración ni `sqlmigrate`: la tarea no tiene flujos de usuario, modelos ni migraciones.

**Lo cubre una prueba:** cada borde de H-08 y H-11 de la tabla de arriba, con los nombres de las clases `…BordesTests` de los cuatro archivos `test_qa_bordes_<app>.py`.

**No pude verificar:**
- El error **exacto** que metió el informe en cada mutación: el informe lo describe y yo lo reproduje a partir de la descripción y del código. En las de «uno de más» uso `+ 1`, que no tiene por qué ser idéntico.
- Que las 10 aserciones nuevas de H-06 muerdan: no hice demostración de mutación para ellas (la tarea la pide solo para los pasos 1 y 2). En la de iot no hay un error realista que la prueba vieja deje pasar y la nueva no (la función es aritmética y la excepción de `cancelar` ya lo detectaba): agrega el resultado explícito, no más sensibilidad.
- Con `--parallel`, el ejecutor se cae en el primer fallo (`cannot pickle 'traceback' object`, falta `tblib`, que no se puede agregar): por eso las demostraciones corrieron **sin `--parallel`**, con `--keepdb`. Es una desviación de `.claude/rules/pruebas.md`, necesaria para ver todos los fallos.
- Que mi base de pruebas sea distinta de la de la otra sesión (QA-02b): no pude comprobarlo (no leo `.env`); antes de cada corrida verifiqué que no hubiera otro `manage.py` de Python en marcha.
- La línea larga de la tarea (todas las apps): la corre el CI en el PR.

**Las pruebas sin aserción directa que no toqué** (20; ni siquiera delegan en un ayudante que asierte). Una por línea, para que el estudiante decida:

1. `contabilidad/tests/test_modelos.py:75` `test_regla_cierre_igual_al_inicio_es_valido`: crea el ejercicio y no mira nada; la excepción es la aserción (borde de `>=` del modelo).
2. `contabilidad/tests/test_modelos.py:97` `test_regla_contador_vacio_vale_en_cualquier_estado`: solo crea el ejercicio «cerrado».
3. `contabilidad/tests/test_modelos.py:132` `test_regla_el_mismo_numero_vale_en_otro_ejercicio`: crea dos asientos con el mismo número.
4. `produccion/tests/test_modelos_cosecha_camara.py:101` `test_regla_los_dos_tipos_de_contrato_son_validos_sin_lote_etapa_ni_cosecha`: crea las dos bitácoras.
5. `inventario/tests/test_comando_revisar_vencimientos.py:83` `test_sin_fallas_no_levanta_error`: solo corre el comando.
6. `inventario/tests/test_modelos_inventario.py:277` `test_regla_8_19_cada_tipo_no_viola`: crea los seis tipos de movimiento.
7. `comercial/tests/test_modelos_cobranza.py:242` `test_sin_cobros_ni_mora_pasa`: solo llama a `verificar_invariantes_de_cobros()` (que lanza si falla).
8. `comercial/tests/test_modelos_cobranza.py:413` `test_un_pago_anulado_con_su_anulacion_pasa`: ídem.
9. `comercial/tests/test_modelos_suministros.py:135` `test_regla_el_motivo_de_la_rescision_esta_en_su_lista`: usa `no_viola` (un `transaction.atomic()`, sin aserción propia).
10. `comercial/tests/test_modelos_suministros.py:211` `test_regla_el_mismo_par_en_otro_contrato_se_admite`: ídem.
11. `comercial/tests/test_modelos_suministros.py:309` `test_regla_d63_el_vinculo_de_un_periodo_lleva_detalle_fecha_y_cantidad`: ídem.
12. `iot/tests/test_comando_revision_iot.py:130` `test_regla_comando_sin_fallos_termina_sin_error`: solo corre el comando.
13. `iot/tests/test_iot_alt_tac.py:202` `test_d80_con_unidad_porcentaje_el_rango_va_de_0_a_100`: da de alta tres tipos de actuador, sin mirar que existan.
14. `iot/tests/test_iot_baj_hdw.py:207` `test_precondicion_e_una_regla_inactiva_no_impide_la_baja`: no mira que los equipos queden dados de baja.
15. `iot/tests/test_iot_cnl_cmd.py:203` `test_regla_4_el_actuador_queda_libre_para_otro_comando`: cancela y crea otro comando, sin mirar el estado del actuador.
16. `iot/tests/test_modelos_iot.py:172` `test_r068_un_sistema_inactivo_no_impide_registrar_otro`: crea tres sistemas.
17. `iot/tests/test_modelos_iot.py:207` `test_md100_el_identificador_puede_repetirse_en_otro_sistema`: crea dos sensores.
18. `iot/tests/test_modelos_iot.py:212` `test_md100_un_equipo_dado_de_baja_no_impide_el_reemplazo`: crea cuatro sensores.
19. `iot/tests/test_modelos_iot.py:424` `test_md105_los_comandos_resueltos_no_cuentan_como_pendientes`: crea los comandos.
20. `iot/tests/test_modelos_iot.py:663` `test_md112_los_extremos_del_dominio_valen`: hace los `update`.

  Otras 408 pruebas no tienen un `assert` literal pero delegan en un ayudante del mismo archivo que sí asierta (`viola`, `rechazo`, `sin_cambios`, `concretada`…); no se listan una por una.

**Bordes que encontré y no cubrí (para `docs/temas_abiertos.md`):**
- El día límite de `inventario/servicios/vencimientos.py` y el máximo con igualdad de `iot/servicios/lecturas.py` (H-11, fuera por indicación).
- La cantidad cero de `produccion/servicios/camara.py::egresar_de_partida` (`cantidad < 1`, línea 179) no tiene ninguna prueba. No está en el informe, así que no la cubrí.
