# UI-16 · Inicio de cada rol: Pendientes, Accesos rápidos y Panorama, y el día de los roles de campo

Estado: pendiente | App: core (y el registrante del Inicio de maestros, compras, contabilidad, iot, comercial y produccion) | Rama: feature/ui-16-inicio | Ronda: «Rediseño 1» (D-01-ui)

Depende de: UI-13, UI-14 y UI-15 (mergeadas). Si alguna no está, frená.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo
que necesitás no está en «Leer», frená (L9). Rige la regla de no romper con las excepciones de D-01-ui (punto 10).

**Cambio rojo aprobado:** el Gerente ve la producción de todos los invernaderos (D-01-ui, punto 11). Toca un servicio de `produccion`. Ese
paso sigue el «Orden en servicios» de `.claude/rules/pruebas.md`: frená para que el estudiante revise las pruebas que fallan.

**Qué resuelve.** El Inicio no es una pantalla fija: cada app le suma secciones con `registrar_seccion_de_inicio` (`core/extensiones.py`,
D-43), y hoy cada una se dibuja a su manera. El rediseño validó un Inicio por rol (validado el 12/12/2026, ajustado el 16/12/2026).

**Roles de oficina.** El Inicio responde, en orden, qué necesita mi atención, qué hago ahora y cómo viene lo mío. Tiene tres zonas iguales
en todos los roles:
- **Pendientes:** una tarjeta por tipo de pendiente, con la cantidad grande y el botón «Revisar». Si no hay nada, una línea: «Nada
  pendiente».
- **Accesos rápidos:** de 2 a 4, y solo si ahorran camino. Si el rol no tiene ninguno, la zona no se muestra.
- **Panorama:** de 6 a 8 indicadores como máximo, cada uno con enlace a su lista ya filtrada.

**Roles de campo.** La lista del día es la protagonista, con botones grandes para registrar.

Resuelve los hallazgos 1 (el Agrónomo pasa por tres pantallas antes de planificar), 2 (el Inicio del Capataz no ofrece registrar) y 3 (el
Vendedor no ve los faltantes por decidir) de la línea de base del rediseño. Resuelve también las observaciones I-4, I-5, I-6 e I-11 del
inventario.

## Casos de uso incluidos

No cambia ningún caso de uso: el Inicio no tiene caso de uso propio (la postcondición a de USR-INI-SES dice que la cuenta llega a su
Inicio). Cada pendiente, acceso o indicador lleva a pantallas que ya existen, con sus permisos. La regla 5 de PROD-CNS-INV («Personal por
asignar» del Gerente) se conserva como pendiente.

## Leer

- Decisiones: **D-01-ui** (puntos 6, 7 y 11), D-43 (puntos de extensión del Inicio), D-51 (punto 10: indicadores del Agrónomo), D-85
  (punto 6), D-91 (punto 6: los pagos del responsable contable), D-30, D-109 (puntos 7 y 8).
- Diseño: `docs/diseno/README.md` («Celular de campo») y las fichas Pendiente, Indicador, BloqueTitulo, CabeceraCampo, TareaCampo,
  EstadoVacio y Boton, con su `.html`.
- Reglas: `.claude/rules/interfaz.md` («Redacción»: tarjetas de «Pendientes», el saludo, «Revisar» y «Órdenes» nunca sola), `.claude/rules/pruebas.md`.
- Código a leer:
  - `core/extensiones.py` (`SeccionDeInicio`, `registrar_seccion_de_inicio`, `alertas_para`, `contadores_de_pendientes`),
    `core/views.py` (`inicio`) y `core/templates/core/inicio.html`;
  - cada registrante y su plantilla: `maestros/servicios/invernaderos.py` (`seccion_de_inicio`), `compras/servicios/inicio.py`
    (`seccion_de_inicio`, `seccion_de_pagos`), `contabilidad/servicios/inicio.py`, `iot/servicios/mantenimiento.py`
    (`seccion_de_mantenimientos`), `comercial/servicios/registrantes.py` (`seccion_de_cosechas`, `seccion_de_entregas`,
    `seccion_de_ruta`), `produccion/servicios/registrantes.py` (`seccion_de_inicio`, `seccion_de_inicio_del_agronomo`) y
    `produccion/servicios/inicio.py` (`indicadores_del_agronomo`);
  - los template tags que ya cuentan pendientes de Comercial (`cobranza_en_mora`, `solicitudes_pendientes`, en `comercial/templatetags/`) y
    el conteo de «Faltantes para decidir» de Contratos;
  - las pruebas de cada sección del Inicio (Grep `seccion_de_inicio`, `_inicio_`, `core:inicio`) y `demo/tests/test_red_de_pantallas.py`.

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Rutas: ninguna.
- Permitido:
  - `core/extensiones.py`: los tres puntos de extensión nuevos del paso 1. `SeccionDeInicio` queda para los roles de campo;
  - `core/views.py` (`inicio`) y `core/templates/core/inicio.html`;
  - en cada app, su registrante del Inicio y su plantilla. Arman lo mismo que hoy con la forma nueva; los datos salen de servicios que ya
    existen (amarillo);
  - `produccion/servicios/inicio.py` (**rojo**, paso 4);
  - las pruebas de las secciones: se actualizan para afirmar el mismo dato en su lugar nuevo, nunca se borran, y se listan en el «Cierre».
- Ningún pendiente, acceso ni indicador lleva a una pantalla que la cuenta no puede abrir (D-30).
- Dependencias nuevas: ninguna.
- Fuera de alcance:
  - el estado de cada sistema IoT en el Panorama del Gerente y las últimas lecturas del Agrónomo, si `iot` no tiene ya una función de
    servicio que las dé: no se escriben consultas nuevas y se anotan en `docs/temas_abiertos.md` (el Inicio por rol las marcaba «a
    verificar»);
  - la miga y las pestañas de las demás pantallas (UI-17).

## El Inicio de cada rol

### Gerente (escritorio)

- **Pendientes**, en este orden:
  1. alertas críticas activas;
  2. órdenes de compra por aprobar;
  3. solicitudes pendientes (la tarjeta que hoy se llama «Pendientes»);
  4. reclamos sin emitir;
  5. entregas en mora;
  6. invernaderos sin personal asignado.
- **Accesos rápidos:** ninguno; la zona no se muestra.
- **Panorama:**
  - Producción de todos los invernaderos activos: lotes activos, órdenes de trabajo vencidas y ocupación (**rojo**).
  - Comercial: entregas de hoy, ventas del mes y por cobrar.
  - Compras: por recibir.
  - IoT: estado de los sistemas, solo si existe la función de servicio (ver «Límites»).
- **Sale:** «Sin confirmar por el cliente». No pide acción y sigue en Cobranza.

### Agrónomo (escritorio o celular)

- **Pendientes:**
  - órdenes de trabajo vencidas;
  - cosechas vencidas o sin Capataz;
  - entregas sin envasado;
  - insumos bajo el mínimo;
  - pedidos con cotizaciones para resolver;
  - por recibir;
  - partidas de cámara por vencer;
  - alertas activas.
- **Accesos rápidos:**
  - «Planificar», que abre `produccion:nueva_orden` (la página de D-112, que muestra Siembra, Transición y Cosecha);
  - «Registrar en bitácora», a `produccion:registrar`;
  - «Realizar pedido», a `compras:pedido_nuevo`.
- **Panorama:** lotes activos, ocupación, a realizar hoy y plantas libres en cámara. Las últimas lecturas del IoT, solo si existe la
  función de servicio (ver «Límites»).

### Vendedor (escritorio o celular)

- **Pendientes:**
  - faltantes por decidir (los de clientes sin correo o con el enlace vencido; hallazgo 3);
  - entregas en mora;
  - entregas de hoy sin transportista.
- **Accesos rápidos:**
  - «Registrar compra-venta»;
  - «Registrar cobro»;
  - un buscador de clientes: un formulario GET a `comercial:clientes` con el parámetro `q` que esa lista ya usa, con la etiqueta «Buscar
    cliente» y el botón «Buscar».
- **Panorama:** entregas de hoy y próximas, ventas del mes y por cobrar.

### Contador (escritorio)

- **Pendientes:** proveedores para pagar, ordenados por vencimiento. Es la sección de pagos de hoy, como tarjeta.
- **Accesos rápidos:** «Registrar asiento» y «Registrar pago».
- **Panorama:**
  - los 5 asientos más recientes, cada uno con su enlace y con «Contraasentar» si se puede (hallazgo 6);
  - el ejercicio abierto y su fecha de cierre;
  - el aviso de «ejercicio en cierre» que hoy da `contabilidad`, como pendiente.

### Capataz (celular)

- **Encabezado:** el saludo arriba de «Hoy», en dos líneas («Buenas tardes, Ana» y «**Capataz** · sábado 12 de diciembre»), con las
  reglas de hora de UI-13.
- **Hoy:** las órdenes del día, una `TareaCampo` por orden, con su botón «Concretar …» de 56 px. Las vencidas van primero y marcadas
  («Vencida ayer»).
- **Registrar:** tres botones grandes, siempre visibles: «Registrar aplicación», «Registrar merma» y «Registrar evento». Se suma «Registrar
  merma en cámara» cuando hay partidas. Hoy están al pie de «Mis órdenes» (hallazgo 2).
- **Debajo de la lista,** «Ver todas mis órdenes».

### Técnico (celular)

- **Hoy:** sus mantenimientos a realizar, los atrasados primero, cada uno con «Concretar mantenimiento» directo a
  `iot:mantenimiento_concretar` (hoy hay que abrir la ficha primero).

### Transportista (celular)

- **Ruta de hoy:** la próxima acción es el botón principal:
  - antes de salir, «Iniciar ruta»;
  - en ruta, «Concretar entrega», con el destino de la siguiente a la vista;
  - al final, «Finalizar ruta».

  Los permisos y los estados son los de hoy (COM-06a). La sección ya sabe la situación de la ruta; hay que pasarle cuál es la próxima
  entrega (amarillo).

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Puntos de extensión** (`core/extensiones.py`; amarillo). Tres nuevos, con el mismo patrón que los de hoy (idempotentes, solo lectura,
   cada función decide para qué rol devuelve algo):
   - `registrar_pendientes_de_inicio(funcion(usuario) -> list[Pendiente])`.
     `Pendiente = namedtuple("Pendiente", "orden cantidad singular plural detalle gravedad url")`. `gravedad` es «critico», «plazo» o
     «espera». `orden` es un entero que fija el orden de la lista de la sección «El Inicio de cada rol». La `url` lleva al pendiente si hay
     uno solo y a la lista filtrada si hay varios.
   - `registrar_accesos_de_inicio(funcion(usuario) -> list[Acceso])`, con `Acceso = namedtuple("Acceso", "orden texto url icono")`.
   - `registrar_indicadores_de_inicio(funcion(usuario) -> list[Indicador])`, con
     `Indicador = namedtuple("Indicador", "grupo orden que_mide cifra contexto tono url")`.

   Una función que no le corresponde al rol devuelve `[]`, **sin consultar la base**. Las alertas críticas activas las arma `core` con
   `alertas_para(usuario)`, porque ya las tiene.

   **Prueba** (`core/tests/test_ui16_inicio.py`, `ExtensionesTests`): cada punto junta los resultados en su orden y un registrante falso
   que devuelve `[]` no suma nada.
2. **El Inicio de oficina** (`core/views.py`, `inicio.html`; verde).
   - **Bloque del título:** «Inicio» y, a la derecha, el total de pendientes («6 pendientes»), sin nada más.
   - **Zonas:** las tres, con sus títulos en 24 px (D-01-ui, punto 2) y los componentes de UI-15:
     - Pendientes, con `_pendiente.html`, en una fila de tarjetas a todo el ancho;
     - Accesos rápidos, solo si hay, como botones grandes con ícono;
     - Panorama, con `_indicador.html`, en filas por grupo.
   - **Sin pendientes:** «Nada pendiente» en una línea, sin tarjetas en cero.
   - **Operás como:** si la cuenta tiene cuentas vinculadas, «Operás como {rol}» sigue (SEG-09), debajo del saludo de la barra.
   - **Pruebas:** el bloque del título con la cantidad; «Nada pendiente»; la zona de accesos ausente para el Gerente; el orden de las
     tarjetas.
3. **Cada app pasa su sección de oficina a la forma nueva** (amarillo). Cada registrante de oficina (`maestros`, `compras`, `contabilidad`,
   `comercial` y `produccion` del Agrónomo) deja de devolver una `SeccionDeInicio` y registra sus pendientes, accesos e indicadores. Los
   datos salen de las mismas funciones de servicio de hoy, más estas:
   - **los faltantes por decidir del Vendedor:** el conteo que hoy usa el enlace «Faltantes para decidir» de Contratos;
   - **las entregas en mora y las solicitudes pendientes:** lo que cuentan `cobranza_en_mora` y `solicitudes_pendientes`;
   - **los 5 últimos asientos y el ejercicio abierto:** las consultas del libro y de los ejercicios que ya existen en `contabilidad`.

   Si un dato del Inicio por rol no sale de ninguna función de servicio existente, no se escribe una consulta nueva: frená (L9) y decí cuál
   falta. Borrá las plantillas de sección que dejan de usarse, y antes buscá con Grep que nada más las incluya.

   **Pruebas:** por rol, con datos armados en la prueba, cada tarjeta con su cantidad, su texto en singular y en plural, su detalle (el más
   urgente) y su `url`, que tiene que dar 200 a esa cuenta (D-30). Cada acceso y cada indicador con su enlace. Las pruebas de las secciones
   de hoy se actualizan para afirmar el mismo dato en su lugar nuevo.
4. **Producción de todos los invernaderos para el Gerente** (`produccion/servicios/inicio.py`; **rojo**).
   - **El cambio:** hoy `indicadores_del_agronomo(actor, invernadero_ids)` acepta solo a un Agrónomo y sus invernaderos. Se suma una
     función hermana, `indicadores_de_produccion(invernadero_ids)`, con el mismo cálculo y sin la regla del actor. La usa
     `indicadores_del_agronomo` y la usa el registrante del Gerente con todos los invernaderos **activos**.
   - **Los números no cambian** para el Agrónomo: sus pruebas tienen que pasar igual.
   - **Orden en servicios:** primero las pruebas, que fallan:
     - el Gerente con dos invernaderos activos y uno inactivo (este no suma);
     - los mismos números que el Agrónomo cuando el Agrónomo tiene todos;
     - sin invernaderos, ceros sin error.

     Frená para que el estudiante las revise, y recién después el código. La docstring cita la fuente: «Inicio del Gerente, D-01-ui punto
     11».
5. **El Inicio de los roles de campo** (verde y amarillo). Las tres secciones de campo siguen como `SeccionDeInicio` y pasan a los
   componentes CabeceraCampo (ya en UI-14) y TareaCampo:
   - **Capataz:** `produccion/_seccion_de_inicio.html` con el saludo, «Hoy», la `TareaCampo` de cada orden y los botones de registrar.
     Mueve arriba los que hoy están al pie. La sección suma `hay_partidas` para «Registrar merma en cámara» (amarillo: la vista de la merma
     en cámara ya sabe si hay partidas; se reusa la misma función).
   - **Técnico:** cada orden con «Concretar mantenimiento» directo.
   - **Transportista:** la próxima acción como botón principal (la sección suma `proxima_entrega`, amarillo).
   - **Pruebas:**
     - el Capataz con una orden vencida (va primera, con «Vencida ayer»), con una de hoy y sin órdenes («No tenés órdenes para hoy.» y
       los botones de registrar igual);
     - el Técnico con un mantenimiento atrasado y el enlace directo a concretar;
     - el Transportista en cada situación (sin salir, en ruta, al final): el botón y su destino.
6. **Recorrido** (`core/tests/test_recorrido_ui16_inicio.py`, D-96), con la demo, por rol:
   - cada rol de oficina entra y ve sus zonas;
   - toca cada «Revisar» y llega a una pantalla que responde 200;
   - el Agrónomo toca «Planificar» y llega a «Nueva orden» en una pantalla (hallazgo 1);
   - el Vendedor ve los faltantes por decidir con un cliente sin correo (hallazgo 3);
   - el Capataz registra una merma desde el Inicio sin pasar por «Ver todas» (hallazgo 2);
   - el Transportista inicia la ruta desde el Inicio.
7. Red de pantallas entera, comando de pruebas y M1 a M4. La línea de base cambia solo por los enlaces nuevos del Inicio: cada línea va al
   «Cierre».

Si el tiempo apremia, lo último que se recorta es: el buscador de clientes del Vendedor y los últimos asientos del Contador (se anotan para
UI-17f y UI-17g).

## Hecho cuando

- Cada rol de oficina ve Pendientes (o «Nada pendiente»), Accesos rápidos (si tiene) y Panorama, con el contenido de la sección «El Inicio
  de cada rol». Todo enlace lleva a una pantalla que la cuenta puede abrir.
- El Gerente ve la producción de todos los invernaderos activos.
- El Capataz, el Técnico y el Transportista ven su día con la acción principal a un toque.
- Pruebas: `core/tests/test_ui16_inicio.py`, las de cada registrante, las de `produccion/servicios/inicio.py`,
  `core/tests/test_recorrido_ui16_inicio.py` y las actualizadas.
- Comando de pruebas: `python manage.py test --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion` (la suite entera: toca
  seis apps).

## Verificación a mano (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code escribe los pasos para el estudiante, con mucho detalle (D-96), con cada cuenta de la demo: qué tarjetas, cantidades y
detalles tiene que ver cada una (los valores de la demo, concretos), qué pasa al tocar «Revisar» con uno y con varios, «Nada pendiente» (cómo
llegar a ese estado), los accesos, el Panorama y, en el celular, el día del Capataz, del Técnico y del Transportista. A 1366 y a 360 px. Antes de
los pasos van las tres listas: Verifiqué, Lo cubre una prueba y No pude verificar. -->

## Cierre (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code suma: qué datos del Inicio por rol no se pudieron mostrar por falta de una función de servicio (a temas abiertos), las
plantillas de sección borradas y las pruebas actualizadas. -->
