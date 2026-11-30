# Pruebas de bordes de producción de la tarea QA-05 (ronda «QA 1», informe QA del 27/11/2026, hallazgos H-08 y H-11).
# Solo agregan pruebas: no cambian código de producción.
#
# - H-08: PROD-CNC-SMB, `siembras._partes_de_salida`: un lote que queda EXACTAMENTE en cero con faltante absorbe el faltante; el resto no se
#   descuenta de otro lote. Dos caminos: FEFO con otro lote vencido (extensión 19b) y lotes elegidos a mano (extensión 17b).
# - H-11: un segundo caso para los bordes de la merma de un lote en pie (`mermas._verificar`: una de más y cero) y de la cámara
#   (`camara.aplicar_merma_de_partida` y `camara.egresar_de_partida`: una de más que lo disponible). Los llamadores (`registrar_merma`, `comercial`)
#   validan antes, así que son otras llamadas directas al servicio, con otro escenario que las pruebas vecinas (lote o partida ya usados en parte).
from datetime import timedelta

from inventario.models import LoteInsumo, MovimientoInsumo
from inventario.tests.fabricas import lote as lote_de_insumo
from produccion.errores import ErrorDeProduccion
from produccion.models import Consumo, Lote, Merma, MovimientoStock, StockCosechado
from produccion.tests.fabricas import orden_suelta, partida_de
from produccion.tests.test_camara_nucleo import Base as BaseDeCamara, camara
from produccion.tests.test_mermas_nucleo import BaseDeMermas
from produccion.tests.test_prod_cnc_smb import Base, D, hoy


class ProdCncSmbBordesTests(Base):
    """H-08: el lote que se vacía justo con faltante lleva el resto; ningún otro lote se toca (`cantidad >= disponible`, no `>`)."""

    def movimientos_del_lote(self, lote):
        """Los movimientos de salida por consumo que tocaron ese lote."""
        return MovimientoInsumo.objects.filter(lote_insumo=lote, tipo_movimiento="salida_por_consumo")

    def test_ext_19b_el_lote_que_queda_justo_en_cero_con_faltante_lleva_el_resto_y_no_se_toca_otro_lote_vencido(self):
        """QA-05, H-08. Extensión 19b y postcondiciones g e i de PROD-CNC-SMB (camino FEFO): el insumo adicional reserva 10 y su lote vigente
        tiene 6; hay otro lote vencido con 3. Lo consumido (10) deja el lote vigente en 0 justo (borde `cantidad == disponible`): el resto (4) sale
        del faltante sin lote y el lote vencido, que FEFO no usa, queda intacto y sin movimientos."""
        adicional = self.adicional_reservado("10", stock=6)
        vigente = LoteInsumo.objects.get(insumo_invernadero=adicional, es_faltante_sin_lote=False)
        vencido = lote_de_insumo(adicional, 3, vence=hoy() - timedelta(days=1))

        self.concretar()

        self.assertEqual(LoteInsumo.objects.get(pk=vigente.pk).cantidad_disponible, D("0"))
        self.assertEqual(LoteInsumo.objects.get(pk=vencido.pk).cantidad_disponible, D("3"))
        self.assertFalse(self.movimientos_del_lote(vencido).exists())
        faltante = LoteInsumo.objects.get(insumo_invernadero=adicional, es_faltante_sin_lote=True)
        self.assertEqual(faltante.cantidad_disponible, D("-4"))

    def test_ext_17b_el_lote_elegido_que_queda_justo_en_cero_con_faltante_lleva_el_resto_y_no_se_toca_otro_lote_con_stock(self):
        """QA-05, H-08. Extensión 17b, punto 2 (camino de lotes elegidos a mano): se consumen 50 semillas, se elige un lote de 30 (queda en 0
        justo) y existe otro lote de 10 que no se eligió. Lo que falta (20) sale del faltante sin lote; el lote de 10 y el de 1.000 siguen iguales."""
        elegido = lote_de_insumo(self.e.existencia_semilla, 30, vence=hoy() + timedelta(days=500))
        sin_elegir = lote_de_insumo(self.e.existencia_semilla, 10, vence=hoy() + timedelta(days=500))

        self.concretar(ajustes=(self.ajuste(self.e.existencia_semilla, lotes=((elegido.pk, D("30")),)),))

        consumo = Consumo.objects.get(siembra=self.orden, insumo_invernadero=self.e.existencia_semilla)
        self.assertEqual(LoteInsumo.objects.get(pk=elegido.pk).cantidad_disponible, D("0"))
        self.assertEqual(LoteInsumo.objects.get(pk=sin_elegir.pk).cantidad_disponible, D("10"))
        self.assertEqual(LoteInsumo.objects.get(pk=self.e.lote_de_semillas.pk).cantidad_disponible, D("1000"))
        self.assertFalse(self.movimientos_del_lote(sin_elegir).exists())
        faltante = LoteInsumo.objects.get(insumo_invernadero=self.e.existencia_semilla, es_faltante_sin_lote=True)
        self.assertEqual(faltante.cantidad_disponible, D("-20"))
        self.assertEqual(MovimientoInsumo.objects.filter(origen=consumo, lote_insumo=elegido).count(), 1)


class MermaDeLoteBordesTests(BaseDeMermas):
    """H-11: los bordes «una de más» y «cero» de la merma de un lote en pie (`mermas._verificar`), con un lote al que ya se le aplicó una merma."""

    def lote_con_una_merma_previa(self):
        """Un lote de 10 plantas al que ya se le aplicó una merma de 3: conserva 7."""
        lote = self.lote(cantidad=10, costo="100.00")
        self.aplicar(lote, 3)
        return lote

    def assert_rechazada(self, lote, cantidad):
        """Falla si `aplicar(lote, cantidad)` no lanza `cantidad_invalida` o si cambió el lote o la bitácora de mermas."""
        antes = (Lote.objects.get(pk=lote.pk).cantidad_actual, Merma.objects.count())
        with self.assertRaises(ErrorDeProduccion) as rechazo:
            self.aplicar(lote, cantidad)
        self.assertEqual(rechazo.exception.codigo, "cantidad_invalida")
        self.assertEqual((Lote.objects.get(pk=lote.pk).cantidad_actual, Merma.objects.count()), antes)

    def test_regla_garantias_una_merma_de_una_planta_mas_de_lo_que_conserva_el_lote_se_rechaza(self):
        """QA-05, H-11. PROD-REG-MRM, «Garantías» (transicion.md): el lote nunca queda negativo. Con 7 plantas después de una merma previa de 3, una merma de 8
        (una de más) se rechaza con `cantidad_invalida` sin cambiar nada; una de 6 (una menos) se aplica y deja 1."""
        lote = self.lote_con_una_merma_previa()

        self.assert_rechazada(lote, 8)
        self.aplicar(lote, 6)

        self.assertEqual(Lote.objects.get(pk=lote.pk).cantidad_actual, 1)

    def test_regla_garantias_una_merma_de_cero_plantas_sobre_un_lote_de_una_sola_planta_se_rechaza(self):
        """QA-05, H-11. PROD-REG-MRM, «Garantías»: la merma es mayor que cero. Un lote de una sola planta rechaza 0 (el borde justo debajo del mínimo) y
        no cambia; una merma de 1 sí se aplica."""
        lote = self.lote(cantidad=1, costo="10.00")

        self.assert_rechazada(lote, 0)
        self.aplicar(lote, 1)

        self.assertEqual(Lote.objects.get(pk=lote.pk).cantidad_actual, 0)


class CamaraBordesTests(BaseDeCamara):
    """H-11: el borde «una de más que lo disponible» de la cámara, con una partida ya usada en parte (6 de 10 disponibles)."""

    def partida_usada_en_parte(self):
        """Una partida que ingresó 10 y conserva 6."""
        return partida_de(self.lote(), 6, ingreso=10)

    def test_ext_la_merma_de_una_planta_mas_de_lo_disponible_de_una_partida_usada_en_parte_se_rechaza(self):
        """QA-05, H-11. COM-04a, núcleo de la cámara (docs/api/produccion.md, sección 8; D-64): `merma_supera_partida` si la merma pasa de lo disponible.
        Con 6 disponibles, 7 se rechaza sin escribir nada; 6, justo lo que hay, se aplica y deja la partida agotada."""
        partida = self.partida_usada_en_parte()

        with self.assertRaises(ErrorDeProduccion) as rechazo:
            camara.aplicar_merma_de_partida(partida, 7, "dano_en_camara", "", None)
        self.assertEqual(rechazo.exception.codigo, "merma_supera_partida")
        self.assertFalse(Merma.objects.exists())
        self.assertEqual(StockCosechado.objects.get(pk=partida.pk).cantidad_disponible_cosechado, 6)

        camara.aplicar_merma_de_partida(partida, 6, "dano_en_camara", "", None)
        self.assertEqual(StockCosechado.objects.get(pk=partida.pk).estado_stock_cosechado, "agotado")

    def test_ext_egresar_una_planta_mas_de_lo_disponible_de_una_partida_usada_en_parte_se_rechaza(self):
        """QA-05, H-11. COM-06a, sección 10 de docs/api/produccion.md: `egreso_supera_partida` si el egreso pasa de lo disponible. Con 6 disponibles, 7 se
        rechaza sin escribir ningún movimiento; 6, justo lo que hay, se egresa."""
        partida = self.partida_usada_en_parte()
        orden = orden_suelta(self.e.invernadero, "entrega")

        with self.assertRaises(ErrorDeProduccion) as rechazo:
            camara.egresar_de_partida(partida, 7, orden)
        self.assertEqual(rechazo.exception.codigo, "egreso_supera_partida")
        self.assertFalse(MovimientoStock.objects.exists())
        self.assertEqual(StockCosechado.objects.get(pk=partida.pk).cantidad_disponible_cosechado, 6)

        camara.egresar_de_partida(partida, 6, orden)
        self.assertEqual(StockCosechado.objects.get(pk=partida.pk).cantidad_disponible_cosechado, 0)
