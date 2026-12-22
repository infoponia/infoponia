# Pruebas del punto de extensión del menú lateral (MAE-01b, regla A4 de D-37, D-25): las apps de nivel mayor registran su
# entrada en ``AppConfig.ready()`` con ``core.menu.registrar_entrada`` y el menú se arma con ``core.menu.menu_de``.
# ``core`` no nombra «Producción»: la registra ``maestros``.
# UI-05 (UX-07; D-109 punto 4): el botón «Menú» del celular despliega las mismas entradas que el menú lateral.

import re
from unittest import mock

from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from core import menu
from core.models import Agronomo, Capataz, Contador, Gerente, Tecnico, Transportista, Usuario, Vendedor
from core.tests.fabricas import crear_administrador, crear_cuenta

ROL = Usuario.Rol
NUEVA = ("Cosecha", "core:inicio", "dash")


def _textos(rol):
    """Los textos del menú de ``rol``, agrupados: ``[(grupo, [texto])]``."""
    return [(grupo, [texto for texto, _, _ in entradas]) for grupo, entradas in menu.menu_de(rol)]


class MenuExtensionTests(SimpleTestCase):
    """``registrar_entrada`` y ``menu_de`` (D-37, regla A4; D-25: el menú muestra solo lo que existe; UI-13: orden fijo y grupos)."""

    def registradas(self, contenido=None):
        """Reemplaza las entradas registradas por las de la prueba, para no depender de las apps instaladas."""
        return mock.patch.object(menu, "_ENTRADAS_DE_APPS", {} if contenido is None else contenido)

    def test_d37_core_no_nombra_las_entradas_de_las_apps_de_negocio(self):
        """D-37, regla A1: ``core`` (nivel 1) no puede nombrar una URL de ``maestros``; el menú fijo de ``core`` no la tiene."""
        textos = [texto for entradas in menu.MENU_POR_ROL.values() for texto, _, _ in entradas]
        self.assertNotIn("Producción", textos)

    def test_ui13_una_entrada_registrada_va_en_su_lugar_del_orden(self):
        """UI-13 paso 1: el lugar lo da el orden fijo, no quien registra: «Producción» (registrada después) va entre «Inicio» y «Usuarios»."""
        with self.registradas():
            menu.registrar_entrada(("Producción", "maestros:invernaderos", "leaf"), [ROL.GERENTE])
            self.assertEqual(_textos(ROL.GERENTE), [("Operación", ["Inicio", "Producción"]), ("Administración", ["Usuarios", "Auditoría"])])

    def test_ui13_un_texto_fuera_del_orden_va_al_final_de_operacion_y_se_avisa(self):
        """UI-13 paso 1: un texto que no está en el orden va al final de «Operación»; ``textos_fuera_del_orden`` lo avisa."""
        with self.registradas():
            menu.registrar_entrada(NUEVA, [ROL.GERENTE])
            self.assertEqual(menu.menu_de(ROL.GERENTE)[0], ("Operación", [menu.MENU_POR_ROL[ROL.GERENTE][0], NUEVA]))
            self.assertEqual(menu.textos_fuera_del_orden(), ["Cosecha"])

    def test_ui13_las_apps_instaladas_no_registran_textos_fuera_del_orden(self):
        """UI-13 paso 1: con las apps instaladas, todo texto registrado figura en ``ORDEN`` (una entrada nueva se suma al orden y a su grupo)."""
        self.assertEqual(menu.textos_fuera_del_orden(), [])

    def test_d37_registrar_dos_veces_la_misma_entrada_no_la_repite(self):
        """D-37, regla A4: ``ready()`` puede volver a correr; la misma entrada para el mismo rol no se repite."""
        with self.registradas():
            menu.registrar_entrada(NUEVA, [ROL.GERENTE])
            menu.registrar_entrada(NUEVA, [ROL.GERENTE])
            self.assertEqual(menu.entradas_de(ROL.GERENTE).count(NUEVA), 1)

    def test_d37_solo_la_ven_los_roles_indicados_y_no_se_pisa_el_menu_fijo(self):
        """D-37, regla A4: un rol sin la entrada no la ve, y registrar no modifica ``MENU_POR_ROL``."""
        fijo = {rol: list(entradas) for rol, entradas in menu.MENU_POR_ROL.items()}
        with self.registradas():
            menu.registrar_entrada(NUEVA, [ROL.GERENTE])
            self.assertNotIn(NUEVA, menu.entradas_de(ROL.VENDEDOR))
            self.assertIn(NUEVA, menu.entradas_de(ROL.GERENTE))
        self.assertEqual(menu.MENU_POR_ROL, fijo)

    def test_ui13_un_grupo_sin_entradas_no_se_devuelve(self):
        """UI-13 paso 1: el Agrónomo sin «Estadísticas» no tiene el grupo «Análisis»; sin entradas, el menú es vacío."""
        with self.registradas():
            self.assertEqual([grupo for grupo, _ in menu.menu_de(ROL.AGRONOMO)], ["Operación"])
            self.assertEqual(menu.menu_de(ROL.CAPATAZ), [])

    def test_ui13_menu_del_gerente(self):
        """UI-13 paso 1 (docs/diseno/README.md, «Menú y navegación»): el Gerente tiene 10 entradas en tres grupos, en el orden del negocio."""
        self.assertEqual(
            _textos(ROL.GERENTE),
            [
                ("Operación", ["Inicio", "Producción", "IoT", "Compras", "Comercial", "Contabilidad"]),
                ("Análisis", ["Estadísticas"]),
                ("Administración", ["Usuarios", "Auditoría", "Configuración"]),
            ],
        )

    def test_ui13_menu_del_agronomo(self):
        """UI-13 paso 1: el Agrónomo tiene 6 entradas."""
        self.assertEqual(
            _textos(ROL.AGRONOMO),
            [("Operación", ["Inicio", "Producción", "IoT", "Inventario", "Compras"]), ("Análisis", ["Estadísticas"])],
        )

    def test_ui13_menu_del_vendedor(self):
        """UI-13 paso 1 (COM-CNS-EST, «Menú»): el Vendedor tiene 3 entradas; «Estadísticas» es suya y abre las comerciales."""
        self.assertEqual(_textos(ROL.VENDEDOR), [("Operación", ["Inicio", "Comercial"]), ("Análisis", ["Estadísticas"])])
        self.assertIn(("Estadísticas", "comercial:estadisticas", "chart"), menu.entradas_de(ROL.VENDEDOR))

    def test_ui13_menu_del_contador(self):
        """UI-13 paso 1 (CMP-REG-PAG, paso 1; D-85 punto 6): el Contador tiene 3 entradas, sin Estadísticas, y «Compras» abre ``compras:pagos``."""
        self.assertEqual(_textos(ROL.CONTADOR), [("Operación", ["Inicio", "Compras", "Contabilidad"])])
        self.assertIn(("Compras", "compras:pagos", "pkg"), menu.entradas_de(ROL.CONTADOR))

    def test_ui13_menu_del_administrador(self):
        """UI-13 paso 1: el Administrador ve «Cuentas» y «Auditoría», en «Administración»."""
        self.assertEqual(_textos(menu.ADMINISTRADOR), [("Administración", ["Cuentas", "Auditoría"])])

    def test_ui13_las_entradas_que_salen_del_menu_no_estan(self):
        """UI-13 paso 1 (D-01-ui punto 6): «Alertas», «Bitácora» y «Pagos a proveedores» ya no son entradas del menú de ningún rol."""
        for rol in ROL:
            textos = [texto for _, entradas in _textos(rol) for texto in entradas]
            for texto in ("Alertas", "Bitácora", "Pagos a proveedores", "Panel de control", "Usuarios y seguridad"):
                with self.subTest(rol=rol, texto=texto):
                    self.assertNotIn(texto, textos)

    def test_ui13_las_entradas_de_la_misma_url_no_se_repiten_en_ningun_rol(self):
        """UI-13 paso 1: ningún rol ve el mismo texto dos veces."""
        for rol in (*ROL, menu.ADMINISTRADOR):
            textos = [texto for texto, _, _ in menu.entradas_de(rol)]
            with self.subTest(rol=rol):
                self.assertEqual(len(textos), len(set(textos)))


def _entradas(html, apertura, cierre):
    """``[(texto, href, aria-current)]`` de los enlaces que hay entre ``apertura`` y ``cierre`` en ``html``."""
    inicio = html.index(apertura)
    tramo = html[inicio : html.index(cierre, inicio)]
    entradas = []
    for atributos, interior in re.findall(r"<a ([^>]*)>(.*?)</a>", tramo, flags=re.S):
        texto = " ".join(re.sub(r"<[^>]+>", " ", interior).split())
        href = re.search(r'href="([^"]*)"', atributos).group(1)
        actual = re.search(r'aria-current="([^"]*)"', atributos)
        entradas.append((texto, href, actual.group(1) if actual else None))
    return entradas


class MenuDelCelularTests(TestCase):
    """UI-05 paso 1 (UX-07; D-109 punto 4): en menos de 760 px, el botón «Menú» (un ``<details>``) despliega las mismas entradas
    del menú lateral, con la activa marcada. Que se vea como botón y se cierre con Esc se mira a mano."""

    PANEL = '<nav class="menu-celular-panel"'
    LATERAL = '<nav class="side-menu"'

    def abrir(self, cuenta, ruta="core:mi_perfil"):
        """Entra con ``cuenta`` y devuelve el HTML de ``ruta`` (por defecto «Mi perfil», que tienen todos los roles)."""
        self.client.force_login(cuenta)
        respuesta = self.client.get(reverse(ruta))
        self.assertEqual(respuesta.status_code, 200)
        return respuesta.content.decode()

    def test_ui05_el_menu_del_celular_trae_las_mismas_entradas_que_el_lateral_para_cada_rol(self):
        """D-109 punto 4: «Menú» reutiliza ``core/menu.py`` (la misma lista, en el mismo orden); no hay una segunda lista."""
        cuentas = {
            Usuario.Rol.GERENTE: crear_cuenta(Gerente, "ger@infoponia.com"),
            Usuario.Rol.AGRONOMO: crear_cuenta(Agronomo, "agr@infoponia.com"),
            Usuario.Rol.VENDEDOR: crear_cuenta(Vendedor, "ven@infoponia.com"),
            Usuario.Rol.CONTADOR: crear_cuenta(Contador, "con@infoponia.com"),
        }
        for rol, cuenta in cuentas.items():
            with self.subTest(rol=rol):
                html = self.abrir(cuenta)
                celular = _entradas(html, self.PANEL, "</nav>")
                lateral = _entradas(html, self.LATERAL, "</nav>")
                self.assertEqual(celular, lateral)
                self.assertEqual([texto for texto, _, _ in celular], [texto for texto, _, _ in menu.entradas_de(rol)])
                self.assertIn('<summary class="btn btn-ghost">', html)
                self.assertIn("<span>Menú</span>", html)

    def test_ui05_el_administrador_tambien_tiene_el_menu_del_celular(self):
        """D-109 punto 4: el Administrador (Cuentas y Auditoría) tiene menú lateral, así que también tiene «Menú»."""
        html = self.abrir(crear_administrador())
        celular = _entradas(html, self.PANEL, "</nav>")
        self.assertEqual(celular, _entradas(html, self.LATERAL, "</nav>"))
        self.assertEqual([texto for texto, _, _ in celular], ["Cuentas", "Auditoría"])

    def test_ui05_la_entrada_activa_se_marca_igual_en_los_dos_menus(self):
        """D-109 punto 4: en «Usuarios», las dos listas marcan esa entrada con ``aria-current="page"`` y ninguna otra."""
        html = self.abrir(crear_cuenta(Gerente, "ger@infoponia.com"), ruta="core:usuarios")
        for tramo in (self.PANEL, self.LATERAL):
            with self.subTest(tramo=tramo):
                entradas = _entradas(html, tramo, "</nav>")
                activas = [texto for texto, _, actual in entradas if actual == "page"]
                self.assertEqual(activas, ["Usuarios"])

    def test_ui05_el_modo_campo_no_muestra_el_menu_del_celular(self):
        """D-25 y D-109 punto 4: Capataz, Técnico y Transportista no tienen menú lateral ni «Menú»; su marco no cambia."""
        for clase in (Capataz, Tecnico, Transportista):
            with self.subTest(rol=clase.__name__):
                html = self.abrir(crear_cuenta(clase, f"{clase.__name__.lower()}@infoponia.com"))
                self.assertNotIn("data-menu-celular", html)
                self.assertNotIn("menu-celular", html)
                self.assertNotIn('<aside class="side"', html)
                self.assertIn('class="shell field"', html)

    def test_ui05_ninguna_plantilla_usa_la_fila_mnav(self):
        """D-109 punto 4 y UI-05, paso 1: la fila de fichas ``.mnav`` salió del marco; el menú del celular es ``.menu-celular``."""
        html = self.abrir(crear_cuenta(Gerente, "ger@infoponia.com"))
        self.assertNotIn("mnav", html)
