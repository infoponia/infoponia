# UI-14 · Marco de campo, pantallas sin sesión y portales

Estado: hecha (21/12/2026; a la espera del PR y de la revisión a mano) | App: core (y el punto de extensión que registra maestros, y el marco de los portales de comercial y compras) | Rama: feature/ui-14-campo-ingreso-portales | Ronda: «Rediseño 1» (D-01-ui)

Depende de: UI-13 (mergeada). Si no está, frená.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo
que necesitás no está en «Leer», frená (L9). Rige la regla de no romper con las excepciones de D-01-ui (punto 10). No hay cambios rojos.
Lo amarillo es un punto de extensión de solo lectura para el invernadero de la cuenta de campo y el contexto del marco.

**Qué resuelve.** Los tres marcos que no son el de oficina pasan al rediseño:

1. **El celular de campo** (Capataz, Técnico y Transportista; D-25):
   - la cabecera de campo en el color 2, con el logo, la organización, la campana y el avatar;
   - debajo, la fecha, el invernadero y el estado de conexión **real**. Hoy el pie dice siempre «En línea», aunque no haya señal;
   - el menú de la cuenta, que trae las secciones del rol (hoy «Mi ruta» del Transportista está registrada pero no se ve).
2. **Las pantallas sin sesión** (iniciar sesión, recuperar y elegir contraseña, invitación): el fondo en el color 4, el logo de la
   organización con protagonismo y la firma discreta de InfoPonia.
3. **Los portales del cliente y del proveedor:** el mismo marco que el ingreso, con el logo real de la organización (hoy muestran el ícono
   `leafmark` aunque haya logo) y la firma de InfoPonia.

El contenido del Inicio de campo («Hoy», las tarjetas de órdenes, el saludo) es de UI-16. El de las pantallas de los portales es de UI-17e
(proveedor) y UI-17f (cliente).

## Casos de uso incluidos

Ninguno nuevo. Las pantallas sin sesión son de USR-INI-SES, USR-RCP-CTR y la invitación (`docs/casos_de_uso/usuarios.md`, «Pantallas»), y
los portales de COM-CNF-ENT, COM-DCD-FLT (`docs/patrones/enlace_del_cliente.md`) y CMP-ENV-COT (`docs/patrones/enlace_del_proveedor.md`).
No cambia lo que hacen.

## Leer

- Decisiones: **D-01-ui** (puntos 4, 6 y 14), D-25, D-48, D-65 (punto 3, el portal del cliente), D-88 (punto 4, el del proveedor), D-106
  (el logo), D-109 (puntos 7 y 8), D-110 (punto 1, el color 4).
- Diseño: `docs/diseno/README.md` («Celular de campo», «Identidad en dos capas» y «Correos y documentos», la firma) y las fichas
  CabeceraCampo, Pie y BarraSuperior (el menú de la cuenta) de `docs/diseno/componentes/`, con su `.html`.
- Reglas: `.claude/rules/interfaz.md`, `.claude/rules/pruebas.md`.
- Patrones: `docs/patrones/enlace_del_cliente.md` y `enlace_del_proveedor.md` (solo «Pantallas» y lo que dicen del marco).
- Código a leer:
  - `core/templates/core/base_con_sesion.html` (el `if modo_campo`), `base_sin_sesion.html`, `_logo.html`, `_avatar.html`,
    `iniciar_sesion.html` y las demás pantallas sin sesión de `core/templates/core/`;
  - `comercial/templates/comercial/cliente/base.html` y `compras/templates/compras/proveedor/base.html`;
  - `core/context_processors.py`, `core/menu.py` (`ROLES_DE_CAMPO`), `core/extensiones.py` (el patrón de `registrar_asignaciones_de_cuenta`);
  - `maestros/apps.py` y `maestros/servicios/invernaderos.py` (`ATRIBUTO_DEL_ROL`) y `maestros/models.py` (`TransportistaInvernadero`, R155);
  - `core/static/core/js/infoponia.js` (el menú de la cuenta) y las reglas `.field`, `.auth` y `.portal` de `infoponia.css` y de
    `comercial.css` y `compras.css`;
  - las pruebas: `core/tests/test_interfaz.py` (el pie), `test_usr_ini_ses.py`, las de los portales (busca con Grep `cliente/base.html`,
    `proveedor/base.html`, `portal`) y `demo/tests/test_red_de_pantallas.py`.

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Rutas: ninguna.
- Permitido:
  - `core`: `base_con_sesion.html` (la rama de campo), `base_sin_sesion.html`, las pantallas sin sesión (solo la parte de marca), `extensiones.py`
    (un punto de extensión nuevo), `context_processors.py`, `infoponia.css` y `infoponia.js`;
  - `maestros`: registrar el invernadero de la cuenta en `apps.py`, con una función de solo lectura en `servicios/invernaderos.py`;
  - `comercial/templates/comercial/cliente/base.html`, `compras/templates/compras/proveedor/base.html` y las reglas de marco de
    `comercial.css` y `compras.css`;
  - las pruebas que afirman lo que cambia: se actualizan y se listan en el «Cierre».
- Ningún formulario, campo, enlace de un solo uso ni mensaje de los portales cambia (D-65, D-88).
- Dependencias nuevas: ninguna.
- Fuera de alcance:
  - el Inicio de campo (UI-16);
  - el contenido de las pantallas de los portales (UI-17e y UI-17f);
  - el trabajo sin conexión con borrador local (mejora futura; bitácora del rediseño, 12/12/2026). Acá solo se **muestra** el estado de la
    conexión.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **El invernadero de la cuenta de campo** (amarillo).
   - **Punto de extensión en `core/extensiones.py`** (A4 de D-37), igual a `registrar_asignaciones_de_cuenta`:
     `registrar_invernaderos_de_cuenta(funcion)`, con `funcion(cuenta) -> list[str]`, e `invernaderos_de_cuenta(cuenta)`. Es de solo
     lectura.
   - **Registrante en `maestros`:** devuelve los nombres de los invernaderos **activos** donde la cuenta es el Capataz o el Técnico
     (`ATRIBUTO_DEL_ROL`) o, para el Transportista, el invernadero de su `TransportistaInvernadero` (R155). Ordenados con `core/orden.py`
     (QA-02b).
   - **El context processor** arma, solo en modo campo, `lugar_de_trabajo`:
     - con uno, su nombre («Norte»);
     - con dos, «Norte y Sur»;
     - con más, «3 invernaderos»;
     - con ninguno, nada, y la línea no muestra el invernadero.

     Una sola consulta por pedido, guardada en el `request` como la identidad.
   - **Pruebas** (`core/tests/test_ui14_campo.py` y `maestros/tests/test_invernaderos_de_cuenta.py`):
     - el Capataz con uno, con dos (uno de nombre con tilde y otro en mayúscula, por el orden) y con un invernadero inactivo, que no cuenta;
     - el Técnico;
     - el Transportista con y sin invernadero;
     - un rol de oficina no consulta nada (`assertNumQueries`).
2. **Cabecera de campo** (ficha CabeceraCampo; verde).
   - **Dónde va:** en `base_con_sesion.html`, con `modo_campo` el `header.top` pasa a la cabecera del componente:
     - **fondo:** `--org-marca`, con la esquina de hoja abajo;
     - **primera línea:** el logo en un recuadro blanco de 52 px (`_logo.html`, con las iniciales si no hay logo, como dejó UI-13), el
       nombre de la organización, la campana y el avatar, los dos de 44 px;
     - **segunda línea:** en una etiqueta blanca, la fecha («sábado 12 de diciembre»), `lugar_de_trabajo` y el estado de conexión.
   - **Estado de conexión:**
     - el servidor dibuja «En línea» con su ícono, en `--estado-correcto`;
     - `infoponia.js` escucha `online` y `offline` y lo cambia a «Sin conexión», con su ícono en `--estado-critico`, y vuelve;
     - el elemento lleva `role="status"`, así el cambio se anuncia;
     - sin JavaScript queda «En línea», como hoy.
   - **Pie:** el pie de campo pasa al componente Pie (el mismo de UI-13, en una columna). Sale de ahí el estado de conexión, que está en la
     cabecera.
   - **Pruebas:**
     - el Capataz ve la cabecera con la organización, la fecha, «Norte» y «En línea», y no ve el menú lateral ni el botón «Menú»;
     - la prueba del pie de UI-02 se actualiza: en el modo campo el estado está en la cabecera y no en el pie;
     - un rol de oficina no recibe la cabecera de campo.
3. **El menú de la cuenta en campo** (verde).
   - **Qué suma:** en el modo campo, el menú de la cuenta (el `pop` de `base_con_sesion.html`) trae, arriba de «Cambiar de cuenta», un
     enlace fijo «Inicio» (a `core:inicio`) y después las entradas que arma `menu_de(rol)`. Hoy `menu_de` no devuelve nada para el
     Capataz ni para el Técnico, y devuelve «Mi ruta» para el Transportista (`comercial/apps.py`, línea 217).
   - **Si el rol no tiene entradas propias,** solo «Inicio».
   - **Medidas:** cada entrada de 44 px como mínimo.
   - **Pruebas:** el Transportista ve «Mi ruta» en el menú de la cuenta, con su enlace; el Capataz y el Técnico ven «Inicio».
4. **Pantallas sin sesión** (verde).
   - **Fondo:** `base_sin_sesion.html` usa el color 4 (`--org-fondo`).
   - **Arriba:** el logo de la organización grande (`_logo.html`, recuadro blanco) y su nombre en 24 px.
   - **Debajo de la tarjeta,** centrada, la firma de InfoPonia: `core/marca/infoponia-logo.svg` de 24 px de alto, con `alt="InfoPonia"`, y
     «versión {{ INFOPONIA_VERSION }}» en 12 px. Sale «Sistema de gestión InfoPonia» de debajo del nombre, para no repetirlo.
   - **Tarjeta:** el formulario sigue en ella, con los estilos de UI-12 (campos y botón de 48 px).
   - **Pruebas:**
     - iniciar sesión sin logo muestra las iniciales; con logo, la imagen;
     - la firma está con su `alt`;
     - el fondo usa `--org-fondo` (afirmación sobre la regla `.auth` de la hoja);
     - las de `test_usr_ini_ses.py` que buscan «Sistema de gestión InfoPonia» se actualizan.
5. **Portales del cliente y del proveedor** (verde).
   - **Base común:** `cliente/base.html` y `proveedor/base.html` toman el mismo marco que el ingreso: fondo en el color 4, el logo de la
     organización (`_logo.html` en lugar de `{% icono "leafmark" %}`), su nombre y el subtítulo de hoy («Su compra», «Pedido de
     cotización»), y la firma de InfoPonia al pie.
   - **Diferencias con el ingreso:** sin la tarjeta angosta de 420 px (D-88, punto 4) y sin nada de una sesión.
   - **Reglas de marco:** las de `comercial.css` y `compras.css` que hoy dibujan el marco (`.portal`, `.portal-marca`, `.portal-p`) pasan a
     una sola regla común en `infoponia.css`. Las de cada portal quedan solo para su contenido.
   - **Pruebas:**
     - cada portal, con y sin logo de la organización, muestra el logo o las iniciales, el nombre y la firma;
     - ningún dato de una sesión aparece aunque el pedido venga con una sesión abierta (las pruebas de D-65 y D-88 que ya lo comprueban,
       corridas).
6. **Recorrido** (`core/tests/test_recorrido_ui14_campo_y_portales.py`, D-96), con la demo:
   - el Capataz, el Técnico y el Transportista entran y ven su cabecera con su invernadero;
   - el Transportista abre «Mi ruta» desde el menú de la cuenta;
   - se cierra la sesión y la pantalla de ingreso muestra la organización y la firma;
   - se abre el portal del cliente con un enlace válido de la demo (como en las pruebas de COM-06b) y el del proveedor (como en las de
     CMP-02b), y los dos muestran el marco nuevo y siguen funcionando hasta el final del envío.
7. Red de pantallas entera, comando de pruebas y M1 a M4. La línea de base no debería cambiar: las entradas del menú de la cuenta no son
   rutas nuevas. Si cambia, cada línea va al «Cierre» con su motivo.

Si el tiempo apremia, lo último que se recorta es: el paso 3 (se anota para UI-16).

## Hecho cuando

- El celular de campo tiene la cabecera del rediseño, con su invernadero y el estado de conexión real, y el menú de la cuenta con las
  secciones del rol.
- El ingreso y los portales muestran el logo real de la organización (o sus iniciales), el fondo en el color 4 y la firma de InfoPonia.
- Ningún formulario ni enlace de los portales cambió.
- Pruebas: `core/tests/test_ui14_campo.py`, `maestros/tests/test_invernaderos_de_cuenta.py`,
  `core/tests/test_recorrido_ui14_campo_y_portales.py` y las actualizadas.
- Comando de pruebas: `python manage.py test core.tests maestros.tests comercial.tests compras.tests demo.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`

## Verificación a mano

### Verifiqué (Claude Code, con el cliente de Django y las bases `test_…`)

- El recorrido `core/tests/test_recorrido_ui14_campo_y_portales.py` (7 pruebas, OK) con la demo cargada: el Capataz, el Técnico y el Transportista entran por la pantalla de ingreso y ven la cabecera de campo con «Norte» y «En línea» (el Capataz 2, «Sur»), sin menú lateral; el Transportista abre «Mi ruta» desde el menú de la cuenta; al cerrar la sesión el ingreso muestra el logo (o las iniciales) y la firma; el portal del cliente (abrir el enlace, revisar, confirmar y «Gracias») y el del proveedor (abrir el enlace, revisar, enviar la cotización) muestran el marco nuevo en cada pantalla y siguen funcionando hasta el final.
- El comando de «Hecho cuando» completo (ver «Cierre», M1).
- Sin migraciones: no hay `sqlmigrate`.

### Lo cubre una prueba

- La cabecera de campo (organización, fecha, invernadero, «En línea», `role="status"`, sin menú lateral ni «Menú»), el pie sin «En línea» y el menú de la cuenta con «Inicio» y «Mi ruta»: `core/tests/test_ui14_campo.py` y el recorrido.
- El invernadero de la cuenta (solo activos, orden con tilde y mayúscula, una consulta por pedido, «N invernaderos»): `maestros/tests/test_invernaderos_de_cuenta.py` y `core/tests/test_ui14_campo.py`.
- El aviso «transportistas sin invernadero» con un invernadero inactivo, también por el camino real con los servicios: `maestros/tests/test_prod_cns_inv.py` (`ProdCnsInvTransportistasSinInvernaderoTests`).
- La insignia «Inactivo» en Mi perfil y en la ficha de la cuenta: `maestros/tests/test_datos_de_cuenta_transportista.py`.
- El marco del ingreso y de los dos portales (logo o iniciales, nombre, firma con su `alt`, `--org-fondo` en `.auth`, sin `leafmark` ni «Sistema de gestión InfoPonia»): `core/tests/test_ui14_campo.py` y el recorrido. Que los portales no muestran datos de una sesión: las pruebas D-65 y D-88 existentes (corridas).

### No pude verificar

- Cómo se ve: colores, tamaños, la esquina de hoja de la cabecera, el recuadro del logo, el aire de la firma. El cliente de Django no pinta nada.
- El JavaScript del estado de conexión (`online` y `offline`): solo revisé que el archivo tenga sintaxis válida.
- El CSRF real y el encabezado `Origin` en los dos portales y en el ingreso: es el paso de «navegador real».
- El comportamiento en un celular real y sin JavaScript.

### Antes de empezar

1. Base local migrada y servidor: `python manage.py migrate` y `python manage.py runserver` (en `http://localhost:8000/`). No hay migraciones nuevas.
2. Las cuentas de campo: si tu base de desarrollo ya tiene un Capataz, un Técnico y un Transportista con invernadero, usalos. Si no, creá a mano un invernadero «Norte», un Capataz, un Técnico y un Transportista asignado a «Norte» (y, para el paso 6, un segundo invernadero «Sur»). La contraseña la ponés vos; no la escribas en ningún archivo del repo.
3. Para los portales hace falta un **enlace real**: uno del cliente (una compra-venta «pendiente de decisión» con faltante, que genera el enlace por correo) y uno del proveedor (un pedido en cotización con un proveedor invitado). Con `CORREO_CONSOLA=1` el correo con el enlace sale en la consola de `runserver`. Si no podés armarlos, hacé solo los pasos 1 a 9 y anotalo.
4. Mirá todo a **360 px** (DevTools, F12, modo celular) o en un celular, salvo los pasos de las pantallas sin sesión, que se ven en ambos anchos.

### Pasos

**El celular de campo**

1. Entrá con el **Capataz** de «Norte». Tiene que haber una cabecera del color 2 con la esquina inferior derecha muy redondeada. Primera línea: el logo en un recuadro blanco (o las iniciales si no hay logo), el nombre de la organización, la campana y el avatar (los dos tocables, de 44 px). Segunda línea: la fecha («lunes 21 de diciembre»), un punto y «Norte», y una etiqueta blanca verde «En línea» con un tilde. No hay botón «Menú» ni menú lateral.
2. Entrá con el **Técnico** de «Norte» y con el **Transportista** asignado a «Norte»: misma cabecera, con «Norte».
3. **Estado real de la conexión.** Con la pantalla de campo abierta, abrí DevTools → pestaña «Network» → «Throttling» → **Offline** (o poné el celular en modo avión). La etiqueta tiene que pasar a **«Sin conexión»**, roja, con una cruz. Volvé a «No throttling» (o sacá el modo avión): vuelve a **«En línea»** verde con el tilde. Con la pantalla abierta ya sin conexión, recargarla no es posible (no hay trabajo sin conexión: es mejora futura).
4. **Pie.** Bajá hasta el final: isotipo, «InfoPonia · versión …» y el © en una columna centrada, sobre fondo claro. **No** dice «En línea» (ahora está arriba).
5. **Menú de la cuenta.** Tocá el avatar. Con el **Capataz** y el **Técnico** aparece «Inicio» y después «Cambiar de cuenta», «Mi perfil» y «Cerrar sesión» como siempre; con el **Transportista** aparecen «Inicio» y **«Mi ruta»**. Tocá «Mi ruta»: abre su ruta. Cada entrada se toca con comodidad (alto de 44 px o más). «Inicio» vuelve al Inicio.
6. **Invernaderos.** Con un Capataz asignado a **dos** invernaderos activos la línea dice «Norte y Sur» (ordenados por nombre); con tres o más, «3 invernaderos»; con ninguno activo, la línea muestra solo la fecha. Un invernadero dado de baja no se muestra en la cabecera, para ningún rol.
7. **Transportista con invernadero dado de baja** (nuevo en esta tarea). Con el Gerente: da de baja la cuenta del Transportista, después da de baja su invernadero y reactivá la cuenta. En el Inicio de invernaderos del Gerente, en «Personal por asignar», tiene que aparecer ese Transportista («Transportista sin invernadero: no recibe entregas.»). Abrí su ficha y «Mi perfil» con su cuenta: en «Invernadero» sigue «Norte» con una insignia **gris «Inactivo»** al lado (es el historial; no se borró). Reactivá el invernadero: el aviso desaparece y la insignia también.
8. **Sin JavaScript** (opcional): desactivá JavaScript y recargá cualquier pantalla de campo: la cabecera se ve igual y la etiqueta queda en **«En línea»**.

**Pantallas sin sesión**

9. Cerrá sesión y mirá **«Iniciar sesión»**. Fondo del color 4 (si la organización no tiene color 4 cargado, el fondo habitual), arriba el logo en un recuadro blanco grande (88 px) y debajo el nombre de la organización en grande. **No** dice «Sistema de gestión InfoPonia». Después la tarjeta con el formulario, y debajo, centrada, la firma: el logo de InfoPonia (24 px de alto) y «versión …».
10. **Con y sin logo.** Con el Gerente, en «Configuración → Identidad visual», cargá un logo: en el ingreso aparece la imagen. Quitalo: aparecen las **iniciales** de la organización. Cargá un **color 4** (por ejemplo `#E8F1EC`): el fondo del ingreso cambia a ese color; el texto sigue legible.
11. Mirá también «¿Olvidó su contraseña?» y, si tenés una invitación pendiente, la pantalla de la invitación: misma marca y firma. Una dirección inexistente (por ejemplo `/algo-que-no-existe/` sin sesión) muestra la página de error con la misma marca.

**Portales**

12. **Portal del cliente.** Abrí el enlace de la decisión de faltante en una **ventana privada**. Tiene que verse: fondo del color 4, el logo de la organización (o las iniciales) en recuadro blanco, el nombre, el subtítulo «Su compra» y, al pie, la firma de InfoPonia. **No** aparece el ícono de la hoja (`leafmark`), ni el menú, ni la campana, ni el nombre de ninguna cuenta. El contenido del portal (opciones, resumen, botón «Confirmar decisión») es el de siempre.
13. **Navegador real (cliente).** En esa ventana privada, elegí una opción, tocá «Revisar», revisá el resumen y **confirmá la decisión hasta el final** («Gracias. Recibimos su decisión.»); después volvé a abrir el mismo enlace: tiene que avisar que el enlace ya no se puede usar. Si aparece una página «Prohibido (403)» o «Verificación CSRF fallida», o un error en la consola (F12), avisá: lo más probable es un encabezado que el cliente de Django no ve (D-65, D-88).
14. **Portal del proveedor.** Abrí el enlace del pedido en otra ventana privada. Misma marca que el cliente, con el subtítulo «Pedido de cotización» y la firma al pie.
15. **Navegador real (proveedor).** Completá cantidad, precio, plazo y validez de una línea, tocá «Revisar», luego **enviá la cotización hasta el final**; después volvé a abrir el enlace: tiene que avisar que el enlace ya no se puede usar o que ya cotizó. Mismo aviso si aparece un 403 o un error de CSRF.
16. **Con y sin logo y con color 4.** Repetí los pasos 12 y 14 (solo mirar) con el logo cargado y sin él, y con el color 4 cargado y vacío.
17. **Sin JavaScript** (opcional): con JavaScript desactivado, el ingreso y los dos portales funcionan igual (son formularios comunes).
18. **A 360 px:** la marca (logo, nombre y subtítulo) y la firma no se desbordan en el ingreso ni en los portales, y el formulario del portal se lee sin desplazarse hacia los costados.

## Cierre

**Qué se hizo** (los pasos del plan, en orden):

1. **Invernadero de la cuenta de campo.** Punto de extensión `registrar_invernaderos_de_cuenta` / `invernaderos_de_cuenta` en `core/extensiones.py`; el registrante `maestros.servicios.invernaderos.invernaderos_de_cuenta` (solo invernaderos **activos**, ordenados con `core/orden.py`, una consulta; otros roles `[]` sin consultar) registrado en `maestros/apps.py`; `lugar_de_trabajo` en el context processor `marco` (solo en modo campo, guardado en el `request`: 1 → «Norte», 2 → «Norte y Sur», 3 o más → «3 invernaderos», ninguno → vacío).
2. **Cabecera de campo.** `header.top.cabecera-campo` de dos líneas en `base_con_sesion.html` (logo con `_logo.html`, nombre, campana, avatar; fecha, invernadero y estado de conexión con `role="status"`); bloque nuevo en `infoponia.js` (`online`/`offline`/`pageshow`; sin JavaScript queda «En línea»); el pie de campo es el mismo de UI-13 en una columna, sin «En línea»; salen `.sdot` y `.field footer.bot` (verde) de `infoponia.css`; filas y alturas del marco solo bajo `.shell.field` (`:root` no se tocó).
3. **Menú de la cuenta en campo.** «Inicio» fijo y las entradas de `menu_de(rol)` (el Transportista ve «Mi ruta»), arriba de «Cambiar de cuenta».
4. **Pantallas sin sesión.** `base_sin_sesion.html`: logo grande en recuadro blanco, nombre, sin «Sistema de gestión InfoPonia», y la firma (`core/_firma_infoponia.html`).
5. **Portales.** `cliente/base.html` y `proveedor/base.html` con el mismo bloque de marca (`_logo.html` en vez de `leafmark`) y la firma; las reglas de marco `.portal`, `.portal-avisos` y `.portal-p` pasaron de `comercial.css` y `compras.css` a `infoponia.css` (ahí también `.auth-brand` y `.firma-infoponia`). Ningún formulario, campo, enlace ni mensaje cambió.
6. **Recorrido** `core/tests/test_recorrido_ui14_campo_y_portales.py`.

**Fuera de «Permitido», con permiso del estudiante** (21/12/2026):

- `core/templates/core/_firma_infoponia.html` (parcial nuevo; lo incluyen `base_sin_sesion.html`, `cliente/base.html` y `proveedor/base.html`).
- `maestros/servicios/invernaderos.py`, `transportistas_sin_invernadero` (regla 5 de PROD-CNS-INV): el Transportista **activo** cuyo invernadero está **inactivo** cuenta como «sin invernadero», igual que el que no tiene fila. La fila de `TransportistaInvernadero` no se toca ni se borra (D-55, puntos 7 y 8; regla 3 de PROD-BAJ-INV): sigue como historial y, al reactivar la cuenta, vuelve a su invernadero.
- `maestros/servicios/transportistas.py` (`datos_de_cuenta`) y `core/extensiones.py` (`DatoDeCuenta` suma el campo opcional `marca`): el invernadero inactivo se muestra con la insignia «Inactivo», con la clase `status-neutral` (el sistema marca en gris un invernadero dado de baja), en `core/templates/core/mi_perfil.html` y `core/templates/core/usuarios/ficha.html`.
- `maestros/forms.py`: el texto de «Marca» de `TEXTOS_DE_LOS_PAPELES` ahora es «Menú lateral, avatar sin foto, cabecera del celular de campo y franja de los comprobantes impresos.» (lo anotó UI-13; lo de los comprobantes sigue siendo de UI-21).

**Pruebas nuevas:** `maestros/tests/test_invernaderos_de_cuenta.py`, `core/tests/test_ui14_campo.py`, `core/tests/test_recorrido_ui14_campo_y_portales.py`.

**Pruebas actualizadas** (afirmaban lo que cambia a propósito):

- `core/tests/test_interfaz.py`: `test_ui02_el_pie_dice_en_linea_solo_en_el_modo_campo` pasó a `test_ui02_el_estado_de_conexion_esta_en_la_cabecera_de_campo_y_no_en_el_pie`.
- `core/tests/test_ui13_marco.py`: `test_ui13_el_pie_de_campo_conserva_en_linea` pasó a `test_ui13_el_pie_de_campo_es_el_mismo_y_no_dice_en_linea`.
- `maestros/tests/test_configuracion_vistas.py`: el texto de «Marca» y la afirmación de que «celular de campo» **no** aparecía, ahora invertida.
- `maestros/tests/test_prod_cns_inv.py`: clase nueva `ProdCnsInvTransportistasSinInvernaderoTests` (4 pruebas, una por el camino real: baja del Transportista, baja del invernadero, reactivación de la cuenta).
- `maestros/tests/test_datos_de_cuenta_transportista.py`: casos nuevos de la marca «Inactivo» en el servicio y en las dos pantallas.

**Lo que difiere de lo escrito en la documentación** (va a `docs/temas_abiertos.md`):

- La tarea pide `assertNumQueries` para «un rol de oficina no consulta nada»; la prueba comprueba que el registrante **no se llama** (el procesador de contexto hace otras consultas de sesión que no son nuestras).
- «Leer» pide la sección «Pantallas» de `enlace_del_cliente.md` y de `enlace_del_proveedor.md`: ninguno de los dos la tiene (solo «plantilla base propia, sin menú ni campana»). Alcanzó con eso.
- El paso 4 pide actualizar pruebas de `test_usr_ini_ses.py` que busquen «Sistema de gestión InfoPonia»: ninguna lo busca; no hubo nada que actualizar.
- `.portal-marca` desapareció como clase (el bloque de marca es `.auth-brand`, común al ingreso y a los portales); `test_colores_en_el_marco.py` solo afirma `.portal` con `fondo-marca`, que se conserva.
- La fecha y el invernadero de la segunda línea van como texto blanco sobre la cabecera y solo «En línea» lleva etiqueta blanca (como en `bundle.css`), y no los tres dentro de una etiqueta.
- Las alturas `--header-height` y `--footer-height` se redefinen solo bajo `.shell.field`, porque la prueba de UI-12 fija las de `:root`.
- El recorrido arma los dos portales con las fábricas de COM-04c y CMP-02a sobre la demo: la demo no trae compra-ventas con faltante ni un pedido abierto a cotizar.
- La red de pantallas (`demo/tests/test_red_de_pantallas.py`, dentro del comando) pasa **sin cambios**: la línea de base `demo/tests/datos/pantallas_esperadas.json` no se tocó (las entradas del menú de la cuenta no son rutas nuevas).

**Pantallas: lo que se corrigió del prototipo (D-61):** nada; el prototipo no se consultó más allá del `bundle.css` de la ficha.

**M1. Resultado del comando de pruebas:**

`python manage.py test core.tests maestros.tests comercial.tests compras.tests demo.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion` → **Ran 7098 tests in 466.035s — OK** (21/12/2026; sin fallas ni errores).
