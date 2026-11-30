# Pruebas de UI-04 (UX-22, D-109 punto 12): el avatar sin foto muestra las iniciales de la persona (nombre y apellido) y, si la cuenta no tiene nombre, la sigla del rol.
# Solo presentación: `sigla` sigue en el contexto y como filtro, y la foto de perfil se muestra igual que antes.

from types import SimpleNamespace

from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from core.tests.fabricas import CLAVE, crear_capataz, crear_gerente
from core.templatetags.cuentas import iniciales, sigla


class InicialesTests(SimpleTestCase):
    """El filtro `iniciales`: la primera letra del nombre y la del apellido, en mayúscula."""

    def test_d109_nombre_y_apellido_dan_dos_iniciales_en_mayuscula(self):
        """D-109 punto 12: «Juan Pérez» → «JP»; un nombre compuesto cuenta solo por su primera letra."""
        self.assertEqual(iniciales(SimpleNamespace(first_name="Juan", last_name="Pérez")), "JP")
        self.assertEqual(iniciales(SimpleNamespace(first_name="maría josé", last_name="álvarez")), "MÁ")

    def test_d109_con_un_solo_dato_da_una_inicial_y_sin_nombre_da_vacio(self):
        """D-109 punto 12: sin apellido, una inicial; sin nombre ni apellido, vacío (el avatar usa entonces la sigla del rol)."""
        self.assertEqual(iniciales(SimpleNamespace(first_name="Juan", last_name="")), "J")
        self.assertEqual(iniciales(SimpleNamespace(first_name="  ", last_name="")), "")
        self.assertEqual(iniciales(SimpleNamespace(first_name=None, last_name=None)), "")


class AvatarVistaTests(TestCase):
    """El avatar del encabezado y el de Mi perfil, sin foto."""

    def entrar(self, cuenta):
        self.client.post(reverse("core:iniciar_sesion"), {"username": cuenta.email, "password": CLAVE})

    def test_d109_el_encabezado_sin_foto_muestra_las_iniciales_y_no_la_sigla(self):
        """D-109 punto 12 (UX-22): el Gerente «Gabriela Sosa» ve «GS» en el avatar y no «GER»."""
        self.entrar(crear_gerente())
        html = self.client.get(reverse("core:inicio")).content.decode()
        self.assertIn('<div class="avatar">GS</div>', html)
        self.assertNotIn('<div class="avatar">GER</div>', html)

    def test_d109_mi_perfil_sin_foto_muestra_las_iniciales(self):
        """D-109 punto 12: el avatar grande de Mi perfil también (la persona «Juan Pérez» → «JP»)."""
        self.entrar(crear_capataz())
        html = self.client.get(reverse("core:mi_perfil")).content.decode()
        self.assertIn(">JP</div>", html)

    def test_d109_una_cuenta_sin_nombre_conserva_la_sigla_de_su_rol(self):
        """D-109 punto 12: sin nombre ni apellido, el respaldo es la sigla del rol («CAP»); `sigla` sigue en el contexto."""
        capataz = crear_capataz(first_name="", last_name="")
        self.entrar(capataz)
        respuesta = self.client.get(reverse("core:inicio"))
        self.assertIn('<div class="avatar">CAP</div>', respuesta.content.decode())
        self.assertEqual(respuesta.context["sigla"], "CAP")
        self.assertEqual(sigla(capataz), "CAP")
