# Pruebas de la sección 15 de ``docs/demo/datos_de_la_demo.md`` (DAT-03, paso 3): el lote existente LS-2 cosechado entero sin contrato, que deja UNA
# partida en cámara de 40 plantas con fecha límite HOY+5, y los pasos 20 y 25 del proceso diario sobre ella (aviso «partida por vencer» en HOY+2,
# vencimiento con merma y asiento en HOY+6; el 25 como red de seguridad). Cada prueba corre el paso con ``correr_proceso_diario(hoy=…, solo=…)``.
# Los secretos de las pruebas se inventan en cada corrida.

import secrets
from datetime import timedelta

from django.test import TestCase
from django.utils import timezone

from comercial.models import ReservaStock
from comercial.servicios import camara
from contabilidad import cuentas
from contabilidad.models import EjercicioContable
from contabilidad.tests.fabricas import PlanDeCuentasMixin
from core.procesos import correr_proceso_diario
from demo import carga
from inventario.tests.fabricas import ConDatosDeInventario
from maestros.models import Alerta
from produccion import extensiones as extensiones_produccion
from produccion.servicios.costos import redondear_monto
from produccion.models import Cosecha, Lote, Merma, OrdenTrabajo, Siembra, StockCosechado
from produccion.servicios import lotes as servicios_lotes

BASE = "ejemplo"


class CargaDePartidaEnCamaraTests(PlanDeCuentasMixin, ConDatosDeInventario, TestCase):
    """DAT-03 paso 3: LS-2, su cosecha sin contrato y la partida en cámara; lo que los pasos 20 y 25 hacen con ella."""

    @classmethod
    def setUpTestData(cls):
        cls.hoy = timezone.localdate()
        cls.contexto = carga.Contexto(hoy=cls.hoy, base=BASE, contrasena=secrets.token_urlsafe(12))
        cls.lineas = carga.cargar(cls.contexto)

    def _correr(self, solo, dias=0):
        """Corre UN paso con ``hoy`` corrido ``dias`` días y devuelve su ``ResumenDePaso`` (falla si el paso lanzó una excepción)."""
        (paso, resumen, error), = correr_proceso_diario(hoy=self.hoy + timedelta(days=dias), solo=solo)
        self.assertIsNone(error, error)
        return resumen

    def _partida(self):
        """La partida de LS-2, filtrada por su lote: en vivo la cosecha de S-1 también deja stock en cámara, así que no hay «una sola»."""
        return StockCosechado.objects.get(lote_id=self.contexto.lotes["LS-2"].pk)

    def _avisos(self):
        return Alerta.objects.filter(tipo_alerta=camara.TIPO_POR_VENCER, estado_alerta=Alerta.Estado.ACTIVA)

    # ---- la carga ----

    def test_dat_03_la_seccion_15_se_carga_sin_saltearse(self):
        """Sección 15: los servicios de lote existente y de cosecha están en el repo, así que no se saltea."""
        self.assertTrue(any(l.startswith("Cargado: 15. Partida en cámara") for l in self.lineas), self.lineas)

    def test_dat_03_ls2_es_un_lote_de_albahaca_en_sur_con_las_fechas_de_la_tabla(self):
        """Sección 15: Albahaca Genovesa en Sur, 40 plantas, siembra en HOY−38, ingreso a Maduración en HOY−3 y fecha máxima de cosecha HOY+7."""
        lote = Lote.objects.get(pk=self.contexto.lotes["LS-2"].pk)
        self.assertEqual((lote.invernadero.nombre_invernadero, lote.siembra.variedad.nombre_variedad, lote.cantidad_inicial), ("Sur", "Genovesa", 40))
        self.assertEqual(Siembra.objects.get(lote=lote).fecha_siembra, self.hoy - timedelta(days=38))
        self.assertEqual(servicios_lotes.fecha_de_entrada_a_maduracion(lote), self.hoy - timedelta(days=3))
        self.assertEqual(lote.costo_acumulado, 0)  # al cosechar, el costo del lote pasa a la partida (movimiento «salida por cosecha», D-64 punto 3)
        self.assertEqual(self._partida().costo_unitario_cosechado * 40, 4800)  # costo estimado 4800,00 sobre 40 plantas: 120 por planta

    def test_dat_03_la_cosecha_sin_contrato_queda_concretada_con_las_40_plantas(self):
        """PROD-PNF-CSC 4a y PROD-CNC-CSC: una sola cosecha concretada en la demo (las de S-1 siguen «a realizar»), de Sur, sin contrato."""
        cosecha = Cosecha.objects.get(estado_orden=OrdenTrabajo.Estado.CONCRETADA)
        self.assertEqual(cosecha.invernadero.nombre_invernadero, "Sur")
        reserva = ReservaStock.objects.get(cosecha=cosecha)
        self.assertIsNone(reserva.detalle_venta_id)
        self.assertIsNone(reserva.detalle_suministro_id)
        self.assertEqual(Lote.objects.get(pk=self.contexto.lotes["LS-2"].pk).cantidad_actual, 0)

    def test_dat_03_la_partida_tiene_40_plantas_libres_y_vence_en_hoy_mas_5(self):
        """Sección 15: la partida es de LS-2, con 40 disponibles, y su fecha límite es HOY + 5 días de postcosecha de la Albahaca Genovesa."""
        partida = self._partida()
        self.assertEqual(partida.lote_id, self.contexto.lotes["LS-2"].pk)
        self.assertEqual((partida.cantidad_disponible_cosechado, partida.estado_stock_cosechado), (40, StockCosechado.Estado.DISPONIBLE))
        self.assertEqual(partida.fecha_limite, self.hoy + timedelta(days=5))

    def test_dat_03_las_escenas_anteriores_no_cambian(self):
        """No-regresión: LN-1 (300, 180 libres), LN-2 (200) y LS-1 (150) siguen igual, S-1 tiene sus 2 períodos reservados y S-2 ninguno."""
        lotes = {c: Lote.objects.get(pk=l.pk) for c, l in self.contexto.lotes.items()}
        self.assertEqual({c: l.cantidad_actual for c, l in lotes.items()}, {"LN-1": 300, "LN-2": 200, "LS-1": 150, "LS-2": 0})
        ln1 = lotes["LN-1"]
        self.assertEqual(ln1.cantidad_actual - extensiones_produccion.reservado_de_lotes([ln1.pk])[ln1.pk], 180)
        self.assertEqual(self.contexto.suministros["S-1"].periodos_reservados, 2)
        self.assertEqual(self.contexto.suministros["S-2"].periodos_reservados, 0)
        self.assertEqual(ReservaStock.objects.filter(detalle_suministro__suministro=self.contexto.suministros["S-2"]).count(), 0)

    # ---- paso 20: vencer partidas en cámara ----

    def test_dat_03_paso_20_un_dia_despues_de_la_carga_todavia_no_avisa(self):
        """Borde, un paso antes: en HOY+1 la fecha límite (HOY+5) queda a 4 días y el aviso es de 3 o menos."""
        self.assertEqual(self._partida().fecha_limite, self.hoy + timedelta(days=5))  # sin partida, «no avisa» sería verdad por vacío
        resumen = self._correr("vencer_partidas_en_camara", dias=1)
        self.assertEqual((resumen.procesados, resumen.creados), (0, 0), resumen)
        self.assertFalse(self._avisos().exists())

    def test_dat_03_paso_20_en_hoy_mas_2_avisa_la_partida_por_vencer_en_sur(self):
        """Borde, justo: en HOY+2 faltan 3 días (``dias_aviso_vencimiento_camara``): nace el aviso «partida por vencer» de Sur y no se vence nada."""
        resumen = self._correr("vencer_partidas_en_camara", dias=2)
        self.assertEqual((resumen.procesados, resumen.creados), (0, 1), resumen)
        self.assertEqual(self._avisos().get().invernadero.nombre_invernadero, "Sur")
        self.assertEqual(self._partida().estado_stock_cosechado, StockCosechado.Estado.DISPONIBLE)

    def test_dat_03_paso_20_el_aviso_no_se_repite_si_se_vuelve_a_correr(self):
        """Contrato de D-56 punto 4: el mismo paso en HOY+2 y después en HOY+3 no crea otro aviso para la misma partida."""
        self._correr("vencer_partidas_en_camara", dias=2)
        resumen = self._correr("vencer_partidas_en_camara", dias=3)
        self.assertEqual(resumen.creados, 0, resumen)
        self.assertEqual(self._avisos().count(), 1)

    def test_dat_03_paso_20_el_dia_de_la_fecha_limite_todavia_no_vence(self):
        """Borde, justo: en HOY+5 (la fecha límite) la partida todavía se entrega: no se vence."""
        resumen = self._correr("vencer_partidas_en_camara", dias=5)
        self.assertEqual(resumen.procesados, 0, resumen)
        self.assertEqual(self._partida().estado_stock_cosechado, StockCosechado.Estado.DISPONIBLE)
        self.assertEqual(Merma.objects.filter(lote=self.contexto.lotes["LS-2"]).count(), 0)

    def test_dat_03_paso_20_un_dia_despues_de_la_fecha_limite_vence_con_merma_y_asiento(self):
        """Borde, un paso después: en HOY+6 la partida vence (40 plantas), con su merma en cámara y un asiento nuevo en el ejercicio."""
        ejercicio = EjercicioContable.objects.get()
        asientos_antes = ejercicio.asientos.count()
        resumen = self._correr("vencer_partidas_en_camara", dias=6)
        self.assertEqual(resumen.procesados, 1, resumen)
        self.assertEqual(self._partida().estado_stock_cosechado, StockCosechado.Estado.VENCIDO)
        merma = Merma.objects.get(lote=self.contexto.lotes["LS-2"])
        self.assertEqual(merma.cant_merma, 40)
        self.assertEqual(ejercicio.asientos.count(), asientos_antes + 1)

    def test_dat_03_paso_20_el_asiento_de_la_merma_por_vencimiento_es_el_costo_de_la_partida_y_cuadra(self):
        """Regla 33 de 8.6 (``asientos_comerciales.asentar_merma_de_partida``, PROD-VNC-CAM postcondición b): Debe «Pérdidas por Mermas» y Haber
        «Productos Terminados» por plantas perdidas × costo unitario de la partida, redondeado a 2 decimales. El asiento tiene su origen en la
        merma, un solo Debe y un solo Haber, del mismo importe (balanceado); con el costo de 4800,00 de LS-2 sobre 40 plantas, 4800,00."""
        self._correr("vencer_partidas_en_camara", dias=6)
        merma = Merma.objects.get(lote=self.contexto.lotes["LS-2"])
        asiento = merma.asiento_contable
        esperado = redondear_monto(merma.cant_merma * self._partida().costo_unitario_cosechado)
        self.assertEqual(str(esperado), "4800.00")
        movimientos = list(asiento.movimientos.select_related("cuenta"))
        self.assertEqual(
            sorted((m.tipo_movimiento, m.cuenta.codigo_cuenta, m.importe_movimiento) for m in movimientos),
            sorted([("D", cuentas.PERDIDAS_POR_MERMAS, esperado), ("H", cuentas.PRODUCTOS_TERMINADOS, esperado)]),
        )
        debe = sum(m.importe_movimiento for m in movimientos if m.tipo_movimiento == "D")
        haber = sum(m.importe_movimiento for m in movimientos if m.tipo_movimiento == "H")
        self.assertEqual(debe, haber)

    def test_dat_03_paso_20_en_orden_creciente_el_aviso_se_resuelve_al_vencer(self):
        """El orden de la defensa (HOY+2 y después HOY+6): al vencer, el aviso «partida por vencer» pasa a «resuelta»."""
        self._correr("vencer_partidas_en_camara", dias=2)
        resumen = self._correr("vencer_partidas_en_camara", dias=6)
        self.assertEqual((resumen.procesados, resumen.resueltos), (1, 1), resumen)
        self.assertFalse(self._avisos().exists())

    # ---- paso 25: reasignar cámara ----

    def test_dat_03_paso_25_sin_contratos_de_albahaca_no_crea_reservas(self):
        """Red de seguridad: revisa la partida (1 con stock libre) y no asigna nada porque ningún contrato espera Albahaca; no cambia la partida."""
        resumen = self._correr("reasignar_camara")
        self.assertEqual((resumen.procesados, resumen.creados), (1, 0), resumen)
        self.assertEqual(self._partida().cantidad_disponible_cosechado, 40)
