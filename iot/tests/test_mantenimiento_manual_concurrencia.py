# Pruebas de concurrencia de IOT-PNF-MNT (IOT-08a, paso 4; docs/casos_de_uso/iot/mantenimiento_manual.md; docs/patrones/bloqueos.md, «IoT: mantenimiento manual»; D-111 puntos 4 y 6): (a) dos planificaciones a la
# vez con el mismo equipo, (b) dos que reservan el último stock libre del mismo repuesto y (c) planificar y cancelar otra orden a la vez, sin *deadlock*. Dos hilos, dos conexiones, el orden fijado con ``primera``
# (core/tests/concurrencia.py). ``TransactionTestCase``: su ``flush`` vacía todas las tablas al terminar, así que cada prueba vuelve a asegurar los datos en ``setUp`` (docs/patrones/datos_de_migracion.md).
#
# Orden de bloqueo de planificar (igual que cancelar, con los repuestos después): cuentas (actor y Técnico) → invernadero → sistema → equipos → repuestos (``TipoInsumo`` → ``Insumo`` → ``InsumoInvernadero``).
# Las pruebas son por RESULTADO (quién gana y quién recibe qué código): ``separar`` clasifica cualquier otra excepción, como un ``DeadlockDetected``, en «otros» y cada prueba exige que esté vacío. NO hay prueba con barrera
# del orden de los repuestos respecto del invernadero: se probó invirtiéndolo a propósito en ``planificar_mantenimiento`` y las ocho siguieron pasando, porque las cuentas del actor se bloquean antes en las dos operaciones y
# las serializan (el mismo caso que el traspaso de IOT-07). Ese orden queda garantizado por la lectura del código y por ``docs/patrones/bloqueos.md``.

from datetime import datetime, timedelta
from datetime import timezone as zona
from decimal import Decimal

from django.core.cache import cache
from django.test import TransactionTestCase, tag
from django.utils import timezone

from core.models import Notificacion, RegistroAuditoria
from core.tests.concurrencia import codigos, correr_a_la_vez, separar
from core.tests.fabricas import crear_gerente
from inventario.categorias import REPUESTOS_DE_HARDWARE
from inventario.tests import fabricas as fab_inventario
from iot.models import MantenimientoTecnico, NodoCentral
from iot.servicios import mantenimiento, mantenimiento_manual
from iot.tests import fabricas
from maestros.servicios import configuracion
from maestros.tests.fabricas import crear_agronomo, crear_invernadero_con_geografia_propia, crear_tecnico
from produccion.models import ReservaInsumo

AHORA = datetime(2026, 11, 23, 15, 0, tzinfo=zona.utc)
MOTIVO = "Ya no hace falta."


@tag("concurrencia")
class IotPnfMntConcurrenciaTests(fabricas.ConCatalogoIot, TransactionTestCase):
    """Planificar a la vez con otra planificación y con una cancelación."""

    def setUp(self):
        cache.clear()
        fabricas.asegurar_datos_de_iot()
        from maestros.tests.fabricas import asegurar_datos_de_maestros

        asegurar_datos_de_maestros()
        self.enterContext(fabricas.con_iot_registrado())
        configuracion.obtener()
        self.gerente = crear_gerente()
        self.laura = crear_agronomo("laura@infoponia.com")
        self.tecnico = crear_tecnico("tecnico@infoponia.com", nombre="Tomás", apellido="Quiroga")
        self.norte = crear_invernadero_con_geografia_propia("Norte", agronomo=self.laura, tecnico=self.tecnico)
        self.sistema = fabricas.sistema(self.norte)
        NodoCentral.objects.filter(sistema=self.sistema).update(ultima_comunicacion=AHORA - timedelta(seconds=30))
        self.tipo = fabricas.tipo_actuador("Extractor")
        self.actuador = fabricas.actuador(self.sistema, self.tipo, "norte/extractor", ultimo_mensaje_en=AHORA - timedelta(hours=1))
        self.sensor = fabricas.sensor(self.sistema, "norte/temperatura")
        self.otro_sensor = fabricas.sensor(self.sistema, "norte/humedad", variable="humedad")

    # ---- ayudas ----

    def repuesto(self, libre):
        """Un repuesto de «Repuestos de hardware» habilitado en Norte con ``libre`` unidades."""
        insumo = fab_inventario.insumo("Relé 5 V", tipo=fab_inventario.categoria_del_sistema(REPUESTOS_DE_HARDWARE), unidad="unidad")
        existencia = fab_inventario.existencia(insumo, self.norte)
        fab_inventario.lote(existencia, libre)
        return existencia

    def planificar(self, equipos, repuestos=(), descripcion="Revisión programada"):
        datos = mantenimiento_manual.DatosDeMantenimiento(
            invernadero_id=self.norte.pk,
            equipo_ids=[e.pk for e in equipos],
            tipo="reparacion",
            prioridad="media",
            fecha_programada=timezone.localdate() + timedelta(days=3),  # la de hoy, no la de ``AHORA``: planificar no admite fechas pasadas
            descripcion=descripcion,
            repuestos=list(repuestos),
        )
        return lambda: mantenimiento_manual.planificar_mantenimiento(self.laura, datos)

    def cancelar(self, orden):
        return lambda: mantenimiento.cancelar_mantenimiento(self.laura, orden.pk, MOTIVO)

    def a_realizar(self):
        return MantenimientoTecnico.objects.filter(estado_orden="a_realizar")

    def registros(self):
        return RegistroAuditoria.objects.filter(accion="planificacion_mantenimiento").count()

    # ---- (a) dos planificaciones a la vez con el mismo equipo ----

    def test_regla_4_dos_planificaciones_con_el_mismo_equipo_una_sola_orden(self):
        """Un equipo está en una sola orden «a realizar» (D-111, punto 4): gana la primera; la segunda, que no vio la orden de la primera (todavía no estaba confirmada), la ve después de bloquear y recibe
        ``equipo_en_otra_orden``. Una orden, una reserva de estado, un registro de auditoría y un aviso."""
        resultados = correr_a_la_vez(self.planificar([self.actuador]), self.planificar([self.actuador, self.sensor]), primera="a")
        exitos, rechazos, otros = separar(resultados)
        self.assertEqual((len(exitos), len(rechazos), otros), (1, 1, []))
        self.assertEqual(codigos(rechazos[0]), ["equipo_en_otra_orden"])
        self.assertEqual(self.a_realizar().count(), 1)
        self.assertEqual(self.registros(), 1)
        self.assertEqual(Notificacion.objects.filter(destinatario=self.tecnico).count(), 1)

    def test_regla_4_dos_planificaciones_con_el_mismo_equipo_al_reves_tambien_una_sola(self):
        """Lo mismo con el orden invertido: gana la segunda función y la otra recibe el rechazo (nunca dos órdenes «a realizar» del mismo equipo)."""
        resultados = correr_a_la_vez(self.planificar([self.actuador]), self.planificar([self.actuador]), primera="b")
        exitos, rechazos, otros = separar(resultados)
        self.assertEqual((len(exitos), len(rechazos), otros), (1, 1, []))
        self.assertEqual(codigos(rechazos[0]), ["equipo_en_otra_orden"])
        self.assertEqual(self.a_realizar().count(), 1)

    def test_regla_4_dos_planificaciones_de_equipos_distintos_se_hacen_las_dos(self):
        """Equipos distintos no se rechazan entre sí: se serializan por el invernadero y terminan las dos."""
        resultados = correr_a_la_vez(self.planificar([self.actuador]), self.planificar([self.sensor]), primera="a")
        exitos, rechazos, otros = separar(resultados)
        self.assertEqual((len(exitos), len(rechazos), otros), (2, 0, []))
        self.assertEqual(self.a_realizar().count(), 2)
        self.assertEqual(self.registros(), 2)

    # ---- (b) dos planificaciones que reservan el último stock libre ----

    def test_regla_6_dos_planificaciones_sobre_el_ultimo_stock_una_pasa_y_la_otra_recibe_stock_insuficiente(self):
        """Regla 6 y extensión 7a: hay 5 libres y las dos piden 5 con equipos distintos. Gana la primera; la segunda, que antes veía los 5 libres, los ve reservados después de bloquear y recibe
        ``stock_insuficiente`` (nunca se reserva más que el libre). Una reserva, una orden, un aviso."""
        relé = self.repuesto(libre=5)
        resultados = correr_a_la_vez(self.planificar([self.actuador], [(relé.pk, "5")]), self.planificar([self.sensor], [(relé.pk, "5")]), primera="a")
        exitos, rechazos, otros = separar(resultados)
        self.assertEqual((len(exitos), len(rechazos), otros), (1, 1, []))
        self.assertEqual(codigos(rechazos[0]), ["stock_insuficiente"])
        self.assertEqual(self.a_realizar().count(), 1)
        reserva = ReservaInsumo.objects.get()
        self.assertEqual((reserva.cantidad_reservada, reserva.estado), (Decimal("5"), "activa"))
        self.assertEqual(self.registros(), 1)
        self.assertEqual(Notificacion.objects.filter(destinatario=self.tecnico).count(), 1)

    def test_regla_6_dos_planificaciones_que_alcanzan_juntas_reservan_las_dos(self):
        """Con 10 libres y 5 cada una, las dos pasan y la suma reservada no supera lo libre."""
        relé = self.repuesto(libre=10)
        resultados = correr_a_la_vez(self.planificar([self.actuador], [(relé.pk, "5")]), self.planificar([self.sensor], [(relé.pk, "5")]), primera="b")
        exitos, rechazos, otros = separar(resultados)
        self.assertEqual((len(exitos), len(rechazos), otros), (2, 0, []))
        self.assertEqual(sum(r.cantidad_reservada for r in ReservaInsumo.objects.all()), Decimal("10"))

    # ---- (c) planificar y cancelar otra orden a la vez ----

    def test_d111_planificar_un_equipo_mientras_se_cancela_su_orden_anterior_no_se_traba(self):
        """El equipo estaba en la orden X. Mientras X se cancela (sin confirmar todavía), planificar el mismo equipo ve que sigue en X y recibe ``equipo_en_otra_orden``: sin *deadlock* ni 500. La
        cancelación termina y la orden nueva no se creó."""
        anterior = fabricas.mantenimiento_tecnico(self.norte, self.tecnico, [self.actuador])
        resultados = correr_a_la_vez(self.cancelar(anterior), self.planificar([self.actuador]), primera="a")
        exitos, rechazos, otros = separar(resultados)
        self.assertEqual((len(exitos), len(rechazos), otros), (1, 1, []))
        self.assertEqual(codigos(rechazos[0]), ["equipo_en_otra_orden"])
        self.assertEqual(MantenimientoTecnico.objects.get(pk=anterior.pk).estado_orden, "cancelada")
        self.assertEqual(self.registros(), 0)
