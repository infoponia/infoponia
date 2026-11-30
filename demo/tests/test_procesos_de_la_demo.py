# Pruebas de DAT-03, paso 2: los pasos del proceso diario (D-56) y la revisión IoT (D-71) que la demo YA dispara con las secciones 1 a 14 del archivo
# de datos, sin escenas nuevas: paso 5 (abrir ejercicio), 10 (vencimientos del fungicida), 33 (resolver suministros), 60 (pedido automático
# cancelado por «nadie cotizó»), 63 (pedido automático de la Solución nutritiva A) y la revisión IoT sin Node-RED. Cada prueba corre el paso con
# ``correr_proceso_diario(hoy=…, solo=…)``, que es lo que hace ``proceso_diario --fecha … --solo …`` en la defensa.
# Las aserciones sobre el pedido buscan SU pedido por su insumo (no cuentan todos los pedidos): así siguen valiendo cuando la sección 16 suma otro.
# Los secretos de las pruebas se inventan en cada corrida.

import secrets
from datetime import timedelta
from io import StringIO

from django.core.management import call_command
from django.test import TestCase
from django.utils import timezone

from compras.models import Pedido
from contabilidad.models import EjercicioContable
from contabilidad.tests.fabricas import PlanDeCuentasMixin
from core.procesos import correr_proceso_diario
from demo import carga
from inventario import alertas as alertas_de_inventario
from inventario.tests.fabricas import ConDatosDeInventario
from iot.servicios import revision
from maestros.models import Alerta

BASE = "ejemplo"


class ProcesosConLosDatosBaseDeLaDemoTests(PlanDeCuentasMixin, ConDatosDeInventario, TestCase):
    """DAT-03 paso 2: lo que cada paso hace con los datos que la carga ya deja."""

    @classmethod
    def setUpTestData(cls):
        cls.hoy = timezone.localdate()
        cls.contexto = carga.Contexto(hoy=cls.hoy, base=BASE, contrasena=secrets.token_urlsafe(12))
        cls.lineas = carga.cargar(cls.contexto)

    def _correr(self, solo, dias=0):
        """Corre UN paso con ``hoy`` corrido ``dias`` días. Devuelve su ``ResumenDePaso`` (falla si el paso lanzó una excepción)."""
        (paso, resumen, error), = correr_proceso_diario(hoy=self.hoy + timedelta(days=dias), solo=solo)
        self.assertIsNone(error, error)
        return resumen

    def _alertas(self, tipo, estado=Alerta.Estado.ACTIVA):
        return Alerta.objects.filter(tipo_alerta=tipo, estado_alerta=estado)

    def _pedido_de_la_solucion(self):
        """El pedido que arma el paso 63: el que lleva la Solución nutritiva A (único en estas pruebas, aunque haya otros pedidos cargados)."""
        return Pedido.objects.get(detalles__insumo_invernadero__insumo__nombre_insumo="Solución nutritiva A")

    # ---- paso 10: el lote de 3 l del fungicida vence en HOY+3 (sección 7) ----

    def test_dat_03_paso_10_hoy_avisa_que_el_fungicida_por_vencer_en_norte(self):
        """Paso 10, regla 3 de CMP-REV-VNC: el lote que vence dentro de ``dias_aviso_vencimiento`` (15) genera una alerta «por vencer» en Norte."""
        resumen = self._correr("revisar_vencimientos")
        self.assertEqual(resumen.creados, 1, resumen)
        alerta = self._alertas(alertas_de_inventario.INSUMO_POR_VENCER).get()
        self.assertEqual(alerta.invernadero.nombre_invernadero, "Norte")
        self.assertFalse(self._alertas(alertas_de_inventario.INSUMO_VENCIDO).exists())

    def test_dat_03_paso_10_es_idempotente_el_mismo_dia(self):
        """Paso 10, contrato de D-56 punto 4: correrlo dos veces el mismo día no duplica la alerta."""
        self._correr("revisar_vencimientos")
        resumen = self._correr("revisar_vencimientos")
        self.assertEqual(resumen.creados, 0, resumen)
        self.assertEqual(self._alertas(alertas_de_inventario.INSUMO_POR_VENCER).count(), 1)

    def test_dat_03_paso_10_el_dia_del_vencimiento_todavia_no_esta_vencido(self):
        """Borde (regla 4: vencido desde el día siguiente): en HOY+3 sigue «por vencer» y no hay alerta «vencido»."""
        self._correr("revisar_vencimientos", dias=3)
        self.assertEqual(self._alertas(alertas_de_inventario.INSUMO_POR_VENCER).count(), 1)
        self.assertFalse(self._alertas(alertas_de_inventario.INSUMO_VENCIDO).exists())

    def test_dat_03_paso_10_al_dia_siguiente_vence_y_resuelve_la_por_vencer(self):
        """Postcondición b: en HOY+4 (después de haber corrido hoy) nace «vencido» y la «por vencer» del mismo lote pasa a «resuelta»."""
        self._correr("revisar_vencimientos")
        resumen = self._correr("revisar_vencimientos", dias=4)
        self.assertEqual((resumen.creados, resumen.resueltos), (1, 1), resumen)
        self.assertEqual(self._alertas(alertas_de_inventario.INSUMO_VENCIDO).count(), 1)
        self.assertFalse(self._alertas(alertas_de_inventario.INSUMO_POR_VENCER).exists())
        self.assertEqual(self._alertas(alertas_de_inventario.INSUMO_POR_VENCER, Alerta.Estado.RESUELTA).count(), 1)

    def test_dat_03_paso_10_con_el_fungicida_vencido_no_aparece_bajo_el_minimo(self):
        """Regla 11: quedan 5 l del otro lote (vence en HOY+120) contra un mínimo de 2, así que no nace «bajo el mínimo» del fungicida."""
        self._correr("revisar_vencimientos", dias=4)
        nombres = [a.descripcion_alerta for a in self._alertas(alertas_de_inventario.INSUMO_BAJO_MINIMO)]
        self.assertFalse([n for n in nombres if "Fungicida" in n], nombres)

    # ---- paso 63: la Solución nutritiva A está en 12 contra un mínimo de 20 (sección 7) ----

    def test_dat_03_paso_63_arma_un_pedido_de_12_l_para_norte_y_ninguno_para_sur(self):
        """CMP-AUT-PED, D-104 punto 3: 20 × 1,2 − 12 = 12 l. Se revisan los dos invernaderos y solo Norte tiene algo bajo el mínimo."""
        resumen = self._correr("generar_pedidos_automaticos")
        self.assertEqual((resumen.procesados, resumen.creados), (2, 1), resumen)
        pedido = self._pedido_de_la_solucion()
        detalle = pedido.detalles.get()
        self.assertEqual(detalle.insumo_invernadero.invernadero.nombre_invernadero, "Norte")
        self.assertEqual(str(detalle.cantidad_detalle), "12.000")
        self.assertEqual(pedido.agronomo.email, self.contexto.correo("agronomo1"))

    def test_dat_03_paso_63_invita_a_proveedor1_y_proveedor3_con_fecha_limite_en_hoy_mas_3(self):
        """Sección 8: los dos proveedores especializados en Nutrientes; ``dias_limite_cotizacion`` = 3."""
        self._correr("generar_pedidos_automaticos")
        pedido = self._pedido_de_la_solucion()
        cuits = sorted(i.proveedor.cuit_proveedor for i in pedido.invitaciones.select_related("proveedor"))
        self.assertEqual(cuits, ["20334445551", "30718889908"])
        self.assertEqual(pedido.fecha_limite_cotizaciones, self.hoy + timedelta(days=3))
        self.assertEqual(pedido.estado_pedido, Pedido.Estado.EN_COTIZACION)

    def test_dat_03_paso_63_es_idempotente_el_mismo_dia(self):
        """El insumo ya está pedido («en cotización»): una segunda corrida no arma otro pedido."""
        self._correr("generar_pedidos_automaticos")
        resumen = self._correr("generar_pedidos_automaticos")
        self.assertEqual(resumen.creados, 0, resumen)
        self.assertEqual(Pedido.objects.filter(detalles__insumo_invernadero__insumo__nombre_insumo="Solución nutritiva A").count(), 1)

    # ---- paso 60: «nadie cotizó» sobre el pedido automático ----

    def test_dat_03_paso_60_el_ultimo_dia_de_la_fecha_limite_el_pedido_sigue_en_cotizacion(self):
        """Borde: el pedido vence cuando ``hoy`` es POSTERIOR a su fecha límite; en HOY+3 (la fecha límite) todavía no."""
        self._correr("generar_pedidos_automaticos")
        self._correr("pedidos_vencidos", dias=3)
        self.assertEqual(self._pedido_de_la_solucion().estado_pedido, Pedido.Estado.EN_COTIZACION)

    def test_dat_03_paso_60_un_dia_despues_sin_cotizaciones_se_cancela_por_nadie_cotizo(self):
        """Paso 60 (D-87 punto 4): en HOY+4 el pedido vencido sin cotizaciones se cancela con la causa «nadie cotizó»."""
        self._correr("generar_pedidos_automaticos")
        self._correr("pedidos_vencidos", dias=4)
        pedido = self._pedido_de_la_solucion()
        self.assertEqual(pedido.estado_pedido, Pedido.Estado.CANCELADO)
        self.assertEqual(pedido.causa_cancelacion, Pedido.Causa.NADIE_COTIZO)

    # ---- paso 5 y paso 33: no tienen nada que hacer con los datos base ----

    def test_dat_03_paso_5_con_el_ejercicio_vigente_no_cambia_nada(self):
        """Paso 5 (CON-ABR-EJE): el ejercicio empezó el día 1 del mes y no venció; «sin cambios» y sigue habiendo uno solo, abierto."""
        resumen = self._correr("abrir_ejercicio")
        self.assertEqual((resumen.procesados, resumen.creados, resumen.detalle), (1, 0, "sin cambios"))
        self.assertEqual(list(EjercicioContable.objects.values_list("estado_ejercicio", flat=True)), [EjercicioContable.Estado.ABIERTO])

    def test_dat_03_paso_33_sin_suministros_con_incumplimientos_no_resuelve_ninguno(self):
        """Paso 33: S-1 y S-2 están vigentes con 0 incumplimientos; la resolución de S-1 de la defensa corre EN LÍNEA al aceptar la solicitud."""
        resumen = self._correr("resolver_suministros")
        self.assertEqual((resumen.procesados, resumen.resueltos), (0, 0))
        self.assertEqual(resumen.detalle, "0 suministros resueltos, 0 descartados, 0 con error")

    # ---- revisión IoT (D-71, D-108) ----

    def test_dat_03_revision_iot_sin_node_red_no_genera_alertas(self):
        """El sistema de Norte nunca se comunicó (``ultima_comunicacion`` y ``ultimo_mensaje_en`` nulos): ni «sin actividad» ni «sin comunicación»."""
        for minutos in (0, 10, 60):
            resumen = revision.revisar(timezone.now() + timedelta(minutes=minutos))
            (sistema,) = resumen.sistemas
            self.assertIsNone(sistema.error)
            self.assertEqual((sistema.alertas_generadas, sistema.alertas_resueltas), (0, 0), minutos)

    def test_dat_03_el_comando_revision_iot_dice_cero_alertas_para_norte(self):
        """El comando de la defensa, sin Node-RED: «Norte: 0 alertas generadas»."""
        salida = StringIO()
        call_command("revision_iot", stdout=salida)
        self.assertIn("Norte: 0 alertas generadas", salida.getvalue())
