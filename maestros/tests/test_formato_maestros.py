# Pruebas del filtro `perfil_legible` de `maestros` (UI-04, UX-06; D-109 punto 7): el perfil familiar guardado se muestra con su etiqueta.

from django.test import SimpleTestCase

from maestros.models import PERFILES_FAMILIARES
from maestros.templatetags.formato_maestros import perfil_legible


class PerfilLegibleTests(SimpleTestCase):
    """D-109 punto 7: «Ningún valor guardado se ve con su clave» (UX-06)."""

    def test_d109_cada_clave_se_muestra_con_su_etiqueta(self):
        """D-109 punto 7: las seis claves de `PERFILES_FAMILIARES` salen con su etiqueta («hoja_verde» → «Hoja verde»)."""
        for clave, etiqueta in PERFILES_FAMILIARES:
            with self.subTest(clave=clave):
                self.assertEqual(perfil_legible(clave), etiqueta)
        self.assertEqual(perfil_legible("hoja_verde"), "Hoja verde")
        self.assertEqual(perfil_legible("frutos_pequenos"), "Frutos pequeños")

    def test_d109_solo_traduce_claves(self):
        """D-109 punto 7: lo que no es una clave se devuelve igual (no se inventa una etiqueta)."""
        self.assertEqual(perfil_legible("otra cosa"), "otra cosa")
