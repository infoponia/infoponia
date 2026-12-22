# Pruebas de UI-12 (D-01-ui, puntos 1 a 5 y 14): las fuentes nuevas (``FuentesTests``), los tokens y los alias de la hoja de estilos
# (``TokensTests``) y el logo y el favicon (``MarcaTests``). Leen la hoja ``infoponia.css`` y los archivos de ``docs/diseno/`` como texto:
# cómo se ve todo se mira a mano (D-96). Cada prueba arma sus propios datos.

import re
from pathlib import Path

from django.conf import settings
from django.test import TestCase
from django.urls import reverse

from core.tests.fabricas import crear_gerente

BASE = Path(settings.BASE_DIR)
HOJA = BASE / "core/static/core/css/infoponia.css"
FUENTES = BASE / "core/static/core/fuentes"
MARCA = BASE / "core/static/core/marca"


def _css():
    """Texto de la hoja de estilos del sistema."""
    return HOJA.read_text(encoding="utf-8")


def _sin_comentarios(css):
    """La hoja sin sus comentarios ``/* … */``."""
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


class FuentesTests(TestCase):
    """UI-12, paso 1 (D-01-ui, punto 2): Atkinson Hyperlegible Next (400, 700 y 800) e IBM Plex Mono (400 y 500) salen del repo; Inter sale."""

    def test_ui12_cada_font_face_apunta_a_un_archivo_que_existe(self):
        """UI-12 paso 1: cada ``url(...)`` de un ``@font-face`` de la hoja existe en ``core/static/core/fuentes/``."""
        bloques = re.findall(r"@font-face\{([^}]*)\}", _css())
        self.assertEqual(len(bloques), 5)
        for bloque in bloques:
            with self.subTest(bloque=bloque[:60]):
                archivo = re.search(r"url\(\.\./fuentes/([^)]+)\)", bloque).group(1)
                self.assertTrue((FUENTES / archivo).is_file(), archivo)
                self.assertIn("font-display:swap", bloque)

    def test_ui12_las_familias_y_los_pesos_son_los_de_los_tokens(self):
        """UI-12 paso 1: Atkinson Hyperlegible Next en 400, 700 y 800; IBM Plex Mono en 400 y 500."""
        pesos = {}
        for bloque in re.findall(r"@font-face\{([^}]*)\}", _css()):
            familia = re.search(r"font-family:'([^']+)'", bloque).group(1)
            pesos.setdefault(familia, set()).add(int(re.search(r"font-weight:(\d+)", bloque).group(1)))
        self.assertEqual(pesos, {"Atkinson Hyperlegible Next": {400, 700, 800}, "IBM Plex Mono": {400, 500}})

    def test_ui12_las_dos_licencias_estan_junto_a_las_fuentes(self):
        """UI-12 paso 1: la OFL pide distribuir la licencia junto con las fuentes."""
        for licencia in ("OFL-atkinson-hyperlegible-next.txt", "OFL-ibm-plex-mono.txt"):
            with self.subTest(licencia=licencia):
                self.assertTrue((FUENTES / licencia).is_file())

    def test_ui12_inter_salio_del_repo(self):
        """UI-12 paso 1: no queda ninguna referencia a Inter en la hoja y no queda ningún archivo suyo."""
        css = _css()
        self.assertNotIn("inter-latin", css)
        self.assertNotRegex(css, r"['\"]Inter['\"]")
        self.assertEqual(sorted(p.name for p in FUENTES.glob("inter-*")), [])
        self.assertFalse((FUENTES / "OFL-inter.txt").exists())

    def test_ui12_el_registro_de_vendor_nombra_las_cinco_fuentes(self):
        """UI-12 paso 1: ``vendor/LEEME.md`` registra las cinco ``woff2`` y ya no nombra a Inter como fuente servida."""
        leeme = (BASE / "core/static/core/vendor/LEEME.md").read_text(encoding="utf-8")
        for archivo in FUENTES.glob("*.woff2"):
            with self.subTest(archivo=archivo.name):
                self.assertIn(archivo.name, leeme)
        self.assertNotIn("inter-latin", leeme)


def _tokens_del_sistema_de_diseno():
    """Los tokens de ``docs/diseno/tokens.css`` (los dos bloques ``:root``), como ``{nombre: valor sin espacios}``."""
    texto = _sin_comentarios((BASE / "docs/diseno/tokens.css").read_text(encoding="utf-8"))
    tokens = {}
    for bloque in re.findall(r":root[^{]*\{([^}]*)\}", texto):
        for nombre, valor in re.findall(r"(--[\w-]+)\s*:\s*([^;]+);", bloque):
            tokens[nombre] = re.sub(r"\s+", "", valor)
    return tokens


def _raiz(css):
    """El cuerpo de la regla ``:root{…}`` de la hoja, sin comentarios, como ``{nombre: valor sin espacios}``."""
    cuerpo = re.search(r"(?:^|\})\s*:root\{([^}]*)\}", _sin_comentarios(css)).group(1)
    return {nombre: re.sub(r"\s+", "", valor) for nombre, valor in re.findall(r"(--[\w-]+)\s*:\s*([^;]+);", cuerpo)}


class TokensTests(TestCase):
    """UI-12, paso 2 (D-01-ui, puntos 1, 3 y 4): los tokens del sistema de diseño están en el ``:root`` de la hoja y las variables viejas
    quedan como alias."""

    def test_ui12_cada_token_de_tokens_css_esta_en_la_hoja_con_el_mismo_valor(self):
        """UI-12 paso 2: cada token de ``docs/diseno/tokens.css`` está en el ``:root`` de la hoja con su nombre y su valor (se leen los dos archivos)."""
        esperados, raiz = _tokens_del_sistema_de_diseno(), _raiz(_css())
        self.assertEqual(len(esperados), 56)  # que la prueba no pase sin revisar nada
        for nombre, valor in esperados.items():
            with self.subTest(token=nombre):
                self.assertEqual(raiz.get(nombre), valor)

    def test_ui12_el_fondo_de_marca_es_el_fondo_de_la_pagina_y_el_sistema_es_azul_pizarra(self):
        """UI-12 paso 2 (D-01-ui, punto 4): ``--org-fondo`` (que el sistema de diseño no tenía) vale ``--fondo-pagina``; sin colores cargados, el
        principal es el azul pizarra ``#3B5B7A``, la marca ``#1E2F3D`` y el acento ``#2F6F86``."""
        raiz = _raiz(_css())
        self.assertEqual(raiz["--org-fondo"], "var(--fondo-pagina)")
        self.assertEqual((raiz["--org-principal"], raiz["--org-marca"], raiz["--org-acento"]), ("#3b5b7a", "#1e2f3d", "#2f6f86"))

    def test_ui12_las_variables_viejas_son_alias_de_los_tokens(self):
        """UI-12 paso 2: la tabla de alias de la tarea (las variables viejas siguen andando para los CSS de las apps y las plantillas)."""
        esperados = {
            "--background": "var(--fondo-pagina)", "--foreground": "var(--texto)", "--card": "var(--superficie)",
            "--subtle": "var(--superficie-interna)", "--primary": "var(--org-principal)",
            "--primary-dark": "color-mix(insrgb,var(--org-principal)80%,#000)", "--primary-soft": "var(--org-principal-suave)",
            "--primary-foreground": "#fff", "--secondary": "var(--estado-neutro-fondo)", "--muted": "var(--estado-neutro-fondo)",
            "--muted-foreground": "var(--texto-secundario)", "--faint": "var(--texto-secundario)", "--border": "var(--borde)",
            "--border-strong": "var(--borde-control)", "--radius": "var(--radio-hoja)", "--radius-sm": "var(--radio-control)",
            "--status-ok": "var(--estado-correcto)", "--status-warn": "var(--estado-atencion)",
            "--status-danger": "var(--estado-critico)", "--status-neutral": "var(--estado-neutro)",
            "--ok-bg": "var(--estado-correcto-fondo)", "--warn-bg": "var(--estado-atencion-fondo)",
            "--danger-bg": "var(--estado-critico-fondo)", "--neutral-bg": "var(--estado-neutro-fondo)",
            "--marca": "var(--org-marca)", "--acento": "var(--org-acento)", "--fondo-marca": "var(--org-fondo)",
            "--font-sans": "var(--font-texto)",
        }
        raiz = _raiz(_css())
        for nombre, valor in esperados.items():
            with self.subTest(alias=nombre):
                self.assertEqual(raiz.get(nombre), valor)

    def test_ui12_lo_que_no_cambia_todavia_sigue_como_estaba(self):
        """UI-12 paso 2: los colores de las etapas de D-47 (los reemplaza UI-19) y las medidas del marco (las cambia UI-13) no se tocan;
        los cinco tokens ``--etapa-*`` entran en ``:root`` sin que ninguna regla los use todavía."""
        raiz, css = _raiz(_css()), _sin_comentarios(_css())
        self.assertEqual(
            {k: raiz[k] for k in ("--e-ger", "--e-cre", "--e-flo", "--e-fru", "--e-mad")},
            {"--e-ger": "#4f7cc4", "--e-cre": "#1f9488", "--e-flo": "#9a5cb8", "--e-fru": "#c2577a", "--e-mad": "#7d8a22"},
        )
        # UI-13: --sidebar-width salió (el menú usa --ancho-menu) y la oficina usa --alto-barra; el marco de campo conserva sus medidas hasta UI-14.
        self.assertEqual(
            {k: raiz[k] for k in ("--header-height", "--footer-height", "--alto-barra")},
            {"--header-height": "56px", "--footer-height": "34px", "--alto-barra": "64px"},
        )
        self.assertNotIn("--sidebar-width", raiz)
        self.assertNotIn("var(--etapa-", css)

    def test_ui12_ninguna_regla_fuera_de_root_usa_un_color_en_hexadecimal(self):
        """UI-12 paso 2: los colores salen de los tokens; fuera de ``:root`` solo valen ``#fff`` y ``#000`` (en mezclas y en el texto sobre un color)."""
        sueltos = []
        for selector, cuerpo in re.findall(r"([^{}]+)\{([^{}]*)\}", _sin_comentarios(_css())):
            if selector.strip() == ":root":
                continue
            sueltos += [f"{' '.join(selector.split())[:50]}: {h}" for h in re.findall(r"#[0-9a-fA-F]{3,8}\b", cuerpo) if h.lower() not in ("#fff", "#000")]
        self.assertEqual(sueltos, [])

    def test_ui12_los_tamanos_de_letra_son_los_de_la_escala_y_los_pesos_los_que_se_sirven(self):
        """UI-12 paso 3 (D-01-ui, punto 2): la escala es 32, 24, 20, 16, 14 y 12 px; los pesos son 400, 700 y 800 (los de Atkinson que se sirven)
        y el 500, solo para las cifras (IBM Plex Mono 500)."""
        css = _sin_comentarios(_css())
        self.assertEqual(set(re.findall(r"font-size:([\d.]+)px", css)) - {"12", "14", "16", "20", "24", "32"}, set())
        self.assertLessEqual(set(re.findall(r"font-weight:(\d+)", css)), {"400", "500", "700", "800"})
        for selector, cuerpo in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
            if "font-weight:500" in cuerpo and not selector.strip().startswith("@font-face"):
                with self.subTest(selector=selector.strip()[:50]):
                    self.assertIn("font-family:var(--font-cifras)", cuerpo)


class MarcaTests(TestCase):
    """UI-12, paso 6 (D-01-ui, punto 14): el favicon y el ícono de app de InfoPonia están en el ``<head>`` de todas las páginas. El logo todavía no se
    muestra en ninguna pantalla (lo ponen el pie, UI-13, y el ingreso y los portales, UI-14)."""

    ENLACES = (
        ("icon", "image/svg+xml", "infoponia-favicon.svg"),
        ("icon", None, "favicon.ico"),
        ("apple-touch-icon", None, "apple-touch-icon.png"),
    )

    def paginas(self):
        """El HTML de una pantalla sin sesión y de otra con sesión."""
        sin_sesion = self.client.get(reverse("core:iniciar_sesion")).content.decode()
        self.client.force_login(crear_gerente())
        con_sesion = self.client.get(reverse("core:inicio")).content.decode()
        return {"sin sesión": sin_sesion, "con sesión": con_sesion}

    def test_ui12_los_tres_enlaces_estan_en_el_head_con_y_sin_sesion(self):
        """UI-12 paso 6: ``<link rel="icon">`` (SVG), ``<link rel="icon" sizes="any">`` (ICO) y ``<link rel="apple-touch-icon">`` en el ``<head>``."""
        for nombre, html in self.paginas().items():
            cabeza = html.split("</head>")[0]
            for rel, tipo, archivo in self.ENLACES:
                with self.subTest(pagina=nombre, archivo=archivo):
                    enlace = re.search(rf'<link rel="{rel}" href="[^"]*core/marca/{re.escape(archivo)}[^"]*"[^>]*>', cabeza)
                    self.assertIsNotNone(enlace, archivo)
                    if tipo:
                        self.assertIn(f'type="{tipo}"', enlace.group(0))
                    if archivo == "favicon.ico":
                        self.assertIn('sizes="any"', enlace.group(0))

    def test_ui12_el_favicon_svg_lleva_la_version_del_archivo(self):
        """UI-12 paso 6 (D-99): el favicon SVG se pide con ``{% static_v %}``, igual que la hoja y los scripts propios."""
        for nombre, html in self.paginas().items():
            with self.subTest(pagina=nombre):
                self.assertRegex(html, r"core/marca/infoponia-favicon\.svg\?v=\d+")

    def test_ui12_los_archivos_de_la_marca_existen_y_no_traen_la_muestra_ni_la_licencia_de_figtree(self):
        """UI-12 paso 6: ``core/static/core/marca/`` es una copia de ``docs/diseno/logo/`` sin ``muestra.png`` ni la licencia de Figtree, que se
        queda en ``docs/``."""
        origen = {p.name for p in (BASE / "docs/diseno/logo").iterdir()} - {"muestra.png", "LICENCIA_Figtree_OFL.txt"}
        self.assertGreaterEqual(len(origen), 13)
        self.assertEqual({p.name for p in MARCA.iterdir()}, origen)
        for _, _, archivo in self.ENLACES:
            self.assertTrue((MARCA / archivo).is_file(), archivo)
        self.assertFalse((MARCA / "muestra.png").exists())
        self.assertFalse((MARCA / "LICENCIA_Figtree_OFL.txt").exists())
        self.assertTrue((BASE / "docs/diseno/logo/LICENCIA_Figtree_OFL.txt").is_file())
