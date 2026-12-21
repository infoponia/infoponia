# UI-18 · Monitoreo IoT: sensores agrupados por variable, grupos plegables, identificador del equipo solo cuando hace falta

Estado: pendiente | App: iot (plantillas, la vista del Monitoreo y su CSS) | Rama: feature/ui-18-monitoreo | Ronda: «Rediseño 1» (D-01-ui)

Depende de: UI-17h (mergeada). Si no está, frená.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo
que necesitás no está en «Leer», frená (L9). Rige la regla de no romper con las excepciones de D-01-ui (punto 10). No hay cambios rojos: el
servicio `iot/servicios/monitoreo.py` no se toca. Lo amarillo está en la vista (`iot/views_monitoreo.py`).

**Qué resuelve.** El Monitoreo pasa al diseño validado en las rondas 2 y 3 del rediseño (16/12/2026):
- el invernadero se elige en el bloque del título y el período junto a «Sensores»;
- los sensores se agrupan por variable, cada grupo en su fila, y se pueden plegar, recordando lo plegado mientras dura la sesión aunque el
  panel se refresque solo;
- todas las tarjetas miden lo mismo, con su gráfico del período y el rango debajo;
- el color dice solo el estado;
- el identificador del equipo se muestra solo si hay dos sensores de la misma variable en el mismo lugar.

Mucho de esto ya existe (UI-07 agrupó por variable; el gráfico por sensor y el período ya están). Lo que cambia es la forma, el pliegue y el
identificador.

## Casos de uso incluidos

| Código | Caso de uso | Extracto | Marcas |
|---|---|---|---|
| IOT-CNS-LEC | Consultar Lecturas (Monitoreo) | docs/casos_de_uso/iot/consultar_lecturas.md | Sin cambios de reglas: solo la presentación |

## Leer

- Decisiones: **D-01-ui** (puntos 3, 7 y 10), D-109 (punto 7, y la excepción del identificador del equipo que se describe abajo), D-71
  (revisión periódica), D-96.
- Diseño: `docs/diseno/README.md` («Monitoreo y producción») y las fichas TarjetaSensor, Pestanas (el selector de período), Opciones,
  BloqueTitulo, Indicador y EstadoVacio, con su `.html`.
- Reglas: `.claude/rules/interfaz.md`, `.claude/rules/pruebas.md`.
- Caso de uso: `docs/casos_de_uso/iot/consultar_lecturas.md` (reglas 3, 4, 5, 8, 10 y 12, y los estados «Sin sistema» y «Sin conexión»).
- Código a leer: `iot/views_monitoreo.py` (entera: `monitoreo`, `_periodo` y cómo guarda `iot_periodo` en la sesión, y
  `_contexto_del_panel`), `iot/templates/iot/monitoreo/pagina.html` y `_panel.html`, `iot/static/iot/css/iot.css`, `iot/servicios/monitoreo.py`
  (`TarjetaDeSensor`, `GrupoDeSensores`, `_grupos`, `PERIODOS`: solo para leer qué datos llegan), `iot/graficos.py` y las pruebas del
  Monitoreo (Grep `monitoreo` en `iot/tests/`).

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Rutas: ninguna.
- Permitido:
  - `iot/views_monitoreo.py`: guardar y leer lo plegado en la sesión, como ya se hace con el período, y calcular qué tarjetas muestran el
    identificador (amarillo);
  - las plantillas del Monitoreo y `iot.css`;
  - `iot/graficos.py`: solo los colores, para tomar los tokens, sin cambiar los datos que dibuja;
  - las pruebas del Monitoreo que afirman la estructura que cambia: se actualizan y se listan en el «Cierre».
- `iot/servicios/monitoreo.py` no se toca. Si falta un dato en `TarjetaDeSensor` o en `GrupoDeSensores`, frená (L7).
- Dependencias nuevas: ninguna.
- Fuera de alcance: la tarjeta «SI … ENTONCES …» de las reglas de actuación (idea de la ronda 2, no validada) y un campo de nombre o
  ubicación del equipo (mejora futura, roja).

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Marco de la pantalla.**
   - **Bloque del título:** «Monitoreo», con el selector del invernadero a la derecha. Es el `Selector` de UI-15, con su flecha propia,
     separada del borde.
   - **Debajo,** el estado de la conexión del sistema («En línea» o «Sin conexión», con su ícono y su color).
   - **Período:** pasa al lado del título «Sensores», con `Opciones` compactas: 1 h, 6 h, 24 h, 7 días y 30 días (`PERIODOS`). Afecta solo
     a los gráficos y conserva su parámetro y su guardado en la sesión.
   - **Arriba,** los indicadores de hoy (`_indicador.html`) y la tabla de alertas activas, con su acción.
   - **Sin sistema:** el estado vacío «{invernadero} no tiene Sistema IoT».
   - **Pruebas:** el selector del invernadero en el bloque del título; el período con sus cinco opciones y la elegida marcada; el estado vacío
     sin sistema.
2. **Tarjetas de sensores** (ficha TarjetaSensor).
   - **Medidas:** todas iguales, de 220 px de ancho y el mismo alto.
   - **Contenido, una idea por línea:**
     - el lugar («Sector 3», o «General» si el sensor no tiene sector), con su etiqueta de estado a la derecha: «En rango» en gris, y
       «Fuera de rango» o «Nivel bajo» en `estado-critico`;
     - el valor en cifra grande con su unidad, y «▲» o «▼» si está fuera de rango;
     - el gráfico del período, con la franja del rango en `estado-correcto-fondo`;
     - «Rango 15–24 °C» en `nota`.
   - **Casos especiales:** el nivel de la solución no tiene gráfico y lleva su recuadro de estado, como hoy; la luz suma el fotoperíodo de
     ayer.
   - **Color:** dice solo el estado. La variable se reconoce por el ícono y el nombre.
   - **Pruebas:** una tarjeta en rango, una fuera de rango (con «▲» y la etiqueta), una de nivel bajo y una sin lecturas («Todavía no llegaron
     lecturas del nodo.», un solo aviso para todo el panel, como dejó UI-07).
3. **Identificador del equipo, solo cuando hace falta** (opción A, decidida el 16/12/2026; amarillo).
   - **Cuándo:** si en un mismo grupo hay dos o más sensores en el mismo lugar (mismo sector, o los dos «General»), cada una de esas tarjetas
     muestra debajo del lugar el `identificador_equipo`, chico y en letra de cifras («Sector 3 · HUM-S3-PUERTA»). En los demás casos no se
     muestra (ya va en el `title`, como desde UI-04).
   - **Dónde se calcula:** en la vista, sobre los grupos que devuelve el servicio.
   - **Por qué se muestra:** es una excepción aprobada al punto 7 de D-109 (nada de códigos internos a la vista). Ese identificador lo
     escribe la organización al dar de alta el equipo y es lo que el técnico ve en el aparato.
   - **Pruebas:**
     - dos sensores de humedad en el sector 3 muestran sus identificadores;
     - uno de humedad y uno de temperatura en el mismo sector no los muestran;
     - dos sin sector («General») los muestran.
4. **Grupos plegables, recordados mientras dura la sesión** (amarillo).
   - **Forma:** cada grupo es un `<details>` con su cabecera en el `<summary>`: el ícono en una burbuja, el nombre, la cantidad («6
     sensores»), la etiqueta roja si alguno está fuera de rango y «Ocultar» o «Mostrar».
   - **Un grupo plegado** sigue mostrando la cantidad y la etiqueta roja: ocultar no es dejar de enterarse.
   - **Cómo se recuerda,** igual que el período (`iot_periodo`): la vista lee `?plegados=` (las variables plegadas, separadas por coma, solo
     de las válidas) y lo guarda en la sesión como `iot_plegados`. Sin parámetro, usa lo guardado.
     - **Con JavaScript:** al abrir o cerrar un grupo, `iot.js` (o un bloque en la plantilla, si no hay archivo de la app) actualiza el
       `hx-get` del panel y la dirección del navegador con `history.replaceState`, sin pedir nada. El refresco de cada 30 s trae el
       parámetro y el panel vuelve con los mismos grupos plegados.
     - **Sin JavaScript:** «Ocultar» y «Mostrar» son enlaces con el parámetro.
   - **El refresco:** hoy no refresca mientras haya un `<details>` abierto en el panel (los parámetros). Los grupos también son `<details>`
     y siempre habría uno abierto, así que la condición pasa a mirar solo los `<details>` de los parámetros (marcados con un
     `data-detener-refresco`).
   - **Pruebas:**
     - `?plegados=humedad` deja el grupo de humedad cerrado y lo guarda en la sesión;
     - el pedido siguiente sin parámetro lo respeta;
     - una variable inválida se ignora;
     - el disparador del refresco usa `data-detener-refresco` y no cualquier `details`;
     - un grupo plegado con un sensor fuera de rango sigue mostrando la etiqueta.
5. **Actuadores y lo demás.** La tabla de actuadores con el estado en una línea («Posición 40 % · informado hace 1 min»). El nombre del equipo
   es su tipo y su sector (UI-04), y el identificador aparece solo con la regla del paso 3. Los parámetros y umbrales van plegados, como hoy.
6. **Recorrido** (`iot/tests/test_recorrido_ui18_monitoreo.py`, D-96):
   - el Gerente abre el Monitoreo de un invernadero de la demo con IoT, cambia el período y pliega un grupo;
   - pide el refresco con `HX-Request` y el grupo sigue plegado;
   - cambia de invernadero a uno sin sistema y ve el estado vacío;
   - el Agrónomo ve solo sus invernaderos.
7. Red de pantallas entera, comando de pruebas y M1 a M4.

## Hecho cuando

- El Monitoreo tiene el invernadero en el bloque del título y el período junto a «Sensores».
- Los grupos por variable se pueden plegar y siguen plegados tras el refresco y al volver a la pantalla en la misma sesión.
- Las tarjetas miden lo mismo, con su gráfico, su rango y el color del estado.
- El identificador se ve solo cuando hay dos sensores iguales en el mismo lugar.
- Pruebas: las del Monitoreo (actualizadas y listadas) y `iot/tests/test_recorrido_ui18_monitoreo.py`.
- Comando de pruebas: `python manage.py test iot.tests demo.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`

## Verificación a mano (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code escribe los pasos para el estudiante, con mucho detalle (D-96). Tienen que incluir, en un navegador real:
- con Node-RED encendido o con lecturas cargadas en la demo (cómo, con valores concretos), abrir el Monitoreo, plegar un grupo y esperar dos
  refrescos (60 s): sigue plegado;
- recargar la página (sigue plegado), cerrar la sesión y volver a entrar (vuelve abierto);
- dos sensores de humedad en el mismo sector (cómo darlos de alta) y ver los identificadores;
- un sensor fuera de rango: la etiqueta y el «▲»;
- a 1366 y a 360 px, con teclado y sin JavaScript.
Antes de los pasos van las tres listas: Verifiqué, Lo cubre una prueba y No pude verificar. -->

## Cierre (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code suma las pruebas actualizadas y lo que quedó distinto de lo escrito. -->
