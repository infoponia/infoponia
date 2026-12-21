# CMP-08 · Cantidades legibles en correos, mensajes y auditoría («14 L», no «14.000 L»)

Estado: pendiente | App: compras (y servicios de inventario) | Rama: feature/cmp-08-cantidades-legibles | Ronda: «Rediseño 1» (D-01-ui)

Depende de: el lote 0 en `main`. No depende de otras tareas de la ronda; conviene hacerla antes de UI-20 (correos en HTML), que va a tomar
las cantidades ya legibles. No en paralelo con UI-17c ni UI-17e (tocan las mismas apps).

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo
que necesitás no está en «Leer», frená (L9).

**Cambio rojo aprobado** (D-01-ui, punto 11): toca servicios, aunque solo cambia el formato de un texto. Sigue el «Orden en servicios» de
`.claude/rules/pruebas.md`: frená para que el estudiante revise las pruebas que fallan.

**Qué resuelve.** Hallazgo 13 de la línea de base del rediseño: el correo de invitación a cotizar dice «14.000 L» mientras el portal dice «14
L», y un proveedor puede leer catorce mil litros.

**Por qué pasa:** `texto_cantidad` (`inventario/servicios/formato.py`) devuelve la cantidad en formato de máquina, con punto y los decimales
de la unidad («14.000», «12.500»), y se usa para textos que lee una persona. Para mostrar ya existen el filtro `num` y `_numero` (con coma y
sin ceros de más: «14», «12,5»; `inventario/templatetags/formato_inventario.py` e `inventario/servicios/alertas_de_stock.py`).

**Decidido por el representante el 17/12/2026: corregir en todos lados.** Eso incluye los datos de auditoría, que desde ahora se guardan
con el formato para leer. Los registros viejos quedan como están.

## Casos de uso incluidos

No cambia ninguna regla. Cambia el formato de los números en los textos de estos casos de uso: CMP-ENV-COT (invitación), CMP-REG-RCP
(recepción y sus correos), CMP-CRR-FLT (cierre con faltante), CMP-EMT-RCL (reclamo), CMP-COR-RCP (corrección), CMP-APR-ODC, CMP-RLZ-PED
(pedido), CMP-AJT-STK (ajuste) y los ABM de insumos y de existencias de inventario.

## Leer

- Decisiones: **D-01-ui** (punto 11), D-36 (auditoría: qué se guarda), D-109 (punto 7: las cantidades sin ceros de más).
- Patrones: `docs/patrones/auditoria.md`.
- Reglas: `.claude/rules/pruebas.md`, `.claude/rules/interfaz.md` («Formato»).
- Código a leer: `inventario/servicios/formato.py`, `inventario/templatetags/formato_inventario.py`, `inventario/servicios/alertas_de_stock.py`
  (`_numero`, `_con_unidad`) y cada uso de la lista del paso 2, con sus pruebas (Grep `12.500`, `14.000` y `texto_cantidad` en `tests/`).

## Límites

- Crea modelos: ninguno. Migraciones: ninguna. Rutas: ninguna.
- Permitido:
  - `inventario/servicios/formato.py` (las funciones nuevas del paso 1);
  - `inventario/servicios/alertas_de_stock.py` y `inventario/templatetags/formato_inventario.py` (para que usen las funciones nuevas);
  - los servicios, vistas y plantillas de correo de la lista del paso 2;
  - las pruebas que esperan el formato de máquina: se **actualizan** al formato nuevo y se listan en el «Cierre».
- **No cambian:**
  - `texto_cantidad` ni `texto_precio`, que siguen existiendo para quien necesite el formato de máquina;
  - `compras/views_pedidos.py` (`_texto_de_cantidad`): es el valor de un campo de un formulario, no un texto para leer;
  - las cantidades de plantas, que son enteras;
  - los correos `aprobacion.txt` y `acuse.txt`, que ya usan `num`;
  - `comercial/servicios/concrecion.py` (`_texto_cantidad`), que ya usa coma y quita los ceros. Si querés unificarlo con la función nueva,
    va al «Cierre» como propuesta, sin hacerlo.
- Los registros de auditoría que ya están guardados no se migran.
- Dependencias nuevas: ninguna.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Funciones para leer** (`inventario/servicios/formato.py`).
   - `cantidad_legible(valor, unidad)`: con los decimales de su unidad, sin ceros de más y con coma decimal («14», «12,5»). Es lo que hoy hace
     `alertas_de_stock._numero`.
   - `cantidad_con_unidad(valor, unidad)`: «12,5 L».
   - `_numero` y `_con_unidad`, y los filtros `num` y `cant`, pasan a llamarlas, así hay un solo lugar.
   - **Pruebas** (`inventario/tests/test_formato.py`, primero, que fallan; frená para que el estudiante las revise):
     - 14,000 L da «14»; 12,500 L da «12,5»; 0 da «0»; 0,001 kg da «0,001»; 1.000 unidades dan «1000» (sin separador de miles, como hoy
       `num`);
     - `cantidad_con_unidad` con cada unidad;
     - los filtros `num` y `cant` dan lo mismo que antes, con las mismas pruebas de hoy.
2. **Cada uso para leer pasa a `cantidad_legible`.** Lista del 17/12/2026 (bitácora del rediseño, repaso, punto 4). Verificá cada línea con
   Grep, porque los números de línea pueden haberse movido:
   - **Correos al proveedor:**
     - `compras/servicios/enlaces.py`, 120 (invitación, el «14.000 L»);
     - `compras/servicios/recepciones.py`, 622, 624, 635 y 668 (recepción y cierre con faltante);
     - `compras/servicios/reclamos.py`, 177;
     - `compras/servicios/correcciones.py`, 384 y 391.
   - **Mensajes en pantalla:**
     - `compras/servicios/correcciones.py`, 204;
     - `compras/servicios/recepciones.py`, 373;
     - `inventario/extensiones.py`, 93, 102 y 110;
     - `inventario/servicios/insumos.py`, 353, 371 y 408;
     - `inventario/servicios/tipos_de_insumo.py`, 182.
   - **Datos de auditoría:**
     - `compras/servicios/correcciones.py`, 287 y 288;
     - `compras/servicios/ordenes.py`, 712;
     - `compras/servicios/recepciones.py`, 463, 465 y 574;
     - `compras/servicios/cotizaciones.py`, 330;
     - `compras/servicios/pedidos.py`, 309;
     - `inventario/servicios/insumos_invernadero.py`, 195 a 249;
     - `inventario/servicios/ajustes.py`, 696 y 697.

   Revisá también cada plantilla de correo que imprime esas cantidades (`compras/templates/compras/correo/*.txt`): si suma la unidad a mano y
   la función nueva ya la trae, que no quede «14 L L».

   **Pruebas:**
   - la invitación a cotizar de 14 L dice «14 L», no «14.000 L»;
   - una recepción de 12,5 L dice «12,5 L» en el correo y en el mensaje;
   - el registro de auditoría de un ajuste guarda «antes» y «después» con el formato nuevo;
   - las pruebas que esperaban «12.500» se actualizan (cada una en el «Cierre» con su archivo).
3. **Recorrido** (`compras/tests/test_recorrido_cmp08_cantidades.py`, D-96): el Agrónomo realiza un pedido de 14 L, la invitación sale con «14
   L»; se registra una recepción parcial de 12,5 L y el correo y el aviso dicen «12,5 L»; la auditoría de la recepción tiene los números para
   leer.
4. Red de pantallas entera, comando de pruebas y M1 a M4.

## Hecho cuando

- Ningún correo, mensaje ni dato nuevo de auditoría de la lista muestra una cantidad con ceros de más o con punto decimal.
- `num`, `cant`, `_numero` y `_con_unidad` usan las funciones nuevas.
- Pruebas: `inventario/tests/test_formato.py`, las de cada uso (actualizadas y listadas) y `compras/tests/test_recorrido_cmp08_cantidades.py`.
- Comando de pruebas: `python manage.py test compras.tests inventario.tests demo.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`

## Verificación a mano (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code escribe los pasos para el estudiante, con mucho detalle (D-96): un pedido de 14 L con un proveedor con correo (consola), la
invitación y el portal dicen «14 L»; una recepción parcial; la auditoría del ajuste. Con el paso de «navegador real» en el portal del proveedor.
Antes de los pasos van las tres listas: Verifiqué, Lo cubre una prueba y No pude verificar. -->

## Cierre (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code suma las pruebas actualizadas y los usos que encontró fuera de la lista. -->
