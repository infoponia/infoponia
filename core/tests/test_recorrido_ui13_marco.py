# Recorrido de UI-13 (marco de oficina: menú, barra superior, bloque del título, pie y colores de la organización; D-01-ui puntos 4, 6, 10, 11, 13 y 14;
# ``docs/patrones/verificacion_a_mano.md``). Carga la demo y entra, con el cliente de Django y por la pantalla de ingreso, con el Gerente, el Contador, el
# Vendedor y el Agrónomo; el Administrador (que la demo no trae) se crea acá. Cada rol recorre las entradas de su menú: todas abren (200) y en cada una hay
# una sola activa, la de su módulo. No reemplaza la «Verificación a mano» ni el navegador real: el cliente de Django no ve cómo se pinta nada, ni el
# JavaScript de los grupos plegables, ni el CSS del marco fijo.

import re
import secrets
from datetime import datetime
from unittest import mock
from zoneinfo import ZoneInfo

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from contabilidad.tests.fabricas import PlanDeCuentasMixin
from core import extensiones, menu
from core.extensiones import Identidad
from core.models import Usuario
from core.tests.fabricas import crear_administrador
from demo import carga
from inventario.tests.fabricas import ConDatosDeInventario

BASE = "ejemplo"
BUENOS_AIRES = ZoneInfo("America/Argentina/Buenos_Aires")


def _lateral(html):
    """El HTML del ``<nav class="side-menu">`` de la página."""
    desde = html.index('<nav class="side-menu"')
    return html[desde : html.index("</nav>", desde)]


def _activas(html):
    """Los textos de las entradas del menú lateral marcadas con ``aria-current="page"``."""
    return [
        " ".join(re.sub(r"<[^>]+>", " ", interior).split())
        for atributos, interior in re.findall(r"<a ([^>]*)>(.*?)</a>", _lateral(html), flags=re.S)
        if 'aria-current="page"' in atributos
    ]


def _pestanas(html):
    """``[(texto, aria-selected)]`` de las pestañas (``role="tab"``) de la página."""
    return [(texto, activa) for activa, texto in re.findall(r'<a class="tab" role="tab" href="[^"]*" aria-selected="(true|false)">([^<]+)</a>', html)]


class RecorridoDeUi13MarcoTests(PlanDeCuentasMixin, ConDatosDeInventario, TestCase):
    """UI-13: el marco de oficina de cada rol, de punta a punta con la demo."""

    @classmethod
    def setUpTestData(cls):
        cls.contrasena = secrets.token_urlsafe(12)
        carga.cargar(carga.Contexto(hoy=timezone.localdate(), base=BASE, contrasena=cls.contrasena))

    def _entrar(self, clave):
        """Inicia sesión por la pantalla, con el correo de la demo y la contraseña de la variable."""
        self.client.logout()
        respuesta = self.client.post(
            reverse("core:iniciar_sesion"), {"username": f"{BASE}+{clave}@gmail.com", "password": self.contrasena}
        )
        self.assertEqual(respuesta.status_code, 302, clave)

    def _abrir(self, ruta, instante=None):
        """El HTML de la pantalla (siguiendo redirecciones), con la hora simulada si se pide."""
        if instante is None:
            respuesta = self.client.get(ruta, follow=True)
        else:
            with mock.patch("django.utils.timezone.now", return_value=instante):
                respuesta = self.client.get(ruta, follow=True)
        self.assertEqual(respuesta.status_code, 200, ruta)
        return respuesta.content.decode()

    def test_ui13_recorrido_del_gerente_saludo_fecha_diez_entradas_y_campana(self):
        """Gerente: el Inicio saluda con su nombre de pila, su rol y la fecha; sus 10 entradas agrupadas abren y en cada pantalla hay una sola activa, la
        suya; la campana trae «Ver todas las alertas» y ese enlace abre."""
        self._entrar("gerente1")
        inicio = self._abrir(reverse("core:inicio"), datetime(2026, 12, 12, 15, 30, tzinfo=BUENOS_AIRES))
        self.assertIn("Buenas tardes, Laura", inicio)
        self.assertIn("<b>Gerente</b> · sábado 12 de diciembre", inicio)
        self.assertIn("InfoPonia · versión", inicio)
        entradas = menu.entradas_de(Usuario.Rol.GERENTE)
        self.assertEqual(len(entradas), 10)
        grupos = re.findall(r'<details class="menu-grupo" open data-grupo="([^"]+)"', _lateral(inicio))
        self.assertEqual(grupos, ["Operación", "Análisis", "Administración"])
        enlaces = re.findall(r'<a class="nav-item[^"]*" href="([^"]+)"', _lateral(inicio))
        self.assertEqual(len(enlaces), 10)
        for texto, href in zip([t for t, _, _ in entradas], enlaces):
            with self.subTest(entrada=texto):
                pantalla = self._abrir(href)
                self.assertEqual(_activas(pantalla), [texto])
                self.assertIn('<nav class="side-menu" aria-label="Menú">', pantalla)
        campana = self._abrir(reverse("core:campana"))
        self.assertIn(f'<a href="{reverse("alertas:lista")}">Ver todas las alertas</a>', campana)
        self._abrir(reverse("alertas:lista"))

    def test_ui13_recorrido_del_contador_compras_abre_pagos(self):
        """Contador: tres entradas (Inicio, Compras, Contabilidad); «Compras» abre «Pagos», con Compras activa y las pestañas «Pagos» y «Órdenes de compra»."""
        self._entrar("contador1")
        inicio = self._abrir(reverse("core:inicio"))
        enlaces = re.findall(r'<a class="nav-item[^"]*" href="([^"]+)"', _lateral(inicio))
        self.assertEqual(len(enlaces), 3)
        self.assertIn(reverse("compras:pagos"), enlaces)
        pagos = self._abrir(reverse("compras:pagos"))
        self.assertEqual(_activas(pagos), ["Compras"])
        self.assertEqual(_pestanas(pagos), [("Pagos", "true"), ("Órdenes de compra", "false")])
        self.assertNotIn("Ver todas las alertas", self._abrir(reverse("core:campana")))

    def test_ui13_recorrido_del_vendedor_estadisticas_es_una_entrada(self):
        """Vendedor: «Estadísticas» está en su menú, abre las comerciales con esa entrada activa, sin las pestañas de Comercial; y Comercial ya no trae la pestaña."""
        self._entrar("vendedor1")
        inicio = self._abrir(reverse("core:inicio"))
        self.assertEqual(re.findall(r'<span>([^<]+)</span>\s*</a>', _lateral(inicio)), ["Inicio", "Comercial", "Estadísticas"])
        estadisticas = self._abrir(reverse("comercial:estadisticas"))
        self.assertEqual(_activas(estadisticas), ["Estadísticas"])
        self.assertEqual(_pestanas(estadisticas), [])
        self.assertIn("<h1>Estadísticas</h1>", estadisticas)
        contratos = self._abrir(reverse("comercial:contratos"))
        self.assertEqual(_activas(contratos), ["Comercial"])
        self.assertNotIn("Estadísticas", [t for t, _ in _pestanas(contratos)])

    def test_ui13_recorrido_del_agronomo_envasado_marca_produccion(self):
        """Agrónomo: Envasado (de Comercial) deja activa «Producción»; sus entradas abren y cada pantalla tiene una sola activa."""
        self._entrar("agronomo1")
        inicio = self._abrir(reverse("core:inicio"))
        enlaces = re.findall(r'<a class="nav-item[^"]*" href="([^"]+)"', _lateral(inicio))
        self.assertEqual(len(enlaces), 6)
        self.assertEqual(_activas(self._abrir(reverse("comercial:envasado"))), ["Producción"])
        for href in enlaces:
            with self.subTest(href=href):
                self.assertEqual(len(_activas(self._abrir(href))), 1)

    def test_ui13_recorrido_del_administrador_cuentas_y_auditoria(self):
        """Administrador: su menú es Cuentas y Auditoría (grupo «Administración»); cada una abre y queda activa."""
        administrador = crear_administrador()
        self.client.force_login(administrador)
        inicio = self._abrir(reverse("core:inicio"))
        self.assertEqual(re.findall(r'data-grupo="([^"]+)"', _lateral(inicio)), ["Administración"])
        self.assertEqual(_activas(self._abrir(reverse("core:usuarios"))), ["Cuentas"])
        self.assertEqual(_activas(self._abrir(reverse("core:auditoria"))), ["Auditoría"])

    def test_ui13_recorrido_con_los_colores_1_y_2_sin_el_3_el_style_trae_la_derivacion_nueva(self):
        """Una organización con colores 1 y 2 y sin el 3: el ``<style>`` escribe la suave al 12 %, el 2 tal cual y el 3 como el 1 al 80 % con negro; sin ``--acento-soft``."""
        registrante = lambda: Identidad("Vivero Los Álamos", "#1A6B3C", None, ("#1A6B3C", "#445566", "", ""))
        self._entrar("gerente1")
        with mock.patch.object(extensiones, "_IDENTIDAD", [registrante]):
            html = self._abrir(reverse("core:inicio"))
        estilo = re.search(r"<style>(.*?)</style>", html.split("infoponia.css")[1].split("</head>")[0], re.S).group(1)
        self.assertIn("--org-marca:#445566", estilo)
        self.assertIn("--org-acento:color-mix(in srgb,var(--org-principal) 80%,#000)", estilo)
        self.assertIn("--org-principal-suave:color-mix(in srgb,var(--org-principal) 12%,#fff)", estilo)
        self.assertIn("--org-fondo:var(--org-principal-suave)", estilo)
        self.assertNotIn("--acento-soft", estilo)
        self.assertIn('<div class="logo logo-iniciales" aria-hidden="true">VL</div>', html)
