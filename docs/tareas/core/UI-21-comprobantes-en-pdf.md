# UI-21 · Comprobantes en PDF, con el membrete de la organización, y adjuntos al correo

Estado: pendiente | App: core (el generador y el documento común) y comercial (los cinco comprobantes) | Rama: feature/ui-21-pdf | Ronda: «Rediseño 1» (D-01-ui)

Depende de: UI-20 (mergeada). Si no está, frená.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo
que necesitás no está en «Leer», frená (L9).

**Cambio rojo aprobado** (D-01-ui, punto 11): la **dependencia nueva `xhtml2pdf`**. Decisión del 10/12/2026: se descartó WeasyPrint porque
necesita Pango, que el runtime nativo de Render no trae. No hay modelos, migraciones ni rutas nuevas: el PDF es un formato de las rutas
`…/comprobante/` que ya existen (`?formato=pdf`).

**Qué resuelve.** Hoy los comprobantes son cinco páginas HTML imprimibles con `window.print()`, con la franja de la organización
(`core/_franja_de_marca.html`, D-110) y la leyenda «Comprobante interno, sin validez fiscal»: compra-venta, suministro, entrega, cobro y
solicitud. El rediseño los pasa al componente Documento:
- un membrete clásico de documento impreso dentro de los márgenes de la hoja, no una franja de color a sangre (corrección del representante
  en la ronda 5);
- en pantalla y en PDF, la misma hoja;
- el PDF generado en el servidor y adjunto a su correo.

## Casos de uso incluidos

No cambia ninguna regla. Los comprobantes son los de COM-REG-CVT, COM-PCT-SUM, COM-CNC-ENT, COM-REG-CBR y la resolución de las solicitudes
(COM-EVL-DSC, COM-RSV-QJA). Sus datos ya están en las páginas de hoy.

## Leer

- Decisiones: **D-01-ui** (puntos 11, 12 y 14), D-110 (la franja que se reemplaza), D-106 (el logo), D-54 y D-14 (el correo), D-30.
- Diseño: la ficha Documento de `docs/diseno/componentes/`, con su `.html`, y `docs/diseno/fuentes/LEEME.md` (sección «Para los PDF»).
- Reglas: `.claude/rules/interfaz.md`, `.claude/rules/pruebas.md`, y en `CLAUDE.md`, «No agregues dependencias»: esta tarea tiene el permiso de
  D-01-ui.
- Código a leer:
  - las cinco vistas de comprobante: `views_contratos.compra_venta_comprobante`, `views_suministros.suministro_comprobante`,
    `views_rutas.comprobante`, `views_cobranza.comprobante` y `views_solicitudes.comprobante`, y sus plantillas `comprobante.html`;
  - las de reenviar el comprobante;
  - `core/templates/core/_franja_de_marca.html`, el CSS de impresión de `comercial/static/comercial/css/comercial.css`, `core/correo.py`
    (UI-20) y los servicios que mandan los correos de comprobante (`comercial/servicios/comprobantes.py`, `concrecion.py`, `cobranza.py` y
    `solicitudes.py`);
  - `requirements.txt` y `.github/workflows/` (el CI instala con `requirements.txt`).

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Rutas: ninguna.
- Dependencias nuevas: **`xhtml2pdf==0.2.29`** (la versión verificada el 17/12/2026; Apache 2.0; requiere Python 3.10 o más), con sus
  dependencias. Instalala en el entorno virtual y fijá en `requirements.txt` la versión exacta de **cada paquete nuevo** que trae. El 17/12/2026
  eran `arabic-reshaper`, `html5lib`, `pypdf`, `reportlab` (5.0.1) y `svglib`, más las de estas: `webencodings`, `charset-normalizer`,
  `lxml`, `tinycss2` y `cssselect2` (`six` ya está). Tomalas de `pip freeze` antes y después, sin escribirlas de memoria. No subas la versión de ningún paquete que ya está (`pillow` 13.0.0 cumple). No
  instales los extras (`signing`, `fonts`, `pycairo`). Si un paquete nuevo no tiene rueda para Linux con Python 3.11, frená.
- Permitido:
  - `core/pdf.py` (nuevo: el generador);
  - `core/templates/core/documentos/` (nuevo: la hoja común);
  - `core/static/core/fuentes/pdf/` (las tres TTF de `docs/diseno/fuentes/pdf/`, con su registro en `vendor/LEEME.md`);
  - las cinco vistas y plantillas de comprobante;
  - `core/correo.py` (los adjuntos) y las llamadas a `enviar_correo` de los correos de comprobante, para sumar el adjunto;
  - `requirements.txt`;
  - las pruebas que afirman la estructura de los comprobantes;
  - borrar `core/_franja_de_marca.html` si ya nada lo usa (Grep antes).
- Fuera de alcance: la validez fiscal (los comprobantes siguen siendo internos) y la firma digital.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **La dependencia.**
   - `xhtml2pdf==0.2.29` y sus dependencias en `requirements.txt`, con versión exacta.
   - Comprobá que el CI instala y corre: alcanza con que la suite corra con el paquete instalado.
   - Prueba (`core/tests/test_ui21_pdf.py`, `DependenciaTests`): `import xhtml2pdf` y la versión es la de `requirements.txt`.
2. **El generador** (`core/pdf.py`, `pdf_de(plantilla, contexto) -> bytes`).
   - **Qué hace:** dibuja la plantilla con `render_to_string` y la pasa por `xhtml2pdf.pisa.CreatePDF`.
   - **Política de recursos** (`xhtml2pdf.config.resources.ResourceAccessPolicy`): sin pedidos a la red (`allow_remote=False`) y con
     lecturas locales solo de `core/static/core/fuentes/pdf/` y `core/static/core/marca/` (`base_dir` y `extra_roots`). Sin esa política,
     xhtml2pdf 0.2.29 no lee los archivos locales y usa Helvetica sin avisar (comprobado el 17/12/2026).
   - **Logo de la organización:** va como URI `data:` armada con los bytes de `DatosParaCorreos` (UI-20). Sin logo, las iniciales.
   - **Errores:** si `CreatePDF` devuelve errores, levanta una excepción propia que la vista convierte en un aviso, sin un 500.
   - **Fuentes:** las tres TTF de `docs/diseno/fuentes/pdf/` van a `core/static/core/fuentes/pdf/` (comprobá su SHA-256) y se declaran con
     `@font-face`. La negrita es una segunda declaración de la misma familia con `font-weight: bold`.
   - **Pruebas:**
     - el PDF empieza con `%PDF`;
     - con `pypdf` (ya es dependencia), el texto extraído tiene el código del comprobante y «Comprobante interno, sin validez fiscal»;
     - las fuentes incrustadas son Atkinson (normal y negrita) e IBM Plex Mono: se leen con `pypdf` los nombres de las fuentes de la
       página;
     - una plantilla con una imagen remota no hace ningún pedido (`allow_remote=False`).
3. **La hoja común** (`core/templates/core/documentos/hoja.html`; componente Documento).
   - **Membrete**, dentro de los márgenes:
     - a la izquierda, el logo con borde fino, el nombre y los datos de la organización (dirección, CUIT, teléfono y correo, los que haya);
     - a la derecha, el tipo de comprobante, el código grande en IBM Plex Mono y la fecha;
     - debajo, una sola línea de 2 px en el color 2.
   - **Cuerpo:** los datos de las partes en dos columnas y la tabla, con texto a la izquierda y números a la derecha, y el total.
   - **Pie:** «Comprobante interno, sin validez fiscal.», la firma de InfoPonia (`infoponia-logo-correo.png`) y el número de página.
   - **Medidas:** A4 con márgenes de 15 mm y letra del cuerpo de 10 pt como mínimo.
   - **Solo tablas y bloques:** xhtml2pdf no soporta flex ni grid.
   - **La misma hoja en pantalla:** «Imprimir» y «Volver a la ficha» van fuera de la hoja.
   - **Prueba:** la hoja se dibuja con y sin logo y con un nombre de organización largo, que pasa de renglón y no se corta.
4. **Los cinco comprobantes.**
   - **Hoja:** cada `comprobante.html` pasa a extender la hoja común, con su contenido de hoy (los datos no cambian).
   - **PDF:** la misma vista con `?formato=pdf` devuelve el PDF (`application/pdf`, `Content-Disposition: inline;
     filename="CV-0001.pdf"`, con el código del comprobante), con los mismos permisos y el mismo alcance que la página.
   - **Botón:** la pantalla suma «Descargar PDF» junto a «Imprimir».
   - **Fuera:** sale la franja `_franja_de_marca.html`.
   - **Pruebas** (en cada app):
     - cada comprobante en HTML y en PDF, con su código en el texto del PDF;
     - una cuenta sin permiso recibe lo mismo que hoy en la página;
     - el `filename` lleva el código.
5. **El PDF adjunto al correo.**
   - **`core/correo.py`:** `enviar_correo` suma `adjuntos=None`, una lista de `(nombre, bytes, tipo)`.
   - **Qué correos lo llevan:** cada correo de comprobante adjunta el suyo, también cuando se reenvía:
     - `comprobante_compra_venta` adjunta el de la compra-venta;
     - `comprobante_suministro`, el del suministro;
     - `comprobante_de_entrega` y `comprobante_de_venta`, el de la entrega;
     - `comprobante_de_cobro`, el del cobro;
     - `indemnizacion`, el de la solicitud.
   - **Cuándo se genera:** después de la transacción, como el envío (D-14).
   - **Si falla:** el correo sale igual, sin el adjunto, y la falla queda en el registro de errores, sin el contenido.
   - **Pruebas:**
     - cada correo de comprobante en `mail.outbox` con su adjunto `application/pdf` y el nombre con el código;
     - un generador que falla deja salir el correo sin adjunto (simulado).
6. **Recorrido** (`comercial/tests/test_recorrido_ui21_pdf.py`, D-96):
   - la Vendedora registra una compra-venta para un cliente con correo y el correo trae el PDF;
   - abre el comprobante en pantalla y en PDF;
   - concreta una entrega de un suministro (como Transportista) y el correo de la entrega trae el suyo;
   - registra un cobro y lo mismo.
7. Red de pantallas entera, comando de pruebas y M1 a M4.

## Hecho cuando

- `xhtml2pdf` y sus dependencias están fijadas en `requirements.txt` y el CI pasa.
- Los cinco comprobantes usan la hoja común, en pantalla y en PDF, con el membrete, las letras del sistema incrustadas y la leyenda.
- Los correos de comprobante adjuntan su PDF.
- Pruebas: `core/tests/test_ui21_pdf.py`, las de cada comprobante y `comercial/tests/test_recorrido_ui21_pdf.py`.
- Comando de pruebas: `python manage.py test core.tests comercial.tests demo.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`

## Verificación a mano (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code escribe los pasos para el estudiante, con mucho detalle (D-96):
- instalar las dependencias nuevas (`pip install -r requirements.txt`);
- abrir cada comprobante en pantalla y en PDF (los cinco, con datos de la demo);
- imprimir uno en papel o a PDF desde el navegador;
- un correo de comprobante en Gmail con el adjunto;
- con y sin logo de la organización;
- **en Render**, después del despliegue, que el PDF se genera (el runtime nativo instala las ruedas).
Antes de los pasos van las tres listas: Verifiqué, Lo cubre una prueba y No pude verificar. -->

## Cierre (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code suma: los paquetes y versiones que se agregaron a requirements.txt, las pruebas actualizadas y lo que quedó distinto. -->
