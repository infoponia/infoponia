# Recorrido de UI-12 (valores base, letras, logo y hoja de estilos; D-01-ui puntos 1 a 5 y 14; ``docs/patrones/verificacion_a_mano.md``).
# Carga la demo y entra, con el cliente de Django, con el Gerente, el Agrónomo, la Vendedora, el Contador y el Capataz. Cada uno abre su
# Inicio, una lista, una ficha (si su rol tiene) y un formulario de su rol: todas dan 200, traen la hoja con ``?v=``, el favicon nuevo y
# ninguna referencia a Inter. No reemplaza la «Verificación a mano» ni el navegador real: el cliente de Django no ve cómo se pinta nada.

import re
import secrets
from pathlib import Path
from unittest import mock

from django.conf import settings
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from contabilidad.tests.fabricas import PlanDeCuentasMixin
from core import extensiones
from core.extensiones import Identidad
from demo import carga
from inventario.tests.fabricas import ConDatosDeInventario

BASE = "ejemplo"

# Por rol: (cuenta, lista, patrón del enlace a una ficha o None, formulario). Rutas tomadas de la línea de base de la red de pantallas.
RECORRIDOS = (
    ("gerente1", "/comercial/clientes/", r"/comercial/clientes/\d+/", "/comercial/contratos/compra-ventas/nueva/"),
    ("agronomo1", "/inventario/existencias/", None, "/produccion/registrar/merma/"),
    ("vendedor1", "/comercial/clientes/", r"/comercial/clientes/\d+/", "/comercial/cobranza/registrar/"),
    ("contador1", "/contabilidad/ejercicios/", None, "/contabilidad/asientos/nuevo/"),
    ("capataz1", "/produccion/bandeja/", None, "/produccion/registrar/merma/"),
)


class RecorridoDeUi12ValoresTests(PlanDeCuentasMixin, ConDatosDeInventario, TestCase):
    """UI-12: cada rol recorre Inicio, una lista, una ficha y un formulario con la hoja y el favicon nuevos y sin Inter."""

    @classmethod
    def setUpTestData(cls):
        cls.contrasena = secrets.token_urlsafe(12)
        carga.cargar(carga.Contexto(hoy=timezone.localdate(), base=BASE, contrasena=cls.contrasena))

    def _entrar(self, clave):
        """Inicia sesión por la pantalla, con el correo y la contraseña de la variable."""
        self.client.logout()
        respuesta = self.client.post(
            reverse("core:iniciar_sesion"), {"username": f"{BASE}+{clave}@gmail.com", "password": self.contrasena}
        )
        self.assertEqual(respuesta.status_code, 302, clave)

    def _revisar(self, cuenta, ruta):
        """Pide la pantalla y comprueba lo que UI-12 cambió en el marco; devuelve el HTML."""
        respuesta = self.client.get(ruta)
        self.assertEqual(respuesta.status_code, 200, f"{cuenta} {ruta}")
        html = respuesta.content.decode()
        self.assertRegex(html, r'href="[^"]*core/css/infoponia\.css\?v=', f"{cuenta} {ruta}: la hoja va con ?v=")
        for archivo in ("infoponia-favicon.svg", "favicon.ico", "apple-touch-icon.png"):
            self.assertIn(f"core/marca/{archivo}", html, f"{cuenta} {ruta}: falta el icono {archivo}")
        self.assertNotRegex(html, r"(?i)inter-latin|font-family:\s*['\"]?inter\b", f"{cuenta} {ruta}: nombra a Inter")
        return html

    def test_ui12_recorrido_cada_rol_abre_sus_pantallas_con_la_hoja_y_el_favicon_nuevos(self):
        """Por rol: Inicio, lista, ficha (si hay) y formulario dan 200 con la hoja con ``?v=``, el favicon nuevo y sin Inter."""
        for cuenta, lista, patron_ficha, formulario in RECORRIDOS:
            with self.subTest(cuenta=cuenta):
                self._entrar(cuenta)
                self._revisar(cuenta, reverse("core:inicio"))
                html_lista = self._revisar(cuenta, lista)
                if patron_ficha:
                    enlace = re.search(rf'href="({patron_ficha})"', html_lista)
                    self.assertIsNotNone(enlace, f"{cuenta}: la lista {lista} no enlaza a una ficha")
                    self._revisar(cuenta, enlace.group(1))
                self._revisar(cuenta, formulario)

    def test_ui12_recorrido_la_hoja_no_nombra_a_inter_ni_trae_las_fuentes_viejas(self):
        """La hoja que se sirve declara Atkinson y Plex Mono y no Inter ni DM Mono (D-01-ui punto 1)."""
        self._entrar("gerente1")
        html = self._revisar("gerente1", reverse("core:inicio"))
        # El cliente de Django no sirve estáticos (los sirve WhiteNoise), así que se lee la hoja del disco, que es la que enlaza la página.
        texto = (Path(settings.BASE_DIR) / "core" / "static" / "core" / "css" / "infoponia.css").read_text(encoding="utf-8")
        self.assertIn("atkinson-hyperlegible-next-latin-400-normal.woff2", texto)
        self.assertIn("ibm-plex-mono-latin-500-normal.woff2", texto)
        self.assertNotRegex(texto, r"(?i)inter-latin|dm-mono|dm mono")

    def test_ui12_recorrido_con_colores_de_la_organizacion_el_marco_escribe_los_nombres_nuevos(self):
        """Con colores guardados, el ``<style>`` del marco trae ``--org-principal`` y el resto de los ``--org-*`` (paso 4 de UI-12)."""
        colores = ("#2E7D32", "#1B5E20", "#F9A825", "#FFF8E1")
        identidad = lambda: Identidad("Vivero Los Álamos", colores[0], None, colores)
        self._entrar("gerente1")
        with mock.patch.object(extensiones, "_IDENTIDAD", [identidad]):
            html = self.client.get(reverse("core:inicio")).content.decode()
        for variable in ("--org-principal:", "--org-marca:", "--org-acento:", "--org-fondo:"):
            self.assertIn(variable, html)
        self.assertNotRegex(html, r"--(primary|marca|acento|fondo-marca):\s*#")

    def test_ui12_recorrido_sin_colores_el_marco_no_escribe_variables_de_la_organizacion(self):
        """Sin colores guardados no hay bloque de colores: manda el azul pizarra de la hoja."""
        self._entrar("gerente1")
        html = self.client.get(reverse("core:inicio")).content.decode()
        self.assertNotIn("--org-principal:", html)
