# Recorrido de los procesos automáticos de la demo (DAT-03, paso 6; ``docs/patrones/verificacion_a_mano.md``): carga la demo con el candado sustituido y corre
# los pasos con el comando que usa el estudiante en la Shell (``proceso_diario --fecha … --solo …``, en el orden creciente de la guía); después entra con el
# cliente de Django por rol y comprueba lo que cada uno ve en pantalla (alertas, notificaciones y libro de gestión). No reemplaza la «Verificación a mano» ni el
# navegador real. La contraseña se inventa en cada corrida. Una sola prueba larga: las corridas con ``--fecha`` no se deshacen y cada paso parte de lo anterior.

import secrets
from datetime import timedelta
from io import StringIO

from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from contabilidad.tests.fabricas import PlanDeCuentasMixin
from demo import carga
from inventario.tests.fabricas import ConDatosDeInventario

BASE = "ejemplo"


class RecorridoDeProcesosTests(PlanDeCuentasMixin, ConDatosDeInventario, TestCase):
    """DAT-03 paso 6: la secuencia de la defensa (HOY, HOY+2, HOY+4 y HOY+6) vista por agronomo1, agronomo2 y contador1."""

    @classmethod
    def setUpTestData(cls):
        cls.hoy = timezone.localdate()
        cls.contrasena = secrets.token_urlsafe(12)
        carga.cargar(carga.Contexto(hoy=cls.hoy, base=BASE, contrasena=cls.contrasena))

    def _proceso(self, solo, dias=0):
        """``manage.py proceso_diario --fecha <HOY+dias> --solo <solo>``; devuelve lo que imprime. Falla si el paso falló (el comando termina con error)."""
        salida = StringIO()
        fecha = (self.hoy + timedelta(days=dias)).isoformat()
        call_command("proceso_diario", fecha=fecha, solo=solo, stdout=salida)
        return salida.getvalue()

    def _entrar(self, clave):
        """Inicia sesión por la pantalla con el correo y la contraseña de la variable."""
        self.client.logout()
        respuesta = self.client.post(reverse("core:iniciar_sesion"), {"username": f"{BASE}+{clave}@gmail.com", "password": self.contrasena})
        self.assertEqual(respuesta.status_code, 302, clave)

    def _ver(self, url):
        respuesta = self.client.get(url)
        self.assertEqual(respuesta.status_code, 200, url)
        return respuesta.content.decode()

    def _notificaciones(self):
        return self._ver(reverse("core:campana") + "?next=%2A&pestana=notificaciones")

    def test_dat_03_recorrido_la_secuencia_de_la_defensa_se_ve_por_rol(self):
        # ---- HOY: el fungicida por vencer (paso 10) y el pedido automático de la Solución nutritiva A (paso 63) ----
        self.assertIn("creados 1", self._proceso("revisar_vencimientos"))
        self.assertIn("creados 1", self._proceso("generar_pedidos_automaticos"))
        self._entrar("agronomo1")
        self.assertIn("Fungicida", self._ver(reverse("alertas:lista")))
        self.assertIn("creado automáticamente", self._notificaciones())

        # ---- HOY+2: aviso de la partida en cámara (20), vencimiento del pedido de Sur (60) y recordatorio de validez (61) ----
        self.assertIn("creados 1", self._proceso("vencer_partidas_en_camara", 2))
        self.assertIn("creados 1", self._proceso("pedidos_vencidos", 2))
        self.assertIn("creados 1", self._proceso("recordatorio_de_validez", 2))
        self._entrar("agronomo2")
        self.assertIn("Genovesa", self._ver(reverse("alertas:lista")))  # la alerta «partida por vencer» de Sur
        notificaciones = self._notificaciones()
        self.assertIn("Venció el pedido", notificaciones)
        self.assertIn("Vence mañana una cotización", notificaciones)

        # ---- HOY+4: el fungicida vence (10) y el pedido de Sur, sin cotización elegible, se cancela (62) ----
        self.assertIn("resueltos 1", self._proceso("revisar_vencimientos", 4))
        self.assertIn("resueltos 1", self._proceso("pedidos_sin_cotizacion_elegible", 4))
        self._entrar("agronomo2")
        self.assertIn("Se canceló el pedido", self._notificaciones())
        self._entrar("agronomo1")
        self.assertIn("Fungicida", self._ver(reverse("alertas:lista")))

        # ---- HOY+6: vence la partida en cámara (20), con su merma y su asiento, que ve el Contador en el libro de gestión ----
        self.assertIn("procesados 1", self._proceso("vencer_partidas_en_camara", 6))
        self._entrar("contador1")
        self.assertIn("Merma de 40 plantas", self._ver(reverse("contabilidad:libro")))
