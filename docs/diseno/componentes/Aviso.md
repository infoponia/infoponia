# Aviso

Recuadro destacado para lo que la persona tiene que leer antes de actuar.

## Variantes
- **Atención** (`alert alert-warn`): lo que no se puede deshacer o tiene un riesgo, y lo que falta para que algo salga bien («Marta Villalba no tiene correo»). Fondo `estado-atencion-fondo`, borde fino `estado-atencion-borde` y borde izquierdo de 5 px en `estado-atencion`. `role="note"`.
- **Crítico** (`alert alert-danger`): algo que está mal ahora y afecta la producción (alerta crítica del IoT). `role="alert"` solo si aparece sin que la persona haga nada.

## Reglas
- Siempre con ícono y con la primera frase en negrita, en el color del aviso: la frase en negrita dice el hecho («No se puede deshacer.»), el resto, qué hacer.
- **Toda advertencia de algo irreversible o riesgoso va en un aviso, nunca en letra chica gris.**
- Va justo antes del botón al que se refiere.
- Uno por zona. Si hay dos cosas para avisar, dos frases en el mismo aviso.

En el repo: `.alert`, `.alert-warn`, `.alert-danger` ya existen; se agrega el borde izquierdo y la primera frase en el color del aviso.
