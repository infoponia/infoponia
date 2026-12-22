# Pruebas de UI-09, paso 4 (D-110 puntos 1, 2 y 6): cómo el marco escribe los cuatro colores de la organización (``base.html`` y el parcial
# ``_colores_de_la_organizacion.html``) y cómo los usa la hoja ``infoponia.css`` (logo, avatar sin foto, número de paso, punto del
# rótulo de los indicadores, fondo de las pantallas sin sesión y de los portales). Criterio que manda: **sin colores, el sistema se ve
# exactamente como hoy**; lo que D-110 punto 6 completa (versión oscura, el 1, la versión suave) se escribe solo si hay algún color.
# Los estados, las etapas y el texto nunca toman un color de la organización (punto 2). Cada prueba arma sus propios datos.

import re
from pathlib import Path
from unittest import mock

from django.conf import settings
from django.template.loader import render_to_string
from django.test import RequestFactory, TestCase
from django.urls import reverse

from core import colores, extensiones
from core.extensiones import Identidad
from core.tests.fabricas import CLAVE, crear_gerente

BASE = Path(settings.BASE_DIR)
VARIABLES_PERMITIDAS = {
    "--org-principal", "--primary-dark", "--org-principal-suave", "--org-marca", "--org-acento", "--org-fondo",  # UI-13: salen --acento-soft y --acento-punto
}
# Lo que nunca toma un color de la organización (D-110 punto 2).
PROHIBIDO_EN_EL_STYLE = ("--status-", "--e-", "--foreground", "--muted-foreground", "--faint", "--ok-bg", "--warn-bg", "--danger-bg", "--neutral-bg", "--border")


def _css():
    return (BASE / "core/static/core/css/infoponia.css").read_text(encoding="utf-8")


def _regla(css, selector):
    """El cuerpo de la primera regla ``selector{...}`` de la hoja."""
    # El selector entero, al inicio de la regla: después de otra regla (``}``), de un comentario (``*/``) o al principio de la hoja.
    coincidencia = re.search(r"(?:^|[}/])\s*" + re.escape(selector) + r"\{([^}]*)\}", css)
    assert coincidencia, f"no hay una regla {selector}"
    return coincidencia.group(1)


def _bloque_de_colores(html):
    """El texto del ``<style>`` de la organización (el que sigue a la hoja ``infoponia.css``), o ``None`` si no se escribió."""
    cabeza = html.split("</head>")[0]
    coincidencia = re.search(r"<style>(.*?)</style>", cabeza.split("infoponia.css")[1], re.S)
    return coincidencia.group(1) if coincidencia else None


def _registrante(*colores_guardados, nombre="Vivero Los Álamos"):
    tupla = tuple(colores_guardados) + ("",) * (4 - len(colores_guardados))
    return lambda: Identidad(nombre, tupla[0], None, tupla)


class EstiloDelMarcoTests(TestCase):
    """Lo que el marco escribe en el ``<style>``, con y sin sesión."""

    def setUp(self):
        crear_gerente()

    def paginas(self):
        """El HTML de una pantalla sin sesión y de otra con sesión."""
        self.client.logout()
        sin_sesion = self.client.get(reverse("core:iniciar_sesion")).content.decode()
        self.client.login(username="gerente@infoponia.com", password=CLAVE)
        con_sesion = self.client.get(reverse("core:inicio")).content.decode()
        return sin_sesion, con_sesion

    def con(self, *guardados):
        return mock.patch.object(extensiones, "_IDENTIDAD", [_registrante(*guardados)])

    def test_d110_6_con_los_cuatro_colores_escribe_las_cuatro_variables(self):
        """D-110 puntos 1 y 6 y UI-13 (D-01-ui punto 4): con los cuatro colores el marco escribe ``--org-principal``, ``--org-marca``, ``--org-acento`` y
        ``--org-fondo``, con y sin sesión; ya no escribe ``--acento-soft`` ni ``--acento-punto`` (se retiraron)."""
        with self.con("#1A6B3C", "#445566", "#112233", "#E8F5EC"):
            for html in self.paginas():
                bloque = _bloque_de_colores(html)
                self.assertIn("--org-principal:#1A6B3C", bloque)
                self.assertIn("--org-marca:#445566", bloque)
                self.assertIn("--org-acento:#112233", bloque)
                self.assertIn("--org-fondo:#E8F5EC", bloque)
                self.assertNotIn("--acento-soft", bloque)
                self.assertNotIn("--acento-punto", bloque)

    def test_d110_6_las_variantes_del_principal_siguen_siendo_las_de_d48(self):
        """D-48 y UI-13: ``--primary-dark`` (al 80 % con negro) y ``--org-principal-suave`` se calculan en el CSS con ``color-mix``; la suave ahora es el 12 %
        (D-01-ui punto 4; antes 10 %), que es lo que valida ``core/colores.py``."""
        with self.con("#1A6B3C"):
            bloque = _bloque_de_colores(self.paginas()[1])
        self.assertIn("--primary-dark:color-mix(in srgb,var(--org-principal) 80%,#000)", bloque)
        self.assertIn("--org-principal-suave:color-mix(in srgb,var(--org-principal) 12%,#fff)", bloque)
        self.assertIn(".btn-ghost:hover{", bloque)

    def test_d110_6_lo_que_falta_se_completa_en_el_css_a_partir_de_los_cargados(self):
        """D-110 punto 6 y UI-13 (D-01-ui punto 4): con solo el color 1, sin el 2 (menú) la marca es el 1 al 60 % con negro; sin el 3 (bloque del
        título), el acento es el 1 al 80 % con negro; sin el 4, el fondo de marca es la versión suave del 1."""
        with self.con("#1A6B3C"):
            bloque = _bloque_de_colores(self.paginas()[0])
        self.assertIn("--org-marca:color-mix(in srgb,var(--org-principal) 60%,#000)", bloque)
        self.assertIn("--org-acento:color-mix(in srgb,var(--org-principal) 80%,#000)", bloque)
        self.assertIn("--org-fondo:var(--org-principal-suave)", bloque)

    def test_d110_6_cada_color_que_falta_se_completa_por_separado(self):
        """Con los colores 1 y 2 cargados, solo el acento (1 al 80 % con negro) y el fondo se completan; la marca es la del 2."""
        with self.con("#1A6B3C", "#445566"):
            bloque = _bloque_de_colores(self.paginas()[0])
        self.assertIn("--org-marca:#445566", bloque)
        self.assertIn("--org-acento:color-mix(in srgb,var(--org-principal) 80%,#000)", bloque)
        self.assertIn("--org-fondo:var(--org-principal-suave)", bloque)

    def test_d110_6_sin_colores_no_escribe_el_style(self):
        """«Sin colores, el sistema se ve exactamente como hoy»: ningún ``<style>`` de color, ni una variable nueva."""
        for registrante in ([], [_registrante()], [lambda: None]):
            with self.subTest(registrante=registrante), mock.patch.object(extensiones, "_IDENTIDAD", registrante):
                for html in self.paginas():
                    self.assertIsNone(_bloque_de_colores(html))
                    for variable in ("--org-marca:", "--org-acento:", "--acento-soft:", "--org-fondo:", "--primary-dark:"):
                        self.assertNotIn(variable, html.split("infoponia.css")[1].split("</head>")[0])

    def test_d110_5_un_color_guardado_que_no_cumple_escribe_la_propuesta(self):
        """D-110 punto 5: el marco escribe la propuesta de ``core/colores.py``, nunca el color que no se lee."""
        with self.con("#F1C40F", "#F1C40F", "#F1C40F", "#336699"):
            for html in self.paginas():
                bloque = _bloque_de_colores(html)
                self.assertNotIn("#F1C40F", bloque)
                self.assertNotIn("#336699", bloque)
                self.assertIn(f"--org-principal:{colores.propuesta('#F1C40F', 'principal')}", bloque)
                self.assertIn(f"--org-marca:{colores.propuesta('#F1C40F', 'marca')}", bloque)
                self.assertIn(f"--org-acento:{colores.propuesta('#F1C40F', 'acento')}", bloque)
                self.assertIn(f"--org-fondo:{colores.propuesta('#336699', 'fondo')}", bloque)

    def test_d48_ninguna_variable_llega_al_html_si_no_cumple_rrggbb(self):
        """D-48: lo que no es ``#RRGGBB`` no llega al HTML en ninguno de los cuatro colores (no hay inyección de CSS ni de etiquetas)."""
        veneno = "red;}</style><script>alert(1)</script>"
        for malo in (veneno, "javascript:alert(1)", "#12345", "#1234567", "rojo", "#GGGGGG"):
            with self.subTest(malo=malo), self.con(malo, malo, malo, malo):
                for html in self.paginas():
                    self.assertIsNone(_bloque_de_colores(html))
                    self.assertNotIn("alert(1)", html)
                    self.assertNotIn("<script>alert", html)

    def test_d110_6_un_color_valido_con_los_demas_malos_solo_escribe_el_valido(self):
        """Un color 2 inválido no impide escribir el 1; la marca queda con su valor derivado (el 1 al 60 % con negro, UI-13)."""
        with self.con("#1A6B3C", "javascript:alert(1)"):
            bloque = _bloque_de_colores(self.paginas()[1])
        self.assertIn("--org-marca:color-mix(in srgb,var(--org-principal) 60%,#000)", bloque)
        self.assertNotIn("javascript", bloque)

    def test_d110_2_el_style_solo_define_las_variables_de_la_organizacion(self):
        """D-110 punto 2: el ``<style>`` define solo ``--org-principal``, ``--primary-dark``, ``--org-principal-suave``, ``--org-marca``,
        ``--org-acento`` y ``--org-fondo`` (UI-13 retiró ``--acento-soft`` y ``--acento-punto``): nunca un color de estado, de etapa ni de texto."""
        with self.con("#1A6B3C", "#445566", "#112233", "#E8F5EC"):
            for html in self.paginas():
                bloque = _bloque_de_colores(html)
                declaradas = set(re.findall(r"(--[\w-]+):", bloque))
                self.assertLessEqual(declaradas, VARIABLES_PERMITIDAS)
                for prohibido in PROHIBIDO_EN_EL_STYLE:
                    self.assertNotIn(prohibido, bloque)

    def test_d110_2_la_hoja_no_cambia_los_colores_de_estado_etapa_y_texto(self):
        """D-110 punto 2 (UI-12: con los tokens del sistema de diseño, D-01-ui punto 3): los valores de ``:root`` de los estados, las etapas y el
        texto no los toma ningún color de la organización; son los de los tokens (y los de D-47 para las etapas, hasta UI-19)."""
        raiz = _regla(_css(), ":root")
        esperado = {
            "--estado-correcto": "#0b6e5e", "--estado-atencion": "#8a4b08", "--estado-critico": "#b42318", "--estado-neutro": "#2c3a30",
            "--estado-correcto-fondo": "#e3f1ec", "--estado-atencion-fondo": "#fbefd9", "--estado-critico-fondo": "#fde7e4",
            "--estado-neutro-fondo": "#ece9df",
            "--e-ger": "#4f7cc4", "--e-cre": "#1f9488", "--e-flo": "#9a5cb8", "--e-fru": "#c2577a", "--e-mad": "#7d8a22",
            "--texto": "#1e2620", "--texto-secundario": "#55604f",
        }
        for variable, valor in esperado.items():
            with self.subTest(variable=variable):
                self.assertRegex(raiz, rf"{re.escape(variable)}:{re.escape(valor)}[;\n}}]")

    def test_d110_2_ninguna_regla_de_estado_o_etapa_usa_las_variables_de_la_organizacion(self):
        """D-110 punto 2 (UI-12: con los tokens): una regla que usa un color de estado (``--estado-``) o de etapa (``--e-``) no usa ``--org-marca``,
        ``--org-acento``, ``--org-fondo`` ni sus alias (``--marca``, ``--acento``, ``--fondo-marca``); y las
        reglas de estado de los números de paso y de los indicadores siguen con su color. Se mira todo menos ``:root``, donde viven los alias."""
        css = _css()
        for selector, cuerpo in re.findall(r"([^{}]+)\{([^}]*)\}", css):
            if selector.strip().endswith(":root"):
                continue
            if "--estado-" in cuerpo or "--status-" in cuerpo or re.search(r"var\(--e-", cuerpo):
                with self.subTest(selector=selector.strip()):
                    self.assertNotRegex(cuerpo, r"var\(--(org-marca|org-acento|org-fondo|marca|acento|fondo-marca)\)")
        self.assertIn("var(--estado-atencion)", _regla(css, ".kpi.warn .k::before"))
        self.assertIn("var(--estado-critico)", _regla(css, ".kpi.danger .k::before"))
        self.assertIn("var(--estado-atencion)", _regla(css, ".sec.hl .sec-num"))
        self.assertIn("var(--texto-secundario)", _regla(css, ".sec.off .sec-num"))


class HojaDeEstilosTests(TestCase):
    """UI-09 (D-110 puntos 1 y 6): los valores por defecto de ``:root`` (el sistema de hoy) y las reglas que usan cada color."""

    def test_d110_6_los_valores_por_defecto_de_root_son_los_de_hoy(self):
        """Criterio «sin colores, el sistema se ve con el azul pizarra de los tokens» (UI-12): los alias ``--marca``, ``--acento`` y ``--fondo-marca``
        valen ``--org-marca``, ``--org-acento`` y ``--org-fondo`` (que vale ``--fondo-pagina``). UI-13 retiró ``--acento-soft`` y ``--acento-punto``."""
        raiz = _regla(_css(), ":root")
        for declaracion in (
            "--marca:var(--org-marca)", "--acento:var(--org-acento)", "--fondo-marca:var(--org-fondo)", "--org-fondo:var(--fondo-pagina)",
        ):
            with self.subTest(declaracion=declaracion):
                self.assertIn(declaracion, raiz)
        for retirada in ("--acento-soft", "--acento-punto"):
            with self.subTest(retirada=retirada):
                self.assertNotIn(retirada, raiz)

    def test_d110_1_el_logo_y_el_avatar_sin_foto_usan_la_marca(self):
        """D-110 punto 1, papel 2: el cuadro ``.logo`` y el ``.avatar`` sin foto pintan con ``--org-marca``; con foto no cambia."""
        css = _css()
        self.assertIn("background:var(--org-marca)", _regla(css, ".logo"))
        self.assertIn("background:var(--org-marca)", _regla(css, ".avatar"))
        self.assertNotIn("--org-marca", _regla(css, ".avatar.photo"))
        self.assertNotIn("--org-marca", _regla(css, ".logo.logo-imagen"))

    def test_regla_ui13_el_numero_de_paso_usa_el_color_1_y_su_version_suave(self):
        """UI-13 (D-01-ui punto 4; antes D-110 punto 1, papel 3): ``.sec-num`` pasa al color 1. UI-15 (ficha Seccion): el círculo es ``--org-principal`` con
        texto blanco (antes ``--org-principal`` sobre ``--org-principal-suave``); el contraste del blanco sobre el color 1 ya lo exige el papel «principal»."""
        regla = _regla(_css(), ".sec-num")
        self.assertIn("background:var(--org-principal);", regla)
        self.assertIn("color:#fff", regla)
        self.assertNotIn("acento", regla)

    def test_regla_ui13_el_punto_del_rotulo_de_los_indicadores_ya_no_usa_el_acento(self):
        """UI-13: el punto de ``.kpi .k::before`` del acento sale (antes ``--acento-punto``); queda el de los estados (atención, crítico, información)
        y la hoja ya no nombra ``--acento-soft`` ni ``--acento-punto``."""
        css = _css()
        self.assertNotRegex(css, r"\.kpi \.k::before\{")
        self.assertNotIn("--acento-soft", css)
        self.assertNotIn("--acento-punto", css)
        self.assertIn("content:", _regla(css, ".kpi:is(.warn,.danger,.info) .k::before"))

    def test_d110_1_las_pantallas_sin_sesion_y_los_portales_usan_el_fondo_de_marca(self):
        """D-110 punto 1, papel 4: ``.auth`` y la clase común ``.fondo-marca`` de los portales pintan con ``--org-fondo``."""
        css = _css()
        self.assertIn("background:var(--org-fondo)", _regla(css, ".auth"))
        self.assertIn("background:var(--org-fondo)", _regla(css, ".fondo-marca"))

    def test_d110_1_la_franja_de_marca_sale_al_imprimir(self):
        """D-110 punto 1: la franja de los comprobantes usa ``--org-marca``, texto blanco y ``print-color-adjust: exact``."""
        regla = _regla(_css(), ".franja-marca")
        self.assertIn("background:var(--org-marca)", regla)
        self.assertIn("color:#fff", regla)
        self.assertIn("print-color-adjust:exact", regla)

    def test_d110_1_los_dos_portales_llevan_el_fondo_de_marca(self):
        """D-110 punto 1: los bases de los portales del cliente y del proveedor llevan la clase ``fondo-marca`` en su ``.portal``."""
        for ruta in ("comercial/templates/comercial/cliente/base.html", "compras/templates/compras/proveedor/base.html"):
            with self.subTest(ruta=ruta):
                self.assertIn('<div class="portal fondo-marca">', (BASE / ruta).read_text(encoding="utf-8"))

    def test_d110_1_las_pantallas_sin_sesion_llevan_el_cuadro_de_marca_y_la_clase_auth(self):
        """La pantalla de ingreso sigue usando ``.auth`` (con su fondo de marca) y el cuadro ``.logo``."""
        crear_gerente()
        html = self.client.get(reverse("core:iniciar_sesion")).content.decode()
        self.assertIn('<div class="auth">', html)
        self.assertIn('class="logo logo-iniciales"', html)  # UI-13: sin logo, las iniciales de la organización


class FranjaDeMarcaTests(TestCase):
    """UI-09 (D-110 punto 1): el parcial de la franja de los comprobantes imprimibles, con el nombre de la organización."""

    def render(self, *guardados):
        pedido = RequestFactory().get("/")
        with mock.patch.object(extensiones, "_IDENTIDAD", [_registrante(*guardados)]):
            from core.context_processors import marco

            return render_to_string("core/_franja_de_marca.html", marco(pedido) | {"request": pedido}, request=pedido)

    def test_d110_1_la_franja_dice_el_nombre_de_la_organizacion(self):
        """La franja lleva el nombre de la organización (escapado) y la clase ``franja-marca``."""
        html = self.render("#1A6B3C")
        self.assertIn('class="franja-marca"', html)
        self.assertIn("Vivero Los Álamos", html)

    def test_d110_1_el_nombre_va_escapado(self):
        """Un nombre con etiquetas no rompe la hoja."""
        pedido = RequestFactory().get("/")
        from core.context_processors import marco

        with mock.patch.object(extensiones, "_IDENTIDAD", [_registrante("#1A6B3C", nombre="<b>X</b>")]):
            html = render_to_string("core/_franja_de_marca.html", marco(pedido), request=pedido)
        self.assertNotIn("<b>X</b>", html)
        self.assertIn("&lt;b&gt;X&lt;/b&gt;", html)
