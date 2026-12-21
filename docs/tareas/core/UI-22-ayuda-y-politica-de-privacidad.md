# UI-22 · Páginas de Ayuda y de Política de privacidad

Estado: **bloqueada** (falta el contenido) | App: core | Rama: feature/ui-22-ayuda-y-privacidad | Ronda: «Rediseño 1» (D-01-ui)

Depende de: UI-13 y UI-14 (mergeadas: el pie con los enlaces) y **del contenido escrito por el equipo** (ver «Qué la desbloquea»). Si falta
algo de eso, frená.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso paso por paso. Si algo
que necesitás no está en «Leer», frená (L9).

**Cambio rojo aprobado** (D-01-ui, punto 11): **dos rutas nuevas** en `core`, públicas. No hay modelos ni migraciones.

**Qué resuelve.** Hallazgo de la línea de base: no hay páginas de Ayuda ni de Política de privacidad, y el pie del rediseño (componente Pie,
UI-13 y UI-14) las enlaza. El sistema guarda datos personales de clientes, proveedores, transportistas y empleados (nombres, documentos,
direcciones, teléfonos y correos), y los portales los ven personas de afuera.

## Qué la desbloquea

El texto de las dos páginas lo escribe el **equipo**, no Claude Code: es un compromiso de la organización con quienes le dan sus datos y no
se puede inventar. El estudiante deja dos archivos en Markdown en `docs/contenido/` y cambia el estado de esta tarea a «pendiente»:

- **`ayuda.md`**: qué es InfoPonia; cómo entrar y recuperar la contraseña; qué hace cada rol, en un párrafo cada uno; a quién recurrir
  (el Administrador de la organización); y preguntas frecuentes, si las hay.
- **`privacidad.md`**: qué datos se guardan y para qué; quién es el responsable de la base (la organización, con los datos de la
  configuración); cuánto tiempo se guardan; con quién se comparten (proveedores del servicio: Render, Neon y el correo); y cómo pedir
  acceso, corrección o supresión.

**Guía para escribirla** (no es asesoramiento legal):
- **Ley:** en la Argentina la ley que aplica es la **25.326** de Protección de los Datos Personales.
- **Órgano de control:** la **Agencia de Acceso a la Información Pública (AAIP)**. En su sitio hay guías y modelos de política.
- **Datos variables:** antes de copiar algo, el equipo verifica que siga vigente: si la organización tiene que inscribir la base y qué leyenda
  sobre la AAIP pide la ley.
- **Datos de cada organización:** el texto los toma de la configuración (nombre, CUIT, dirección y correo), no escritos a mano, porque
  InfoPonia lo usa más de una organización.

## Casos de uso incluidos

Ninguno: son páginas de información.

## Leer

- Decisiones: **D-01-ui** (puntos 5 y 11), D-30.
- Diseño: la ficha Pie y la de Página de texto de `docs/diseno/componentes/` (si no está, el marco de oficina con un `article` de ancho de
  lectura).
- Reglas: `.claude/rules/interfaz.md` (guía de redacción).
- Contenido: `docs/contenido/ayuda.md` y `docs/contenido/privacidad.md`.
- Código a leer: `core/urls.py`, `core/views.py`, el pie de UI-13 y UI-14 y `core/context_processors.py` (los datos de la organización).

## Límites

- Crea modelos: ninguno. Migraciones: ninguna.
- Rutas nuevas: `core:ayuda` (`/ayuda/`) y `core:privacidad` (`/privacidad/`), **públicas**: se ven sin entrar, desde el ingreso y los
  portales.
- Dependencias nuevas: ninguna. El Markdown se pasa a mano a una plantilla HTML; no se agrega un paquete de Markdown.
- Permitido: `core/urls.py`, `core/views.py`, `core/templates/core/paginas/` (nuevas), el pie, y las pruebas.
- Fuera de alcance: el aviso de cookies (InfoPonia solo usa la de la sesión y la de CSRF, que son necesarias) y la ayuda dentro de cada
  pantalla.

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Las dos páginas.**
   - **Vistas:** dos vistas sin `login_required`.
   - **Marco:** con la sesión iniciada, el de oficina o el de campo, según el rol; sin sesión, el del ingreso.
   - **Texto:** el de `docs/contenido/`, pasado a HTML, con los datos de la organización tomados de la configuración.
   - **Fecha:** «Última actualización: {fecha}», con la fecha escrita en la plantilla.
   - **Prueba** (`core/tests/test_ui22_paginas.py`): las dos responden 200 sin sesión y con cada rol, muestran el nombre de la organización
     y no muestran ningún dato de otra.
2. **Los enlaces.** El pie de los cuatro marcos (oficina, campo, ingreso y portales) enlaza a las dos. **Prueba:** los enlaces están en cada
   marco.
3. Red de pantallas entera (con las dos rutas nuevas en su lista), comando de pruebas y M1 a M4.

## Hecho cuando

- Las dos páginas existen, son públicas, tienen el texto del equipo y el pie las enlaza en todos los marcos.
- Comando de pruebas: `python manage.py test core.tests --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`

## Verificación a mano (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code escribe los pasos para el estudiante, con mucho detalle (D-96): abrir las dos páginas sin entrar, desde el
ingreso, desde un portal y con un rol de oficina y uno de campo; leerlas enteras en el celular. Antes de los pasos van las tres listas:
Verifiqué, Lo cubre una prueba y No pude verificar. -->

## Cierre (la completa Claude Code al cerrar)

<!-- Al cerrar, Claude Code suma lo que quedó distinto. -->
