# Fuentes del rediseño (D-01-ui, punto 2)

Las dos letras del sistema de diseño, listas para servir. UI-12 las copia a `core/static/core/fuentes/` y suma su registro a
`core/static/core/vendor/LEEME.md`, con la tabla de abajo.

**Licencia:** las dos son SIL Open Font License 1.1 (`OFL-atkinson-hyperlegible-next.txt` y `OFL-ibm-plex-mono.txt`), que permite servirlas,
subconjuntarlas y redistribuirlas con su licencia.

## Origen y cómo se hicieron

- **Origen:** el repositorio de Google Fonts (`github.com/google/fonts`, rama `main`, bajado el 17/12/2026):
  - `ofl/atkinsonhyperlegiblenext/AtkinsonHyperlegibleNext[wght].ttf` (variable), SHA-256
    `5a455d1cfa099b601ab70751bb9673e8fe1854dc4500c80e1a220d0d75e31745`;
  - `ofl/ibmplexmono/IBMPlexMono-Regular.ttf`, SHA-256 `6a3412f058c7d8dfd9170c41e85ade48e5156ecb89356110ca57a0a27734af46`;
  - `ofl/ibmplexmono/IBMPlexMono-Medium.ttf`, SHA-256 `a9b4c49bb299e05b5f6c481e7fb5e78943d2793249a0c8874ab574a2d1ea6755`.
- **Pesos:** de la variable de Atkinson se sacaron instancias fijas de 400, 700 y 800 (los pesos que usan los tokens) con
  `fontTools.varLib.instancer` y `updateFontNames=True`, así cada peso tiene su propio nombre interno («…-Bold», «…-ExtraBold»). Sin eso,
  ReportLab (el motor de xhtml2pdf) confunde los pesos. De IBM Plex Mono, el 400 y el 500.
- **Subconjunto latino:** se dejaron solo los caracteres latinos con `fontTools.subset`, en `woff2`. Es el mismo rango que las fuentes
  de Inter de hoy (U+0000–00FF, U+0131, U+0152–0153, U+02BB–02BC, U+02C6, U+02DA, U+02DC, U+2000–206F, U+2074, U+20AC, U+2122,
  U+2212, U+2215, U+FEFF y U+FFFD), más U+2190–2193 (flechas) y U+25B2 y U+25BC (▲ ▼ del Monitoreo).
- **Cobertura:** cubre á, é, í, ó, ú, ñ, ü, ¿, ¡, « », ·, …, —, $ y €. Se comprobó con la tabla de caracteres de cada archivo.
- **Peso total de las `woff2`:** 68 KB, contra 96 KB de las cuatro de Inter de hoy (hallazgo 15 del rediseño: la primera visita a los portales pesaba de
  240 a 270 KB).

| Archivo | Familia y peso | SHA-256 |
|---|---|---|
| `atkinson-hyperlegible-next-latin-400-normal.woff2` | Atkinson Hyperlegible Next 400 | `fb8c132d41eab2060b53ce60167c40eb060669924cad7eecd27a3f35b07af260` |
| `atkinson-hyperlegible-next-latin-700-normal.woff2` | Atkinson Hyperlegible Next 700 | `942d67c1d921abdeaf877cd3f63b4013e1f3a214393a3f5c69b2d04f97cae970` |
| `atkinson-hyperlegible-next-latin-800-normal.woff2` | Atkinson Hyperlegible Next 800 | `970361213873ca270d67063a5212b66d8ac3ee54a5b2db8a0876f1df77cb6063` |
| `ibm-plex-mono-latin-400-normal.woff2` | IBM Plex Mono 400 | `2fd4f32a2d5c53452a24d74c1a15f47bb72051762af550a66606e11a28fbe95d` |
| `ibm-plex-mono-latin-500-normal.woff2` | IBM Plex Mono 500 | `a41ac02f04de633508492d82011cf2eed57dcad414173bb6e1473974e6dacfd0` |

## Para los PDF (UI-21)

xhtml2pdf no lee `woff2`: los comprobantes en PDF usan versiones TTF con el mismo subconjunto latino (sin U+25B2 ni U+25BC, que el PDF no
usa), en `pdf/`. Se comprobó el 17/12/2026 con xhtml2pdf 0.2.29: un membrete de prueba sale con Atkinson normal y negrita e IBM Plex Mono
incrustadas, y el PNG del logo, siempre que el PDF se arme con una `ResourceAccessPolicy` que permita leer estas carpetas (ver UI-21).

| Archivo | Familia y peso | SHA-256 |
|---|---|---|
| `pdf/atkinson-hyperlegible-next-latin-400.ttf` | Atkinson Hyperlegible Next 400 | `59f08baf089600888fdcd6b88512405306ba8e39eb3e842f63b8e266861a5d90` |
| `pdf/atkinson-hyperlegible-next-latin-700.ttf` | Atkinson Hyperlegible Next 700 | `414d60c20c6eed541148bff0acd39c49508bc9c2ddb7b51ae7851b2b503b18b4` |
| `pdf/ibm-plex-mono-latin-400.ttf` | IBM Plex Mono 400 | `4cecc60d129ea2ae93e92343e6af0db093deae65d825236f46f1098c2ae8afe3` |
