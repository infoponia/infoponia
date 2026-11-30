<!-- Copia sin cambios del informe de Agustín (27/11/2026, commit ef9216d). Es una fuente: no se edita. El estado de cada hallazgo hoy está en docs/decisiones/D-NN-qa.md y en las tareas docs/tareas/qa/. -->

# Informe QA de pruebas de InfoPonia

Nov 27, 2026 · @Agustín

## Veredicto

Las pruebas de InfoPonia son buenas: cubren el 97,4 % de las líneas y el 93,8 % de las ramas, detectaron 19 de 21 errores que introduje a propósito y las 478 pruebas de concurrencia y las 12 de migraciones pasan. Lo que falla no es cuánto código se prueba sino lo que la suite no puede ver: diferencias entre el CI y producción, pruebas que se romperán solas cuando crezca el volumen y un despliegue sin ninguna comprobación automática.

Lo primero, por orden de importancia:

1. **Arreglar la diferencia de ordenamiento entre tu base en Neon y el CI.** Dos pruebas fallaron en mi entorno por cómo se ordenan los nombres con acento y mayúsculas; tu base en Neon usa ese mismo criterio (C.UTF-8, confirmado por vos el 27/11) y el CI probablemente no (hallazgo H-01).
2. **Cambiar tres pruebas que fallarán solas** cuando un contador pase de 9999 (H-02) y etiquetar una prueba de migraciones que corre donde no debe (H-07). Son cambios de minutos.
3. **Agregar al CI lo mínimo del despliegue** (`collectstatic`, `check --deploy`) y una ruta de salud para Render (H-03 y H-04).

Cómo leer el informe: cada criterio tiene una calificación (cumple, cumple parcialmente, no cumple, no verificable) y cada hallazgo una gravedad (crítica, alta, media, baja). No encontré ningún hallazgo crítico.

## Cómo medí

Revisé la rama `main` en el commit `ef9216d` (el merge de CON-05), con una base PostgreSQL propia y descartable en mi espacio de trabajo; no toqué Neon ni Render. Corrí la suite completa en cuatro tandas:

| Corrida | Pruebas | Tiempo | Resultado |
| --- | --- | --- | --- |
| En paralelo con cobertura de ramas (sin etiquetas de concurrencia ni migraciones) | 11.399 | 567 s | 2 fallas (H-01) |
| En paralelo y en orden aleatorio (semilla 1289824290) | 11.399 | 395 s | 3 fallas (H-01 y H-02) |
| Solo concurrencia, en serie | 478 | 161 s | OK |
| Solo migraciones, en serie | 12 | 232 s | OK |

Además analicé el código y las pruebas sin ejecutarlos (11.881 pruebas en 461 archivos, unas 152.000 líneas de pruebas contra unas 75.000 de código) e introduje a mano 21 errores en servicios críticos para ver si alguna prueba los detectaba.

Los límites que importan para interpretar los números:

- Mi entorno usa Python 3.13 y PostgreSQL 16 con orden C.UTF-8. El CI y Render usan Python 3.11 y el CI, PostgreSQL 17. Las diferencias de versión no las pude medir; la de orden alfabético sí apareció (H-01).
- Los cruces automáticos entre casos de uso y pruebas, y entre rutas y pruebas, dan pistas y no pruebas: los revisé a mano sobre una muestra y marco en cada caso qué quedó confirmado.
- Los 21 errores introducidos son una muestra elegida por mí en lugares de riesgo (dinero, stock, permisos, fechas), no al azar.

## Calificación de los criterios

La calificación es global; la desagregé por app solo donde se indica. Los umbrales de cobertura y de mutación son los que te propuse (servicios y vistas con ramas ≥ 90 % y ≥ 80 %; mutantes detectados ≥ 80 %), no un estándar de la industria.

| Criterio | Calificación | Evidencia |
| --- | --- | --- |
| C1 Trazabilidad a requisitos | Cumple parcialmente | 365 de 432 extensiones de casos de uso (84 %) tienen una prueba que las nombra (`test_ext_<n><letra>`). 33 de las 67 restantes no aparecen en ningún lado, pero de 10 que revisé a mano 3 estaban cubiertas con otro nombre y 7 quedaron dudosas (H-09). En contabilidad hay 5 sin nombre; confirmé a mano una (CON-REG-ASI 1b, cubierta por test\_c4\_corrige\_…) y las otras 4 no las revisé. |
| C2 Cobertura de código | Cumple | 97,4 % de líneas y 93,8 % de ramas sobre 38.070 líneas. Servicios 94,4 % de ramas, vistas 91,0 %. El peor archivo grande es `comercial/views_contratos.py` con 78,8 %. Medido sin las pruebas de concurrencia; las 13 líneas sin cubrir en los dos servicios principales de contabilidad son en su mayoría defensas (cambios simultáneos, estados imposibles). |
| C3 Poder de detección | Cumple | 19 de 21 errores introducidos fueron detectados (90,5 %). Muestra chica y elegida por mí. |
| C4 Calidad del oráculo | Cumple parcialmente | 242 pruebas no tienen aserción directa. De 5 revisadas, 3 delegan en un ayudante con aserciones sólidas y 2 no comprueban lo que su nombre promete (H-06). |
| C5 Valores límite | Cumple parcialmente | De 13 errores de borde («>» por «>=», cero, único día), 11 fueron detectados y 2 sobrevivieron (H-08). |
| C6 Casos negativos y autorización | No verificable por ruta | La estructura es sólida: 224 de 253 rutas declaran sus roles y hay un chequeo global de sesión. No pude confirmar con un cruce automático que cada ruta tenga una prueba con un rol no autorizado (H-05). |
| C7 Determinismo e independencia | Cumple parcialmente | En orden aleatorio fallaron 3 pruebas, por dos causas ya identificadas: contadores que pasan de 9999 (H-02) y orden alfabético (H-01). Fuera de eso, la suite no depende del orden. Una clase de migraciones sin etiqueta corre donde no debe (H-07). |
| C8 Atomicidad y concurrencia | Cumple | 478 pruebas en 101 clases, todas en verde. CON-05 probó la atomicidad en tres puntos. No probé quitar los bloqueos a propósito, porque tu regla de pruebas lo prohibe salvo pedido expreso. |
| C9 Fidelidad de los dobles | Cumple parcialmente | Unas 615 pruebas (5 %) usan `mock`. R2 se reemplaza por `InMemoryStorage`: la configuración real del bucket privado nunca se ejecuta en pruebas (H-10). |
| C10 Parecido con producción | No cumple | Python coincide (3.11 en el CI y en Render), pero la versión de PostgreSQL de Neon no la pude ver y el orden de la base probablemente no (H-01) y el CI no corre `collectstatic`, `check --deploy` ni arranca la aplicación (H-03). |
| C11 Mantenibilidad | Cumple | Convención de nombres documentada y respetada, fábricas de datos, docstrings que citan la regla que prueban. |
| C12 Costo de ejecución | Cumple | 11.399 pruebas en 395 s con 2 núcleos. Dos pruebas de migración sin etiqueta tardan 42 s cada una (H-07). El resto no pasa de 1,7 s. |
| C13 Proporción entre tipos | Cumple | Por nombre de clase: servicios 28 %, vistas 13 %, concurrencia 4 %, recorridos 0,5 % (63 pruebas) y 54 % sin clasificar por nombre. Domina lo rápido; los recorridos, lo lento, son pocos. La clasificación es aproximada. |

## Hallazgos

Ordenados por gravedad. No hay ninguno crítico (que pueda afectar dinero, stock o datos de otra organización sin que ninguna prueba lo frene). Cada uno se puede convertir en una tarea para Claude Code.

| ID | Gravedad | Hallazgo y evidencia | Qué hacer | Esfuerzo |
| --- | --- | --- | --- | --- |
| H-01 | Alta | **El orden alfabético de producción (C.UTF-8) es distinto al que probablemente prueba el CI.** Dos pruebas fallaron en una base con orden C.UTF-8: `test_regla_5_los_transportistas_van_por_apellido_y_nombre` (`maestros/tests/test_prod_cns_inv.py`) y `test_regla_8_ofrece_los_activos_…` (`maestros/tests/test_prod_mod_inv_transportistas.py`). Con ese orden, «Ana Álvarez» queda después de «Marcos vera». Neon documenta que su orden por defecto es C.UTF-8 y que no se puede cambiar después de crear la base. El CI usa el contenedor `postgres:17` sin fijar el orden; creo que esa imagen usa `en_US.utf8`, pero no lo verifiqué. | 1) Confirmado: tu base en Neon usa C.UTF-8. 2) Crear la base del CI con ese mismo orden. 3) Decidir cómo ordenar nombres con acento y mayúsculas (en Python, o con un orden ICU creado por migración; Neon lo permite). | Medio |
| H-02 | Media | **Tres pruebas se romperán solas cuando un contador pase de 9999.** Exigen códigos de cuatro dígitos: `OT-\d{4}` en `comercial/tests/test_prod_asg_stk.py:367` y `COB-\d{4}` en `test_com_reg_cbr.py:88` y `test_modelos_cobranza.py:179`. En mi corrida aleatoria una dio `OT-16579`. El código de producción no tiene el problema (formatea con `:04d` y admite más dígitos); el de `iot` ya lo corregiste. | Cambiar las tres expresiones a `\d{4,}`. | Bajo |
| H-03 | Media | **El CI no comprueba nada del despliegue.** Corre `check` y `makemigrations --check`, pero no `collectstatic`, `check --deploy` ni arranca la aplicación con la configuración de producción. La lógica de configuración sí está probada (HTTPS y HSTS en `core/tests/test_seguridad_despliegue.py`; R2 obligatorio en `core/tests/test_imagenes.py`), pero no el caso que ya te pasó el 26/11: una `DATABASE_URL` mal copiada. `check --deploy` da dos avisos de HSTS (W005 y W021) que son decisión tuya, y uno de clave corta que es de mi clave falsa. | Agregar al workflow `collectstatic --noinput`, `check --deploy` (silenciando W005 y W021 con el motivo) y un paso que importe `config.wsgi` con `DEBUG=0` y una `DATABASE_URL` válida. | Bajo |
| H-04 | Media | **No hay chequeo de salud propio.** En el log del deploy de las 19:59 Render hace `HEAD /` y recibe un 301 (la redirección a https). Funciona, pero no comprueba que la aplicación ni la base estén sanas. | Una vista `/salud/` sin sesión, exenta de la redirección, que consulte la base (`SELECT 1`) y devuelva 503 si falla; con sus pruebas. Después se carga en Render, en Settings, «Health Check Path». | Bajo a medio |
| H-05 | Media | **La autorización por ruta no tiene una prueba general.** 224 de las 253 rutas declaran sus roles y hay un chequeo global de sesión. Las otras 29 son públicas a propósito (login, recuperación de contraseña, enlaces de clientes y proveedores, API de IoT) o controlan dentro de la vista; una de ellas, `produccion/sectores/fuera-de-servicio/`, verifica el rol a mano y no con el decorador. No pude confirmar por ruta que exista una prueba con un rol no autorizado: mi cruce automático dio falsos positivos porque las pruebas usan ayudantes. | Dos pruebas generales: (a) recorrer todas las URL y exigir que cada una declare sus roles o esté en una lista explícita de públicas; (b) por cada ruta con roles, entrar con cada rol no permitido y exigir 403. Corren en segundos y cubren las vistas nuevas automáticamente. | Medio |
| H-06 | Media | **Unas 240 pruebas no tienen aserción directa.** De 5 que revisé, 3 delegan en un ayudante sólido (`sin_cambios`, `viola`) y 2 no comprueban lo que dicen: `test_regla_4_cambiar_solo_el_nombre_no_advierte` (`maestros/tests/test_prod_mod_sct.py`) llama al servicio y no mira que no haya advertencia. | Revisar con `grep` las que se llaman «no\_advierte», «no\_hace\_nada» o «no\_bloquea» y agregar la aserción del resultado. | Medio |
| H-07 | Media | **Una prueba de migraciones corre donde no debe.** `MigracionEmailTests` (`core/tests/test_usr_ini_ses.py:615`) vuelve el esquema atrás y adelante y no lleva `@tag("migracion")`, como pide `.claude/rules/pruebas.md`. Corre en la tanda paralela del CI y sus dos pruebas tardan 42 s cada una (84 s de 395 en mi corrida). | Agregar la etiqueta. | Trivial |
| H-08 | Media | **Dos bordes sin prueba.** Sobrevivieron dos errores: en `contabilidad/servicios/ejercicios.py:167` (la simulación del libro trata el día de cierre como ya vencido; la comprobación real, línea 261, sí está probada) y en `produccion/servicios/siembras.py:917` (un lote que queda exactamente en cero con faltante se descontaría de otro lote). | Una prueba de borde para cada uno: el día exacto de cierre en el resumen y el consumo exacto del lote con faltante. | Bajo |
| H-09 | Baja | **La trazabilidad entre casos de uso y pruebas depende de los nombres.** El 84 % de las extensiones tiene una prueba nombrada y 33 de las restantes no aparecen en ningún lado, pero de 10 que revisé al menos 3 estaban cubiertas con otro nombre. No puedo decirte cuántas faltan de verdad. | Generar una matriz caso de uso × regla o extensión × prueba con un script, a partir de los docstrings que ya citan la regla, y confirmar a mano las que queden sin prueba. | Medio |
| H-10 | Baja | **R2 solo se prueba con un reemplazo en memoria.** La configuración real (bucket privado, URLs firmadas que vencen a los 3600 s) solo se verifica comparando el diccionario de `settings`; ninguna prueba la ejecuta. | Un paso manual en la «Verificación a mano» del primer deploy y cada vez que cambie R2: subir un logo, verlo y comprobar que la URL vence. | Bajo |
| H-11 | Baja | **Poca redundancia en los bordes.** De los 19 errores detectados, 10 los detectó una sola prueba. Funciona, pero si esa prueba se debilita, el error pasa. | Al corregir H-08, agregar un segundo caso en los bordes de dinero y stock. | Bajo |

Para H-01, la consulta que corriste en Neon el 27/11/2026 fue:

```sql
SELECT datname, datcollate, datctype FROM pg_database WHERE datname = current_database();
```

Resultado: la base `neondb` devolvió `C.UTF-8` en `datcollate` y en `datctype`, el mismo orden que mi entorno.

## Pruebas de mutación

Introducía un error por vez en una copia del código y corría solo las pruebas del área. Un error «detectado» es uno que hizo fallar al menos una prueba; uno que «sobrevive» pasa sin que nadie lo note. Detecté 19 de 21 (90,5 %).

| Error introducido | Dónde | Tipo | Resultado |
| --- | --- | --- | --- |
| Asiento desbalanceado tolerado hasta $1 | `contabilidad/servicios/asientos.py` | Lógica | Detectado por 3 pruebas |
| Importe negativo de −$1 aceptado | `asientos.py` | Borde | Detectado por 1 |
| Numeración de asientos salta de 2 en 2 | `asientos.py` | Lógica | Detectado por 40 |
| Cualquiera puede registrar asientos | `contabilidad/servicios/responsables.py` | Lógica | Detectado por 47 |
| El Gerente tiene prioridad sobre el Contador | `responsables.py` | Lógica | Detectado por 211 |
| Se acepta una fecha futura (+1 día) | `contabilidad/servicios/ejercicios.py` | Borde | Detectado por 6 |
| El ejercicio vence un día antes, en la apertura real | `ejercicios.py:261` | Borde | Detectado por 1 |
| **El ejercicio vence un día antes, en la simulación del libro** | `ejercicios.py:167` | Borde | **Sobrevive** |
| El aviso de contabilidad no iniciada atiende cualquier error contable | `contabilidad/middleware.py` | Lógica | Detectado por 2 |
| Se puede descontar $1 más que el stock del lote | `inventario/servicios/stock.py` | Borde | Detectado por 1 |
| Cantidad cero aceptada en la corrección de stock | `stock.py` | Borde | Detectado por 1 |
| El pago a proveedor suma solo la primera línea | `compras/servicios/pagos.py` | Lógica | Detectado por 12 |
| Una entrega ya saldada se deja cobrar | `comercial/servicios/cobranza.py` | Borde | Detectado por 1 |
| El día límite del vencimiento no avisa | `inventario/servicios/vencimientos.py` | Borde | Detectado por 1 |
| Se desactiva el control de rol en todas las vistas | `core/acceso.py` | Lógica | Detectado por 8 |
| Se puede mermar 1 unidad más que las del lote | `produccion/servicios/mermas.py` | Borde | Detectado por 1 |
| Merma de cantidad cero aceptada | `mermas.py` | Borde | Detectado por 1 |
| Se descuenta 1 unidad más que lo disponible en cámara | `produccion/servicios/camara.py` | Borde | Detectado por 1 |
| El máximo de un sensor se supera con igualdad | `iot/servicios/lecturas.py` | Borde | Detectado por 1 |
| La histéresis no se aplica al volver | `lecturas.py` | Lógica | Detectado por 2 |
| **Lote que queda exactamente en cero no se detecta con faltante** | `produccion/servicios/siembras.py:917` | Borde | **Sobrevive** |

Los dos supervivientes son el hallazgo H-08. Los errores que quitan o relajan los permisos y la numeración, que son los que más daño harían, los detectaron muchas pruebas; los bordes, en cambio, dependen de una sola (H-11).

## Bloqueos de fila (experimento)

Quité, archivo por archivo, el `select_for_update` de los 73 archivos que lo usan (347 llamadas) y corrí las pruebas de concurrencia de la app de cada archivo.

| App | Archivos | Llamadas | Archivos que ninguna prueba nota | Llamadas sin vigilancia |
| --- | --- | --- | --- | --- |
| comercial | 21 | 141 | 15 | 88 |
| compras | 12 | 47 | 6 | 13 |
| contabilidad | 3 | 5 | 1 | 1 |
| core | 1 | 12 | 0 | 0 |
| inventario | 7 | 29 | 1 | 2 |
| iot | 12 | 53 | 11 | 50 |
| maestros | 7 | 15 | 1 | 3 |
| produccion | 10 | 45 | 10 | 45 |
| **Total** | **73** | **347** | **45** | **202** |

En 28 archivos las pruebas de concurrencia fallan al quitar el bloqueo (core, asientos y ejercicios de contabilidad, cobranza, entregas, ordenes y pagos de compras, stock de inventario, entre otros). En 45 archivos no falla ninguna: producción e IoT casi enteros y la mayor parte de los servicios de comercial.

Cómo leerlo: no prueba que falte un bloqueo, prueba que si alguien lo borrara por error, ninguna prueba de concurrencia lo notaría. Limitaciones: solo corrí las pruebas de concurrencia de la misma app (una prueba de otra app podría vigilar un archivo y no la conté), y la unidad es el archivo, no cada llamada. Es el hallazgo H-12 y da la tarea QA-06: una prueba de carrera por cada servicio que mueve stock o saldos y hoy figura sin vigilancia.

## Plan de tareas propuesto

En este orden, de lo más barato y más urgente a lo más grande. Cada tarea es chica y se puede llevar a Claude Code con el mismo método de siempre (pruebas primero, vos revisás, después se implementa).

1. **Orden de tu base en Neon: ya confirmado** Hecho el 27/11: C.UTF-8. Por eso la tarea 3 ya no depende de nada.
2. **QA-01: higiene de pruebas** (H-02 y H-07). Cambiar tres expresiones `\d{4}` por `\d{4,}` y agregar `@tag("migracion")` a `MigracionEmailTests`. Sin cambios de código de producción.
3. **QA-02: el CI se parece a producción** (H-01 y H-03). Crear la base del CI con el orden de Neon, imprimir `SHOW lc_collate` en el log, y agregar `collectstatic --noinput` y `check --deploy`. Con ese orden las dos pruebas de transportistas fallan: el ordenamiento se arregla en una tarea aparte.
4. **QA-03: pruebas generales de autorización** (H-05). La que exige que cada ruta declare sus roles o esté en una lista de públicas, y la que prueba el 403 de cada rol no permitido. Es la de mayor valor por el riesgo que cubre.
5. **QA-04: ruta de salud** (H-04). Vista `/salud/` con sus pruebas y, después del deploy, configurarla en Render.
6. **QA-05: bordes y aserciones** (H-06, H-08 y H-11). Las dos pruebas de borde que sobrevivieron, un segundo caso en los bordes de dinero y stock, y revisar las pruebas «no\_advierte».
7. **QA-06: matriz de trazabilidad** (H-09). Un script que cruce casos de uso y pruebas, y confirmar a mano las que queden sin prueba.
8. **QA-07: corridas periódicas en el CI.** Una vez por semana, la suite en orden aleatorio (`--shuffle`) y con cobertura, solo informativa. Es lo que habría detectado H-02 antes.

## Lo que no pude verificar y lo que necesito de vos

| Qué no pude verificar | Por qué | Qué podés hacer |
| --- | --- | --- |
| Qué orden usa la imagen postgres:17 del CI (H-01) | No abrí la documentación de esa imagen | Agregar SHOW lc\_collate al CI (tarea QA-02) y ver qué imprime |
| Python 3.11 y PostgreSQL 17 reales | Mi entorno usa 3.13 y 16 | Nada; el CI ya corre con 3.11 y 17 |
| Que cada ruta tenga una prueba con un rol no autorizado (H-05) | Las pruebas usan ayudantes y mi análisis estático no puede seguirlos | Aprobar la tarea QA-03, que lo comprueba de forma general |
| Qué pasa si se quitan los bloqueos de fila (`select_for_update`) | Tu regla de pruebas prohibe ese experimento salvo pedido expreso | **Autorizarme a hacerlo.** Corro las pruebas de concurrencia con los bloqueos quitados, de a uno, y te digo cuáles nadie nota |
| Interfaz en un navegador (HTMX, ventanas emergentes, estilos) | No tengo navegador en mi entorno | Pedirme que lo revise en tu Chrome contra una base local o la demo, nunca contra producción |
| Tiempos reales y la regla de los 3 segundos | Mi máquina no se parece a Render | Medir en el despliegue, con la base de producción y datos reales |
| R2, correo e IoT reales | Mi red bloquea esos servicios | Un paso manual en la «Verificación a mano» (H-10) |
| Historial de corridas del CI y su estabilidad | No tengo acceso a GitHub Actions | Pasarme las últimas corridas del flujo «Pruebas» si querés que busque fallas intermitentes |

Una corrección a lo que te dije antes sobre Neon: el plan gratuito suspende el cómputo tras 5 minutos sin uso y, según su documentación, se reactiva en «unos cientos de milisegundos» en la próxima consulta; no son los «pocos segundos» que mencioné. No es un riesgo para el cron ni para los 3 segundos del registro, aunque sí conviene medirlo.

## Fuentes

- [Neon: compatibilidad con PostgreSQL](https://neon.com/docs/reference/compatibility), para el orden por defecto (C.UTF-8) y que no se cambia después de crear la base.
- [Neon: escala a cero](https://neon.com/docs/introduction/scale-to-zero), para la suspensión a los 5 minutos y la reactivación en unos cientos de milisegundos.
- Log del deploy de Render de las 19:59 del 27/11/2026 (me lo pasaste vos), para Python 3.11.9, el comando de compilación y el chequeo `HEAD /` con 301.
- Repositorio `infoponia/infoponia`, rama `main` en el commit `ef9216d`: `.github/workflows/pruebas.yml`, `config/settings.py`, `core/acceso.py` y las pruebas citadas.
- La imagen de contenedor `postgres:17` del CI: no la consulté, por eso en H-01 dice «creo».
