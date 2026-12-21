# Pie

Pie de página a todo lo ancho, debajo del menú y del contenido.

## Reglas
- Fondo `pie`, borde superior `borde`, todo en 14 px y `texto-pie`.
- Contiene: el logo de InfoPonia, «InfoPonia · versión X.Y.Z» (de `INFOPONIA_VERSION`), «© 2026 Lautaro Fernández y Fabrizio Piloni · Todos los derechos reservados», y los enlaces Ayuda y Política de privacidad (`estado-neutro`, con 44 px de área de toque).
- El contenido llega hasta el pie sin hueco; el pie no queda flotando.

En el repo: el pie es `<footer class="bot">` (`core/templates/core/base_con_sesion.html`); pasa a todo lo ancho. **No confundir con `.footbar`**, que en el repo es la barra de botones fija al pie de los formularios y conserva ese papel (corrección del 17/12/2026: la versión del artefacto de claude.ai decía `.footbar`).
