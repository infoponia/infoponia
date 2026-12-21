# UI-14 · Marco de campo, pantallas sin sesión y portales

Estado: pendiente | App: core (y el punto de extensión que registra maestros, y el marco de los portales de comercial y compras) | Rama: feature/ui-14-campo-ingreso-portales | Ronda: «Rediseño 1» (D-01-ui)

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

## Verificación a mano (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code escribe los pasos para el estudiante, con mucho detalle (D-96). Tienen que incluir:
- en el celular (o el navegador a 360 px), entrar como Capataz, Técnico y Transportista de la demo; ver la cabecera y el invernadero; activar el modo
  avión (o «Offline» en las DevTools) y ver «Sin conexión», y volver;
- el menú de la cuenta del Transportista con «Mi ruta»;
- el ingreso con y sin logo cargado, y con un color 4 cargado;
- el paso de «navegador real» (ventana privada) en el portal del cliente y en el del proveedor, enviando hasta el final, como piden
  docs/patrones/verificacion_a_mano.md, D-65 y D-88;
- todo también sin JavaScript (el estado queda en «En línea»).
Antes de los pasos van las tres listas: Verifiqué, Lo cubre una prueba y No pude verificar. -->

## Cierre (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code suma las pruebas actualizadas y las reglas de los portales que pasó a infoponia.css. -->
