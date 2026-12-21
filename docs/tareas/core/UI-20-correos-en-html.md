# UI-20 · Correos en HTML, con su versión de texto, la identidad de la organización y respuesta a una persona

Estado: pendiente | App: core (`core/correo.py` y la estructura común) y las plantillas de correo de cada app | Rama: feature/ui-20-correos | Ronda: «Rediseño 1» (D-01-ui)

Depende de: UI-12 (el logo en `core/static/core/marca/`) y CMP-08 (las cantidades legibles), mergeadas. Si alguna no está, frená.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo
que necesitás no está en «Leer», frená (L9).

Lo amarillo, aprobado en D-01-ui (punto 12), es esto:
- `core/correo.py` arma las dos versiones y acepta `responder_a`;
- los servicios que llaman a `enviar_correo` pasan, en cada llamada, quién responde. Solo se suma ese argumento: no cambia ninguna regla,
  destinatario, asunto ni momento del envío;
- un punto de extensión de solo lectura para el logo y los datos de contacto de la organización.

**Qué resuelve.** Hallazgo 14 de la línea de base y objetivo 7 del rediseño («profesionalismo hacia afuera»). Hoy los 31 correos salen en
texto plano, con el enlace crudo y sin la identidad de la organización. Pasan a tener dos versiones juntas (`multipart/alternative`):
- **HTML,** con la estructura del componente Correo: cabecera con el logo y el nombre de la organización sobre su color de marca, el trámite
  y el título, el saludo y los datos clave en un recuadro, un solo botón con el enlace también escrito, los riesgos en el aviso ámbar y, al
  pie, los datos de la organización, por qué le llega el correo y «Enviado con InfoPonia»;
- **texto,** la de hoy, que siguen leyendo los programas que no muestran HTML y algunos lectores de pantalla.

Los correos de comercial responden a la Vendedora del contrato: hoy salen de una dirección sin respuesta, y lo que el cliente contesta no le
llega a nadie. Bocetos validados: ronda 5 del lienzo (17/12/2026).

## Casos de uso incluidos

No cambia ninguna regla ni ningún destinatario. Cambia la forma de los correos de USR-ALT-USR (invitación), USR-RCP-CTR (recuperar la
contraseña), CMP-ENV-COT, CMP-APR-ODC, CMP-CNL-PED, CMP-REG-RCP, CMP-CRR-FLT, CMP-COR-RCP, CMP-EMT-RCL, CMP-REG-PAG, COM-REG-CVT,
COM-PCT-SUM, COM-PNF-ENT, COM-CNC-ENT, COM-CNF-ENT, COM-DCD-FLT, COM-REG-CBR, COM-CNL-CVT, la resolución de las solicitudes de revisión (COM-EVL-DSC, COM-RSV-QJA) y la resolución de suministros por incumplimientos (COM-RSV-SUM),
y del aviso de alerta crítica del IoT (IOT-ENT-INF). Los textos de cada correo ya están en sus plantillas `.txt` y en los extractos.

## Leer

- Decisiones: **D-01-ui** (puntos 12 y 14), D-54 (`core/correo.py` es el único lugar de envío), D-33, D-35, D-14 (el envío va fuera de la
  transacción), D-48, D-65, D-88, D-106 (el logo: R2 con URL firmada de una hora, que no sirve en un correo), D-109 (punto 7: «usted» hacia
  afuera y el dinero con su filtro).
- Diseño: la ficha Correo de `docs/diseno/componentes/` (reglas técnicas: 600 px, tablas y estilos en línea, botón hecho con una tabla,
  legible sin imágenes) y `docs/diseno/README.md` («Correos y documentos»).
- Reglas: `.claude/rules/interfaz.md` («Redacción»: trato y avisos), `.claude/rules/pruebas.md`.
- API: `docs/api/` (el contrato del correo de `core`, D-54).
- Código a leer:
  - `core/correo.py`, `core/identidad.py`, `core/extensiones.py` (`Identidad`, `registrar_identidad_de_la_organizacion`) y el registrante de
    la identidad en `maestros` (`perfil.identidad`);
  - las 31 plantillas `.txt` y sus llamadas: en `core/servicios.py` y en `compras`, `comercial` e `iot` (Grep `enviar_correo(` y `correos/`,
    `correo/`);
  - `config/settings.py` (`DEFAULT_FROM_EMAIL`, `URL_DEL_SITIO`, `CORREO_CONFIGURADO`);
  - las pruebas que leen `mail.outbox` (Grep `mail.outbox`).

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Rutas: ninguna.
- Permitido:
  - `core/correo.py`;
  - `core/extensiones.py`: un punto de extensión `registrar_datos_para_correos(funcion() -> DatosParaCorreos)`, con
    `DatosParaCorreos = namedtuple("DatosParaCorreos", "direccion telefono correo cuit logo logo_tipo")` (`logo` en bytes o `None`);
  - el registrante en `maestros` (lee el perfil y, si hay logo, sus bytes del almacenamiento, sin URL firmada);
  - `core/templates/core/correos/base.html` (nuevo, la estructura común) y una plantilla `.html` junto a cada `.txt`;
  - las llamadas a `enviar_correo`, para sumar `responder_a`;
  - los textos que cambian en las `.txt` (paso 5);
  - las pruebas que leen `mail.outbox` y afirman lo que cambia: se actualizan y se listan en el «Cierre».
- `enviar_correo` sigue con su firma de hoy (`cuenta`, `asunto`, `plantilla`, `contexto`). Lo nuevo va como argumentos con nombre y con valor
  por omisión, así nadie se rompe.
- Dependencias nuevas: ninguna (`EmailMultiAlternatives` y `MIMEImage` son de Django y de Python).
- Fuera de alcance: el PDF adjunto (UI-21), que suma `adjuntos` sobre esto.

## Los 31 correos

Cuatro formas (componente Correo).

| Forma | Correos | Responde a |
|---|---|---|
| **Con un enlace para actuar** (botón y enlace escrito; aviso «El enlace es personal. Por seguridad, no lo comparta con otras personas.») | `compras/correo/invitacion.txt`; `comercial/correos/enlace_faltante.txt`, `confirmacion_entrega.txt`; `core/correos/invitacion.txt`, `recuperar_contrasena.txt` | Invitación a cotizar: ver «Decisión pendiente». Cliente: la Vendedora del contrato. Cuentas: nadie (`DEFAULT_FROM_EMAIL`) |
| **Comprobante** (en UI-21 lleva el PDF) | `comercial/correos/comprobante_compra_venta.txt`, `comprobante_suministro.txt`, `comprobante_de_entrega.txt`, `comprobante_de_venta.txt`, `comprobante_de_cobro.txt`, `indemnizacion.txt` | La Vendedora del contrato |
| **Aviso** (un hecho y, si hace falta, qué hacer) | `comercial/correos/acuse_confirmacion.txt`, `acuse_faltante.txt`, `aviso_mora.txt`, `cancelacion_compra_venta.txt`, `entrega_cambio_de_fecha.txt`, `entrega_planificada.txt`, `faltante_cubierto.txt`, `resolucion_suministro.txt`, `solicitud_aceptada.txt`, `solicitud_rechazada.txt`; `compras/correo/acuse.txt`, `aprobacion.txt`, `cancelacion.txt`, `cierre_faltante.txt`, `correccion.txt`, `descarte.txt`, `pago.txt`, `recepcion.txt`, `reclamo.txt` | Comercial: la Vendedora del contrato. Compras: ver «Decisión pendiente» |
| **Interno** (al personal, en voseo) | `iot/correo/alerta_critica.txt` | Nadie |

**Decidido por el estudiante el 17/12/2026: a quién responden los correos al proveedor** (D-01-ui, punto 12):
- los del pedido, la orden y la recepción (invitación, acuse, cancelación, descarte, aprobación, recepción, corrección, cierre con
  faltante y reclamo) responden al Agrónomo del invernadero de destino del pedido;
- el del pago, a la cuenta que registró el pago (el Contador, o el Gerente sin Contador).

Si la cuenta que corresponde no tiene correo, ese correo sale sin `reply_to`, como hoy.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **`core/correo.py`.**
   - **La HTML:** `enviar_correo(cuenta, asunto, plantilla, contexto, *, responder_a=None)` arma la versión de texto con la plantilla `.txt`,
     como hoy. Si existe la plantilla con el mismo nombre terminada en `.html`, arma también la HTML y envía las dos con
     `EmailMultiAlternatives`. Sin `.html`, sale solo el texto, como hoy.
   - **El contexto de las dos** suma `organizacion` (el nombre, el color de marca y el principal ya ajustados por `core/identidad.py`, y los
     datos de `DatosParaCorreos`) y `url_del_sitio`.
   - **Logo de la organización:**
     - **Si hay logo,** va incrustado (`MIMEImage` con `Content-ID`, `cid:logo-organizacion`), nunca por URL: la URL firmada de R2 vence a
       la hora (D-106).
     - **Si no hay, o leerlo falla,** la cabecera muestra las iniciales en el recuadro blanco y la falla va al registro de errores, sin el
       contenido del correo, como ya hace con el envío.
   - **Logo de InfoPonia:** `infoponia-logo-correo.png` por URL absoluta (`URL_DEL_SITIO` más la ruta de `static`), con `alt="InfoPonia"`.
     Sin `URL_DEL_SITIO`, solo el texto «Enviado con InfoPonia».
   - **`responder_a`:** una lista de direcciones. Las vacías se descartan.
   - **Lo que no cambia:** el registro de fallas y que se llame fuera de una transacción (D-14).
   - **Pruebas** (`core/tests/test_ui20_correo.py`):
     - con `.html`, el mensaje de `mail.outbox` tiene `alternatives` con `text/html`;
     - sin `.html`, solo texto;
     - el `cid` del logo cuando hay logo, y las iniciales cuando no hay o leerlo falla (registrante falso que levanta una excepción);
     - `reply_to` con y sin `responder_a`;
     - el logo de InfoPonia con y sin `URL_DEL_SITIO`.
2. **Datos de la organización para correos** (`core/extensiones.py` y `maestros`; amarillo, solo lectura).
   - **Qué devuelve el registrante:** la dirección, el teléfono, el correo y el CUIT del perfil de la organización (los que estén cargados)
     y, si hay logo, sus bytes y su tipo.
   - **Lectura del logo:** con el almacenamiento de Django (`default_storage.open`), nunca con la URL firmada.
   - **Sin perfil:** todo vacío.
   - **Pruebas:** con perfil completo, sin logo y sin perfil; el logo se lee del almacenamiento de pruebas.
3. **La estructura común** (`core/templates/core/correos/base.html`; componente Correo).
   - **Forma técnica:** un ancho máximo de 600 px, armado con tablas y estilos en línea; la letra Atkinson con Arial de respaldo; sin
     imágenes de fondo; el botón hecho con una tabla («a prueba de balas»).
   - **Cabecera y cuerpo:** la cabecera en el color de marca de la organización (el 2, o el que derive `core/identidad.py`), con el logo en
     un recuadro blanco y el nombre. Después, una línea chica en el color principal con el trámite y su código, y el título con el hecho.
   - **Bloques del contenido:** `saludo`, `datos` (el recuadro), `boton` (texto y URL, con el enlace escrito debajo), `aviso` (ámbar) y
     `cuerpo`.
   - **Pie:** los datos de la organización, por qué le llega el correo y «Enviado con InfoPonia».
   - **Legibilidad:** se tiene que poder leer sin imágenes y a 360 px.
   - **Prueba:** se dibuja con cada bloque y sin los opcionales. El HTML no tiene `<script>`, `<form>`, `<style>` con `@import` ni imágenes
     de fondo.
4. **Una `.html` por correo**, con la estructura común y el contenido de su `.txt`.
   - **Trato:** usted hacia afuera, vos al personal. El dinero con el filtro de su app.
   - **Botón:** un solo botón por correo, el de la acción principal (por ejemplo, «Cotizar» o «Confirmar la recepción»), y en los demás
     ninguno.
   - **Contenido:** la versión de texto no se toca, salvo lo del paso 5. Las dos tienen que decir lo mismo; si una prueba de un correo afirma
     un texto, la `.html` lo tiene que tener también.
   - **Pruebas:**
     - por cada uno de los 31, que se envía con las dos versiones y que la HTML trae el asunto como título, el botón (si tiene) con la
       misma URL que el texto, y el pie;
     - las pruebas de cada correo, corridas sin cambios, salvo las del paso 5.
5. **Textos que cambian** (bocetos de la ronda 5, validados el 17/12/2026; cada uno en las dos versiones):
   - **Comprobantes:** ya no dicen «responda este correo». Nombran a la Vendedora con su correo («Si tiene dudas, escríbale a Sofía Acosta,
     sofia.acosta@…»), y la respuesta le llega por `reply_to`.
   - **Correos con un enlace:** el aviso «El enlace es personal. Por seguridad, no lo comparta con otras personas.».
   - **Alerta crítica interna:**
     - suma el botón «Ver la alerta», a la ficha de la alerta (`alertas:detalle`, URL absoluta);
     - deja de decir «entrá al menú Alertas», porque el menú ya no la tiene (UI-13);
     - para el nivel de la solución, la frase debajo del botón es «La alerta se resuelve cuando el nivel del tanque vuelve a la normalidad.».
   - **Pruebas:** las de cada correo que afirmaban los textos viejos se actualizan.
6. **`responder_a` en cada llamada.** Comercial pasa el correo de la Vendedora del contrato (o de quien registró la operación, si el contrato
   no tiene Vendedora: frená si no hay una regla para eso en el caso de uso). Compras pasa lo decidido arriba (Agrónomo del invernadero de destino; para el pago, quien lo registró).
   - **Pruebas:** un comprobante de compra-venta tiene `reply_to` con la Vendedora; la invitación a una cuenta no tiene.
7. **Recorrido** (`core/tests/test_recorrido_ui20_correos.py`, D-96):
   - la Vendedora registra una compra-venta para un cliente con correo y el comprobante sale con las dos versiones, el logo incrustado y
     `reply_to`;
   - el Agrónomo realiza un pedido y la invitación sale con el botón «Cotizar» y el enlace escrito;
   - una alerta crítica de nivel sale con «Ver la alerta».
8. Red de pantallas entera, comando de pruebas y M1 a M4.

## Hecho cuando

- Los 31 correos salen en HTML y texto, con la identidad de la organización, legibles sin imágenes y a 360 px, con su forma.
- Los de comercial responden a la Vendedora, y los de compras según la decisión.
- Los textos del paso 5 están cambiados en las dos versiones.
- Pruebas: `core/tests/test_ui20_correo.py`, las de cada correo (actualizadas y listadas) y `core/tests/test_recorrido_ui20_correos.py`.
- Comando de pruebas: `python manage.py test --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion` (la suite entera: hay
  correos en cuatro apps).

## Verificación a mano (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code escribe los pasos para el estudiante, con mucho detalle (D-96). El cliente de Django no ve cómo se dibuja un correo, así
que la prueba de verdad es en programas de correo reales:
- con el envío configurado contra una casilla de prueba (cómo, sin escribir contraseñas en archivos versionados), mandar a una cuenta de Gmail y
  a una de Outlook: la invitación a cotizar, un comprobante de compra-venta, un aviso de mora y la alerta crítica;
- mirarlos en la computadora y en el celular, con las imágenes bloqueadas y desbloqueadas, en modo oscuro;
- contestar el comprobante y ver que la respuesta le llega a la Vendedora;
- abrir el botón y el enlace escrito: llevan al mismo lugar.
Antes de los pasos van las tres listas: Verifiqué, Lo cubre una prueba y No pude verificar. -->

## Cierre (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code suma: la decisión de compras como quedó, los textos cambiados y las pruebas actualizadas. -->
