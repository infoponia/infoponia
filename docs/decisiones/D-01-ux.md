## D-NN-ux — Rediseño de la interfaz (versión 0.5.0): sistema de diseño «InfoPonia», marco, patrones de pantalla, correos y comprobantes

- Fecha: 17/12/2026
- Número: se asigna al mergear, después de `git fetch`, mirando `docs/decisiones/` en `main` (regla de `CLAUDE.md`). Hasta entonces
  se nombra D-NN-ux.
- Decidió: el estudiante, como representante del cliente, en el rediseño UX/UI hecho con Claude en claude.ai entre el 10 y el
  17/12/2026. Las decisiones de diseño (puntos 1 a 9, 11 y 12) están validadas una por una en ese trabajo. Los puntos que eran
  **«a validar»** los escribió Claude al pasar el diseño a reglas para el repo; el estudiante los validó uno por uno el 17/12/2026
  (marcados «validado el 17/12/2026»). El lote se aprueba entero (M6). La redacción es
  de Claude.
- Antes:
  - **Estilo:** D-47 adoptó el «Diseño v2» del prototipo de producción, con la letra Inter (D-24) y bordes de 10 px. D-109 (punto 11)
    planeó una escala de seis tamaños (12, 14, 16, 20, 24 y 28 px) y la limpieza de los estilos sueltos app por app (UI-08, pendiente).
    Hoy hay 1.740 atributos `style="` en las plantillas, de los que 23 llevan valores calculados (conteo del 17/12/2026 sobre
    `3d3f218`; UX-04 contaba 831 el 27/11/2026).
  - **Colores de la organización:** D-110 les da un papel a los cuatro colores. El 2 pinta el cuadro del ícono, el avatar y la franja
    de los comprobantes; el 3, los números de paso y el punto de los indicadores. El contraste se mide contra `#FFFFFF`, `#F5F6F8` y
    `#F9FAFB`. El color por defecto es el verde `#1a6b3c`.
  - **Resumen antes de confirmar:** se muestra de tres maneras. En unas 14 pantallas es una página completa aparte, en unas 18 aparece
    al pie después de «Ver resumen» y en 4 es una ventana con resumen lateral (rediseño, `ux_patrones_pantalla.md`, 3.1).
  - **Avisos breves (D-29):** todos duran 10 segundos, también los de error, y el botón para cerrar mide 28 px.
  - **Correos:** salen en texto plano por `core/correo.py` (D-54).
  - **Comprobantes:** son páginas HTML imprimibles con `window.print()` y la franja de la organización.
  - **Sin versión:** no hay número de versión ni páginas de Ayuda o de Política de privacidad.

- Decisión:
  1. **Sistema de diseño.** La referencia visual del sistema pasa a ser el sistema de diseño «InfoPonia», copiado en `docs/diseno/`:
     - los valores en `tokens.css`;
     - los estilos de los componentes en `bundle.css`;
     - las reglas en el `README.md`;
     - una ficha por componente en `componentes/`.

     **Reemplaza el estilo de D-47** («Diseño v2») y lo que queda del estilo de D-24. Desde este lote, el prototipo es una referencia
     de estructura y contenido, no de estilo (D-61 sigue).

     `bundle.css` usa los nombres de clase que ya tiene `core/static/core/css/infoponia.css` (`btn`, `field-input`, `status-badge`,
     `alert`, `data-table`, `card`, `modal`, `kv`, `filters`, `pager`, `dd`, `nav-item`, `kpi` y `footer.bot`, el pie de página; `.footbar`, la barra de botones de los formularios, conserva su papel). Así el cambio se hace
     sobre todo en la hoja de estilos, sin tocar cientos de plantillas. Los tokens tienen nombres en castellano (`--org-principal`,
     `--fondo-pagina`). Mientras dura la ronda, las variables viejas (`--primary`, `--marca`, `--acento`, `--fondo-marca`,
     `--background`…) se mantienen como alias de las nuevas y se borran al cerrar la ronda.
  2. **Letra.**
     - **Texto:** Atkinson Hyperlegible Next, para todo el texto. Su cero cruzado distingue 0 de O en los códigos.
     - **Cifras:** IBM Plex Mono, solo para cifras e identificadores dentro del contenido. Nunca en títulos, aunque lleven un código.
     - **Archivos:** las dos se sirven desde el repo (`core/static/core/fuentes/`), en `woff2`, solo el subconjunto latino y solo los
       pesos que usan los tokens, cada una con su licencia SIL OFL 1.1. Inter sale. Permiso de archivos de terceros: este punto.
     - **Escala:** 32, 24, 20, 16, 14 y 12 px. Reemplaza la de D-109, punto 11: el 28 pasa a 32 y los títulos tienen tres niveles,
       pantalla, bloque y zona.
  3. **Colores de InfoPonia.**
     - **Neutros cálidos:** página `#F4F2EA`, superficies `#FFFDF8`, tarjetas internas `#FFFFFF`, bordes `#E3DFD2`, borde de los
       controles `#8C8778` (3:1 como mínimo, WCAG 1.4.11), texto `#1E2620` y texto secundario `#55604F`.
     - **Estados:**
       - crítico `#B42318`;
       - atención `#8A4B08`, que vale para plazos y para lo que no se puede deshacer;
       - neutro `#2C3A30`;
       - correcto `#0B6E5E`.

       Cada uno con su fondo y su borde, según `tokens.css`. Ningún color es decorativo y nunca va solo, sin texto, ícono o número.
     - **Etapas** (las cinco de `TipoEtapa`; validadas por el estudiante el 17/12/2026): germinación `#A6E1F2` (celeste agua),
       crecimiento `#BFE3B0` (verde hoja), floración `#C2B3EE` (lila), fructificación `#E4A88C` (terracota) y maduración `#E8D47E`
       (dorado), con texto oscuro encima (7,6:1 o más). Cada una tiene un tono distinto: la primera propuesta tenía crecimiento y
       maduración, y germinación y fructificación, demasiado parecidos. El par más parecido da ΔE 16,9 (CIEDE2000) con visión normal y
       7,7 con daltonismo rojo-verde; el círculo rojo de una orden vencida tiene 3:1 o más sobre todas. Reemplazan a los colores de D-47
       en UI-19.
     - **Verde de la marca:** el verde del logo de InfoPonia (`#0D753D`) es solo de la marca. Nunca es un color de la interfaz.
  4. **Colores de la organización: enmienda a D-110.**
     - **Papeles** (cambia la tabla del punto 1 de D-110):

       | Color | Papel | Dónde se usa | Requisito |
       |---|---|---|---|
       | 1 · Principal | Acción | Botones principales, enlaces, foco, pestaña activa, borde de los botones secundarios, números de paso | 4,5:1 contra `#FFFFFF`, `#FFFDF8`, `#F4F2EA` y su versión suave, y con texto blanco encima |
       | 2 · Marca | Marco | Menú lateral, avatar sin foto, cabecera del celular de campo, línea del membrete de los comprobantes | 4,5:1 con texto blanco encima |
       | 3 · Acento | Bloque del título | El bloque de color con el título de cada pantalla | 4,5:1 con texto blanco encima |
       | 4 · Fondo de marca | Afuera del sistema | Ingreso, pantallas sin sesión y portales | Tan claro que `#1E2620` y `#55604F` se lean encima a 4,5:1 |

     - **Versión suave del color 1** (`--org-principal-suave`): `color-mix(in srgb, color 12%, #fff)`. Antes era el 10 %.
     - **Colores que faltan** (cambia el punto 6 de D-110; **validado el 17/12/2026**):
       - sin el 2, se usa `color-mix(in srgb, color 1 60%, #000)`;
       - sin el 3, se usa `color-mix(in srgb, color 1 80%, #000)`, que es el `--primary-dark` de hoy.

       Los dos quedan más oscuros que el color 1, que ya cumple 4,5:1 con texto blanco. Por eso también cumplen y no hace falta
       ajustarlos.
     - **Sin ningún color:** se usan los tokens: azul pizarra `#3B5B7A` como principal, `#1E2F3D` en el menú y `#2F6F86` en el bloque
       del título. El verde `#1a6b3c` deja de ser el color por defecto (aprobado el 13/12/2026).
     - **Aviso nuevo** (como los del punto 4 de D-110; **validado el 17/12/2026**: avisa y deja guardar): si los colores 2 y 3 casi no se distinguen (contraste entre
       ellos menor que 1,3:1), la pantalla avisa «Los colores 2 y 3 casi no se distinguen: el menú y el bloque del título se van a
       ver iguales.» y deja guardar.
     - **Sin logo** (**validado el 17/12/2026**): el recuadro blanco del menú muestra las iniciales de la organización en el color 2.
     - **Muestras:** las del punto 8 de D-110 se vuelven a verificar con los requisitos nuevos.
     - **Lo que no cambia:** la validación al guardar (regla 5 bis de ADM-MOD-ORG), la propuesta del mismo tono, los avisos, los
       colores guardados que no cumplen y el modelo. Cambian las constantes y los requisitos de `core/colores.py`: es un cambio rojo,
       aprobado acá, que se hace en UI-13.
  5. **Forma y medidas.**
     - **Esquinas:** tarjetas y bloques con la esquina de hoja (`16px 16px 16px 4px`); botones y etiquetas en píldora.
     - **Alturas:** campos, selectores y botones de formularios y ventanas, 48 px. Nada que se toca mide menos de 44 px (también los
       botones de ícono, las entradas del menú y las acciones dentro de una fila). La acción principal del celular de campo mide 56 px.
     - **Foco:** anillo sólido de 3 px en el color 1, separado 2 px del control.
  6. **Marco.**
     - **Menú lateral** en el color 2, con el logo de la organización en un recuadro blanco y grupos con título: «Operación»,
       «Análisis» y «Administración». La entrada activa se marca por módulo, no por dirección.
     - **Barra superior** con la fecha, el saludo en dos líneas solo en el Inicio, la campana y la cuenta.
     - **Bloque del título** en el color 3.
     - **Pie** a todo el ancho, en beige `#ECE9DF`: isotipo de InfoPonia, versión, «© 2026 Lautaro Fernández y Fabrizio Piloni ·
       Todos los derechos reservados» y los enlaces Ayuda y Política de privacidad.
     - **Al desplazar,** el menú y la barra superior quedan fijos.
     - **Nombres:** «Panel de control» pasa a «Inicio» y «Usuarios y seguridad» pasa a «Usuarios».
     - **Menú y pestañas** de cada rol: `docs/diseno/README.md`, sección «Menú y navegación». Salen del menú Bitácora (pasa a pestaña
       de Producción), Pagos a proveedores (pestaña «Pagos» de Compras) y Alertas (se llega desde la campana y desde «Pendientes»).
       El Vendedor suma la entrada «Estadísticas».
     - **Roles de campo:** Capataz, Técnico y Transportista siguen sin menú, con la cabecera de campo en el color 2. D-25 sigue en
       todo lo demás.
  7. **Patrones de pantalla.** Cada pantalla es de un tipo: formulario de tarea, confirmación o anulación, lista, ficha, consulta o
     tablero, documento, portal o acceso. Se arma con las piezas de ese tipo (`docs/diseno/README.md`, «Patrones de pantalla»).

     Para confirmar, un solo tipo de resumen por pantalla, y solo si hace falta:

     | Caso | Cómo se confirma |
     |---|---|
     | Formulario largo (líneas que se agregan o varias secciones) | Resumen lateral a la derecha, con la acción al pie del resumen. Sin paso «Revisar» |
     | Formulario corto | Sin resumen. Antes del botón, «Qué va a pasar», con lo que el formulario no muestra |
     | Acción de pocos campos con consecuencias (anular, cancelar, dar de baja, cerrar) | Ventana con todo adentro; a pantalla entera en el celular |
     | Formulario corto sin consecuencias | Se guarda directo y se avisa con el aviso breve |

     Lo que no se puede deshacer, o tiene un riesgo, va siempre en el aviso de atención (ámbar, con ícono y la primera frase en
     negrita).

     La página completa del resumen se conserva como respaldo sin JavaScript. Con JavaScript, las vistas responden con la parte que
     pide HTMX (amarillo).
  8. **Resumen lateral en vivo y la regla de INV-02** (**validado el 17/12/2026**).
     - **Cómo funciona hoy:** el resumen lateral de compra-venta y de suministro se actualiza recién al tocar «Actualizar», porque
       INV-02 prohíbe recalcular mientras se escribe. El rediseño pide que se complete mientras se carga el formulario.
     - **Cómo se concilian:**
       - el resumen lateral se completa **en el navegador**, con lo que ya está en la página: cuenta las filas, multiplica cantidad
         por precio y suma, y copia los valores elegidos;
       - no hace pedidos al servidor y no valida nada;
       - lo que vale sigue calculándose y validándose en el servidor al tocar la acción, y si difiere, manda el servidor;
       - lo que el navegador no puede saber (el stock libre, un precio que calcula el servidor) muestra «—», como dice D-109 en el
         punto 10;
       - sin JavaScript queda «Actualizar».
     - **Regla de INV-02:** sigue vigente para todo pedido al servidor.
  9. **Avisos breves: enmienda a D-29.**
     - El aviso de un resultado correcto se va solo a los 10 segundos, como hoy.
     - El de error **queda hasta que se cierra**, con `role="alert"`, y dice qué pasó, qué quedó hecho y cómo seguir.
     - El botón para cerrar pasa de 28 a 44 px.
     - Uno a la vez. El resto de D-29 sigue.
  10. **Qué se puede tocar: enmienda a la regla de no romper de D-109, punto 2.** La regla sigue para la ronda «Rediseño 1», con
      estas excepciones:
      - **Textos:** cambian los visibles: botones (los «Nuevo X» pasan a verbo, según `.claude/rules/interfaz.md`), títulos, avisos y
        correos. Las pruebas que los afirman se actualizan en el mismo PR y nunca se borran.
      - **Plantillas:** se reestructuran según su patrón. Se conservan los `name` de los campos, los `name` y `value` de los botones,
        las rutas y los nombres de URL. Un `id`, `data-*` o `hx-*` que usa un script o una prueba se puede cambiar solo si la tarea lo
        dice y se actualiza cada uso.
      - **Vistas:** cambios chicos (amarillo) para responder la parte que pide HTMX o para pasarle a la plantilla datos que ya
        existen. Cada tarea los lista.
      - **Lo rojo:** solo lo que aprueba el punto 11. Cualquier otro cambio de modelo, servicio, regla, permiso o URL frena la tarea
        (L7).
      - **Enmienda a D-112** (**validada el 17/12/2026**): los botones de la cabecera de Producción siguen la guía de redacción: «Nueva orden» pasa a
        «Planificar» y «Nuevo registro» vuelve a «Registrar en bitácora». La página de D-112 y su ruta (`produccion:nueva_orden`)
        no cambian; su título repite el botón que la abre. «Bitácora» deja de ser un botón de la cabecera y pasa a ser una pestaña de
        Producción (punto 6).
  11. **Cambios rojos aprobados**, cada uno en su tarea:
      - **Colores:** papeles y validación del punto 4, en `core/colores.py` y el servicio del perfil (UI-13).
      - **Inicio del Gerente:** muestra la producción de todos los invernaderos (lotes activos, órdenes vencidas y ocupación). Se amplía
        `indicadores_del_agronomo` o se suma una función hermana en `produccion/servicios/inicio.py` (UI-16).
      - **Línea de tiempo de lotes:** vista nueva de Órdenes de trabajo (UI-19).
      - **Cantidades legibles:** una función nueva, `cantidad_legible`, con el formato del filtro `num`, reemplaza a `texto_cantidad` en
        correos, mensajes y auditoría (CMP-08, hallazgo 13).
      - **Comprobantes en PDF:** se generan en el servidor con **`xhtml2pdf`, dependencia nueva aprobada** (UI-21). Se descartó
        WeasyPrint porque necesita Pango, que el runtime nativo de Render no trae. El PDF es un formato (`?formato=pdf`) de las rutas
        de comprobante que ya existen: no hay rutas nuevas.
      - **Alertas de merma:** se resuelven solas (PRD-06; PROD-REG-MRM y MD-114).
      - **Ayuda y Política de privacidad:** dos páginas nuevas (UI-22). El contenido lo escribe el equipo.
  12. **Correos y comprobantes.**
      - **Correos:** cada uno sale en dos versiones, HTML y texto (`multipart/alternative`), con la estructura del componente Correo:
        - ancho máximo de 600 px y estilos en línea;
        - un solo botón, con el enlace también escrito;
        - legible sin imágenes y a 360 px.

        Hacia afuera se trata de usted; al personal, de vos. Los que mandan las personas de la organización llevan `reply_to` con su
        correo (amarillo en `core/correo.py`, que sigue siendo el único lugar de envío, D-54). En los correos a proveedores (compras),
        se responde al Agrónomo del invernadero de destino del pedido, y en el del pago, a la cuenta que lo registró (decidido por el
        estudiante el 17/12/2026).
      - **Comprobantes:** llevan la identidad como membrete dentro de la hoja (componente Documento), armados solo con tablas y
        bloques, y se adjuntan en PDF.
  13. **Versión.**
      - **Numeración:** versionado semántico (MAYOR.MENOR.PARCHE). `INFOPONIA_VERSION` va en `config/settings.py` y llega al pie por
        `core/context_processors.py` (amarillo).
      - **Versiones anteriores** (con etiquetas que crea el equipo; Claude Code no hace operaciones de Git):
        - 0.1.0 (`44d291c`, 30/10/2026);
        - 0.2.0 (`917160e`, 18/11/2026);
        - 0.3.0 (`4872439`, 26/11/2026);
        - 0.4.0 (`3d3f218`, 30/11/2026).
      - **Esta ronda:** el rediseño sale como 0.5.0, cuando se mergea su última tarea. Mientras tanto, `INFOPONIA_VERSION` vale
        `"0.5.0-dev"` (versión previa, en la notación de semver). La 1.0.0 llega cuando el sistema opere en
        producción con una organización real.
  14. **Logo de InfoPonia.** Los archivos están en `docs/diseno/logo/`: color, una tinta, blanco, isotipo, favicon simplificado para
      16 y 32 px, ícono de app y PNG para los correos. Se usa solo como firma (pie, ingreso, portales, correos y comprobantes). La
      organización manda.
  15. **Verificación.** D-96 sigue: Claude Code no abre un navegador ni mira capturas.
      - **Lo que hace Claude Code:** corre la red de pantallas (`demo/tests/test_red_de_pantallas.py`) en cada tarea y escribe la
        «Verificación a mano».
      - **Lo que se hace fuera del repo:**
        - la revisión visual contra el sistema de diseño, a 1366 y a 360 px;
        - la medición repetida de los recorridos clave (objetivo 5);
        - la revisión automática de accesibilidad (objetivo 4).

        La hace Claude en claude.ai con los scripts del rediseño, que usan Playwright fuera del repo, o la hace el equipo. No se agregan
        dependencias de prueba al repo.

- Por qué:
  - **Identidad:** el estilo de hoy es genérico. InfoPonia necesita una identidad propia que se reconozca con cualquier paleta de la
    organización (objetivo 1 del rediseño).
  - **Una sola manera de confirmar:** tres maneras de mostrar el resumen es la mayor inconsistencia del sistema. Un criterio único,
    que depende de la forma del formulario, la elimina.
  - **Medidas para el campo:** las medidas de toque, la letra legible y el celular de campo responden a cómo se usa el sistema en el
    invernadero, con guantes, con manos mojadas y con mala señal (proto-personas del rediseño).
  - **Menos trabajo en las plantillas:** conservar los nombres de clase deja el cambio de estilo casi todo en la hoja de estilos.
- Fuentes: documentos del rediseño en claude.ai (bitácora del 10 al 17/12/2026; principios visuales; patrones de pantalla; menú y
  navegación; Inicio por rol; guía de redacción; línea de base de los recorridos); sistema de diseño «InfoPonia»; D-24, D-25, D-29,
  D-47, D-48, D-54, D-61, D-96, D-109, D-110 y D-112; ADM-MOD-ORG; WCAG 2.2 (1.4.3, 1.4.11 y 2.5.8).
- Consecuencias:
  - **Ronda «Rediseño 1»** (`docs/tareas/ronda_redisenio_1.md`): UI-11 a UI-22, CMP-08 y PRD-06. **UI-08 queda reemplazada:** sus
    objetivos (escala, colores solo de `:root`, sin `style=` salvo valores calculados) se cumplen en UI-12 y en UI-17a a UI-17h.
  - **Reglas de interfaz:** `.claude/rules/interfaz.md` se reescribe con este lote.
  - **Casos de uso:** cambian los extractos de EST-CNS-CNS (regla 1), COM-CNS-EST, CMP-REG-PAG, la consulta de alertas,
    CMP-REG-RCP (paso 5), CON-CRR-EJE (regla 4), PROD-REG-MRM (postcondiciones k y l) y ADM-MOD-ORG (regla 5 bis, por el punto 4), y el
    modelo de `maestros` (MD-114).
  - **Decisiones enmendadas:** D-24, D-29, D-47, D-109 (puntos 2 y 11), D-110 y D-112 suman a su «Estado» una referencia a esta
    decisión.
- Estado: puntos validados por el estudiante el 17/12/2026; se aprueba junto con los lotes 0 a 3 de la ronda «Rediseño 1» (M6)
