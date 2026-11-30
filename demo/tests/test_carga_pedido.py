# Pruebas de la sección 16 de ``docs/demo/datos_de_la_demo.md`` (DAT-03, paso 4): el pedido de 50 bandejas de Sur, invitado a proveedor3 y con su
# cotización «propuesta», y los pasos 60, 61 y 62 del proceso diario sobre él (aviso de vencimiento y recordatorio de validez en HOY+2, cancelación por
# «sin cotizaciones elegibles» en HOY+4). Cada prueba corre el paso con ``correr_proceso_diario(hoy=…, solo=…)``. El pedido se busca por SU invernadero
# (Sur): el pedido automático de Norte (paso 63) es otro y no entra en las cuentas. Los secretos de las pruebas se inventan en cada corrida.

import secrets
from datetime import timedelta

from django.test import TestCase
from django.utils import timezone

from compras import procesos
from compras.servicios import ordenes
from compras.models import Cotizacion, EnlaceProveedor, Pedido
from contabilidad.tests.fabricas import PlanDeCuentasMixin
from core.models import Notificacion
from core.procesos import correr_proceso_diario
from demo import carga
from inventario.tests.fabricas import ConDatosDeInventario

BASE = "ejemplo"
CUIT_PROVEEDOR3 = "20334445551"


class CargaDelPedidoDeSurTests(PlanDeCuentasMixin, ConDatosDeInventario, TestCase):
    """DAT-03 paso 4: el pedido de bandejas de Sur con una cotización y lo que los pasos 60, 61 y 62 hacen con él."""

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

    def _pedido(self):
        return Pedido.objects.get(detalles__insumo_invernadero__invernadero__nombre_invernadero="Sur")

    def _avisos(self, titulo):
        """Las notificaciones de agronomo2 cuyo título empieza con ``titulo``."""
        return Notificacion.objects.filter(destinatario__email=self.contexto.correo("agronomo2"), titulo__startswith=titulo)

    # ---- la carga ----

    def test_dat_03_la_seccion_16_se_carga_sin_saltearse(self):
        """Sección 16: los servicios de pedido y de cotización están en el repo, así que no se saltea."""
        self.assertTrue(any(l.startswith("Cargado: 16. Pedido de bandejas de Sur") for l in self.lineas), self.lineas)

    def test_dat_03_el_pedido_es_de_50_bandejas_de_sur_a_nombre_de_agronomo2_con_fecha_limite_hoy_mas_1(self):
        """Sección 16 (CMP-RLZ-PED): un pedido «en cotización» de agronomo2, con un detalle de 50 «Bandeja de cartón x 12» de Sur, creado hoy."""
        pedido = self._pedido()
        self.assertEqual(pedido.estado_pedido, Pedido.Estado.EN_COTIZACION)
        self.assertEqual(pedido.agronomo.email, self.contexto.correo("agronomo2"))
        self.assertEqual((pedido.fecha_pedido, pedido.fecha_limite_cotizaciones), (self.hoy, self.hoy + timedelta(days=1)))
        detalle = pedido.detalles.get()
        self.assertEqual(detalle.insumo_invernadero.insumo.nombre_insumo, "Bandeja de cartón x 12")
        self.assertEqual(str(detalle.cantidad_detalle), "50.000")

    def test_dat_03_el_unico_invitado_es_proveedor3(self):
        """Sección 16: solo proveedor3 (Ramón Ojeda, especialidad envases)."""
        invitados = [i.proveedor.cuit_proveedor for i in self._pedido().invitaciones.select_related("proveedor")]
        self.assertEqual(invitados, [CUIT_PROVEEDOR3])

    def test_dat_03_la_cotizacion_de_proveedor3_es_de_50_por_16500_con_plazo_3_y_validez_hoy_mas_3(self):
        """Sección 16 (CMP-ENV-COT): una cotización «propuesta» de proveedor3, válida hasta HOY+3, con una línea de 50 por 16500,00 a 3 días."""
        cotizacion = Cotizacion.objects.get(pedido=self._pedido())
        self.assertEqual((cotizacion.proveedor.cuit_proveedor, cotizacion.estado_cotizacion), (CUIT_PROVEEDOR3, Cotizacion.Estado.PROPUESTA))
        self.assertEqual(cotizacion.fecha_validez_cotizacion, self.hoy + timedelta(days=3))
        linea = cotizacion.lineas.get()
        self.assertEqual((str(linea.cantidad_cotizada), str(linea.total_linea), linea.plazo_entrega_dias), ("50.000", "16500.00", 3))

    def test_dat_03_el_enlace_del_proveedor_queda_usado(self):
        """Al cotizar, el enlace de la invitación pasa a «usado» (no se puede cotizar dos veces)."""
        enlace = EnlaceProveedor.objects.get(invitacion__pedido=self._pedido())
        self.assertEqual(enlace.estado, EnlaceProveedor.Estado.USADO)

    def test_dat_03_agronomo2_recibe_el_aviso_de_pedido_cubierto(self):
        """CMP-ENV-COT paso 11c: con la cotización de 50 sobre 50 pedidas el pedido «quedó cubierto» y se avisa una vez a agronomo2."""
        avisos = Notificacion.objects.filter(destinatario__email=self.contexto.correo("agronomo2"), detalle__contains="quedó cubierto")
        self.assertEqual(avisos.count(), 1)

    def test_dat_03_el_pedido_de_sur_no_cambia_el_pedido_automatico_de_norte(self):
        """No-regresión del paso 63: las bandejas de Sur (100 contra un mínimo de 20) no están bajo el mínimo, así que sigue armando UN pedido, el de
        Norte, y el de Sur no cambia."""
        resumen = self._correr("generar_pedidos_automaticos")
        self.assertEqual((resumen.procesados, resumen.creados), (2, 1), resumen)
        self.assertEqual(Pedido.objects.count(), 2)
        pedido = self._pedido()
        self.assertEqual((pedido.estado_pedido, pedido.detalles.count(), pedido.cotizaciones.count()), (Pedido.Estado.EN_COTIZACION, 1, 1))

    # ---- paso 60: pedidos vencidos ----

    def test_dat_03_paso_60_el_dia_de_la_fecha_limite_todavia_no_avisa(self):
        """Borde, un paso antes: en HOY+1 (la fecha límite) el pedido no venció."""
        self._correr("pedidos_vencidos", dias=1)
        self.assertFalse(self._avisos(f"Venció el pedido").exists())
        self.assertFalse(self._pedido().aviso_vencimiento_dado)

    def test_dat_03_paso_60_un_dia_despues_avisa_a_agronomo2_y_no_cancela(self):
        """Borde, justo: en HOY+2 el pedido venció y tiene una cotización: avisa a agronomo2 (no cancela, que es lo de «nadie cotizó»)."""
        resumen = self._correr("pedidos_vencidos", dias=2)
        self.assertEqual((resumen.creados, resumen.resueltos), (1, 0), resumen)
        self.assertEqual(self._avisos("Venció el pedido").count(), 1)
        pedido = self._pedido()
        self.assertTrue(pedido.aviso_vencimiento_dado)
        self.assertEqual(pedido.estado_pedido, Pedido.Estado.EN_COTIZACION)

    def test_dat_03_paso_60_no_repite_el_aviso(self):
        """Contrato de D-56 punto 4: correrlo otra vez (HOY+3) no avisa de nuevo."""
        self._correr("pedidos_vencidos", dias=2)
        resumen = self._correr("pedidos_vencidos", dias=3)
        self.assertEqual(resumen.creados, 0, resumen)
        self.assertEqual(self._avisos("Venció el pedido").count(), 1)

    # ---- paso 61: recordatorio de validez ----

    def test_dat_03_paso_61_antes_de_que_venza_el_pedido_no_recuerda(self):
        """Borde, un paso antes: en HOY+1 el pedido todavía no venció, así que el paso lo ignora."""
        self.assertEqual(self._pedido().recordatorio_validez_para, None)  # sin pedido, «no recuerda» sería verdad por vacío
        resumen = self._correr("recordatorio_de_validez", dias=1)
        self.assertEqual(resumen.creados, 0, resumen)
        self.assertFalse(self._avisos("Vence mañana").exists())

    def test_dat_03_paso_61_la_vispera_de_la_validez_recuerda_una_sola_vez(self):
        """Borde, justo: en HOY+2 la cotización vence mañana (HOY+3): un recordatorio a agronomo2; una segunda corrida no lo repite."""
        resumen = self._correr("recordatorio_de_validez", dias=2)
        self.assertEqual(resumen.creados, 1, resumen)
        self.assertEqual(self._avisos("Vence mañana una cotización").count(), 1)
        self.assertEqual(self._pedido().recordatorio_validez_para, self.hoy + timedelta(days=3))
        self.assertEqual(self._correr("recordatorio_de_validez", dias=2).creados, 0)
        self.assertEqual(self._avisos("Vence mañana una cotización").count(), 1)

    def test_dat_03_paso_61_el_dia_de_la_validez_ya_no_recuerda(self):
        """Borde, un paso después: en HOY+3 la validez vence hoy, no mañana: no hay recordatorio nuevo."""
        self.assertEqual(self._pedido().cotizaciones.get().fecha_validez_cotizacion, self.hoy + timedelta(days=3))  # sin pedido sería verdad por vacío
        resumen = self._correr("recordatorio_de_validez", dias=3)
        self.assertEqual(resumen.creados, 0, resumen)
        self.assertFalse(self._avisos("Vence mañana").exists())

    # ---- paso 62: pedidos sin cotización elegible ----

    def test_dat_03_paso_62_el_dia_de_la_validez_la_cotizacion_todavia_se_puede_elegir(self):
        """Borde, un paso antes (regla «Cotización con la validez vencida»): en HOY+3 la validez de hoy todavía sirve: no se cancela."""
        resumen = self._correr("pedidos_sin_cotizacion_elegible", dias=3)
        self.assertEqual(resumen.resueltos, 0, resumen)
        self.assertEqual(self._pedido().estado_pedido, Pedido.Estado.EN_COTIZACION)

    def test_dat_03_paso_62_un_dia_despues_de_la_validez_cancela_por_sin_cotizaciones_elegibles(self):
        """Borde, justo: en HOY+4 la validez venció y no hay otra cotización: se cancela con la causa «sin cotizaciones elegibles»."""
        resumen = self._correr("pedidos_sin_cotizacion_elegible", dias=4)
        self.assertEqual(resumen.resueltos, 1, resumen)
        pedido = self._pedido()
        self.assertEqual((pedido.estado_pedido, pedido.causa_cancelacion), (Pedido.Estado.CANCELADO, Pedido.Causa.SIN_COTIZACIONES_ELEGIBLES))

    def test_dat_03_la_secuencia_de_la_defensa_60_y_61_en_hoy_mas_2_y_62_en_hoy_mas_4(self):
        """El orden real y creciente de la guía: HOY+2 avisa el vencimiento (60) y recuerda la validez (61); HOY+4 cancela (62). El paso 60 pasa a
        «vencido» los enlaces VIGENTES, pero el de proveedor3 ya está «usado» (cotizó): no cambia lo que ve el 61 (la cotización sigue elegible y el
        recordatorio sale igual que corrido solo) ni lo que cancela el 62 en HOY+4."""
        cotizacion = Cotizacion.objects.select_related("proveedor").get(pedido=self._pedido())
        enlace = EnlaceProveedor.objects.get(invitacion__pedido=self._pedido())
        self.assertEqual(enlace.estado, EnlaceProveedor.Estado.USADO)

        self._correr(procesos.CODIGO_VENCIDOS, dias=2)
        enlace.refresh_from_db()
        cotizacion.refresh_from_db()
        self.assertEqual(enlace.estado, EnlaceProveedor.Estado.USADO)  # el 60 no lo pasó a «vencido»: solo toca los vigentes
        self.assertEqual(cotizacion.estado_cotizacion, Cotizacion.Estado.PROPUESTA)
        self.assertIsNone(ordenes.motivo_no_elegible(cotizacion, self.hoy + timedelta(days=2)))  # sigue elegible para el 61

        resumen_61 = self._correr(procesos.CODIGO_RECORDATORIO, dias=2)
        self.assertEqual(resumen_61.creados, 1, resumen_61)  # lo mismo que el 61 corrido solo en las pruebas del paso 61

        self._correr(procesos.CODIGO_SIN_ELEGIBLE, dias=4)
        self.assertEqual((self._avisos("Venció el pedido").count(), self._avisos("Vence mañana una cotización").count()), (1, 1))
        pedido = self._pedido()
        self.assertEqual((pedido.estado_pedido, pedido.causa_cancelacion), (Pedido.Estado.CANCELADO, Pedido.Causa.SIN_COTIZACIONES_ELEGIBLES))
