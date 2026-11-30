# Pruebas de bordes de inventario de la tarea QA-05 (ronda «QA 1», informe QA del 27/11/2026, hallazgo H-11: poca redundancia en los bordes de dinero y stock).
# Solo agregan pruebas: no cambian código de producción.
#
# `stock.registrar_salida_por_correccion_de_recepcion` (CMP-06 / CMP-COR-RCP; D-90 puntos 1, 2 y 4) tiene dos bordes con UNA sola prueba cada uno en
# `test_salida_por_correccion.py`: «un paso de más que el lote conserva» y «cantidad cero». El único llamador (`compras.servicios.correcciones`) los rechaza
# antes de llegar acá, así que el segundo camino es otra llamada directa con otro escenario y otro valor límite: un insumo en kg (tres decimales), un lote
# ya consumido en parte y pasos de 0,001.
from decimal import Decimal

from django.test import TestCase

from inventario.models import InsumoInvernadero, LoteInsumo, MovimientoInsumo
from inventario.servicios import stock
from inventario.tests.fabricas import ConDatosDeInventario, existencia, insumo, lote, origen_falso, verificar_invariantes
from maestros.tests.fabricas import crear_agronomo, crear_invernadero

D = Decimal


class SalidaPorCorreccionBordesTests(ConDatosDeInventario, TestCase):
    """H-11: los bordes del lote y del cero de la salida por corrección de recepción, con otro escenario que la prueba vecina."""

    def setUp(self):
        self.agronomo = crear_agronomo()
        self.invernadero = crear_invernadero("Norte", agronomo=self.agronomo)
        self.iin = existencia(insumo("Turba", unidad="kg"), self.invernadero, minimo=0, precio="8.00", transito=2)
        self.lote = lote(self.iin, D("7.500"), ingresada=D("12.500"))  # ya se consumieron 5 kg: conserva 7,5
        self.origen = origen_falso()

    def corregir(self, cantidad):
        return stock.registrar_salida_por_correccion_de_recepcion(self.lote.pk, cantidad, origen_id=self.origen.pk)

    def disponible(self):
        return LoteInsumo.objects.get(pk=self.lote.pk).cantidad_disponible

    def transito(self):
        return InsumoInvernadero.objects.get(pk=self.iin.pk).cant_transito_insumo

    def rechazado(self, cantidad):
        """Falla si `corregir(cantidad)` no lanza `ValueError` o si cambió el lote, los movimientos o el tránsito."""
        antes = (self.disponible(), MovimientoInsumo.objects.count(), self.transito())
        with self.assertRaises(ValueError):
            self.corregir(cantidad)
        self.assertEqual((self.disponible(), MovimientoInsumo.objects.count(), self.transito()), antes)

    def test_regla_no_se_corrige_un_milesimo_mas_de_lo_que_el_lote_conserva(self):
        """QA-05, H-11. CMP-COR-RCP, extensión 4a, y D-90 punto 4 (borde `cantidad > disponible`): con 7,500 kg disponibles, 7,501 se rechaza
        con `ValueError` y no cambia el lote, los movimientos ni el tránsito."""
        self.rechazado(D("7.501"))
        verificar_invariantes(self.iin)

    def test_regla_se_corrige_justo_lo_que_el_lote_conserva_y_un_milesimo_menos(self):
        """QA-05, H-11. Los otros dos lados del mismo borde (D-90 punto 4): 7,499 kg se corrigen y dejan 0,001; después, 0,001 deja el lote en
        cero justo y sigue existiendo. Un movimiento por cada corrección."""
        antes = MovimientoInsumo.objects.count()
        self.corregir(D("7.499"))
        self.assertEqual(self.disponible(), D("0.001"))
        self.corregir(D("0.001"))
        self.assertEqual(self.disponible(), D("0.000"))
        self.assertEqual(MovimientoInsumo.objects.count(), antes + 2)
        self.assertEqual(self.transito(), D("9.500"))  # 2 + 7,499 + 0,001
        verificar_invariantes(self.iin)

    def test_regla_2_de_8_23_la_cantidad_cero_con_tres_decimales_se_rechaza_y_el_menor_paso_positivo_se_admite(self):
        """QA-05, H-11. Regla 2 de 8.23 («mayor que cero») en un insumo en kg: 0,000 se rechaza sin tocar nada y 0,001, el paso más chico
        que admite la unidad, se corrige."""
        self.rechazado(D("0.000"))
        movimiento = self.corregir(D("0.001"))
        self.assertEqual((movimiento.cantidad, self.disponible()), (D("0.001"), D("7.499")))
        verificar_invariantes(self.iin)
