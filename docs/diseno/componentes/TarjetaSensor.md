# TarjetaSensor

Tarjeta con la lectura actual de un sensor, dentro del grupo de su variable (Temperatura, Humedad, Intensidad lumínica, Temperatura de la solución, Nivel de la solución).

## Reglas
- **Agrupadas por variable**, como hoy en el sistema. Cada grupo tiene una cabecera con una burbuja con el ícono, el nombre, la cantidad de sensores, una etiqueta si alguno está fuera de rango, y «Ocultar» o «Mostrar». Lo que se oculta se recuerda en la sesión.
- **La variable se reconoce por el ícono y el nombre, no por el color.** El color solo dice el estado: neutro dentro del rango y crítico fuera de rango.
- Una idea por línea:
  - primero el lugar («Sector 3», o «General» si el sensor no tiene sector) y la etiqueta de estado;
  - después el valor en `cifra-grande` con su unidad;
  - después la serie del período;
  - al final, el rango en `nota`.
- **Fuera de rango:** borde de 2 px en `estado-critico-borde`, el valor y la serie en `estado-critico`, «▲» o «▼» junto al valor y la etiqueta «Fuera de rango». Nunca solo el color.
- La serie dibuja el rango de la variedad como una banda en `estado-correcto-fondo`.
- Todas las tarjetas miden lo mismo, haya 1 sensor o 6. Cada grupo ocupa su propia fila.
- **Sin sistema IoT:** en lugar de las tarjetas va un `EstadoVacio` con «{invernadero} no tiene Sistema IoT». **Sin conexión:** cada tarjeta muestra el último valor con «hace N min» y la cabecera de la pantalla dice «Sin conexión» en `estado-critico`.
