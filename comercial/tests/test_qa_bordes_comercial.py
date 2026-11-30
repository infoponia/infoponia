# Pruebas de bordes de comercial de la tarea QA-05 (ronda «QA 1», informe QA del 27/11/2026, hallazgo H-11: poca redundancia en los bordes de dinero).
# Solo agregan pruebas: no cambian código de producción.
#
# COM-REG-CBR, regla «Entrega cobrable» (docs/casos_de_uso/comercial/cobranza.md; MD-125): una entrega saldada (monto a cobrar $ 0,00) no se cobra.
# `test_com_reg_cbr.py` lo prueba solo por `registrar_cobro`. Acá, por el otro llamador de la misma comprobación (`resumen_de_cobro`, el paso 8 que
# arma el resumen) y con el borde de un centavo.
from comercial.servicios import cobranza
from comercial.tests.base_cobranza import HOY, BaseDeCobranza, codigos
from comercial.tests.fabricas import discrepancia_aceptada

DatosDeCobro = cobranza.DatosDeCobro


class ComRegCbrBordesTests(BaseDeCobranza):
    """H-11: el borde de la entrega saldada (monto a cobrar cero) por el resumen previo y el de un centavo pendiente."""

    def datos(self, entrega):
        return DatosDeCobro(cliente_id=self.e.cliente.pk, entrega_ids=[entrega.pk], medio_pago="transferencia")

    def test_regla_entrega_cobrable_el_resumen_de_una_entrega_saldada_se_rechaza(self):
        """QA-05, H-11. COM-REG-CBR, regla «Entrega cobrable» (MD-125), paso 8: el resumen de una entrega con monto a cobrar $ 0,00 (descontado
        todo lo facturado) lanza `entrega_no_cobrable` y no escribe ningún cobro."""
        saldada = self.concretada()
        discrepancia_aceptada(saldada, monto="1000.00", descontado="1000.00")

        error = self.rechazo(cobranza.resumen_de_cobro, self.gerente, self.datos(saldada), HOY)

        self.assertEqual(codigos(error), ["entrega_no_cobrable"])

    def test_regla_entrega_cobrable_con_un_centavo_pendiente_el_resumen_la_admite(self):
        """QA-05, H-11. El otro lado del borde, un paso después de cero: una indemnización de $ 999,99 descontada entera de los $ 1.000,00 deja $ 0,01 por cobrar, y la entrega
        es cobrable."""
        casi_saldada = self.concretada()
        discrepancia_aceptada(casi_saldada, monto="999.99", descontado="999.99")

        resumen = cobranza.resumen_de_cobro(self.gerente, self.datos(casi_saldada), HOY)

        self.assertEqual([str(l.monto_a_cobrar) for l in resumen.lineas], ["0.01"])
