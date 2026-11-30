# Pruebas de concurrencia de IOT-PNF-MNT (IOT-08a, paso 4) y de IOT-CNC-MNT (IOT-08b, paso 4: ``IotCncMntConcurrenciaTests``, al final); docs/casos_de_uso/iot/mantenimiento_manual.md; docs/patrones/bloqueos.md, «IoT: mantenimiento manual»; D-111 puntos 4 y 6): (a) dos planificaciones a la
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
from django.db import transaction
from django.db.utils import OperationalError
from django.test import TransactionTestCase, tag
from django.utils import timezone

from contabilidad.models import AsientoContable, EjercicioContable
from contabilidad.servicios import asientos
from contabilidad.tests.fabricas import asegurar_plan_de_cuentas, ejercicio_abierto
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
from produccion.models import Consumo, ReservaInsumo
from produccion.servicios import reservas as reservas_de_produccion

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



# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# IOT-CNC-MNT (IOT-08b, paso 4): concretar a la vez con otra concreción y con una cancelación, y el orden de bloqueo con el ejercicio
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Orden de bloqueo de concretar (docs/patrones/bloqueos.md, «IoT: mantenimiento manual»): cuentas (el Técnico y los responsables) → invernadero → sistema y equipos → repuestos y sus lotes → la orden y sus
# reservas → AL FINAL el ejercicio contable (lo bloquea ``registrar_asiento_automatico``). Las pruebas son por RESULTADO: ``separar`` deja en «otros» cualquier excepción que no sea un rechazo de negocio
# (un ``DeadlockDetected``, por ejemplo) y cada prueba exige que esté vacío, salvo la del orden invertido, que lo exige no vacío.


@tag("concurrencia")
class IotCncMntConcurrenciaTests(fabricas.ConCatalogoIot, TransactionTestCase):
    """Concretar a la vez con otra concreción (de otra orden) y con la cancelación de la misma orden, y el orden de bloqueo respecto del ejercicio."""

    def setUp(self):
        cache.clear()
        fabricas.asegurar_datos_de_iot()
        from maestros.tests.fabricas import asegurar_datos_de_maestros

        asegurar_datos_de_maestros()
        asegurar_plan_de_cuentas()  # el ``flush`` de la prueba anterior vació el plan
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
        self.ejercicio = ejercicio_abierto()
        insumo = fab_inventario.insumo("Relé 5 V", tipo=fab_inventario.categoria_del_sistema(REPUESTOS_DE_HARDWARE), unidad="unidad")
        self.rele = fab_inventario.existencia(insumo, self.norte, precio="10.00")
        fab_inventario.lote(self.rele, 50)

    # ---- ayudas ----

    def orden(self, equipo, con_reserva=False):
        """Una orden «a realizar» del equipo; con ``con_reserva``, con una reserva de 2 relés (se crea dentro de una transacción: la función de núcleo la exige)."""
        orden = fabricas.mantenimiento_tecnico(self.norte, self.tecnico, [equipo], agronomo=self.laura, tipo_mantenimiento="reparacion", descripcion_orden="Revisión")
        reserva = None
        if con_reserva:
            with transaction.atomic():
                reserva = reservas_de_produccion.reservar(orden, self.rele, Decimal("2"), timezone.localdate())
        return orden, reserva

    def concretar(self, orden, reserva=None):
        """La concreción del Técnico: lo reservado se usa entero y, sin reserva, se declara un relé usado."""
        datos = mantenimiento_manual.DatosDeConcrecion(
            fecha=timezone.localdate(),
            trabajo="Cambié el relé",
            resultados={e.pk: "funcionando" for e in orden.hardware.all()},
            usados={reserva.pk: reserva.cantidad_reservada} if reserva else {},
            agregados=[] if reserva else [(self.rele.pk, Decimal("1"))],
        )
        return lambda: mantenimiento_manual.concretar_mantenimiento(self.tecnico, orden.pk, datos)

    def cancelar(self, orden):
        return lambda: mantenimiento.cancelar_mantenimiento(self.laura, orden.pk, MOTIVO)

    def numeros(self):
        return sorted(AsientoContable.objects.filter(ejercicio=self.ejercicio).values_list("numero_asiento", flat=True))

    # ---- (a) dos concreciones con repuestos a la vez ----

    def test_post_g_dos_concreciones_con_repuestos_toman_numeros_de_asiento_distintos_y_sin_hueco(self):
        """Dos concreciones con repuestos de órdenes distintas, a la vez: se serializan y asientan con los números 1 y 2 (H8), sin hueco ni repetido; cada una con su consumo y su asiento."""
        primera, segunda = self.orden(self.actuador)[0], self.orden(self.sensor)[0]
        resultados = correr_a_la_vez(self.concretar(primera), self.concretar(segunda), primera="a")
        exitos, rechazos, otros = separar(resultados)
        self.assertEqual((len(exitos), len(rechazos), otros), (2, 0, []))
        self.assertEqual(self.numeros(), [1, 2])
        self.assertEqual((Consumo.objects.count(), AsientoContable.objects.count()), (2, 2))
        self.assertEqual(MantenimientoTecnico.objects.filter(estado_orden="concretada").count(), 2)
        self.assertEqual(RegistroAuditoria.objects.filter(accion="concrecion_mantenimiento").count(), 2)

    def test_post_g_dos_concreciones_a_la_vez_con_la_otra_primera_tambien_terminan_las_dos(self):
        """Lo mismo con la segunda función detenida primero: el resultado no depende de cuál llegue antes."""
        primera, segunda = self.orden(self.actuador, con_reserva=True), self.orden(self.sensor, con_reserva=True)
        resultados = correr_a_la_vez(self.concretar(*primera), self.concretar(*segunda), primera="b")
        exitos, rechazos, otros = separar(resultados)
        self.assertEqual((len(exitos), len(rechazos), otros), (2, 0, []))
        self.assertEqual(self.numeros(), [1, 2])
        self.assertFalse(ReservaInsumo.objects.filter(estado="activa").exists())

    def test_regla_d86_con_la_primera_detenida_justo_antes_de_bloquear_el_ejercicio_la_otra_espera_y_termina_sin_deadlock(self):
        """La concreción A se detiene justo ANTES de bloquear el ejercicio, con el invernadero, los equipos y los repuestos ya tomados; la B, del mismo invernadero, espera esas filas (no el ejercicio) y termina después: sin
        *deadlock*, con los números 1 y 2."""
        primera, segunda = self.orden(self.actuador)[0], self.orden(self.sensor)[0]
        resultados = correr_a_la_vez(self.concretar(primera), self.concretar(segunda), primera="a", detener_antes_de=(asientos, "_bloquear_ejercicio"))
        exitos, rechazos, otros = separar(resultados)
        self.assertEqual((len(exitos), len(rechazos), otros), (2, 0, []))
        self.assertEqual(self.numeros(), [1, 2])

    # ---- (b) concretar y cancelar la misma orden a la vez ----

    def _una_sola_gana(self, orden, reserva, primera_funcion, segunda_funcion, primera, gana_concretar):
        resultados = correr_a_la_vez(primera_funcion, segunda_funcion, primera=primera)
        exitos, rechazos, otros = separar(resultados)
        self.assertEqual((len(exitos), len(rechazos), otros), (1, 1, []))
        self.assertEqual(codigos(rechazos[0]), ["orden_no_pendiente"])
        orden = MantenimientoTecnico.objects.get(pk=orden.pk)
        if gana_concretar:
            self.assertEqual(orden.estado_orden, "concretada")
            self.assertEqual((Consumo.objects.count(), AsientoContable.objects.count(), ReservaInsumo.objects.get(pk=reserva.pk).estado), (1, 1, "consumida"))
            self.assertEqual(RegistroAuditoria.objects.filter(accion="cancelacion_orden").count(), 0)
        else:
            self.assertEqual(orden.estado_orden, "cancelada")
            self.assertEqual((Consumo.objects.count(), AsientoContable.objects.count(), ReservaInsumo.objects.get(pk=reserva.pk).estado), (0, 0, "cancelada"))
            self.assertIsNone(orden.registro_bitacora_id)
            self.assertEqual(RegistroAuditoria.objects.filter(accion="concrecion_mantenimiento").count(), 0)

    def test_garantia_concretar_y_cancelar_la_misma_orden_a_la_vez_gana_la_concrecion_y_la_cancelacion_se_rechaza(self):
        """Garantía mínima («una orden se concreta una sola vez»): con la concreción primera, la cancelación ve la orden concretada después de bloquear y recibe ``orden_no_pendiente``."""
        orden, reserva = self.orden(self.actuador, con_reserva=True)
        self._una_sola_gana(orden, reserva, self.concretar(orden, reserva), self.cancelar(orden), "a", gana_concretar=True)

    def test_garantia_concretar_y_cancelar_la_misma_orden_a_la_vez_gana_la_cancelacion_y_la_concrecion_se_rechaza(self):
        """Con la cancelación primera, la concreción ve la orden cancelada después de bloquear y recibe ``orden_no_pendiente``: no queda bitácora, consumo, asiento ni cambio de estado."""
        orden, reserva = self.orden(self.actuador, con_reserva=True)
        self._una_sola_gana(orden, reserva, self.cancelar(orden), self.concretar(orden, reserva), "a", gana_concretar=False)

    # ---- (c) el orden de bloqueo respecto del ejercicio ----

    def test_regla_d86_tomar_el_ejercicio_antes_que_las_filas_del_iot_hace_deadlock_con_concretar(self):
        """La prueba que rompe el orden (``docs/patrones/asientos.md``, sección 4): la concreción A se detiene justo antes del ejercicio, con sus filas del IoT tomadas; la B toma el ejercicio PRIMERO y después las filas
        del IoT (el orden prohibido) y, al esperar las de A mientras A espera el ejercicio, la base detecta un *deadlock* y aborta a una. Demuestra el choque que el orden «el ejercicio, último» evita. SÍ discrimina (verificado el 29/11/2026 invirtiendo a propósito el orden en ``concretar_mantenimiento``, con el ejercicio bloqueado antes que las cuentas: esta
        prueba fue la única que falló, porque sin las filas del IoT tomadas por A ya no hay *deadlock*; las demás de esta clase siguieron pasando). Lo que NO discrimina es el orden de las filas del IoT entre sí (cuentas, invernadero,
        equipos, repuestos): las cuentas se bloquean primero en todas las operaciones y las serializan, como en IOT-08a (tema 11 de ``docs/temas_abiertos.md``); eso queda garantizado por el código y por ``docs/patrones/bloqueos.md``."""
        orden_a, orden_b = self.orden(self.actuador)[0], self.orden(self.sensor)[0]

        def ejercicio_primero():
            with transaction.atomic():
                EjercicioContable.objects.select_for_update(no_key=True).get(pk=self.ejercicio.pk)
                return mantenimiento.cancelar_mantenimiento(self.laura, orden_b.pk, MOTIVO)

        resultados = correr_a_la_vez(self.concretar(orden_a), ejercicio_primero, primera="a", detener_antes_de=(asientos, "_bloquear_ejercicio"))
        exitos, rechazos, otros = separar(resultados)
        self.assertEqual(len(otros), 1, resultados)
        self.assertIsInstance(otros[0], OperationalError)
        self.assertIn("deadlock", str(otros[0]).lower())
        self.assertEqual(len(exitos), 1)
