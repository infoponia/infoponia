# QA-06 · Matriz de trazabilidad: casos de uso, reglas y extensiones contra pruebas

Estado: hecha, falta PR y revisión a mano | App: core (un comando de gestión) y docs | Rama: feature/qa-06-matriz-de-trazabilidad | Ronda: «QA 1» (D-NN-qa)

Depende de: — (ninguna). Conviene después de QA-05.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo que necesitás no está en «Leer», frená (L9).

**Aclaración de numeración.** El informe llama «QA-06» a dos cosas. Acá es **la matriz de trazabilidad (H-09)**; la prueba de carrera por servicio (H-12) es **QA-08** (D-NN-qa, punto 1).

**Qué resuelve.** Hallazgo H-09. Hoy se sabe por el nombre de las pruebas (`test_ext_<n><letra>`) que 365 de 432 extensiones (84 %) tienen prueba; 33 de las 67 restantes no aparecen en ningún lado, pero de 10 revisadas a mano, 3 estaban cubiertas con otro nombre. No se sabe cuántas faltan de verdad. Esta tarea arma una matriz que lo muestre y deja la lista corta para revisar a mano.

## Casos de uso incluidos

Ninguno: herramienta de calidad.

## Leer

- Hallazgo: `docs/informes/informe_qa_2026-11-27.md` (H-09 y criterio C1) y D-NN-qa (punto 1).
- Reglas: .claude/rules/pruebas.md («Nombres»: las pruebas llevan un docstring con la fuente exacta, caso de uso y regla o extensión).
- Código a leer: un caso de uso extendido de cada app en `docs/casos_de_uso/<app>/` para ver cómo se escriben las reglas y las extensiones; unos diez archivos de pruebas de distintas apps para ver cómo citan la fuente en el docstring; `core/management/commands/` para el estilo de los comandos.

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Dependencias nuevas: ninguna (solo biblioteca estándar: `ast`, `re`, `pathlib`).
- Archivos nuevos: `core/management/commands/matriz_trazabilidad.py` (solo lectura; no toca la base) con sus pruebas `core/tests/test_matriz_trazabilidad.py` (sobre una carpeta de ejemplo mínima dentro de la prueba, no sobre los documentos reales), y el resultado `docs/qa/matriz_trazabilidad.md` (carpeta nueva).
- Fuera de alcance: exigir la matriz en el CI; escribir las pruebas que falten (si aparecen faltas reales, son tareas nuevas que propone el estudiante); cambiar docstrings existentes.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Paso 0: los formatos.** Recorré los casos de uso (`docs/casos_de_uso/**`) y las pruebas y escribí en el informe: cómo se identifican una regla, una extensión y una postcondición en cada documento; cómo las citan los docstrings (código del caso de uso, «regla 5», «extensión 3a», «postcondición d», nombres de regla en texto); y cuántas pruebas no citan nada. Si los formatos no alcanzan para cruzarlos sin adivinar, **frená** y proponé qué agregar (L9).
2. **Pruebas primero.** `core/tests/test_matriz_trazabilidad.py`, con una carpeta de ejemplo armada en un directorio temporal (un caso de uso con 3 reglas y 2 extensiones y dos archivos de pruebas, uno con docstrings que citan y otro con el nombre `test_ext_1a_…`): el comando marca cuáles tienen prueba por docstring, cuáles solo por nombre y cuáles ninguna. Corrélas, mostrá que fallan y esperá la revisión.
3. **El comando.** `python manage.py matriz_trazabilidad` lee `docs/casos_de_uso/` y `*/tests/`, y escribe `docs/qa/matriz_trazabilidad.md` con: (a) por caso de uso, cada regla, extensión y postcondición con las pruebas que la citan (por docstring o por nombre) y cuántas son; (b) al final, la lista «Sin prueba que la cite», ordenada por app; (c) el total y el porcentaje, separando «por docstring» de «solo por nombre». Es una pista, no una prueba: lo dice en el encabezado.
4. **Corrida y revisión.** Corrélo y mostrá el resultado. Tomá las **diez** primeras de «Sin prueba que la cite» y revisalas a mano buscando en las pruebas de ese caso de uso: decí cuáles están cubiertas con otro nombre (y proponé el docstring que habría que agregar) y cuáles no. El resto de la lista queda para el estudiante.

## Hecho cuando

- El comando corre en menos de 60 s, no toca la base y es idempotente (dos corridas dan el mismo archivo).
- `docs/qa/matriz_trazabilidad.md` existe con las tres partes y la revisión de las diez.
- Comando de pruebas: `python manage.py test core.tests.test_matriz_trazabilidad --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`.

## Verificación a mano (la completa Claude Code al cerrar)

Sin migración, sin pantallas y sin formularios: no hay paso de «navegador real». El comando solo lee archivos de texto. Todos los pasos son en PowerShell, con el entorno virtual activo, en la rama `feature/qa-06-matriz-de-trazabilidad` y con el árbol limpio salvo los archivos nuevos de la tarea.

**Precondiciones.** `docs/qa/matriz_trazabilidad.md` existe (lo trae la rama). No hace falta crear datos ni tener el servidor en marcha.

1. **Correr el comando y mirar el mensaje.** `python manage.py matriz_trazabilidad`. Tiene que decir algo como «146 casos de uso, 2731 elementos (2000 por docstring, 151 solo por nombre, 580 sin prueba que la cite)». Las cifras pueden moverse un poco si `main` cambió desde esta rama; lo que no puede pasar es que falle ni que tarde más de un minuto (en esta máquina tardó unos 10 segundos).
2. **Idempotencia.** Antes del paso 1 anotá `Get-FileHash docs\qa\matriz_trazabilidad.md` y compará con el hash después de correr el comando dos veces seguidas: los dos hashes tienen que ser iguales. Después `git status --short`: solo tienen que figurar los tres archivos de la tarea (el comando, sus pruebas y `docs/qa/`).
3. **No necesita la base.** Corré `$env:DATABASE_URL="postgres://nadie:nada@127.0.0.1:1/inexistente"; python manage.py matriz_trazabilidad; Remove-Item Env:DATABASE_URL`. Tiene que escribir el mismo archivo (hash igual) aunque la base sea inalcanzable.
4. **Leer la matriz.** Abrí `docs/qa/matriz_trazabilidad.md`. Arriba tiene que decir «Es una pista, no una prueba». Después van «Totales» (tres líneas: por docstring, solo por nombre y sin prueba), «Sin prueba que la cite» (por app), «Revisión a mano de las diez primeras», «Pruebas sin caso de uso asignable», «Citas que no se pudieron cruzar», «Documentos no analizables» (tienen que ser exactamente tres: `iot/mantenimiento_automatico.md`, `maestros/alertas.md` y `usuarios_rol_contador.md`) y, al final, «Por caso de uso».
5. **Comparar un caso de uso con su documento.** En «Por caso de uso» buscá `CMP-REG-RCP` y abrí `docs/casos_de_uso/compras/recepcion.md`. Elegí tres elementos (por ejemplo «Extensión 4a», «Postcondición c» y «Regla «Quién registra»») y confirmá que están en la tabla, que la cantidad de pruebas es razonable y que las tres primeras pruebas nombradas existen en `compras/tests/test_cmp_reg_rcp.py`. Repetilo con `USR-ALT-USR` (reglas numeradas) y con `PROD-PNF-SMB` (extensiones sin negrita).
6. **Controlar mi revisión de las diez.** Para tres de las diez (te sugiero la 1, la 4 y la 9) abrí el archivo de pruebas que cito y confirmá que lo que dije es cierto: que `core/tests/test_usr_mod_usr.py` líneas 182 y 1140 cubren «el rol no se modifica» (1), que de verdad no hay ninguna prueba de que el inicio de sesión no se audita (4: buscá «audit» en `core/tests/test_usr_ini_ses.py`) y que `comercial/tests/test_com_anl_srv.py` no tiene una prueba de «cancelar antes de confirmar» (9). El resto de la lista queda para vos.
7. **La revisión a mano sobrevive.** En la sección «Revisión a mano de las diez primeras», entre las dos marcas, agregá una línea cualquiera, corré el comando y comprobá que la línea sigue ahí. Volvé a quitarla (o `git restore docs/qa/matriz_trazabilidad.md`) para no dejar basura.
8. **Las pruebas.** `python manage.py test core.tests.test_matriz_trazabilidad --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`: 23 pruebas, todas en verde.

**Lo cubre una prueba (no hace falta repetirlo a mano):** la lectura de las cinco formas de extensión, las dos de postcondición y las reglas numeradas y con nombre; que una prueba se asigna al caso de uso por el código y no por la carpeta; que una regla del modelo («regla 2 de 8.20») no cuenta; que una cita ambigua o de un elemento inexistente no cuenta; el orden por punto de código; UTF-8, `\n` y rutas con `/`; las dos corridas iguales; que la sección de revisión sobrevive; y que el comando importa solo la biblioteca estándar.

## Cierre (la completa Claude Code al cerrar)

**Qué se hizo.** El comando `python manage.py matriz_trazabilidad` (`core/management/commands/matriz_trazabilidad.py`), sus 23 pruebas (`core/tests/test_matriz_trazabilidad.py`) y la matriz que genera sobre el repositorio real (`docs/qa/matriz_trazabilidad.md`, carpeta nueva). Solo lectura, solo biblioteca estándar, sin modelos, sin migración (`makemigrations --check` no detecta cambios) y sin dependencias nuevas. No se escribió ninguna prueba faltante ni se cambió ningún docstring.

**Qué mide.** 146 casos de uso con 2731 elementos (reglas, extensiones y postcondiciones): **2000 (73,2 %) con una prueba que los cita en el docstring, 151 (5,5 %) solo por nombre y 580 (21,2 %) sin prueba que los cite.** De las 580, 388 son reglas, 159 extensiones (77 son `*a` y `*b`) y 33 postcondiciones. La matriz es una pista, no una prueba, y lo dice en el encabezado.

**Decisiones del estudiante durante la tarea** (Paso 0 y Paso 2): (1) los tres documentos sin encabezado de caso de uso reconocible se listan como «documentos no analizables» y no se les inventa un código; (2) las pruebas sin caso de uso asignable no se tocan ni se cuentan como cobertura, se muestran por app; (3) la parte (a) muestra por elemento la cantidad de pruebas y solo las tres primeras; (4) «por docstring» si el docstring cita el elemento aunque el nombre también lo cite, «solo por nombre» únicamente cuando falta el docstring; (5) columna de pruebas vacía si no hay ninguna.

**Comparación con el informe (H-09), numerador.** El informe dice que 365 extensiones tienen una prueba nombrada `test_ext_<n><letra>`. El comando cuenta **519 extensiones con alguna prueba cuyo nombre las cita** (86 solo por nombre y 433 por docstring que además tienen nombre), a partir de 1315 pruebas `test_ext_<n><letra>`. La diferencia es de 154 y **no la pude reconciliar**: probé que el informe contara identificadores sin separar por caso de uso (da 74) o por archivo (da 696), y ninguno se acerca a 365. El informe no dice cómo contó. El denominador (432 contra las 745 extensiones únicas que leo) tampoco coincide, y no lo intenté reconciliar, como se acordó. Antes de usar el «84 %» del informe como línea de base, conviene tomar la cifra de la matriz.

**Revisión a mano de las diez primeras** (en el archivo, entre las marcas): 7 cubiertas con otro nombre (dos de ellas en parte) y 3 sin cubrir: USR-BAJ-USR postcondición f (marcada «para más adelante» en el documento), USR-INI-SES regla 6 (el login no se audita; no hay prueba) y COM-ANL-SRV extensión *a. El resto de la lista queda para el estudiante.

**Lo que se aprendió de los formatos (informe del Paso 0, ya aprobado).** Las extensiones se escriben de cinco formas y las postcondiciones de dos; el comando lee todas con expresiones tolerantes, sin cambiar la documentación. Quedan sin cruzar, y se muestran en el archivo: 503 citas (306 de un elemento que no existe en su caso de uso y 197 ambiguas, con más de un caso de uso posible), 75 citas de regla por nombre que no coinciden con ninguna regla, y 2767 pruebas sin caso de uso asignable (243 de ellas citan un elemento).

**Documentación: lo que difiere o queda abierto.**
- *Encabezados que habría que agregar a los tres documentos no analizables* (se decide aparte): `iot/mantenimiento_automatico.md` y `usuarios_rol_contador.md` necesitan un encabezado `## <CÓDIGO> · <Nombre>` y sus precondiciones, postcondiciones y reglas en las secciones estándar; `maestros/alertas.md` ya tiene `## CU-46 · Consultar Alerta`, pero sus reglas R1 a R9 están en otro formato (hay que ponerlas bajo `**Reglas:**` como lista numerada).
- `PROD-REG-MRM` está en dos documentos (`merma.md` y `transicion.md`); el comando los une por código.
- Las pruebas de producción viven en `comercial/tests/` y `maestros/tests/` (por ejemplo `test_prod_asg_cam.py`): por eso el cruce se hace por código de caso de uso y no por carpeta de la app.
- Se creó la carpeta `docs/qa/` (la tarea lo prevé). No se exige la matriz en el CI (fuera de alcance).
- La rama `feature/qa-06-matriz-de-trazabilidad` no existía (el árbol estaba en `main`, una versión atrás de `origin/main`, que ya traía QA-02, #121): se creó desde `origin/main` con `git switch -c`, sin tocar el historial y sin conflictos (QA-02 no toca ningún archivo de esta tarea), y se le quitó el upstream. Detalle en `docs/temas_abiertos.md`.

**Pantallas, migraciones y base.** Sin pantallas (no aplica «Pantallas: lo que se corrigió del prototipo», D-61). Sin migración: no hay `sqlmigrate` ni migración que aplicar. No se borró ningún dato de la base de desarrollo ni se tocó ninguna base.

**Verifiqué.**
- Las 23 pruebas pasan con el comando de «Hecho cuando» (primero se vieron fallar, 22 errores y 1 fallo, antes de escribir el comando).
- Sobre el repositorio real: el comando tarda unos 10 segundos (límite 60), dos corridas dan el mismo archivo byte a byte, y una tercera y una cuarta, ya con la revisión a mano escrita, también (la sección se conserva).
- Con `DATABASE_URL` apuntando a un puerto sin servidor, el comando escribe el mismo archivo: no usa la base.
- El archivo no tiene `\r`, ni barras invertidas, ni la ruta de esta máquina.
- No hay recorrido de punta a punta con el cliente de Django (D-96): la tarea no tiene vistas ni roles.

**Lo cubre una prueba.** Ver la lista al final de «Verificación a mano».

**No pude verificar.** (1) Que la salida sea idéntica en Linux: las pruebas fijan UTF-8, `\n`, rutas con `/` y el orden por punto de código, pero la matriz solo se generó en Windows. Si se quiere comprobar, correr el comando en el CI y comparar el hash. (2) Que el 365 del informe provenga de la misma lectura de los nombres (ver arriba). (3) Que las 570 entradas de «Sin prueba que la cite» que no revisé estén o no cubiertas con otro nombre: es el trabajo del estudiante.
