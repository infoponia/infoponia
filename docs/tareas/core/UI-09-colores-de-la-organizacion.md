# UI-09 · Los cuatro colores de la organización: papeles, contraste validado y elección sin escribir códigos (D-110)

Estado: hecha en rama (falta PR y revisión a mano) | App: core y maestros (toca el marco y plantillas de `comercial`, `compras` y `estadisticas` donde se ven los colores) | Rama: feature/ui-09-colores-de-la-organizacion | Ronda: —

Depende de: UI-02 (red de pantallas) y UI-04 (el avatar ya muestra iniciales; acá solo cambia su color). Si no están mergeadas,
frená. Va antes de UI-08.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso
paso por paso. Si algo que necesitás no está en «Leer», frená (L9).

**A diferencia de UI-02 a UI-08, esta tarea sí cambia una regla de negocio**: el servicio del perfil valida el contraste (D-110,
punto 3). Por eso lleva pruebas de servicio primero, como cualquier caso de uso (`.claude/rules/pruebas.md`, «Orden en servicios»).
Todo lo demás sigue la regla de no romper de D-109 (punto 2): sin cambios de modelo ni migraciones, sin cambiar los nombres de los
campos ni los códigos de error que ya existen (`color_formato`, `color_fuera_de_orden`), y con el respaldo sin JavaScript.

## Casos de uso incluidos

| Código | Caso de uso | Extracto | Marcas |
|---|---|---|---|
| ADM-MOD-ORG | Modificar el perfil de la organización (reglas 2, 5, 6 y 7; regla nueva 5 bis de D-110) | docs/casos_de_uso/maestros/configuracion.md | — |

## Leer

- Decisiones: D-110 (entera), D-48, D-36, D-47, D-109 (puntos 2, 3 y 12)
- Caso de uso: docs/casos_de_uso/maestros/configuracion.md — ADM-MOD-ORG y «Cómo se aplica…», viñeta «Colores»
- Modelo: docs/modelo/maestros.md — `PerfilOrganizacion` (fila de los colores)
- Reglas: .claude/rules/pruebas.md, .claude/rules/interfaz.md; patrón docs/patrones/verificacion_a_mano.md
- Código: `maestros/servicios/perfil.py` (`_validar`, `modificar_perfil`, `identidad`), `maestros/forms.py` (formulario del perfil),
  `maestros/templates/maestros/configuracion/_organizacion.html` y `pantalla.html`, la vista que guarda la organización
  (`configuracion/organizacion/`) y cómo muestra las «advertencias» de los parámetros (el mismo mecanismo se reutiliza);
  `core/extensiones.py` (`Identidad`), `core/identidad.py`, `core/context_processors.py`, `core/templates/core/base.html` (el `<style>`
  del color), `core/static/core/css/infoponia.css` (`.logo`, `.avatar`, `.sec-num`, `.kpi`, `.auth`); `core/tests/test_identidad.py`,
  `maestros/tests/test_adm_mod_org.py`, `maestros/tests/test_identidad_organizacion.py`.

## Límites

- Crea modelos: ninguno. Migraciones: ninguna (D-110, punto 9).
- Permitido fuera de `core` y `maestros`: los bases de los portales (`comercial/templates/comercial/cliente/base.html`,
  `compras/templates/compras/proveedor/base.html`) si hace falta para el fondo de marca; los comprobantes imprimibles de `comercial`
  (`*/comprobante.html`) para la franja de marca; las pruebas que afirmen lo que cambia.
- Dependencias nuevas: ninguna. El selector de color es el `<input type="color">` del navegador; las cuentas son de `core/colores.py`.
- Fuera de alcance: una segunda serie en los gráficos (no existe hoy); los colores en los correos (D-106: el logo tampoco va).

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **`core/colores.py` (D-110, punto 7)**, con pruebas en `core/tests/test_colores.py` primero (mostralas fallando y frená):
   - `luminancia(hex)` y `contraste(a, b)` según WCAG 2.x (canales con 0,03928 de corte y 2,4 de exponente). Valores de control:
     `#FFFFFF` contra `#000000` da 21; `#1A6B3C` contra `#FFFFFF` da 6,54; `#F1C40F` contra `#FFFFFF` da 1,66 (redondeo a dos decimales).
   - `mezclar(a, b, proporcion_de_a)`: igual que `color-mix(in srgb, a p%, b)`, canal por canal, redondeado. `--primary-soft` es
     `mezclar(principal, "#FFFFFF", 0.10)` y `--primary-dark` es `mezclar(principal, "#000000", 0.80)`, como el marco de hoy.
   - `cumple(hex, papel)` con los requisitos de la tabla de D-110 (punto 1), para `"principal"`, `"marca"`, `"acento"` y `"fondo"`.
   - `propuesta(hex, papel)`: el mismo tono y la misma saturación (HSL, con `colorsys`), con la luminosidad más cercana a la original
     que cumple, buscada por bisección; más oscura para principal, marca y acento, más clara para fondo. Valores de control (cálculo del
     27/11/2026, la prueba admite ±1 por canal): principal `#2F6FDB` → `#2668D9`; `#F1C40F` → `#846B08`; `#16A085` → `#117B67`.
   - `parecido_al_error(hex)` (tono entre 345° y 15°, saturación ≥ 40 %) y `casi_iguales(a, b)` (contraste entre ellos < 1,3).
   - `MUESTRAS`: diez colores por papel, en tonos variados (verde, azul, violeta, bordó, marrón, gris azulado…; pasteles para el fondo).
     Prueba: todas cumplen su papel y no hay dos casi iguales en el mismo papel.
2. **Servicio del perfil (D-110, puntos 3 y 4)**, pruebas en `maestros/tests/test_adm_mod_org.py` primero (fallando, y frená):
   - En `_validar`, después del formato y del orden, cada color cargado cumple su papel (1 principal, 2 marca, 3 acento, 4 fondo). Si
     no, error `color_sin_contraste` en su campo con el mensaje de D-110 y la propuesta disponible para la pantalla (en el
     `params` del `ValidationError`, por ejemplo `{"propuesta": "#2668D9"}`). Todo o nada (regla 7): un color sin contraste no deja
     guardar los demás datos.
   - Avisos que no impiden guardar: color 1 parecido al rojo de error; colores 1 y 3 casi iguales. `modificar_perfil` los devuelve
     igual que la configuración devuelve sus advertencias (mirá cómo lo hace y repetilo; si su forma no sirve, frená y preguntá).
   - Los errores y los mensajes de formato y de orden de hoy no cambian. Guardar sin cambios sigue sin auditar (D-28); la auditoría de
     los colores, igual.
   - Prueba de no romper: un perfil con un color guardado antes que no cumple **se puede leer y mostrar** sin error, y modificar otro
     dato sin tocar el color da `color_sin_contraste` en ese color (D-110, punto 5: la validación le pide corregirlo al guardar).
3. **Identidad del marco (D-110, puntos 5 y 6).**
   - `Identidad` suma un campo `colores` (la tupla de los cuatro, `""` si falta) con valor por defecto `None`, **al final**, para que
     las llamadas de hoy con dos o tres valores sigan funcionando (Grep de `Identidad(`; hay pruebas que la arman con dos).
     `color_principal` sigue existiendo y significando lo mismo.
   - `maestros.servicios.perfil.identidad()` la completa. `core/identidad.py` suma `colores_de_la_organizacion(registrada)`: devuelve
     los cuatro ya listos para el CSS, con la propuesta de `core/colores.py` en lugar de cada color guardado que no cumple, y `None` en
     los que faltan. `color_principal()` también devuelve el ajustado si el guardado no cumple.
   - `core/context_processors.py` los pone en el contexto, con la misma consulta única por pedido de hoy.
4. **Marco y pantallas (D-110, puntos 1, 2 y 6).** En el `<style>` de `core/templates/core/base.html`, además de las tres variables
   de hoy: `--marca` (color 2 o, si falta, `var(--primary-dark)`), `--acento` (color 3 o `var(--primary)`), `--acento-soft`
   (`color-mix` del acento con blanco al 10 %) y `--fondo-marca` (color 4 o `var(--primary-soft)`); y `--acento-punto` (`var(--acento)`). Todo eso se
   escribe **solo si hay al menos un color cargado**. En `:root` de `infoponia.css` van los valores de hoy, para que sin color cargado el sistema se vea
   exactamente como hoy: `--marca` y `--acento` = `var(--primary)`, `--acento-soft` = `var(--primary-soft)`, `--fondo-marca` = `var(--background)` y
   `--acento-punto` = `var(--border-strong)` (el punto gris de los indicadores). Después:
   - `.logo` y `.avatar` (sin foto) usan `--marca`; `.sec-num` usa `--acento` sobre `--acento-soft`; el punto del rótulo de `.kpi` usa
     `--acento` (Grep de la clase que lo pinta hoy);
   - `.auth` (pantallas sin sesión) y los bases de los dos portales usan `--fondo-marca` como fondo de la página;
   - los comprobantes imprimibles de `comercial` suman una franja superior en `--marca` con el nombre de la organización (con
     `print-color-adjust: exact` para que salga al imprimir).
   **Nada de esto toca `--status-*`, los colores de etapa ni los del texto** (D-110, punto 2): agregá una prueba que lo controle en el
   `<style>` del marco.
   Pruebas: con los cuatro colores, el marco escribe las cuatro variables; sin colores, no escribe el `<style>`; con un color guardado
   que no cumple, escribe la propuesta; ninguna variable llega al HTML si no cumple `#RRGGBB`.
5. **Pestaña «Organización» (D-110, punto 8).** Por cada color: las muestras de `MUESTRAS` como botones de opción con el color de
   fondo y su nombre accesible («Verde bosque, #1A6B3C»), «Personalizado» con `<input type="color">` y el campo del código (que es el
   que se envía: **el `name` del campo no cambia**), y «Sin color» para los colores 2 a 4. Una vista previa (botón principal, enlace,
   cuadro de marca, número de paso y fondo de ingreso) que se actualiza en el navegador al elegir, sin pedidos al servidor. Con el error
   `color_sin_contraste`, el campo muestra el mensaje y un botón «Usar este color» que pone la propuesta en el campo (con JavaScript) o
   un enlace que vuelve a cargar el formulario con la propuesta (sin JavaScript; si eso complica, alcanza con el código escrito en el
   mensaje). Los avisos del punto 4 de D-110 se muestran junto al formulario. Sin JavaScript queda el campo del código, como hoy.
   Pruebas de vista: guardar una muestra; guardar un personalizado que cumple; guardar uno que no cumple (error y propuesta en el
   HTML); el aviso del rojo; la pantalla sin JavaScript trae los cuatro campos de código.
6. **Cierre de documentación (propuesto en M3, sin aplicarlo):** la viñeta «Colores» de `docs/casos_de_uso/maestros/configuracion.md`
   (sale «el sistema no valida el contraste»; entra la regla 5 bis de D-110); las dos filas de `docs/temas_abiertos.md`; el «Estado» de
   D-48; la fila de los colores en `docs/modelo/maestros.md` (los papeles, sin cambio de campos).
7. Red de pantallas entera, comando de pruebas y M1 a M4.

## Hecho cuando

- Ningún color que no cumpla su papel se puede guardar, y el Gerente recibe una propuesta del mismo tono.
- Un color guardado antes que no cumple se muestra ajustado y no rompe ninguna pantalla.
- Los cuatro colores se ven en sus lugares; sin colores, el sistema se ve exactamente como hoy.
- Los estados y las etapas no cambian de color con ninguna combinación.
- Pruebas: `core/tests/test_colores.py`, `maestros/tests/test_adm_mod_org.py` (servicio y vistas), `core/tests/test_identidad.py`,
  `maestros/tests/test_identidad_organizacion.py`, `maestros/tests/test_configuracion_vistas.py`, la red de pantallas.
- Comando de pruebas: python manage.py test --parallel --exclude-tag concurrencia --exclude-tag migracion

## Verificación a mano (la completa Claude Code al cerrar)

**Antes de empezar**

- No hay migración nueva. Igual, con el entorno virtual activo: `python manage.py migrate` y `python manage.py runserver`. Abrí `http://localhost:8000/`.
- Cuentas que necesitás: la de **Gerente** (la que usás siempre) y una cuenta de otro rol, por ejemplo un **Agrónomo** (para el paso del 403). Un **Capataz** o **Transportista** sirve para ver el avatar en el celular.
- Datos que hay que tener a mano: un **cliente con una compra-venta** y un **suministro** (los comprobantes). Si no los tenés, creá un cliente y registrá una compra-venta y un suministro como siempre; con uno de cada uno alcanza.
- **Valores que vas a escribir**: `#1A6B3C` (verde, cumple todo), `#F1C40F` (amarillo, no cumple), `#C0392B` (rojo, cumple pero avisa), `#445566` (gris azulado), `#E8F5EC` (menta).
- Cada paso se mira a **1366 px** (ventana grande de computadora) y, donde se diga, a **360 px** (en el navegador: F12 → «Dispositivo» / modo móvil, ancho 360). Lo que está marcado «(lo cubre una prueba)» ya se verificó por código; lo que importa acá es **cómo se ve**.
- Estado de partida: la pestaña «Organización» sin ningún color cargado (si tiene colores, usá «Sin color» en los colores 2 a 4 y borrá el código del 1, y guardá).

**A. Sin colores: el sistema se ve como siempre**

1. Entrá como **Gerente**. Mirá el encabezado, el menú, un botón verde y el cuadro verde de la izquierda. **Tiene que verse igual que antes de UI-09**: cuadro de marca y avatar en el verde del sistema, botones verdes, la pantalla de ingreso en el gris claro de siempre (abrila en una ventana privada). (Lo cubre una prueba: `test_d110_6_sin_colores_no_escribe_el_style`.)

**B. Elegir los colores con muestras**

2. Andá a **Configuración → Organización**. En «Identidad visual» tienen que verse **cuatro bloques**: «Color 1 · Principal», «Color 2 · Marca (opcional)», «Color 3 · Acento (opcional)» y «Color 4 · Fondo de marca (opcional)», cada uno con una línea que dice dónde se usa, **diez cuadraditos de color**, «Personalizado» (un selector de color), «Sin color» (solo en los colores 2 a 4), el campo del código y, al final, una **«Vista previa»** (botón, enlace, cuadro de marca, número de paso).
3. Pasá el mouse por un cuadradito: el cuadro tiene que decir su nombre y el código (por ejemplo «Verde bosque, #1A6B3C»). Con **Tab** llegá a las muestras y movete con las **flechas**: elegís una por vez; la elegida tiene un aro negro y un punto blanco.
4. En el **Color 1** tocá «Verde bosque». El campo del código tiene que pasar a `#1A6B3C`, el cuadradito de al lado a verde, y la **vista previa** cambia al instante (sin que se recargue la página). Hacelo con las demás: Color 2 «Gris azulado», Color 3 «Ciruela», Color 4 «Menta». La vista previa tiene que mostrar el botón en el color 1, el cuadro de marca en el 2, el número de paso en el 3 y el fondo en el 4.
5. Tocá **«Guardar cambios»**. Tiene que aparecer «Se guardó la configuración.» y **ningún** aviso de color.
6. Mirá el sistema: el **cuadro del encabezado** y el **avatar** (sin foto) en el color 2 (gris azulado); los botones y los enlaces en el verde; (lo cubre una prueba: `test_d110_6_con_los_cuatro_colores_escribe_las_cuatro_variables`).
7. Abrí **Nueva compra-venta** (como Gerente o Vendedor, desde el menú): los **números de los pasos** (1, 2, 3…) tienen que verse en el color 3 (ciruela) sobre un fondo clarito del mismo color.
8. Abrí el **Inicio** (o «Estadísticas»): el **puntito** a la izquierda del rótulo de cada indicador tiene que ser del color 3. Un indicador en estado «advertencia» o «peligro» (naranja o rojo) **no** cambia de color. Las etapas del cultivo (germinación, crecimiento…) y los estados («Crítica», «Activo»…) **tampoco** cambian: se ven como antes.
9. **Navegador real, pantalla pública.** Abrí **una ventana privada** (Ctrl+Shift+N), entrá a `http://localhost:8000/iniciar-sesion/` (la pantalla de ingreso). Tiene que verse con el **fondo de marca** (menta, color 4) y el cuadro del color 2. Probá enviar el formulario hasta el final: escribí un email y contraseña de una cuenta tuya y entrá. Si aparece «Prohibido (403)», «Verificación CSRF fallida» o un error en la consola (F12), avisá.
10. Otra pantalla **sin sesión** (en el ingreso, el enlace «¿Olvidaste tu contraseña?»): mismo fondo menta.
11. Si tenés un **enlace del portal del cliente o del proveedor** (de una cotización o entrega ya enviada), abrilo en la ventana privada: el fondo de **toda** la página tiene que ser menta y el cuadro del encabezado, del color 2. (Lo cubre una prueba: `test_d110_1_los_dos_portales_llevan_el_fondo_de_marca`; acá se mira el aspecto. Si no tenés el enlace, saltealo.)
12. Abrí el **comprobante imprimible** de una compra-venta (ficha → «Imprimir comprobante») y el de un suministro. Arriba tiene que verse una **franja ancha del color 2** con el nombre de la organización en blanco. Imprimí a PDF (Ctrl+P → «Guardar como PDF», activá «Gráficos de fondo»): **la franja tiene que salir en el PDF**. Las pantallas de comprobante de cobro, de entrega y de indemnización **no** llevan franja (no cambian). (Lo cubren: `test_d110_1_el_comprobante_lleva_la_franja_de_marca_con_el_nombre_y_los_colores`.)

**C. Un color que no se lee: error y propuesta**

13. En «Organización», escribí en el código del **Color 1** `#F1C40F` (amarillo) y tocá «Guardar cambios». **No se tiene que guardar nada.** Tiene que aparecer, **debajo del campo del color 1**, el mensaje «Este color no se lee bien en el sistema. Te proponemos `#…`, el mismo tono más oscuro.» (el código propuesto es un ocre oscuro) y un botón **«Usar este color»**. Arriba de todo, el cartel «Revisá los campos marcados: no se guardó ningún cambio.»; el nombre y el resto de los datos que escribiste siguen en pantalla. (Lo cubre una prueba: `test_d110_8_guardar_uno_que_no_cumple_muestra_el_error_en_su_campo_con_la_propuesta`.)
14. Tocá **«Usar este color»**: el campo del color 1 tiene que pasar a la propuesta, y la vista previa también. Guardá: «Se guardó la configuración.»; el sistema queda con ese ocre oscuro, **legible** (botones con letra blanca bien leída).
15. En el **Color 4** escribí `#336699` (azul medio, muy oscuro para un fondo) y guardá: error debajo del color 4 con «el mismo tono **más claro**» y su propuesta. Corregilo con «Usar este color» y guardá.
16. Probá **un color escrito mal** (`rojo`): «Ingresá el color con el formato #RRGGBB.», como antes. Y cargá el **Color 2 con el 1 vacío**: «Cargá primero el color 1.», como antes. (Lo cubre una prueba.)

**D. Avisos que dejan guardar**

17. En el **Color 1** poné `#C0392B` (rojo). Guardá. Se guarda y, **junto al formulario**, aparece un recuadro amarillo: «El color principal se parece al rojo que el sistema usa para los errores. Los botones pueden parecer advertencias.» (Lo cubre una prueba.) Volvé a abrir la pestaña: el aviso sigue ahí mientras el color sea así.
18. Poné el Color 1 en `#1A6B3C`, el 2 en `#445566` y el 3 en `#1B6C3D` (casi igual al 1). Guardá: se guarda y aparece «Los colores 1 y 3 casi no se distinguen.» Cambiá el 3 a «Ciruela»: el aviso desaparece.

**E. Quitar todo**

19. Dejá el Color 1 en blanco (si hay colores 2 a 4, antes tocá **«Sin color»** en el 4, el 3 y el 2: si no, borrar solo el 1 da «Cargá primero el color 1.» en el color 2: es lo esperado). Guardá. El sistema vuelve a verse **exactamente como en el paso 1** (verde de siempre, ingreso gris claro, sin franja distinta). (Lo cubre el recorrido.)

**F. Por rol**

20. Entrá como **Agrónomo** (o cualquier otro rol que no sea Gerente). Con un color cargado por el Gerente, el sistema se ve teñido (botones y cuadro de marca). Escribí a mano `http://localhost:8000/configuracion/?pestana=organizacion`: tiene que dar **403** (no se ve la pestaña). (Lo cubre una prueba.)
21. **Colores viejos que no cumplen.** Solo si querés comprobarlo a mano: no hay forma de cargar uno desde la pantalla (la validación lo impide). Lo cubren las pruebas `test_d110_5_*` (se muestra ajustado sin error y al guardar otro dato se pide corregirlo, con el error en el campo del color).

**G. Sin JavaScript (opcional)**

22. Desactivá JavaScript (F12 → Ctrl+Shift+P → «Disable JavaScript») y recargá «Organización». Tienen que verse **los cuatro campos del código** (uno por color) y la vista previa estática; **no** deben verse las muestras, «Personalizado», «Sin color» ni «Usar este color». Escribí `#F1C40F` en el color 1 y guardá: el mensaje de error trae el código propuesto **completo, con el `#`**, para copiarlo y pegarlo en el campo; hacelo, guardá y tiene que guardar. (Lo cubren: `test_d110_8_sin_javascript_quedan_los_cuatro_campos_del_codigo_a_la_vista` y `test_d110_8_la_propuesta_va_dentro_del_error_del_campo_y_con_el_numeral`.)

**H. En el celular (360 px, opcional pero recomendado)**

23. Con el ancho en 360 px, abrí «Organización»: los diez cuadraditos de cada color tienen que **bajar de renglón** (no salirse de la pantalla), el campo del código, «Personalizado» y «Sin color» entran sin scroll horizontal, y la vista previa se lee entera.
24. A 360 px, mirá el encabezado (cuadro de marca y avatar), la pantalla de ingreso (fondo de marca) y Nueva compra-venta (números de paso): se ven con los colores y **sin que la página se estire de costado**.
25. Con un **Capataz** (marco angosto de celular) el avatar del encabezado tiene que verse en el color 2.

Lo que **no** se puede mirar con una prueba: el aspecto (los pasos 2 a 12, 14, 17, 22 y 23 a 25), la impresión (12), el selector de color del navegador «Personalizado» (elegí un color con el selector y comprobá que pasa al campo del código y a la vista previa) y la tecla de flechas entre muestras (3).

## Cierre

**Qué se hizo** (rama `feature/ui-09-colores-de-la-organizacion`; sin modelos ni migraciones; sin commit, push ni PR).

- `core/colores.py` (nuevo, funciones puras con `colorsys`): `luminancia`, `contraste`, `mezclar` (igual a `color-mix(in srgb, …)`), `cumple(color, papel)`, `propuesta(color, papel)` (misma tonalidad y saturación, bisección sobre la luminosidad HSL probando **el color ya redondeado a `#RRGGBB`**), `parecido_al_error`, `casi_iguales` y `MUESTRAS` (diez por papel).
- Servicio del perfil (`maestros/servicios/perfil.py`): `_validar` agrega la regla 5 bis (D-110 puntos 1 y 3): error `color_sin_contraste` en el campo del color, con `params={"propuesta", "sentido"}`; el mensaje es el de D-110. El error de formato y el de orden mandan sobre el de contraste. `modificar_perfil` devuelve `Resultado(perfil, advertencias)` (igual que `modificar_configuracion`); `advertencias_de_los_colores(principal, acento)` (pura) da los dos avisos del punto 4. Un color guardado antes que no cumple se lee sin error y pide corregirse al guardar cualquier otro dato (punto 5).
- Identidad del marco: `Identidad` suma `colores` al final (`defaults=(None, None)`); `maestros.servicios.perfil.identidad()` la completa; `core/identidad.py` suma `colores_de_la_organizacion()` (ajusta con la propuesta lo que no cumple y da `None` a lo que falta) y `color_principal()` devuelve el ajustado; el procesador de contexto agrega `colores_organizacion` con la misma consulta única por pedido.
- Marco y hoja: parcial `core/_colores_de_la_organizacion.html` (lo incluyen `base.html` y los dos comprobantes sueltos) que escribe `--primary*`, `--marca`, `--acento`, `--acento-soft`, `--acento-punto` y `--fondo-marca` solo si hay algún color. `infoponia.css`: valores por defecto en `:root` («como hoy»), `.logo` y `.avatar` con `--marca`, `.sec-num` con `--acento`/`--acento-soft`, el punto de `.kpi .k::before` con `--acento-punto`, `.auth` y `.fondo-marca` (clase nueva en los dos portales) con `--fondo-marca`, y `.franja-marca` (comprobantes de contratos y suministros, con `print-color-adjust: exact`).
- Pestaña «Organización»: por color, muestras como botones de opción con nombre accesible, «Personalizado» (`<input type="color">` sin `name`), «Sin color» (colores 2 a 4), campo del código (el `name` no cambia), «Usar este color» y vista previa que se actualiza en el navegador (`maestros/static/maestros/js/colores.js`, `colores.css`). Los avisos van junto al formulario (mismo marcado que las advertencias de los parámetros). Todo lo de JavaScript viene oculto (`data-solo-js hidden`): sin JavaScript queda el campo del código y el mensaje de error con la propuesta completa, con el «#».

**Pruebas.** Comando de la tarea (`python manage.py test --parallel --exclude-tag concurrencia --exclude-tag migracion`): **12.304 pruebas, OK** (11 min 14 s). Aparte: la red de pantallas y los recorridos de `demo` (24 pruebas, OK, sobre una base de pruebas recién creada: `pantallas_esperadas.json` **no cambió**, no se regeneró), `maestros.tests.test_adm_mod_org --tag concurrencia` (2, OK) y `makemigrations --check` (sin cambios). Nuevas: `core/tests/test_colores.py` (54), `core/tests/test_colores_en_el_marco.py` (21), `IdentidadConColoresTests` en `core/tests/test_identidad.py` (12), `AdmModOrgColoresServicioTests` en `maestros/tests/test_adm_mod_org.py`, `ConfiguracionColoresVistasTests` en `maestros/tests/test_configuracion_vistas.py` (17), `maestros/tests/test_recorrido_colores.py` (3) y una prueba de franja en cada comprobante (`test_compra_ventas_vistas.py` y `test_suministros_vistas.py`). Las pruebas de `core/colores.py` y las del servicio se escribieron primero y se mostraron fallando antes de implementar.

**Pruebas existentes modificadas** (ninguna se borró ni se debilitó; la regla cambió con D-110):

| Prueba | Qué cambió | Por qué |
|---|---|---|
| `test_adm_mod_org.py` · `test_regla_5_cuatro_colores_en_orden_se_guardan_en_mayusculas` | colores de entrada `#2e7d32` y `#aabbcc` → `#1a6b3c` y `#445566`; la lista esperada, igual | `#2E7D32` da 4,49 contra su versión suave (no cumple como principal) y `#AABBCC` no cumple como marca. Mismas aserciones |
| ídem · `test_regla_5_sin_ningun_color_se_usa_la_paleta_del_sistema` y `test_post_b_audita_con_el_antes_y_el_despues_de_cada_dato` | `#2E7D32` → `#1A6B3C` | Igual que arriba |
| ídem · `test_d48_identidad_devuelve_el_nombre_y_el_color_principal` | usa `#1A6B3C` y espera `Identidad(nombre, color, None, ("#1A6B3C","","",""))` | `Identidad` suma `colores` |
| ídem · `test_d28_quitar_el_logo_sin_logo_no_falla…` y `test_regla_1_sin_enviar_logo_y_cambiando_otro_campo…` | `modificar_perfil(...)` → `modificar_perfil(...).perfil` | Ahora devuelve `Resultado(perfil, advertencias)`; ninguna aserción se pierde |
| `test_identidad_organizacion.py` · `test_d48_un_color_valido_escribe_las_tres_variables…` y `test_d48_sin_colores_no_escribe_nada` | `#2e7d32`/`#2E7D32` → `#1a6b3c`/`#1A6B3C` | `#2E7D32` ya no se guarda como principal |
| ídem · `test_d48_el_color_secundario_no_tine_el_sistema` | **reescrita** (mismo nombre): el color 2 va solo a `--marca` y nunca a `--primary` ni a sus variantes; `#AABBCC` → `#445566` | D-48 decía que los colores 2 a 4 no se usan; D-110 le da al 2 el papel de marca. La aserción nueva es más fuerte (aparece una vez y en `--marca`) |
| `test_configuracion_vistas.py` · `test_flujo_principal_guardar_la_organizacion_con_htmx…` | `#2e7d32` → `#1a6b3c` y `--primary:#1A6B3C` | `#2E7D32` ya no se guarda como principal |

**Decisiones de esta tarea con el estudiante** (para `temas_abiertos.md`; no hay decisión nueva):

- **Valores por defecto de `:root`: «sin colores, como hoy»** (el paso 4 de la tarea se contradecía: pedía `--marca = --primary-dark`, `--fondo-marca = --primary-soft` y el punto en el acento también en `:root`, pero hoy el logo y el avatar usan el principal, el ingreso es gris y el punto es gris). En `:root` van los valores de hoy (`--marca` y `--acento` = `--primary`, `--acento-soft` = `--primary-soft`, `--fondo-marca` = `--background`, `--acento-punto` = `--border-strong`); lo del punto 6 de D-110 se escribe solo en el `<style>` cuando hay al menos un color.
- **Muestras distintas entre sí:** el contraste de 1,3:1 de `casi_iguales` no sirve para decidir si dos muestras del mismo papel se distinguen (los colores que cumplen un papel ocupan un rango corto de luminancia: principal y acento de 0 a 0,153, marca de 0 a 0,181 y fondo de 0,823 a 1; caben a lo sumo 6 con 1,3:1 entre todos y ni siquiera 2 fondos). La prueba pide una distancia RGB mínima (40; 8 en el fondo) y al menos 5 familias de tono de 20°. `casi_iguales` y el aviso de los colores 1 y 3 no cambian.
- **Franja de marca solo en los dos comprobantes sueltos** (contratos y suministros). Cobranza, rutas y solicitudes, que son pantallas dentro del marco, no la llevan.
- **«Usar este color» sin JavaScript:** alcanza con el código escrito en el mensaje (con «#», entre un espacio y una coma), como permitía la tarea; un enlace que recargue el formulario perdería lo escrito en los otros campos.
- Corregí dos errores de aritmética míos en pruebas que ya habías aprobado: `--primary-dark` calculado de `#1A6B3C` es `#155630` (el `#145431` de `:root` está escrito a mano) y la saturación de `#D25A5A` es 57 %, no 40 % (se usó `#8C3C3C`).

**Lo implementado distinto de lo escrito** (para `docs/temas_abiertos.md`; no se corrigió en silencio):

1. El paso 4 de la tarea (valores por defecto en `:root`), según la decisión de arriba.
2. `modificar_perfil` devuelve `Resultado(perfil, advertencias)` y no la fila (D-110 punto 4 pedía el mismo mecanismo que las advertencias de la configuración).
3. La prueba de las muestras (D-110 punto 8: «ninguna se parece a otra») usa distancia RGB y familias de tono, no el contraste de 1,3:1.
4. Variable nueva `--acento-punto` (el punto de `.kpi .k::before`): D-110 dice que usa el acento, pero «sin colores, como hoy» exige que siga gris.
5. Las muestras de principal, marca y acento son las mismas diez (el requisito de la marca y del acento está contenido en el del principal).
6. La vista previa se dibuja en el servidor con los valores `#RRGGBB` válidos (`--pv-*`, único valor que llega a un `style`) y el JavaScript la actualiza.
7. `.sec-num` conserva sus reglas de estado: `.sec.hl .sec-num` (resaltada) y `.sec.off .sec-num` (apagada) no usan el acento.

**Pantallas: lo que se corrigió del prototipo (D-61).** No hay prototipo de esta pestaña ni de los cuatro papeles de color: la tarea las define. Lo agregado por criterio de diseño y accesibilidad: nombre accesible «Nombre, #RRGGBB» en cada muestra, grupo de opciones con flechas, selector «Personalizado» sin `name`, vista previa y respaldo sin JavaScript.

**Informe (D-96).**

*Verifiqué:*
- El recorrido `maestros/tests/test_recorrido_colores.py` (3 pruebas): sin colores → cuatro muestras → inicio e ingreso teñidos → amarillo (error y propuesta, sin guardar) → propuesta → rojo (guarda y avisa) → color viejo que no cumple (se muestra ajustado; pide corregirlo) → quitar todo; las combinaciones de colores no tocan estados ni etapas; otro rol y sin sesión.
- Sin migración: `makemigrations --check` no detecta cambios. No hay `sqlmigrate` que leer.
- La hoja y las pantallas: la red de pantallas y los dos recorridos de `demo` (24 pruebas) pasan sin cambiar el JSON de la red; `colores.js` pasa `node --check`.
- Los valores de control del paso 1 coinciden con mi cálculo (21; 6,54; 1,66; `#2F6FDB`→`#2668D9`, `#F1C40F`→`#846B08`, `#16A085`→`#117B67`; `#2E7D32` 4,49; `#2F6FDB` 4,18).

*Lo cubre una prueba:* `test_d110_6_sin_colores_no_escribe_el_style`; `test_d110_6_con_los_cuatro_colores_escribe_las_cuatro_variables`; `test_d110_2_el_style_solo_define_las_variables_de_la_organizacion`; `test_d110_2_la_hoja_no_cambia_los_colores_de_estado_etapa_y_texto`; `test_d110_2_ninguna_regla_de_estado_o_etapa_usa_las_variables_de_la_organizacion`; `test_d110_5_un_color_guardado_que_no_cumple_escribe_la_propuesta`; `test_d48_ninguna_variable_llega_al_html_si_no_cumple_rrggbb`; `test_d110_8_sin_javascript_quedan_los_cuatro_campos_del_codigo_a_la_vista`; `test_d110_8_guardar_uno_que_no_cumple_muestra_el_error_en_su_campo_con_la_propuesta`; `test_d110_5_un_color_guardado_antes_que_no_cumple_da_el_error_en_ese_color_al_modificar_otro_dato`; `test_d110_8_la_propuesta_va_dentro_del_error_del_campo_y_con_el_numeral`; los avisos (`test_d110_4_*`); `test_d110_1_los_dos_portales_llevan_el_fondo_de_marca`; la franja de cada comprobante; y el servicio completo en `AdmModOrgColoresServicioTests` (incluida la prueba que fija que vaciar el color 1 con el 2 a 4 cargados da `color_fuera_de_orden`).

*No pude verificar:*
- **El aspecto** (colores, contraste a simple vista, el aro de la muestra elegida, el cuadro de marca, la franja): lo mira una persona, a 360 px y a 1366 px.
- **El JavaScript** de las muestras, «Personalizado», «Sin color», «Usar este color», las flechas y la vista previa: no hay pruebas de navegador (D-96); solo `node --check`. Va como paso de «navegador real».
- **La impresión a PDF** de la franja (`print-color-adjust: exact`) y el selector de color del navegador.
- **El CSRF y el encabezado `Origin`** del envío del formulario en un navegador real.
- **Los portales del cliente y del proveedor en un navegador** (solo se comprobó por prueba que llevan la clase `fondo-marca` y que la hoja la pinta).
- Un `--keepdb` con pruebas de concurrencia vacía los datos de migración que usa el cargador de la demo (`KeyError: 'Ventilador'`): no es de esta tarea; recrear la base de pruebas (`--noinput`) lo resuelve.
