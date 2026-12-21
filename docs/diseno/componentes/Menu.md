# Menu

Menú lateral del escritorio, en el color de marco de la organización.

## Reglas
- Fondo `org-marca`, `ancho-menu` (252 px), esquina inferior derecha `radio-menu` hacia el pie, hoja de fondo al 10 %.
- Arriba, el **logo de la organización en un recuadro blanco grande** y el nombre debajo.
- Grupos con título en `nota` negrita: **Operación**, **Análisis**, **Administración**. Se pliegan y se recuerdan en la sesión.
- Entradas `nav-item` de `alto-toque-minimo` con ícono de 20 px (trazo 1,8). La activa: píldora blanca, texto `org-marca`, negrita, trazo 2,6 y `aria-current="page"`.
- Cada rol ve solo sus entradas (`core/menu.py`). Nombres cortos: «Usuarios», no «Usuarios y seguridad».
- Al desplazar, el menú queda fijo.

## Íconos
Trazo de 24 × 24, puntas redondeadas, `currentColor`. Inicio, Producción (brote), IoT (señal), Inventario (caja), Compras (carro), Comercial (tarjeta), Contabilidad (hoja con renglones), Estadísticas (barras), Usuarios, Auditoría (escudo), Configuración (perillas).

En el repo: `.nav-item` (`.active`) existe; cambian el color y la forma.
