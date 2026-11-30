# Recorrido de punta a punta de la ruta de salud (QA-04, H-04, D-NN-qa punto 5) con el cliente de Django (D-96,
# docs/patrones/verificacion_a_mano.md): como lo haría Render (sin sesión, por http, con los ajustes de producción), con una
# cuenta con sesión, con la base sana y con la base caída. Usa los valores que calcula ``ajustes_https`` para dar lo mismo en el CI
# y con el .env de cada máquina. No ve lo que solo Render ve (su encabezado ``Host``, el balanceador): eso va en la «Verificación a mano».

from unittest import mock

from django.db import OperationalError, connection
from django.test import TestCase, override_settings

from config.seguridad import ajustes_https
from core.tests.fabricas import CLAVE, crear_gerente


@override_settings(**ajustes_https(False, False))
class RecorridoDeSaludTests(TestCase):
    """Producción (DEBUG apagado, redirección a https encendida) vista por el cliente de Django."""

    def test_recorrido_de_salud_de_punta_a_punta(self):
        # Como Render: sin sesión y por http, HEAD y GET a /salud/ dan 200 y no la redirección a https.
        self.assertEqual(self.client.head("/salud/").status_code, 200)
        respuesta = self.client.get("/salud/")
        self.assertEqual((respuesta.status_code, respuesta.content), (200, b"ok"))

        # Control: en las mismas condiciones el resto del sitio sí redirige a https.
        self.assertEqual(self.client.get("/").status_code, 301)

        # /salud/base/ con la base sana: 200 «ok».
        respuesta = self.client.get("/salud/base/")
        self.assertEqual((respuesta.status_code, respuesta.content), (200, b"ok"))

        # Con la base caída, /salud/base/ da 503 con el texto fijo y /salud/ sigue en 200 (no depende de la base).
        with mock.patch.object(connection, "cursor", side_effect=OperationalError("detalle-secreto")):
            caida = self.client.get("/salud/base/")
            sigue_viva = self.client.get("/salud/")
        self.assertEqual((caida.status_code, caida.content), (503, b"base no disponible"))
        self.assertEqual((sigue_viva.status_code, sigue_viva.content), (200, b"ok"))

        # Con una cuenta con sesión, las dos rutas responden igual: no dependen del rol.
        crear_gerente()
        entrada = self.client.post("/iniciar-sesion/", {"username": "gerente@infoponia.com", "password": CLAVE}, secure=True)
        self.assertEqual(entrada.status_code, 302)
        for ruta in ("/salud/", "/salud/base/"):
            with self.subTest("con sesión", ruta=ruta):
                respuesta = self.client.get(ruta)
                self.assertEqual((respuesta.status_code, respuesta.content), (200, b"ok"))
