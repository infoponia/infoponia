# Archivos de terceros incluidos en el repo

Este archivo registra el origen de cada archivo de terceros que se sirve como estático desde `core`.
Los archivos minificados y las fuentes no pueden llevar el comentario inicial que pide `CLAUDE.md`,
así que su propósito, su versión y su origen quedan acá. Fuente: D-24 (HTMX como archivo estático) y
la autorización del 08/11/2026 para las fuentes (tarea 02).

Cada paquete se bajó del registro de npm, y antes de extraerlo se verificó que su `sha512` coincidiera
con el `integrity` publicado en el registro. La columna SHA-256 corresponde al archivo copiado, para
poder comprobar después que no cambió.

## HTMX

| Archivo | Paquete npm | Licencia |
|---|---|---|
| `vendor/htmx-2.0.11.min.js` (copia de `dist/htmx.min.js`) | `htmx.org@2.0.11` | Zero-Clause BSD (`vendor/htmx-LICENSE.txt`) |

- Integrity del paquete: `sha512-Thx/WtpeOQqSrqBCw/A1cwGJGg4UrVa3+sW0GmrM3p4gJgO89ecH4qtbnyzDDWFvBTqjnIMCgELTNt636dtamA==`
- SHA-256 del archivo: `d6fdc75f204e6bdefa99b69bf1e6d4ac69b8a364f77929f45c13476b4000f717`

## Fuentes (subconjunto *latin*: U+0000–00FF, U+2000–206F y otros; cubre á, ñ, ü, ¿, « » y —)

Desde UI-12 (D-01-ui, punto 2) las letras son Atkinson Hyperlegible Next (texto) e IBM Plex Mono (cifras e identificadores). Inter salió
del repo. Las `woff2` están en `core/static/core/fuentes/`, con su licencia al lado. Origen y cómo se hicieron: el repositorio de Google
Fonts (`github.com/google/fonts`, rama `main`, bajado el 17/12/2026):

- `ofl/atkinsonhyperlegiblenext/AtkinsonHyperlegibleNext[wght].ttf` (variable), SHA-256 `5a455d1cfa099b601ab70751bb9673e8fe1854dc4500c80e1a220d0d75e31745`;
- `ofl/ibmplexmono/IBMPlexMono-Regular.ttf`, SHA-256 `6a3412f058c7d8dfd9170c41e85ade48e5156ecb89356110ca57a0a27734af46`;
- `ofl/ibmplexmono/IBMPlexMono-Medium.ttf`, SHA-256 `a9b4c49bb299e05b5f6c481e7fb5e78943d2793249a0c8874ab574a2d1ea6755`.

De la variable de Atkinson se sacaron instancias fijas de 400, 700 y 800 (`fontTools.varLib.instancer`); de IBM Plex Mono, el 400 y el 500.
Se dejó solo el subconjunto latino (`fontTools.subset`, `woff2`), más las flechas U+2190–2193 y ▲ ▼ (U+25B2 y U+25BC) del Monitoreo.
Detalle completo: `docs/diseno/fuentes/LEEME.md`.

| Archivo | Familia y peso | SHA-256 |
|---|---|---|
| `fuentes/atkinson-hyperlegible-next-latin-400-normal.woff2` | Atkinson Hyperlegible Next 400 | `fb8c132d41eab2060b53ce60167c40eb060669924cad7eecd27a3f35b07af260` |
| `fuentes/atkinson-hyperlegible-next-latin-700-normal.woff2` | Atkinson Hyperlegible Next 700 | `942d67c1d921abdeaf877cd3f63b4013e1f3a214393a3f5c69b2d04f97cae970` |
| `fuentes/atkinson-hyperlegible-next-latin-800-normal.woff2` | Atkinson Hyperlegible Next 800 | `970361213873ca270d67063a5212b66d8ac3ee54a5b2db8a0876f1df77cb6063` |
| `fuentes/ibm-plex-mono-latin-400-normal.woff2` | IBM Plex Mono 400 | `2fd4f32a2d5c53452a24d74c1a15f47bb72051762af550a66606e11a28fbe95d` |
| `fuentes/ibm-plex-mono-latin-500-normal.woff2` | IBM Plex Mono 500 | `a41ac02f04de633508492d82011cf2eed57dcad414173bb6e1473974e6dacfd0` |

- Licencia: SIL Open Font License 1.1 (`fuentes/OFL-atkinson-hyperlegible-next.txt` y `fuentes/OFL-ibm-plex-mono.txt`). La OFL pide
  distribuir la licencia junto con las fuentes; por eso las copias están en la misma carpeta.
- Se quitaron Inter (cuatro pesos y `OFL-inter.txt`) y, antes, DM Mono (UI-01, D-47).

## Logo y favicon (`core/static/core/marca/`)

Copia de `docs/diseno/logo/` (UI-12, D-01-ui, punto 14), sin `muestra.png` ni `LICENCIA_Figtree_OFL.txt`, que se quedan en `docs/`. Son
archivos propios de InfoPonia, no de terceros; el texto del logo está convertido a trazos (letra Figtree, OFL), así que no se sirve ninguna
fuente más.

## Para actualizar

Cambiá la versión en el nombre del archivo y en las plantillas que lo cargan, repetí la verificación
del `integrity` y actualizá esta tabla.
