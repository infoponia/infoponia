# Indicador

Tarjeta del Panorama del Inicio con una cifra que se lee de un vistazo.

## Reglas
- Arriba, qué se mide (`secundario`); en el medio, la cifra en `cifra-grande`; abajo, una línea de contexto en negrita: en `estado-critico` si pide atención, en `estado-correcto` si mejora, en `texto` si es neutra.
- La cifra dice de dónde sale («de 6 a realizar», «que noviembre»). Nunca un porcentaje sin su comparación.
- Todas las tarjetas de una fila miden lo mismo; una idea por línea.

En el repo: `.kpi` (`.k`, `.v`, `.c`) existe; se quita el punto de color de `.k::before` (color sin significado).
