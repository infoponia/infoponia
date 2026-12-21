# Correo

Estructura de todos los correos que envía InfoPonia (31 plantillas), con cuatro formas: con un enlace para actuar, comprobante con PDF adjunto, aviso, y aviso interno al personal. Bocetos completos en el lienzo del rediseño (claude.ai, fuera del repo), página «Ronda 5 · correos».

## Estructura
1. Cabecera con el logo de la organización en un recuadro blanco y su nombre, sobre `org-marca`.
2. Una línea chica en `org-principal` con el trámite y su código; debajo, el título en 24 a 26 px con el hecho («Lo invitamos a cotizar», «El pago de la entrega OT-0022 está vencido»).
3. Saludo y una o dos oraciones.
4. Los datos clave en un recuadro `fondo-pagina`, etiqueta y valor.
5. **Un solo botón**, con el enlace también escrito debajo por si el botón no funciona.
6. Los riesgos en un aviso de atención, con texto formal que dice qué hacer y no explica lo obvio: «**El enlace es personal.** Por seguridad, no lo comparta con otras personas.»
7. Pie en `pie`: nombre, dirección, teléfono y correo de la organización; por qué le llega el correo; «Enviado con InfoPonia» con la gota en `marca-infoponia`.

## Reglas técnicas (no las cubre `bundle.css`: los correos llevan estilos en línea)
- Cada correo sale con dos versiones (multipart/alternative): HTML y texto. La de texto tiene el mismo contenido, con renglones de unos 60 caracteres.
- Ancho máximo 600 px; armado con tablas y estilos en línea; letra Atkinson con Arial de respaldo; sin imágenes de fondo; el botón hecho con una tabla («a prueba de balas»); legible con las imágenes bloqueadas (el logo tiene texto alternativo).
- Se prueba en Gmail, Outlook y el celular, también con modo oscuro.
- Hacia afuera, usted; al personal, vos. Nunca «responda este correo» mientras el envío no tenga `reply_to`: se nombra a la persona de contacto con su correo.
- Los comprobantes van como PDF adjunto (ver `Documento`).

En el repo: hoy todos los correos son de texto (`core/correo.py`, `send_mail`); pasar a HTML más texto es amarillo.
