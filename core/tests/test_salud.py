# Pruebas de la ruta de salud para Render (QA-04; hallazgo H-04 del informe QA del 27/11/2026; D-NN-qa punto 5). Son dos rutas:
# ``/salud/`` responde «ok» sin sesión, sin redirección a https y sin tocar la base (es la que se carga en Render), y ``/salud/base/``
# hace ``SELECT 1`` y responde 200 o 503 con un texto fijo (se usa a mano; no se carga en Render para no tener a Neon despierto).
# Las rutas se piden escritas, no con ``reverse``: la dirección es lo que se carga en Render. Cada prueba arma sus propios datos.

from unittest import mock

from django.db import OperationalError, connection
from django.test import TestCase, override_settings

SALUD = "/salud/"
SALUD_BASE = "/salud/base/"
TEXTO_PLANO = "text/plain; charset=utf-8"


class Qa04SaludTests(TestCase):
    """QA-04, D-NN-qa punto 5: ``/salud/`` responde «ok» sin sesión y sin consultar la base."""

    def test_qa04_salud_responde_ok_sin_sesion(self):
        """QA-04, D-NN-qa punto 5: sin sesión, GET a ``/salud/`` da 200 con el texto plano «ok» (no redirige al inicio de sesión)."""
        respuesta = self.client.get(SALUD)

        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta["Content-Type"], TEXTO_PLANO)
        self.assertEqual(respuesta.content, b"ok")

    def test_qa04_salud_responde_a_head(self):
        """QA-04, H-04: Render comprueba con ``HEAD``; sin sesión, ``HEAD /salud/`` da 200."""
        respuesta = self.client.head(SALUD)

        self.assertEqual(respuesta.status_code, 200)

    def test_qa04_salud_no_hace_ninguna_consulta(self):
        """QA-04, D-NN-qa punto 5: ``/salud/`` no toca la base. Render la pide cada pocos segundos y una consulta tendría a Neon
        despierto todo el mes."""
        with self.assertNumQueries(0):
            respuesta = self.client.get(SALUD)

        self.assertEqual(respuesta.status_code, 200)

    def test_qa04_salud_rechaza_post(self):
        """QA-04 («Límites»: ``require_safe``): un POST a ``/salud/`` da 405."""
        self.assertEqual(self.client.post(SALUD).status_code, 405)

    def test_qa04_salud_no_se_guarda_en_cache(self):
        """QA-04 («Límites»: ``never_cache``): la respuesta de ``/salud/`` no se guarda en ningún caché intermedio."""
        self.assertIn("no-store", self.client.get(SALUD)["Cache-Control"])


class Qa04SaludBaseTests(TestCase):
    """QA-04, D-NN-qa punto 5: ``/salud/base/`` hace ``SELECT 1`` y responde 200 o 503, con un texto fijo."""

    def test_qa04_salud_base_responde_ok_con_la_base_sana(self):
        """QA-04, D-NN-qa punto 5: con la base sana, ``/salud/base/`` da 200 con el texto plano «ok»."""
        respuesta = self.client.get(SALUD_BASE)

        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta["Content-Type"], TEXTO_PLANO)
        self.assertEqual(respuesta.content, b"ok")

    def test_qa04_salud_base_responde_a_head(self):
        """QA-04 («Límites»: ``require_safe``, GET y HEAD): sin sesión, ``HEAD /salud/base/`` da 200."""
        self.assertEqual(self.client.head(SALUD_BASE).status_code, 200)

    def test_qa04_salud_base_da_503_sin_el_detalle_del_error(self):
        """QA-04, D-NN-qa punto 5: si la consulta falla, ``/salud/base/`` da 503 con el texto fijo «base no disponible», sin el
        texto del error (podría nombrar el servidor o el usuario de la base)."""
        error = OperationalError("detalle-secreto del servidor de la base")
        with mock.patch.object(connection, "cursor", side_effect=error):
            respuesta = self.client.get(SALUD_BASE)

        self.assertEqual(respuesta.status_code, 503)
        self.assertEqual(respuesta["Content-Type"], TEXTO_PLANO)
        self.assertEqual(respuesta.content.decode(), "base no disponible")
        self.assertNotIn(b"detalle-secreto", respuesta.content)

    def test_qa04_salud_base_rechaza_post(self):
        """QA-04 («Límites»: ``require_safe``): un POST a ``/salud/base/`` da 405."""
        self.assertEqual(self.client.post(SALUD_BASE).status_code, 405)

    def test_qa04_salud_base_no_se_guarda_en_cache(self):
        """QA-04 («Límites»: ``never_cache``): la respuesta de ``/salud/base/`` no se guarda en ningún caché intermedio."""
        self.assertIn("no-store", self.client.get(SALUD_BASE)["Cache-Control"])


# Producción (USR-09a): con DEBUG apagado, SecurityMiddleware redirige a https todo pedido que no llegue con
# ``X-Forwarded-Proto: https``. Con ``manage.py test`` la redirección está apagada (``config/seguridad.py``); acá se enciende. El
# ``SECURE_REDIRECT_EXEMPT`` no se pisa: se prueba el de ``config/settings.py``.
@override_settings(DEBUG=False, SECURE_SSL_REDIRECT=True)
class Qa04SaludSinRedireccionTests(TestCase):
    """QA-04, D-NN-qa punto 5: las dos rutas de salud están exentas de la redirección a https; el resto del sitio, no."""

    def test_qa04_salud_no_redirige_a_https(self):
        """QA-04, H-04: con la redirección encendida y sin ``X-Forwarded-Proto``, ``/salud/`` da 200 «ok» y no 301."""
        respuesta = self.client.get(SALUD)

        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.content, b"ok")

    def test_qa04_salud_base_no_redirige_a_https(self):
        """QA-04, D-NN-qa punto 5: con la redirección encendida y sin ``X-Forwarded-Proto``, ``/salud/base/`` da 200 y no 301."""
        self.assertEqual(self.client.get(SALUD_BASE).status_code, 200)

    def test_qa04_las_demas_rutas_siguen_redirigiendo(self):
        """QA-04 (control de las dos anteriores; SEG-16, USR-09a): con los mismos ajustes, ``/iniciar-sesion/`` sigue dando 301 a
        https. Sin este control, las dos pruebas anteriores pasarían aunque la redirección no se hubiera encendido."""
        respuesta = self.client.get("/iniciar-sesion/")

        self.assertEqual(respuesta.status_code, 301)
        self.assertEqual(respuesta["Location"], "https://testserver/iniciar-sesion/")


class Qa04SaludHostPermitidoTests(TestCase):
    """QA-04, «Pasos» 1: el ``Host`` aceptado sigue siendo el de ``ALLOWED_HOSTS``; la ruta de salud no cambia esa regla (USR-09a)."""

    def test_qa04_host_no_permitido_da_400(self):
        """QA-04: un ``Host`` que no está en ``ALLOWED_HOSTS`` da 400 también en ``/salud/`` (Django lo registra como
        ``DisallowedHost``). Es lo que pasa en Render si falta el dominio en ``DJANGO_ALLOWED_HOSTS``."""
        with self.assertLogs("django.security.DisallowedHost", level="ERROR"):
            respuesta = self.client.get(SALUD, HTTP_HOST="sitio-ajeno.example")

        self.assertEqual(respuesta.status_code, 400)

    @override_settings(ALLOWED_HOSTS=["infoponia.onrender.com"])
    def test_qa04_host_permitido_da_200(self):
        """QA-04: con el dominio de Render en ``ALLOWED_HOSTS``, ``/salud/`` pedida con ese ``Host`` da 200 «ok»."""
        respuesta = self.client.get(SALUD, HTTP_HOST="infoponia.onrender.com")

        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.content, b"ok")
