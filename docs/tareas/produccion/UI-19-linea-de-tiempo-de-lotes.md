# UI-19 · Línea de tiempo de lotes en Órdenes de trabajo

Estado: pendiente | App: produccion (una función de servicio de solo lectura, la vista de la lista y su plantilla) | Rama: feature/ui-19-linea-de-tiempo | Ronda: «Rediseño 1» (D-01-ui)

Depende de: UI-17d (mergeada) y UI-12 (los tokens de las etapas). Si alguna no está, frená.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo
que necesitás no está en «Leer», frená (L9).

**Cambio rojo aprobado** (D-01-ui, punto 11): una función de servicio nueva, de solo lectura, que arma la línea de tiempo. Sigue el «Orden en
servicios» de `.claude/rules/pruebas.md`: frená para que el estudiante revise las pruebas que fallan. No hay modelos, migraciones ni rutas
nuevas: la vista es un modo de la lista que ya existe (`produccion:ordenes?vista=linea`).

**Qué resuelve.** Hoy Órdenes de trabajo es una tabla. El Agrónomo planifica sobre el tiempo, y en la tabla no se ve qué lote está en qué etapa
ni qué viene después. La línea de tiempo (idea tomada de Tend, aprobada el 13/12/2026, bocetada en las rondas 2 y 3 del lienzo) muestra
cada lote como una fila con sus etapas en el tiempo, sus órdenes como puntos y la raya de «Hoy». Es una vista alternativa de la misma
pantalla: «Lista» y «Línea de tiempo» son pestañas.

## Casos de uso incluidos

No hay caso de uso de la lista de órdenes (`produccion/views.py`, `lista`). Es una pantalla sin caso de uso, como el Inicio (bitácora del
rediseño, 13/12/2026). Usa los datos que ya guardan los casos de uso de siembra, transición y cosecha. **No cambia ninguna regla.**

## Leer

- Decisiones: **D-01-ui** (puntos 3, 7 y 11), D-47 (los colores de las etapas de hoy), D-51, D-112, D-30, D-96.
- Diseño: la ficha LineaTiempo de `docs/diseno/componentes/`, con su `.html`, y la ficha Pestanas.
- Reglas: `.claude/rules/interfaz.md`, `.claude/rules/pruebas.md`.
- Modelo: `docs/modelo/produccion.md` (`Lote`, `OrdenTrabajo`, `Siembra`, `TransicionEtapa`, `Cosecha`, `OcupacionSector`) y
  `docs/modelo/maestros.md` (`TipoEtapa`, `EtapaProductiva`, `Ciclo`).
- Código a leer: `produccion/models.py` (las fechas: `fecha_siembra`, `fecha_transicion`, `fecha_cosecha`, `fecha_programada_orden`,
  `fecha_resolucion_orden`; `Lote.etapa`), `maestros/models.py` (`TipoEtapa.codigo`, `EtapaProductiva.duracion_estimada_dias`),
  `produccion/views.py` (`lista`), `produccion/servicios/ordenes.py` (`lista_de_ordenes` y su alcance), `produccion/servicios/lotes.py`,
  `produccion/templates/produccion/lista.html` y `_tabla_de_ordenes.html`, y las pruebas de la lista (Grep `produccion:ordenes`).

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Rutas: ninguna (la vista es `?vista=linea` en `produccion:ordenes`).
- Permitido:
  - `produccion/servicios/lotes.py`: la función nueva `linea_de_tiempo` (**rojo**, de solo lectura);
  - `produccion/views.py` (`lista`): elegir la vista con el parámetro (amarillo);
  - las plantillas de la lista y un parcial nuevo `_linea_de_tiempo.html`;
  - `infoponia.css` (los colores de las etapas: los tokens nuevos y los de D-47 que se reemplazan);
  - las pruebas de la lista que afirman la estructura que cambia.
- Dependencias nuevas: ninguna. El dibujo es HTML y CSS (una grilla), sin bibliotecas de gráficos.
- Fuera de alcance:
  - la ficha de un lote: no existe y no se crea. Tocar un tramo abre la orden de siembra del lote;
  - la línea de tiempo en el celular: en el celular no se muestra (ficha LineaTiempo) y la pestaña lleva a la lista.

## Colores de las etapas (validados por el estudiante el 17/12/2026; D-01-ui, punto 3)

Ya están en `docs/diseno/tokens.css` y `tokens.json`, y UI-12 los suma a la hoja. Texto `#1E2620` encima:

| Etapa (`codigo`) | Token | Color | Contraste del texto |
|---|---|---|---|
| Germinación | `--etapa-germinacion` | `#A6E1F2` (celeste agua) | 10,8:1 |
| Crecimiento | `--etapa-crecimiento` | `#BFE3B0` (verde hoja) | 11,0:1 |
| Floración | `--etapa-floracion` | `#C2B3EE` (lila) | 8,1:1 |
| Fructificación | `--etapa-fructificacion` | `#E4A88C` (terracota) | 7,6:1 |
| Maduración | `--etapa-maduracion` | `#E8D47E` (dorado) | 10,5:1 |

Cada etapa tiene un tono distinto (el par más parecido da ΔE 16,9 con visión normal y 7,7 con daltonismo rojo-verde), y el círculo de una
orden vencida (`estado-critico`) tiene 3:1 o más sobre todas. Igual, **cada tramo lleva siempre escrito el nombre de su etapa** y hay
leyenda: nunca solo color (D-01-ui, punto 3). Esta tarea reemplaza los `--e-*` de D-47 por estos tokens en todas las pantallas que los
usan (Grep `--e-ger`, `--e-cre`, `--e-flo`, `--e-fru` y `--e-mad`) y borra los `--e-*` de la hoja.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **El servicio** (`produccion/servicios/lotes.py`, `linea_de_tiempo(actor, invernadero_id=None, desde, hasta)`; **rojo**).
   - **Alcance y período:** los lotes **activos** del alcance del actor (el mismo de `lista_de_ordenes`: el Agrónomo, sus invernaderos; el
     Gerente, todos), con sus tramos y sus órdenes entre `desde` y `hasta`. Por defecto, 30 días atrás y 60 adelante.
   - **Tramos pasados:** salen de las fechas que ya están guardadas:
     - la germinación empieza en `fecha_siembra` de su `Siembra`;
     - cada `TransicionEtapa` concretada cierra el tramo anterior y abre el de su etapa destino en `fecha_transicion`;
     - un lote existente (PRD-05) empieza en la `fecha_bitacora` de su carga, en la etapa con la que se cargó.

     No se usan las ocupaciones de sector, que no guardan fechas (bitácora del rediseño).
   - **Tramo actual y futuros:**
     - el actual va hasta la `fecha_programada_orden` de la próxima transición o cosecha a realizar del lote;
     - si no hay, hasta la fecha estimada con `EtapaProductiva.duracion_estimada_dias`.

     Los futuros se dibujan **estimados** (marcados como tales, `estimado=True`), con las órdenes a realizar o con las duraciones del ciclo.
   - **Órdenes:** cada orden del lote como un punto en su fecha: la programada si está a realizar y la de resolución si no. Lleva su estado
     y `vencida` (a realizar con fecha programada anterior a hoy).
   - **Datos por grupo y por lote:** por invernadero, la cantidad de lotes activos y la ocupación («148 de 240 agujeros», con el mismo
     cálculo que el indicador de ocupación de `produccion/servicios/inicio.py`). Por lote, el código, la variedad, las plantas actuales y
     los sectores.
   - **Pruebas** (`produccion/tests/test_linea_de_tiempo.py`, primero, que fallan, y frená para que el estudiante las revise):
     - un lote sembrado hace 10 días sin transiciones (un tramo de germinación hasta hoy y uno estimado);
     - uno con una transición concretada (dos tramos con la fecha exacta);
     - uno con una transición a realizar (el tramo actual termina en su fecha programada);
     - un lote existente (empieza en su fecha de carga);
     - una orden vencida;
     - un lote finalizado no aparece;
     - el alcance: el Agrónomo no ve lotes de otro invernadero y el Gerente ve todos;
     - una cantidad fija de consultas, sin importar cuántos lotes haya (`assertNumQueries` con 1 y con 10 lotes).
2. **La vista** (`produccion/views.py`, `lista`; amarillo).
   - **El parámetro:** `?vista=linea` arma la línea de tiempo con `linea_de_tiempo`. Sin el parámetro, o con otro valor, la lista de hoy.
   - **Las pestañas** «Lista» y «Línea de tiempo» van arriba, con el componente Pestanas, y conservan los filtros que aplican (el
     invernadero).
   - **Período:** «Anterior» y «Siguiente» mueven 30 días con `?desde=`.
   - **Pruebas:** con y sin el parámetro, el Agrónomo y el Gerente; el Capataz recibe lo mismo que hoy en la lista (su permiso no cambia).
3. **La plantilla** (`_linea_de_tiempo.html`; verde). Sigue la ficha LineaTiempo:
   - **Grupos y filas:** una fila por lote, agrupadas por invernadero, con la cabecera de grupo. A la izquierda, el código y la variedad, y
     debajo las plantas y los sectores, sin colores delante del lote.
   - **Tramos:** cada tramo con su nombre escrito y su color. Los estimados con un borde punteado, la leyenda lo explica. Tocar un tramo
     abre la orden de siembra del lote.
   - **Órdenes:** cada una es un círculo, en `texto` si está a realizar y en `estado-critico` si está vencida. Su nombre accesible es
     «Cosecha vencida · 11/12» y el círculo abre la orden.
   - **Hoy y leyenda:** la raya de «Hoy» atraviesa todas las filas y, debajo, va la leyenda completa.
   - **Dibujo:** una grilla de CSS con una columna por día. Las posiciones son valores calculados, así que van en `style` (`grid-column`), la
     excepción que permite `.claude/rules/interfaz.md`.
   - **En el celular** (menos de 760 px) no se dibuja: un aviso lleva a la lista.
   - **Accesibilidad:** cada fila es una lista con el lote como encabezado; cada tramo y cada orden tiene su texto («Crecimiento, del
     05/12 al 19/12, estimado»).
   - **Sin lotes activos:** el estado vacío, «No hay lotes activos en este período.», con «Planificar» si la cuenta puede.
   - **Pruebas:** la plantilla con datos armados (una fila, sus tramos con su texto accesible, la orden vencida en rojo, la raya de hoy) y el
     estado vacío.
4. **Colores de las etapas.** Los cinco tokens decididos en `tokens.css`, `tokens.json` (de `docs/diseno/`) e `infoponia.css`, y cada uso de
   `--e-*` pasado al token nuevo. **Prueba:** ningún `--e-ger`, `--e-cre`, `--e-flo`, `--e-fru` ni `--e-mad` queda en el repo (Grep en una
   prueba de lectura).
5. **Recorrido** (`produccion/tests/test_recorrido_ui19_linea_de_tiempo.py`, D-96): el Agrónomo de la demo abre Órdenes de trabajo, pasa a
   «Línea de tiempo», ve sus lotes, mueve el período y abre una orden desde su círculo; el Gerente ve todos los invernaderos.
6. Red de pantallas entera, comando de pruebas y M1 a M4. La red suma la ruta con `?vista=linea` si la recorre: va al «Cierre».

## Hecho cuando

- `produccion:ordenes?vista=linea` muestra la línea de tiempo de los lotes activos del alcance, con tramos pasados reales, tramos futuros
  estimados, órdenes con su estado, la raya de hoy y la leyenda. La lista de siempre sigue igual sin el parámetro.
- Las cinco etapas tienen su token, y no quedan los colores de D-47.
- Pruebas: `produccion/tests/test_linea_de_tiempo.py`, las de la vista y la plantilla, y
  `produccion/tests/test_recorrido_ui19_linea_de_tiempo.py`.
- Comando de pruebas: `python manage.py test produccion.tests demo.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`

## Verificación a mano (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code escribe los pasos para el estudiante, con mucho detalle (D-96): con la demo, qué lotes tiene que ver el Agrónomo y en qué
etapa (valores concretos), un tramo estimado, una orden vencida, la raya de hoy; concretar una transición y ver el tramo cerrado en esa fecha;
a 1366 px y, a 360 px, el aviso que lleva a la lista; con teclado (cada círculo se alcanza con Tab) y con el lector de pantalla. Antes de los
pasos van las tres listas: Verifiqué, Lo cubre una prueba y No pude verificar. -->

## Cierre (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code suma: qué fechas usó para cada tramo, los usos de --e-* que cambió y lo que quedó distinto de lo escrito. -->
