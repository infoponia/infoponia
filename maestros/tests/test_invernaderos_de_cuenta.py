# Pruebas de UI-14, paso 1: lo que `maestros` registra en ``core.extensiones.registrar_invernaderos_de_cuenta`` (D-01-ui punto 6; UI-14): los nombres de
# los invernaderos ACTIVOS donde la cuenta de campo trabaja, para la segunda línea de la cabecera del celular. Capataz y Técnico: los que la tienen en su
# rol (``ATRIBUTO_DEL_ROL``); Transportista: el de su ``TransportistaInvernadero`` (R155). Un invernadero inactivo no se muestra, para ningún rol (el
# estudiante, al revisar el plan de UI-14, 21/12/2026): la fila del Transportista queda como historial (D-55 punto 8) y no se toca. Cualquier otro rol,
# nada y sin consultar. Solo lectura, ordenado con ``core/orden.py`` (QA-02b). Se prueba el registrante real, sin aislarlo de otros.

from django.test import TestCase

from core import extensiones
from core.tests.fabricas import crear_gerente
from maestros.models import Invernadero, TransportistaInvernadero
from maestros.servicios import invernaderos
from maestros.tests.fabricas import (
    ConGeoref,
    asignar_transportista,
    crear_agronomo,
    crear_capataz_activo,
    crear_invernadero,
    crear_tecnico,
    crear_transportista,
    crear_vendedor,
)


class InvernaderosDeCuentaTests(ConGeoref, TestCase):
    """``invernaderos.invernaderos_de_cuenta`` y su registro en ``core.extensiones`` (UI-14 paso 1)."""

    def test_ui14_el_capataz_ve_su_invernadero(self):
        """UI-14 paso 1: el Capataz con un invernadero activo ve su nombre."""
        capataz = crear_capataz_activo()
        crear_invernadero("Norte", capataz=capataz)

        self.assertEqual(invernaderos.invernaderos_de_cuenta(capataz), ["Norte"])

    def test_ui14_el_capataz_con_dos_los_ve_ordenados_sin_depender_de_la_base(self):
        """UI-14 paso 1 y QA-02b: con dos, por nombre sin distinguir mayúsculas y con las tildes donde las pone una persona que lee
        español: «Álamos» antes de «BETA» (con el orden de una base ``C.UTF-8`` iría después)."""
        capataz = crear_capataz_activo()
        crear_invernadero("BETA", capataz=capataz)
        crear_invernadero("Álamos", capataz=capataz)

        self.assertEqual(invernaderos.invernaderos_de_cuenta(capataz), ["Álamos", "BETA"])

    def test_ui14_un_invernadero_inactivo_del_capataz_no_cuenta(self):
        """UI-14 paso 1: el inactivo no se muestra; el activo sí."""
        capataz = crear_capataz_activo()
        crear_invernadero("Norte", capataz=capataz)
        crear_invernadero("Viejo", capataz=capataz, activo=False)

        self.assertEqual(invernaderos.invernaderos_de_cuenta(capataz), ["Norte"])

    def test_ui14_no_trae_los_invernaderos_de_otra_persona(self):
        """UI-14 paso 1: solo los de la cuenta."""
        capataz = crear_capataz_activo()
        crear_invernadero("Norte", capataz=capataz)
        crear_invernadero("Sur", capataz=crear_capataz_activo("otro.capataz@infoponia.com"))

        self.assertEqual(invernaderos.invernaderos_de_cuenta(capataz), ["Norte"])

    def test_ui14_el_tecnico_ve_su_invernadero(self):
        """UI-14 paso 1: el Técnico, por el atributo ``tecnico`` del invernadero."""
        tecnico = crear_tecnico()
        crear_invernadero("Norte", tecnico=tecnico)
        crear_invernadero("Sur", capataz=crear_capataz_activo())

        self.assertEqual(invernaderos.invernaderos_de_cuenta(tecnico), ["Norte"])

    def test_ui14_el_transportista_ve_el_invernadero_de_su_fila(self):
        """UI-14 paso 1 y R155: el Transportista, por su ``TransportistaInvernadero``."""
        transportista = crear_transportista()
        asignar_transportista(transportista, crear_invernadero("Norte"))

        self.assertEqual(invernaderos.invernaderos_de_cuenta(transportista), ["Norte"])

    def test_ui14_el_transportista_sin_invernadero_no_ve_ninguno(self):
        """UI-14 paso 1: sin fila, lista vacía."""
        self.assertEqual(invernaderos.invernaderos_de_cuenta(crear_transportista()), [])

    def test_ui14_el_transportista_con_invernadero_inactivo_no_ve_ninguno_y_su_fila_sigue(self):
        """UI-14 paso 1 y D-55 punto 8: el invernadero inactivo no se muestra, pero la fila queda como historial (ni se borra ni cambia)."""
        transportista = crear_transportista()
        invernadero = crear_invernadero("Norte")
        fila = asignar_transportista(transportista, invernadero)
        Invernadero.objects.filter(pk=invernadero.pk).update(estado_invernadero=Invernadero.Estado.INACTIVO)

        self.assertEqual(invernaderos.invernaderos_de_cuenta(transportista), [])
        self.assertEqual(
            list(TransportistaInvernadero.objects.filter(transportista=transportista).values_list("pk", "invernadero_id")),
            [(fila.pk, invernadero.pk)],
        )

    def test_ui14_los_demas_roles_no_ven_ninguno_aunque_tengan_invernaderos(self):
        """UI-14 paso 1: la cabecera es de campo; el Agrónomo, el Vendedor y el Gerente no usan esta línea."""
        agronomo, vendedor = crear_agronomo(), crear_vendedor()
        crear_invernadero("Norte", agronomo=agronomo, vendedor=vendedor)
        for cuenta in (agronomo, vendedor, crear_gerente()):
            with self.subTest(rol=cuenta.rol):
                self.assertEqual(invernaderos.invernaderos_de_cuenta(cuenta), [])

    def test_ui14_una_sola_consulta_para_campo_y_ninguna_para_los_demas(self):
        """UI-14 paso 1: se lee de un tirón; un rol que no es de campo no consulta nada."""
        capataz, transportista, agronomo = crear_capataz_activo(), crear_transportista(), crear_agronomo()
        norte = crear_invernadero("Norte", capataz=capataz, agronomo=agronomo)
        asignar_transportista(transportista, norte)

        for cuenta in (capataz, transportista):
            with self.subTest(rol=cuenta.rol), self.assertNumQueries(1):
                invernaderos.invernaderos_de_cuenta(cuenta)
        with self.assertNumQueries(0):
            invernaderos.invernaderos_de_cuenta(agronomo)

    def test_ui14_maestros_lo_registra_en_core(self):
        """UI-14 paso 1 (regla A4 de D-37): ``MaestrosConfig.ready()`` registra la función, y ``core`` la usa sin importar `maestros`."""
        self.assertIn(invernaderos.invernaderos_de_cuenta, extensiones._INVERNADEROS_DE_CUENTA)
        capataz = crear_capataz_activo()
        crear_invernadero("Norte", capataz=capataz)

        self.assertEqual(extensiones.invernaderos_de_cuenta(capataz), ["Norte"])
