# Pruebas de IOT-CNS-MNT · Consultar Mantenimientos y de las lecturas de IOT-PNF-MNT (IOT-08a, paso 2; docs/casos_de_uso/iot/mantenimiento_manual.md, reglas 1 a 6 de IOT-CNS-MNT y
# reglas 4 y 6 de IOT-PNF-MNT; D-111 puntos 4, 6 y 16). Se escribieron ANTES que el servicio (.claude/rules/pruebas.md, «Orden en servicios»).
#
# Servicios que se prueban (iot/servicios/mantenimiento_manual.py, nuevo), tomados del módulo dentro de cada prueba. Ninguno escribe, bloquea ni audita (SEG-14).
#   datos_para_planificar(actor, invernadero_id, equipo_id=None) -> DatosParaPlanificar(invernadero, sistema, tecnico, tecnico_inactivo, equipos, repuestos, tipos, prioridades, hoy, preelegido)
#       ``sistema`` el vigente (o ``None``); ``tecnico`` el del invernadero (o ``None``: extensión 2a); ``equipos`` son ``FilaDeEquipo(equipo, clase, identificador, nombre, estado, sector)``
#       (regla 4); ``repuestos`` son ``FilaDeRepuesto(insumo_invernadero, nombre, unidad, libre)`` (regla 6, el libre a hoy); ``tipos`` y ``prioridades`` son listas ``(valor, texto)``;
#       ``preelegido`` es el ``equipo_id`` pedido si se puede incluir, si no ``None``. Quien solo consulta (el Gerente con un Agrónomo activo), ``PermissionDenied``.
#   propuesta_de_reemplazo(actor, invernadero_id, equipo_ids) -> PropuestaDeReemplazo(repuestos=[(insumo_invernadero_id, Decimal)], sin_repuesto=[equipo, ...])      (regla 6)
#   lista_de_mantenimientos(actor, invernadero_id, estado=None, pagina=1) -> PaginaDeMantenimientos(filas, pagina, paginas, total)                                   (regla 2)
#       ``filas`` son ``FilaDeMantenimiento(orden, equipos, vencida, automatica)``.
#   ficha_de_mantenimiento(actor, orden_id) -> FichaDeMantenimiento(orden, equipos, reservas, alerta, planifico, automatica, vencida, puede_cancelar, puede_concretar)  (reglas 3 y 4)
#       ``puede_concretar`` (IOT-08b): ``True`` solo para el Técnico de la orden, con la cuenta activa y la orden «a realizar».
# Errores: ``PermissionDenied`` (otros roles y cuentas inactivas), ``Http404`` (fuera del alcance de consulta, D-28; el Técnico, una orden que no es suya).
# Las consultas no crecen con la cantidad de filas: se comparan con 1 y con 5 (no se fija un número).

from datetime import timedelta
from decimal import Decimal

from django.core.exceptions import PermissionDenied
from django.db import connection
from django.http import Http404
from django.test import TestCase
from django.test.utils import CaptureQueriesContext
from django.utils import timezone

from core.tests.fabricas import crear_capataz
from inventario.categorias import REPUESTOS_DE_HARDWARE
from inventario.tests import fabricas as fab_inventario
from inventario.tests.fabricas import perezoso
from iot.models import Hardware, SistemaIoT
from iot.tests import fabricas
from iot.tests.test_iot_rsv_cmd_mantenimiento import Escena
from maestros.tests.fabricas import crear_agronomo, crear_invernadero, crear_tecnico
from produccion.models import ReservaInsumo
from produccion.tests.fabricas import orden_suelta

mantenimiento = perezoso("iot.servicios.mantenimiento_manual")


def hoy():
    return timezone.localdate()


def dias(n):
    """Hoy más ``n`` días (negativo: antes)."""
    return hoy() + timedelta(days=n)


class Base(Escena, TestCase):
    """Norte con su Agrónomo (Laura), su Técnico, su sistema, su nodo y un actuador activo; el Gerente. ``Sur`` y el resto se arman en cada prueba."""

    def setUp(self):
        super().setUp()
        self.capataz = crear_capataz("capataz.mnt@infoponia.com")

    def laura_inactiva(self):
        """Norte queda sin Agrónomo activo: lo opera el Gerente (regla 1)."""
        type(self.laura).objects.filter(pk=self.laura.pk).update(is_active=False)

    def sur(self):
        """Otro invernadero con su Agrónomo, su Técnico y su sistema (fuera del alcance de Laura)."""
        self.pedro = crear_agronomo("pedro@infoponia.com")
        self.otro_tecnico = crear_tecnico("otro.tecnico@infoponia.com", nombre="Rosa", apellido="Paz")
        self.sur_inv = crear_invernadero("Sur", agronomo=self.pedro, tecnico=self.otro_tecnico)
        self.sur_sistema = fabricas.sistema(self.sur_inv)
        return self.sur_inv

    def orden(self, equipos=None, **extra):
        return fabricas.mantenimiento_tecnico(self.norte, self.tecnico, equipos or [self.actuador], **extra)

    def repuesto(self, nombre="Relé 5 V", libre=10, categoria=REPUESTOS_DE_HARDWARE, activo=True, habilitado=True, invernadero=None):
        """Un insumo de ``categoria`` con su existencia habilitada en el invernadero y ``libre`` unidades en un lote. Devuelve el ``InsumoInvernadero``."""
        tipo = fab_inventario.categoria_del_sistema(categoria) if categoria == REPUESTOS_DE_HARDWARE else fab_inventario.tipo_de_insumo("Limpieza")
        insumo = fab_inventario.insumo(nombre, tipo=tipo, unidad="unidad", activo=activo)
        if not habilitado:
            return insumo
        existencia = fab_inventario.existencia(insumo, invernadero or self.norte)
        if libre:
            fab_inventario.lote(existencia, libre)
        return existencia

    def consultas(self, llamada):
        """Cuántas consultas hace ``llamada`` (después de una pasada para entrar en calor)."""
        llamada()
        with CaptureQueriesContext(connection) as capturadas:
            llamada()
        return len(capturadas)


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Regla 1 de IOT-CNS-MNT: el alcance
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


class AlcanceDeLaListaTests(Base):
    """Regla 1 de IOT-CNS-MNT: la lista es del Agrónomo (sus invernaderos) y del Gerente (todos); el Técnico no la tiene."""

    def test_regla_1_el_agronomo_a_cargo_ve_la_lista_de_su_invernadero(self):
        self.orden()
        pagina = mantenimiento.lista_de_mantenimientos(self.laura, self.norte.pk)
        self.assertEqual(pagina.total, 1)

    def test_regla_1_el_agronomo_de_otro_invernadero_recibe_404(self):
        self.sur()
        with self.assertRaises(Http404):
            mantenimiento.lista_de_mantenimientos(self.laura, self.sur_inv.pk)

    def test_regla_1_el_gerente_ve_todos_los_invernaderos_aun_con_agronomo_activo(self):
        self.sur()
        self.orden()
        self.assertEqual(mantenimiento.lista_de_mantenimientos(self.gerente, self.norte.pk).total, 1)
        self.assertEqual(mantenimiento.lista_de_mantenimientos(self.gerente, self.sur_inv.pk).total, 0)

    def test_regla_1_el_tecnico_y_otros_roles_no_tienen_la_lista(self):
        for cuenta in (self.tecnico, self.capataz):
            with self.subTest(cuenta=cuenta.email), self.assertRaises(PermissionDenied):
                mantenimiento.lista_de_mantenimientos(cuenta, self.norte.pk)

    def test_regla_1_una_cuenta_inactiva_recibe_permiso_denegado(self):
        self.laura_inactiva()
        self.laura.refresh_from_db()
        with self.assertRaises(PermissionDenied):
            mantenimiento.lista_de_mantenimientos(self.laura, self.norte.pk)

    def test_regla_1_un_invernadero_que_no_existe_da_404(self):
        with self.assertRaises(Http404):
            mantenimiento.lista_de_mantenimientos(self.gerente, 999999)


class AlcanceDeLaFichaTests(Base):
    """Regla 1 de IOT-CNS-MNT: la ficha, además, es del Técnico de la orden (y de nadie más)."""

    def test_regla_1_el_agronomo_a_cargo_y_el_gerente_abren_la_ficha(self):
        orden = self.orden()
        for cuenta in (self.laura, self.gerente):
            with self.subTest(cuenta=cuenta.email):
                self.assertEqual(mantenimiento.ficha_de_mantenimiento(cuenta, orden.pk).orden.pk, orden.pk)

    def test_regla_1_el_agronomo_de_otro_invernadero_recibe_404(self):
        self.sur()
        orden = self.orden()
        with self.assertRaises(Http404):
            mantenimiento.ficha_de_mantenimiento(self.pedro, orden.pk)

    def test_regla_1_el_tecnico_asignado_abre_la_ficha_de_su_orden(self):
        """Ajuste b del estudiante: el Técnico de la orden la abre (el «Ver» del Inicio no da 403)."""
        orden = self.orden()
        self.assertEqual(mantenimiento.ficha_de_mantenimiento(self.tecnico, orden.pk).orden.pk, orden.pk)

    def test_regla_1_otro_tecnico_recibe_404(self):
        self.sur()
        orden = self.orden()
        with self.assertRaises(Http404):
            mantenimiento.ficha_de_mantenimiento(self.otro_tecnico, orden.pk)

    def test_regla_1_el_tecnico_ve_concretar_y_no_cancelar_en_su_ficha(self):
        """Ajuste b (IOT-08b, regla 4 de IOT-CNS-MNT): sin «Cancelar orden» (es de quien opera el IoT), pero sí «Concretar» (el Técnico asignado, con la cuenta activa, una orden «a realizar»)."""
        ficha = mantenimiento.ficha_de_mantenimiento(self.tecnico, self.orden().pk)
        self.assertFalse(ficha.puede_cancelar)
        self.assertTrue(ficha.puede_concretar)

    def test_regla_1_otros_roles_reciben_permiso_denegado(self):
        orden = self.orden()
        with self.assertRaises(PermissionDenied):
            mantenimiento.ficha_de_mantenimiento(self.capataz, orden.pk)

    def test_regla_1_una_orden_que_no_existe_o_no_es_un_mantenimiento_da_404(self):
        siembra = orden_suelta(self.norte, "siembra")
        for orden_id in (999999, siembra.pk):
            with self.subTest(orden_id=orden_id), self.assertRaises(Http404):
                mantenimiento.ficha_de_mantenimiento(self.gerente, orden_id)


class AlcanceDePlanificarTests(Base):
    """Las lecturas de planificar son de quien opera el IoT del invernadero (regla 1 de IOT-PNF-MNT)."""

    def test_regla_1_el_agronomo_a_cargo_las_lee(self):
        self.assertEqual(mantenimiento.datos_para_planificar(self.laura, self.norte.pk).invernadero.pk, self.norte.pk)

    def test_regla_1_el_gerente_las_lee_si_no_hay_agronomo_activo(self):
        self.laura_inactiva()
        self.assertEqual(mantenimiento.datos_para_planificar(self.gerente, self.norte.pk).invernadero.pk, self.norte.pk)

    def test_regla_1_el_gerente_con_agronomo_activo_solo_consulta(self):
        with self.assertRaises(PermissionDenied):
            mantenimiento.datos_para_planificar(self.gerente, self.norte.pk)
        with self.assertRaises(PermissionDenied):
            mantenimiento.propuesta_de_reemplazo(self.gerente, self.norte.pk, [self.actuador.pk])

    def test_regla_1_el_tecnico_recibe_permiso_denegado(self):
        with self.assertRaises(PermissionDenied):
            mantenimiento.datos_para_planificar(self.tecnico, self.norte.pk)

    def test_regla_1_el_agronomo_de_otro_invernadero_recibe_404(self):
        self.sur()
        with self.assertRaises(Http404):
            mantenimiento.datos_para_planificar(self.laura, self.sur_inv.pk)


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Regla 2 de IOT-CNS-MNT: la lista
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


class ListaTests(Base):
    """Regla 2 de IOT-CNS-MNT: primero las «a realizar» (fecha programada, prioridad de alta a baja, número); después las concretadas y canceladas (fecha de resolución, de la más nueva a la más vieja)."""

    def setUp(self):
        super().setUp()
        self.a = self.orden(fecha_programada_orden=dias(3), prioridad_orden="alta")
        self.b = self.orden(fecha_programada_orden=dias(1), prioridad_orden="baja")
        self.c = self.orden(fecha_programada_orden=dias(1), prioridad_orden="alta")
        self.d = self.orden(fecha_programada_orden=dias(1), prioridad_orden="alta")
        self.e = self.orden(estado="concretada", fecha_resolucion_orden=dias(-1))
        self.f = self.orden(estado="cancelada", fecha_resolucion_orden=dias(-3))
        self.g = self.orden(estado="concretada", fecha_resolucion_orden=dias(-2))

    def codigos(self, **filtros):
        return [fila.orden.pk for fila in mantenimiento.lista_de_mantenimientos(self.laura, self.norte.pk, **filtros).filas]

    def test_regla_2_el_orden_de_la_lista(self):
        self.assertEqual(self.codigos(), [o.pk for o in (self.c, self.d, self.b, self.a, self.e, self.g, self.f)])

    def test_regla_2_el_filtro_por_estado(self):
        self.assertEqual(self.codigos(estado="a_realizar"), [o.pk for o in (self.c, self.d, self.b, self.a)])
        self.assertEqual(self.codigos(estado="concretada"), [o.pk for o in (self.e, self.g)])
        self.assertEqual(self.codigos(estado="cancelada"), [self.f.pk])

    def test_regla_2_un_estado_desconocido_o_vacio_no_filtra(self):
        for estado in (None, "", "todas", "inventado"):
            with self.subTest(estado=estado):
                self.assertEqual(len(self.codigos(estado=estado)), 7)

    def test_regla_2_solo_se_listan_las_ordenes_del_invernadero_elegido(self):
        self.sur()
        fabricas.mantenimiento_tecnico(self.sur_inv, self.otro_tecnico, [fabricas.actuador(self.sur_sistema)])
        self.assertEqual(len(self.codigos()), 7)

    def test_regla_2_una_orden_automatica_y_una_planificada_se_distinguen(self):
        """Automática: sin Agrónomo y con alerta. Planificada: con Agrónomo, o sin él pero sin alerta (la planificó el Gerente)."""
        from iot.servicios import alertas_iot

        alerta = alertas_iot.asegurar_alerta_iot(
            self.norte.pk, self.sistema, "iot_comando_fallido", f"hw:{self.actuador.pk}", "norte/extractor · Encender no se ejecutó", hardware=self.actuador
        ).alerta
        automatica = self.orden(alerta=alerta, agronomo=None)
        de_agronomo = self.orden(agronomo=self.laura)
        del_gerente = self.orden(agronomo=None)
        por_pk = {f.orden.pk: f for f in mantenimiento.lista_de_mantenimientos(self.laura, self.norte.pk).filas}
        self.assertTrue(por_pk[automatica.pk].automatica)
        self.assertFalse(por_pk[de_agronomo.pk].automatica)
        self.assertFalse(por_pk[del_gerente.pk].automatica)

    def test_regla_2_una_orden_a_realizar_anterior_a_hoy_es_vencida(self):
        vencida = self.orden(fecha_creacion_orden=dias(-5), fecha_programada_orden=dias(-2))
        concretada_vieja = self.orden(estado="concretada", fecha_creacion_orden=dias(-9), fecha_programada_orden=dias(-8), fecha_resolucion_orden=dias(-1))
        por_pk = {f.orden.pk: f for f in mantenimiento.lista_de_mantenimientos(self.laura, self.norte.pk).filas}
        self.assertTrue(por_pk[vencida.pk].vencida)
        self.assertFalse(por_pk[concretada_vieja.pk].vencida)  # solo las «a realizar» se marcan
        self.assertFalse(por_pk[self.a.pk].vencida)

    def test_regla_2_cada_fila_trae_sus_equipos(self):
        sensor = fabricas.sensor(self.sistema, "norte/temperatura")
        orden = self.orden([self.actuador, sensor])
        fila = next(f for f in mantenimiento.lista_de_mantenimientos(self.laura, self.norte.pk).filas if f.orden.pk == orden.pk)
        self.assertEqual({e.pk for e in fila.equipos}, {self.actuador.pk, sensor.pk})

    def test_regla_2_las_filas_traen_tecnico_y_equipos_sin_consultas_extra(self):
        """La tabla muestra el Técnico y los identificadores de cada orden: leerlos después no hace ninguna consulta más (sin consultas por fila)."""
        self.orden([self.actuador, fabricas.sensor(self.sistema)])
        filas = mantenimiento.lista_de_mantenimientos(self.laura, self.norte.pk).filas
        with self.assertNumQueries(0):
            for fila in filas:
                fila.orden.tecnico.get_full_name()
                [e.identificador_equipo for e in fila.equipos]

    def test_regla_2_la_pagina_es_de_25_y_una_fuera_de_rango_se_acota(self):
        for _ in range(19):  # con las 7 de arriba, 26
            self.orden()
        primera = mantenimiento.lista_de_mantenimientos(self.laura, self.norte.pk, pagina=1)
        segunda = mantenimiento.lista_de_mantenimientos(self.laura, self.norte.pk, pagina=2)
        self.assertEqual((len(primera.filas), primera.paginas, primera.total), (25, 2, 26))
        self.assertEqual((len(segunda.filas), segunda.pagina), (1, 2))
        for pedida, esperada in ((99, 2), (0, 1), (-3, 1), (None, 1)):
            with self.subTest(pedida=pedida):
                self.assertEqual(mantenimiento.lista_de_mantenimientos(self.laura, self.norte.pk, pagina=pedida).pagina, esperada)

    def test_regla_2_una_lista_vacia_tiene_una_pagina(self):
        self.sur()
        pagina = mantenimiento.lista_de_mantenimientos(self.gerente, self.sur_inv.pk)
        self.assertEqual((pagina.filas, pagina.pagina, pagina.paginas, pagina.total), ([], 1, 1, 0))

    def test_regla_2_las_consultas_no_crecen_con_la_cantidad_de_ordenes(self):
        """Una consulta por tabla (con ``prefetch_related``): con 7 órdenes y con 12 hace las mismas."""
        pocas = self.consultas(lambda: mantenimiento.lista_de_mantenimientos(self.laura, self.norte.pk))
        for _ in range(5):
            self.orden([self.actuador, fabricas.sensor(self.sistema)])
        muchas = self.consultas(lambda: mantenimiento.lista_de_mantenimientos(self.laura, self.norte.pk))
        self.assertEqual(pocas, muchas)


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Regla 3 y 4 de IOT-CNS-MNT: la ficha de la orden
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


class FichaTests(Base):
    """Reglas 3 y 4 de IOT-CNS-MNT: todo lo de la lista, más repuestos, alerta, quién la planificó y las acciones."""

    def test_regla_3_trae_la_orden_sus_equipos_y_sus_reservas(self):
        sensor = fabricas.sensor(self.sistema, "norte/temperatura")
        orden = self.orden([self.actuador, sensor])
        existencia = self.repuesto()
        reserva = ReservaInsumo.objects.create(orden=orden, insumo_invernadero=existencia, cantidad_reservada=Decimal("2"))
        ficha = mantenimiento.ficha_de_mantenimiento(self.laura, orden.pk)
        self.assertEqual([e.pk for e in ficha.equipos], sorted([self.actuador.pk, sensor.pk]))
        self.assertEqual([r.pk for r in ficha.reservas], [reserva.pk])
        self.assertEqual(ficha.reservas[0].insumo_invernadero.insumo.nombre_insumo, "Relé 5 V")

    def test_regla_3_una_orden_sin_reservas_las_trae_vacias(self):
        self.assertEqual(mantenimiento.ficha_de_mantenimiento(self.laura, self.orden().pk).reservas, [])

    def test_regla_3_quien_la_planifico_es_el_agronomo(self):
        ficha = mantenimiento.ficha_de_mantenimiento(self.gerente, self.orden(agronomo=self.laura).pk)
        self.assertEqual(ficha.planifico, self.laura.get_full_name() or self.laura.email)
        self.assertFalse(ficha.automatica)

    def test_regla_3_una_orden_automatica_dice_infoponia_y_trae_su_alerta(self):
        from iot.servicios import alertas_iot

        alerta = alertas_iot.asegurar_alerta_iot(
            self.norte.pk, self.sistema, "iot_comando_fallido", f"hw:{self.actuador.pk}", "norte/extractor · Encender no se ejecutó", hardware=self.actuador
        ).alerta
        ficha = mantenimiento.ficha_de_mantenimiento(self.laura, self.orden(agronomo=None, alerta=alerta).pk)
        self.assertEqual(ficha.planifico, "InfoPonia")
        self.assertTrue(ficha.automatica)
        self.assertEqual(ficha.alerta.pk, alerta.pk)

    def test_regla_3_una_orden_planificada_no_tiene_alerta(self):
        self.assertIsNone(mantenimiento.ficha_de_mantenimiento(self.laura, self.orden(agronomo=self.laura).pk).alerta)

    # «Quién la planificó» se decide por la ALERTA y no por el Agrónomo nulo (D-111, punto 2: ``agronomo`` es nulo también cuando planifica el Gerente):
    #   con alerta y sin Agrónomo → «InfoPonia»; sin alerta y sin Agrónomo → el Gerente, leído del registro de auditoría ``planificacion_mantenimiento``; sin dato → «—».

    def alerta_de_falla(self):
        from iot.servicios import alertas_iot

        return alertas_iot.asegurar_alerta_iot(
            self.norte.pk, self.sistema, "iot_comando_fallido", f"hw:{self.actuador.pk}", "norte/extractor · Encender no se ejecutó", hardware=self.actuador
        ).alerta

    def planificada_por(self, usuario, orden):
        """Deja el registro de auditoría de una planificación de ``usuario`` sobre ``orden`` (lo que escribe ``planificar_mantenimiento``)."""
        from core.models import RegistroAuditoria

        RegistroAuditoria.objects.registrar(
            usuario=usuario,
            accion=RegistroAuditoria.Accion.PLANIFICACION_MANTENIMIENTO,
            afectados=[orden],
            detalle={"datos": {"tipo_mantenimiento": "revision"}},
        )

    def test_regla_3_sin_alerta_ni_agronomo_quien_la_planifico_es_el_gerente_de_la_auditoria(self):
        orden = self.orden(agronomo=None)
        self.planificada_por(self.gerente, orden)
        ficha = mantenimiento.ficha_de_mantenimiento(self.laura, orden.pk)
        self.assertEqual(ficha.planifico, self.gerente.get_full_name() or self.gerente.email)
        self.assertFalse(ficha.automatica)

    def test_regla_3_sin_alerta_ni_agronomo_ni_registro_dice_guion(self):
        self.assertEqual(mantenimiento.ficha_de_mantenimiento(self.laura, self.orden(agronomo=None).pk).planifico, "—")

    def test_regla_3_el_registro_de_otra_orden_no_cuenta(self):
        otra = self.orden(agronomo=None)
        self.planificada_por(self.gerente, otra)
        propia = self.orden(agronomo=None)
        self.assertEqual(mantenimiento.ficha_de_mantenimiento(self.laura, propia.pk).planifico, "—")

    def test_regla_3_el_cruce_de_alerta_y_agronomo(self):
        """Cada combinación da su respuesta: (alerta, sin Agrónomo) InfoPonia; (sin alerta, Agrónomo) el Agrónomo; (alerta, Agrónomo) el Agrónomo y no es automática;
        (sin alerta, sin Agrónomo) el Gerente de la auditoría."""
        alerta = self.alerta_de_falla()
        automatica = self.orden(agronomo=None, alerta=alerta)
        de_laura = self.orden(agronomo=self.laura)
        del_gerente = self.orden(agronomo=None)
        self.planificada_por(self.gerente, del_gerente)
        nombre_laura = self.laura.get_full_name() or self.laura.email
        nombre_gerente = self.gerente.get_full_name() or self.gerente.email
        esperado = ((automatica, "InfoPonia", True), (de_laura, nombre_laura, False), (del_gerente, nombre_gerente, False))
        for orden, quien, es_automatica in esperado:
            with self.subTest(orden=orden.codigo):
                ficha = mantenimiento.ficha_de_mantenimiento(self.laura, orden.pk)
                self.assertEqual((ficha.planifico, ficha.automatica), (quien, es_automatica))

    def test_regla_3_la_automatica_manda_aunque_tenga_registro_de_auditoria(self):
        """Con alerta y sin Agrónomo es de InfoPonia: un registro de auditoría de planificación sobre ella no cambia la respuesta."""
        orden = self.orden(agronomo=None, alerta=self.alerta_de_falla())
        self.planificada_por(self.gerente, orden)
        self.assertEqual(mantenimiento.ficha_de_mantenimiento(self.laura, orden.pk).planifico, "InfoPonia")

    def test_regla_3_una_orden_cancelada_trae_su_motivo_y_su_fecha(self):
        ficha = mantenimiento.ficha_de_mantenimiento(self.laura, self.orden(estado="cancelada", fecha_resolucion_orden=dias(-1), motivo_cancelacion="Ya se arregló solo").pk)
        self.assertEqual((ficha.orden.motivo_cancelacion, ficha.orden.fecha_resolucion_orden), ("Ya se arregló solo", dias(-1)))
        self.assertEqual(ficha.orden.estado_orden, "cancelada")

    def test_regla_1_un_tecnico_inactivo_recibe_permiso_denegado(self):
        orden = self.orden()
        type(self.tecnico).objects.filter(pk=self.tecnico.pk).update(is_active=False)
        self.tecnico.refresh_from_db()
        with self.assertRaises(PermissionDenied):
            mantenimiento.ficha_de_mantenimiento(self.tecnico, orden.pk)

    def test_regla_3_una_orden_a_realizar_anterior_a_hoy_es_vencida(self):
        ficha = mantenimiento.ficha_de_mantenimiento(self.laura, self.orden(fecha_creacion_orden=dias(-5), fecha_programada_orden=dias(-1)).pk)
        self.assertTrue(ficha.vencida)

    def test_regla_4_puede_cancelar_quien_opera_una_orden_a_realizar(self):
        ficha = mantenimiento.ficha_de_mantenimiento(self.laura, self.orden().pk)
        self.assertTrue(ficha.puede_cancelar)
        self.assertFalse(ficha.puede_concretar)  # quien opera el IoT no concreta (IOT-08b)

    def test_regla_4_el_gerente_con_agronomo_activo_no_ve_acciones(self):
        ficha = mantenimiento.ficha_de_mantenimiento(self.gerente, self.orden().pk)
        self.assertFalse(ficha.puede_cancelar)
        self.assertFalse(ficha.puede_concretar)

    def test_regla_4_el_gerente_sin_agronomo_activo_cancela(self):
        self.laura_inactiva()
        self.assertTrue(mantenimiento.ficha_de_mantenimiento(self.gerente, self.orden().pk).puede_cancelar)

    def test_regla_4_el_agronomo_de_otro_invernadero_no_llega_a_la_ficha(self):
        self.sur()
        with self.assertRaises(Http404):
            mantenimiento.ficha_de_mantenimiento(self.pedro, self.orden().pk)

    def test_regla_4_una_orden_concretada_o_cancelada_no_se_cancela(self):
        for estado in ("concretada", "cancelada"):
            with self.subTest(estado=estado):
                self.assertFalse(mantenimiento.ficha_de_mantenimiento(self.laura, self.orden(estado=estado).pk).puede_cancelar)


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Regla 4 de IOT-PNF-MNT: los equipos que se pueden incluir
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


class EquiposParaPlanificarTests(Base):
    """Regla 4 de IOT-PNF-MNT: sensores, actuadores y el nodo del sistema en estado «activo» o «fuera de servicio» que no estén en otra orden «a realizar»."""

    def ids(self, **pedido):
        datos = mantenimiento.datos_para_planificar(self.laura, self.norte.pk, **pedido)
        return {fila.equipo.pk for fila in datos.equipos}

    def test_regla_4_ofrece_sensores_actuadores_y_el_nodo(self):
        sensor = fabricas.sensor(self.sistema, "norte/temperatura")
        self.assertEqual(self.ids(), {self.actuador.pk, sensor.pk, self.nodo.pk})

    def test_regla_4_cada_fila_trae_clase_identificador_nombre_estado_y_sector(self):
        sensor = fabricas.sensor(self.sistema, "norte/temperatura", estado="fuera_de_servicio")
        filas = {f.equipo.pk: f for f in mantenimiento.datos_para_planificar(self.laura, self.norte.pk).equipos}
        self.assertEqual((filas[sensor.pk].clase, filas[sensor.pk].identificador, filas[sensor.pk].estado), ("sensor", "norte/temperatura", "fuera_de_servicio"))
        self.assertEqual(filas[sensor.pk].nombre, "Temperatura")
        self.assertIsNone(filas[sensor.pk].sector)
        self.assertEqual((filas[self.actuador.pk].clase, filas[self.actuador.pk].nombre), ("actuador", "Extractor"))
        self.assertEqual((filas[self.nodo.pk].clase, filas[self.nodo.pk].identificador), ("nodo", "Nodo de prueba"))  # el nodo se nombra por su nombre

    def test_regla_4_un_equipo_fuera_de_servicio_se_ofrece(self):
        fuera = fabricas.actuador(self.sistema, self.tipo, "norte/bomba", estado="fuera_de_servicio")
        self.assertIn(fuera.pk, self.ids())

    def test_regla_4_un_equipo_dado_de_baja_no_se_ofrece(self):
        baja = fabricas.sensor(self.sistema, "norte/viejo", estado="inactivo")
        self.assertNotIn(baja.pk, self.ids())

    def test_regla_4_un_equipo_en_otra_orden_a_realizar_no_se_ofrece(self):
        ocupado = fabricas.sensor(self.sistema, "norte/humedad", variable="humedad")
        self.orden([ocupado])
        self.assertNotIn(ocupado.pk, self.ids())
        self.assertIn(self.actuador.pk, self.ids())

    def test_regla_4_una_orden_concretada_o_cancelada_no_ocupa_al_equipo(self):
        for estado in ("concretada", "cancelada"):
            with self.subTest(estado=estado):
                libre = fabricas.sensor(self.sistema)
                self.orden([libre], estado=estado)
                self.assertIn(libre.pk, self.ids())

    def test_regla_4_con_el_sistema_desconectado_tambien_se_ofrecen(self):
        SistemaIoT.objects.filter(pk=self.sistema.pk).update(estado_sistema="desconectado")
        self.assertIn(self.actuador.pk, self.ids())

    def test_regla_4_sin_sistema_vigente_no_hay_equipos(self):
        SistemaIoT.objects.filter(pk=self.sistema.pk).update(estado_sistema="inactivo")
        datos = mantenimiento.datos_para_planificar(self.laura, self.norte.pk)
        self.assertEqual((datos.sistema, datos.equipos), (None, []))

    def test_regla_4_no_ofrece_equipos_de_otro_invernadero(self):
        self.sur()
        ajeno = fabricas.sensor(self.sur_sistema, "sur/temperatura")
        self.assertNotIn(ajeno.pk, self.ids())

    def test_regla_4_el_equipo_pedido_queda_preelegido_si_se_puede_incluir(self):
        datos = mantenimiento.datos_para_planificar(self.laura, self.norte.pk, equipo_id=self.actuador.pk)
        self.assertEqual(datos.preelegido, self.actuador.pk)

    def test_regla_4_el_equipo_pedido_no_se_preelige_si_esta_en_otra_orden_es_ajeno_o_no_existe(self):
        self.sur()
        ocupado = self.actuador
        self.orden([ocupado])
        ajeno = fabricas.sensor(self.sur_sistema, "sur/temperatura")
        for equipo_id in (ocupado.pk, ajeno.pk, 999999):
            with self.subTest(equipo_id=equipo_id):
                self.assertIsNone(mantenimiento.datos_para_planificar(self.laura, self.norte.pk, equipo_id=equipo_id).preelegido)

    def test_regla_4_sin_equipo_pedido_no_hay_preelegido(self):
        self.assertIsNone(mantenimiento.datos_para_planificar(self.laura, self.norte.pk).preelegido)

    def test_ext_2c_si_todos_estan_en_otra_orden_no_queda_ninguno_que_incluir(self):
        """Extensión 2c: la pantalla informa y termina; el servicio lo dice con ``equipos`` vacío (y el sistema vigente: no es el caso «sin sistema»)."""
        sensor = fabricas.sensor(self.sistema, "norte/temperatura")
        self.orden([self.actuador, sensor, self.nodo])
        datos = mantenimiento.datos_para_planificar(self.laura, self.norte.pk)
        self.assertEqual(datos.equipos, [])
        self.assertEqual(datos.sistema.pk, self.sistema.pk)

    def test_regla_4_los_equipos_salen_agrupados_por_clase_y_por_identificador(self):
        """Nodo central, sensores y actuadores, cada grupo por identificador: así la pantalla los agrupa sin reordenar."""
        fabricas.sensor(self.sistema, "norte/z-humedad", variable="humedad")
        fabricas.sensor(self.sistema, "norte/a-temperatura")
        fabricas.actuador(self.sistema, self.tipo, "norte/a-bomba")
        filas = mantenimiento.datos_para_planificar(self.laura, self.norte.pk).equipos
        self.assertEqual(
            [(f.clase, f.identificador) for f in filas],
            [("nodo", "Nodo de prueba"), ("sensor", "norte/a-temperatura"), ("sensor", "norte/z-humedad"), ("actuador", "norte/a-bomba"), ("actuador", "norte/extractor")],
        )

    def test_regla_4_las_consultas_no_crecen_con_la_cantidad_de_equipos(self):
        """Con 1 sensor y con 5: las mismas consultas (sin consultas por fila)."""
        fabricas.sensor(self.sistema)
        pocas = self.consultas(lambda: mantenimiento.datos_para_planificar(self.laura, self.norte.pk))
        for _ in range(4):
            fabricas.sensor(self.sistema)
        muchas = self.consultas(lambda: mantenimiento.datos_para_planificar(self.laura, self.norte.pk))
        self.assertEqual(pocas, muchas)


class TecnicoYListasFijasTests(Base):
    """Extensiones 2a y 2b y las listas fijas de la pantalla (pasos 1 y 2 del flujo)."""

    def test_ext_2a_sin_tecnico_asignado_no_hay_tecnico(self):
        type(self.norte).objects.filter(pk=self.norte.pk).update(tecnico=None)
        datos = mantenimiento.datos_para_planificar(self.laura, self.norte.pk)
        self.assertIsNone(datos.tecnico)

    def test_ext_2b_con_la_cuenta_del_tecnico_inactiva_se_avisa(self):
        type(self.tecnico).objects.filter(pk=self.tecnico.pk).update(is_active=False)
        datos = mantenimiento.datos_para_planificar(self.laura, self.norte.pk)
        self.assertEqual(datos.tecnico.pk, self.tecnico.pk)
        self.assertTrue(datos.tecnico_inactivo)

    def test_ext_2b_con_la_cuenta_activa_no_hay_aviso(self):
        self.assertFalse(mantenimiento.datos_para_planificar(self.laura, self.norte.pk).tecnico_inactivo)

    def test_regla_2_los_tipos_y_las_prioridades_son_los_del_modelo(self):
        datos = mantenimiento.datos_para_planificar(self.laura, self.norte.pk)
        self.assertEqual([v for v, _ in datos.tipos], ["revision", "reparacion", "calibracion", "reemplazo", "mantenimiento_general"])
        self.assertEqual([t for _, t in datos.tipos], ["Revisión", "Reparación", "Calibración", "Reemplazo", "Mantenimiento general"])
        self.assertEqual([v for v, _ in datos.prioridades], ["alta", "media", "baja"])
        self.assertEqual(datos.hoy, hoy())


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Regla 6 de IOT-PNF-MNT: los repuestos
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


class RepuestosParaPlanificarTests(Base):
    """Regla 6 de IOT-PNF-MNT: insumos de la categoría «Repuestos de hardware», habilitados y activos en el invernadero, con su stock libre a hoy."""

    def repuestos(self):
        return {f.insumo_invernadero.pk: f for f in mantenimiento.datos_para_planificar(self.laura, self.norte.pk).repuestos}

    def test_regla_6_ofrece_un_repuesto_habilitado_con_su_libre(self):
        relé = self.repuesto("Relé 5 V", libre=10)
        fila = self.repuestos()[relé.pk]
        self.assertEqual((fila.nombre, fila.unidad, fila.libre), ("Relé 5 V", "unidad", Decimal("10")))

    def test_regla_6_el_libre_descuenta_las_reservas_activas(self):
        relé = self.repuesto(libre=10)
        ReservaInsumo.objects.create(orden=self.orden(), insumo_invernadero=relé, cantidad_reservada=Decimal("4"))
        self.assertEqual(self.repuestos()[relé.pk].libre, Decimal("6"))

    def test_regla_6_un_repuesto_sin_stock_se_ofrece_con_libre_cero(self):
        sin_stock = self.repuesto("Fusible", libre=0)
        self.assertEqual(self.repuestos()[sin_stock.pk].libre, Decimal("0"))

    def test_regla_6_no_ofrece_insumos_de_otra_categoria(self):
        otra = self.repuesto("Detergente", categoria="limpieza")
        self.assertNotIn(otra.pk, self.repuestos())

    def test_regla_6_no_ofrece_un_insumo_que_no_esta_habilitado_en_el_invernadero(self):
        self.repuesto("Sin habilitar", habilitado=False)
        self.assertEqual(self.repuestos(), {})

    def test_regla_6_no_ofrece_una_existencia_inactiva_ni_un_insumo_inactivo(self):
        inactivo = self.repuesto("Insumo inactivo", activo=False)
        existencia_inactiva = self.repuesto("Existencia inactiva")
        type(existencia_inactiva).objects.filter(pk=existencia_inactiva.pk).update(estado_insumo_invernadero="inactivo")
        self.assertNotIn(inactivo.pk, self.repuestos())
        self.assertNotIn(existencia_inactiva.pk, self.repuestos())

    def test_regla_6_no_ofrece_repuestos_de_otro_invernadero(self):
        self.sur()
        ajeno = self.repuesto("De Sur", invernadero=self.sur_inv)
        self.assertNotIn(ajeno.pk, self.repuestos())

    def test_regla_6_los_repuestos_salen_por_nombre(self):
        self.repuesto("Sensor de repuesto")
        self.repuesto("Bomba")
        nombres = [f.nombre for f in mantenimiento.datos_para_planificar(self.laura, self.norte.pk).repuestos]
        self.assertEqual(nombres, ["Bomba", "Sensor de repuesto"])

    def test_regla_6_las_consultas_no_crecen_con_la_cantidad_de_repuestos(self):
        self.repuesto("Uno")
        pocas = self.consultas(lambda: mantenimiento.datos_para_planificar(self.laura, self.norte.pk))
        for n in range(4):
            self.repuesto(f"Otro {n}")
        muchas = self.consultas(lambda: mantenimiento.datos_para_planificar(self.laura, self.norte.pk))
        self.assertEqual(pocas, muchas)


class PropuestaDeReemplazoTests(Base):
    """Regla 6 de IOT-PNF-MNT: en un reemplazo, una unidad del insumo de cada equipo (R072); solo los habilitados y activos; el resto se avisa."""

    def equipos(self, n=2):
        return [fabricas.sensor(self.sistema, f"norte/s{i}") for i in range(n)]

    def con_insumo(self, equipos, existencia):
        Hardware.objects.filter(pk__in=[e.pk for e in equipos]).update(insumo=existencia.insumo)

    def test_regla_6_dos_equipos_del_mismo_insumo_suman_dos_unidades(self):
        equipos = self.equipos(2)
        relé = self.repuesto("Relé")
        self.con_insumo(equipos, relé)
        propuesta = mantenimiento.propuesta_de_reemplazo(self.laura, self.norte.pk, [e.pk for e in equipos])
        self.assertEqual(propuesta.repuestos, [(relé.pk, Decimal("2"))])
        self.assertEqual(propuesta.sin_repuesto, [])

    def test_regla_6_dos_equipos_de_insumos_distintos_dan_una_unidad_de_cada_uno(self):
        a, b = self.equipos(2)
        uno, otro = self.repuesto("Uno"), self.repuesto("Otro")
        self.con_insumo([a], uno)
        self.con_insumo([b], otro)
        propuesta = mantenimiento.propuesta_de_reemplazo(self.laura, self.norte.pk, [a.pk, b.pk])
        self.assertEqual(sorted(propuesta.repuestos), sorted([(uno.pk, Decimal("1")), (otro.pk, Decimal("1"))]))

    def test_regla_6_un_equipo_cuyo_insumo_no_esta_habilitado_va_a_sin_repuesto(self):
        habilitado, sin_habilitar = self.equipos(2)
        relé = self.repuesto("Relé")
        self.con_insumo([habilitado], relé)
        propuesta = mantenimiento.propuesta_de_reemplazo(self.laura, self.norte.pk, [habilitado.pk, sin_habilitar.pk])
        self.assertEqual(propuesta.repuestos, [(relé.pk, Decimal("1"))])
        self.assertEqual([e.pk for e in propuesta.sin_repuesto], [sin_habilitar.pk])

    def test_regla_6_un_insumo_con_la_existencia_inactiva_va_a_sin_repuesto(self):
        (equipo,) = self.equipos(1)
        relé = self.repuesto("Relé")
        self.con_insumo([equipo], relé)
        type(relé).objects.filter(pk=relé.pk).update(estado_insumo_invernadero="inactivo")
        propuesta = mantenimiento.propuesta_de_reemplazo(self.laura, self.norte.pk, [equipo.pk])
        self.assertEqual((propuesta.repuestos, [e.pk for e in propuesta.sin_repuesto]), ([], [equipo.pk]))

    def test_regla_6_sin_equipos_la_propuesta_es_vacia(self):
        propuesta = mantenimiento.propuesta_de_reemplazo(self.laura, self.norte.pk, [])
        self.assertEqual((propuesta.repuestos, propuesta.sin_repuesto), ([], []))

    def test_regla_6_ignora_equipos_de_otro_invernadero_o_que_no_existen(self):
        self.sur()
        ajeno = fabricas.sensor(self.sur_sistema, "sur/temperatura")
        propuesta = mantenimiento.propuesta_de_reemplazo(self.laura, self.norte.pk, [ajeno.pk, 999999])
        self.assertEqual((propuesta.repuestos, propuesta.sin_repuesto), ([], []))

    def test_regla_6_las_consultas_no_crecen_con_la_cantidad_de_equipos(self):
        uno = self.equipos(1)
        pocas = self.consultas(lambda: mantenimiento.propuesta_de_reemplazo(self.laura, self.norte.pk, [e.pk for e in uno]))
        cinco = uno + [fabricas.sensor(self.sistema, f"norte/m{i}") for i in range(4)]
        muchas = self.consultas(lambda: mantenimiento.propuesta_de_reemplazo(self.laura, self.norte.pk, [e.pk for e in cinco]))
        self.assertEqual(pocas, muchas)


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Las pantallas de IOT-CNS-MNT (paso 5): la pestaña «Mantenimiento», la ficha de la orden y «Cancelar orden» desde la ficha
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

import re  # noqa: E402

from django.urls import reverse  # noqa: E402

from core.models import Notificacion  # noqa: E402
from iot.servicios import alertas_iot  # noqa: E402
from maestros.servicios import alertas as api_alertas  # noqa: E402

HTMX = {"HX-Request": "true"}
CODIGOS_INTERNOS = re.compile(r"\b(?:IOT|PRD|COM|CMP|CON|MAE|USR|UI|INV|PROD|AUD|NOT)-[A-Z0-9]{2,}\b|\bD-\d{2,3}\b|\bR\d{3}\b")
MOTIVO = "Ya no hace falta la revisión"


class VistasBase(Base):
    """Norte con Laura y su Técnico; entra Laura. Ayudas para las rutas y el HTML."""

    def setUp(self):
        super().setUp()
        self.client.force_login(self.laura)

    def url(self, nombre, *args, **consulta):
        ruta = reverse(f"iot:{nombre}", args=args)
        return f"{ruta}?" + "&".join(f"{k}={v}" for k, v in consulta.items()) if consulta else ruta

    def como(self, usuario):
        self.client.force_login(usuario)

    def lista(self, **consulta):
        return self.client.get(self.url("mantenimientos", invernadero=consulta.pop("invernadero", self.norte.pk), **consulta))

    def html(self, respuesta):
        return respuesta.content.decode()

    def planificada(self, **extra):
        return self.orden(agronomo=self.laura, **extra)

    def automatica(self, **extra):
        alerta = alertas_iot.asegurar_alerta_iot(
            self.norte.pk, self.sistema, "iot_comando_fallido", f"hw:{self.actuador.pk}", "norte/extractor · Encender no se ejecutó", hardware=self.actuador
        ).alerta
        return self.orden(agronomo=None, alerta=alerta, **extra)


class IotCnsMntVistaTests(VistasBase):
    """IOT-CNS-MNT: la lista, la ficha y la cancelación desde la ficha, con el cliente de prueba (el navegador real va en la «Verificación a mano»)."""

    # ---- permisos y alcance de cada URL ----

    def test_regla_1_la_lista_es_del_agronomo_y_del_gerente(self):
        for cuenta in (self.laura, self.gerente):
            with self.subTest(cuenta=cuenta.email):
                self.como(cuenta)
                self.assertEqual(self.lista().status_code, 200)

    def test_regla_1_el_tecnico_y_el_capataz_no_tienen_la_lista_y_sin_sesion_pide_ingresar(self):
        for cuenta in (self.tecnico, self.capataz):
            with self.subTest(cuenta=cuenta.email):
                self.como(cuenta)
                self.assertEqual(self.lista().status_code, 403)
        self.client.logout()
        self.assertEqual(self.lista().status_code, 302)

    def test_regla_1_el_agronomo_de_otro_invernadero_recibe_404_y_la_lista_solo_acepta_get(self):
        self.sur()
        self.assertEqual(self.lista(invernadero=self.sur_inv.pk).status_code, 404)
        self.assertEqual(self.client.post(self.url("mantenimientos")).status_code, 405)

    def test_regla_1_la_ficha_es_del_agronomo_el_gerente_y_el_tecnico_de_la_orden(self):
        orden = self.planificada()
        for cuenta in (self.laura, self.gerente, self.tecnico):
            with self.subTest(cuenta=cuenta.email):
                self.como(cuenta)
                self.assertEqual(self.client.get(self.url("mantenimiento_ficha", orden.pk)).status_code, 200)

    def test_regla_1_otro_tecnico_y_otro_agronomo_reciben_404_y_el_capataz_403(self):
        self.sur()
        orden = self.planificada()
        for cuenta, codigo in ((self.otro_tecnico, 404), (self.pedro, 404), (self.capataz, 403)):
            with self.subTest(cuenta=cuenta.email):
                self.como(cuenta)
                self.assertEqual(self.client.get(self.url("mantenimiento_ficha", orden.pk)).status_code, codigo)

    def test_regla_1_una_orden_que_no_existe_da_404(self):
        self.assertEqual(self.client.get(self.url("mantenimiento_ficha", 999999)).status_code, 404)

    # ---- la lista ----

    def test_regla_2_la_lista_muestra_las_columnas_y_el_origen_de_cada_orden(self):
        planificada, automatica = self.planificada(), self.automatica()
        html = self.html(self.lista())
        for texto in ("Código", "Tipo", "Equipos", "Prioridad", "Programada", "Técnico", "Estado", "Origen", planificada.codigo, automatica.codigo, "Tomás Quiroga", "norte/extractor", "A realizar"):
            self.assertIn(texto, html)
        self.assertEqual((html.count("Planificada"), html.count("Automática")), (1, 1))

    def test_regla_2_el_codigo_enlaza_a_la_ficha_y_una_vencida_se_marca(self):
        vencida = self.planificada(fecha_creacion_orden=dias(-6), fecha_programada_orden=dias(-3))
        html = self.html(self.lista())
        self.assertIn(f'href="{self.url("mantenimiento_ficha", vencida.pk)}"', html)
        self.assertIn("Vencida", html)

    def test_regla_2_cada_celda_de_datos_lleva_su_rotulo_para_el_celular(self):
        """UI-05: la tabla se apila en el celular; cada celda trae el «data-rotulo» de su encabezado."""
        self.planificada()
        html = self.html(self.lista())
        self.assertIn("tabla-apilable", html)
        self.assertEqual(len(re.findall(r'<td data-rotulo="', html)), 8)

    def test_regla_2_sin_ordenes_la_lista_lo_dice(self):
        self.assertIn("Todavía no hay órdenes de mantenimiento en este invernadero.", self.html(self.lista()))

    def test_regla_2_el_filtro_por_estado_marca_la_vista_activa_y_filtra(self):
        a_realizar, cancelada = self.planificada(), self.planificada(estado="cancelada")
        html = self.html(self.lista(estado="cancelada"))
        self.assertIn(cancelada.codigo, html)
        self.assertNotIn(a_realizar.codigo, html)
        self.assertEqual(len(re.findall(r'<a class="chip"[^>]*aria-current="page"[^>]*>Canceladas</a>', html)), 1)
        self.assertEqual(len(re.findall(r'<a class="chip"[^>]*aria-current="page"[^>]*>Todas</a>', self.html(self.lista()))), 1)
        self.assertNotIn("aria-pressed", html)

    def test_regla_2_un_filtro_sin_ordenes_dice_cual_es(self):
        self.assertIn("No hay órdenes con este estado en el invernadero.", self.html(self.lista(estado="concretada")))

    def test_regla_2_con_htmx_el_filtro_y_la_pagina_reemplazan_solo_la_tabla(self):
        self.planificada()
        respuesta = self.client.get(self.url("mantenimientos", invernadero=self.norte.pk, estado="a_realizar"), headers=HTMX)
        html = self.html(respuesta)
        self.assertNotIn("<html", html)
        self.assertIn("<table", html)

    def test_regla_2_la_paginacion_conserva_el_filtro_y_una_pagina_mal_escrita_no_rompe(self):
        for _ in range(26):
            self.planificada()
        primera = self.html(self.lista(estado="a_realizar"))
        self.assertIn("Página 1 de 2", primera)
        self.assertIn("estado=a_realizar&amp;pagina=2", primera)
        self.assertIn("Página 2 de 2", self.html(self.lista(estado="a_realizar", pagina=2)))
        for pagina in ("abc", "-1", "0", "9999"):
            with self.subTest(pagina=pagina):
                self.assertEqual(self.lista(pagina=pagina).status_code, 200)

    def test_regla_4_planificar_solo_lo_ve_quien_opera_el_invernadero(self):
        """El Agrónomo a cargo lo ve; el Gerente con un Agrónomo activo no, y se le avisa que solo consulta; el Gerente sin Agrónomo activo, sí (D-30: ningún botón lleva a un 403)."""
        self.assertContains(self.lista(), "Planificar mantenimiento")
        self.como(self.gerente)
        con_agronomo = self.lista()
        self.assertNotContains(con_agronomo, "Planificar mantenimiento")
        self.assertContains(con_agronomo, "lo consulta")
        self.laura_inactiva()
        self.assertContains(self.lista(), "Planificar mantenimiento")

    # ---- la ficha de la orden ----

    def test_regla_3_la_ficha_muestra_todo_de_la_orden(self):
        relé = self.repuesto("Relé 5 V")
        orden = self.planificada(tipo_mantenimiento="reemplazo", descripcion_orden="El relé se quemó")
        ReservaInsumo.objects.create(orden=orden, insumo_invernadero=relé, cantidad_reservada=Decimal("2"))
        html = self.html(self.client.get(self.url("mantenimiento_ficha", orden.pk)))
        for texto in (orden.codigo, "Reemplazo", "Alta", "Tomás Quiroga", "El relé se quemó", "norte/extractor", "Relé 5 V", "2 unidad", "Orden planificada", self.laura.get_full_name()):
            self.assertIn(texto, html)

    def test_regla_3_una_automatica_dice_infoponia_y_enlaza_a_su_alerta(self):
        orden = self.automatica()
        html = self.html(self.client.get(self.url("mantenimiento_ficha", orden.pk)))
        self.assertIn("InfoPonia", html)
        self.assertIn(f'href="{reverse("alertas:detalle", args=[orden.alerta_id])}"', html)

    def test_regla_3_una_cancelada_muestra_su_motivo_y_su_fecha_y_no_se_cancela(self):
        orden = self.planificada(estado="cancelada", motivo_cancelacion="Cambió el plan")
        html = self.html(self.client.get(self.url("mantenimiento_ficha", orden.pk)))
        self.assertIn("Cambió el plan", html)
        self.assertNotIn("Cancelar orden", html)

    def test_regla_4_cancelar_orden_lo_ve_quien_opera_y_si_esta_a_realizar(self):
        orden = self.planificada()
        self.assertContains(self.client.get(self.url("mantenimiento_ficha", orden.pk)), "Cancelar orden")
        self.como(self.gerente)  # con un Agrónomo activo
        self.assertNotContains(self.client.get(self.url("mantenimiento_ficha", orden.pk)), "Cancelar orden")
        self.laura_inactiva()
        self.assertContains(self.client.get(self.url("mantenimiento_ficha", orden.pk)), "Cancelar orden")

    def test_regla_1_la_ficha_del_tecnico_tiene_concretar_y_no_cancelar_ni_el_marco_del_iot(self):
        """Ajuste b del estudiante: el Técnico de la orden la abre; sin «Cancelar orden», sin las pestañas del IoT y con la vuelta al Inicio. IOT-08b (regla 4 de IOT-CNS-MNT): con «Concretar» (antes, «ni Concretar»)."""
        orden = self.planificada()
        self.como(self.tecnico)
        html = self.html(self.client.get(self.url("mantenimiento_ficha", orden.pk)))
        for ausente in ("Cancelar orden", 'aria-label="Secciones de IoT"', "Volver a Mantenimiento"):
            self.assertNotIn(ausente, html)
        self.assertIn(">Concretar</a>", html)
        self.assertIn("Volver al inicio", html)
        self.assertIn(orden.codigo, html)

    def test_regla_1_el_ver_del_inicio_del_tecnico_lleva_a_su_ficha_sin_403(self):
        orden = self.planificada()
        self.como(self.tecnico)
        inicio = self.html(self.client.get(reverse("core:inicio")))
        enlace = re.search(r'href="(/iot/mantenimientos/\d+/)"', inicio).group(1)
        self.assertEqual(enlace, self.url("mantenimiento_ficha", orden.pk))
        self.assertEqual(self.client.get(enlace).status_code, 200)

    def test_regla_3_los_equipos_de_la_ficha_enlazan_a_su_ficha_salvo_para_el_tecnico(self):
        orden = self.planificada()
        enlace = f'href="{self.url("hardware_ficha", self.actuador.pk)}"'
        self.assertIn(enlace, self.html(self.client.get(self.url("mantenimiento_ficha", orden.pk))))
        self.como(self.tecnico)
        self.assertNotIn(enlace, self.html(self.client.get(self.url("mantenimiento_ficha", orden.pk))))

    # ---- cancelar desde la ficha de la orden (PROD-CNL-ORD para un mantenimiento; enmienda del punto 1 de D-79) ----

    def cancelar(self, orden, motivo=MOTIVO, **extra):
        return self.client.post(self.url("mantenimiento_cancelar", orden.pk), {"motivo": motivo}, **extra)

    def test_ext_8_cancelar_desde_la_ficha_cancela_avisa_y_vuelve_a_la_ficha_de_la_orden(self):
        """El flujo completo sin HTMX y con HTMX: redirige a la ficha de la orden, avisa, la orden queda cancelada y el equipo conserva su estado."""
        for cabeceras in ({}, HTMX):
            with self.subTest(htmx=bool(cabeceras)):
                orden = self.planificada()
                respuesta = self.cancelar(orden, headers=cabeceras, follow=True)
                self.assertRedirects(respuesta, self.url("mantenimiento_ficha", orden.pk))
                self.assertContains(respuesta, f"{orden.codigo} cancelada.")
                self.assertContains(respuesta, MOTIVO)
                orden.refresh_from_db()
                self.assertEqual(orden.estado_orden, "cancelada")
        self.assertEqual(Notificacion.objects.filter(destinatario=self.tecnico, titulo__endswith="cancelada").count(), 2)

    def test_ext_8_una_planificada_cancela_su_mensaje_dice_que_los_equipos_conservan_su_estado(self):
        respuesta = self.cancelar(self.planificada(), follow=True)
        self.assertContains(respuesta, "Los equipos conservan su estado")
        self.assertNotContains(respuesta, "sigue activa")

    def test_ext_8_una_automatica_cancela_su_mensaje_dice_que_la_alerta_sigue_activa(self):
        self.assertContains(self.cancelar(self.automatica(), follow=True), "la alerta «comando fallido» sigue activa")

    def test_regla_4_la_ventana_de_una_planificada_no_dice_que_la_alerta_sigue_activa(self):
        """Pedido del estudiante: una orden planificada, sin alerta, no muestra el aviso de la alerta."""
        ventana = self.html(self.client.get(self.url("mantenimiento_cancelar", self.planificada().pk), headers=HTMX))
        self.assertIn("Cancelar la orden", ventana)
        self.assertNotIn("sigue activa", ventana)
        self.assertIn("Los equipos conservan su estado", ventana)

    def test_regla_4_la_ventana_de_una_automatica_con_la_alerta_activa_si_lo_dice(self):
        ventana = self.html(self.client.get(self.url("mantenimiento_cancelar", self.automatica().pk), headers=HTMX))
        self.assertIn("La alerta «comando fallido» sigue activa", ventana)

    def test_regla_4_la_ventana_de_una_automatica_con_la_alerta_ya_resuelta_no_lo_dice(self):
        orden = self.automatica()
        api_alertas.resolver_alerta_de_estado(self.norte.pk, "iot_comando_fallido", f"hw:{self.actuador.pk}")
        ventana = self.html(self.client.get(self.url("mantenimiento_cancelar", orden.pk), headers=HTMX))
        self.assertNotIn("sigue activa", ventana)

    def test_ext_8_con_htmx_la_ventana_es_un_fragmento_y_sin_javascript_es_la_ficha_con_la_ventana_abierta(self):
        orden = self.planificada()
        fragmento = self.html(self.client.get(self.url("mantenimiento_cancelar", orden.pk), headers=HTMX))
        self.assertNotIn("<html", fragmento)
        self.assertIn(f'action="{self.url("mantenimiento_cancelar", orden.pk)}"', fragmento)
        pagina = self.html(self.client.get(self.url("mantenimiento_cancelar", orden.pk)))
        self.assertIn("<html", pagina)
        self.assertIn("Cancelar la orden", pagina)
        self.assertIn(f'href="{self.url("mantenimiento_ficha", orden.pk)}" data-cerrar-ventana', pagina)

    def test_ext_6a_un_motivo_vacio_o_largo_vuelve_a_la_ventana_con_el_error_y_lo_escrito(self):
        orden = self.planificada()
        vacio = self.cancelar(orden, motivo="  ")
        self.assertContains(vacio, "Indicá el motivo de la cancelación.")
        largo = self.cancelar(orden, motivo="x" * 301)
        self.assertContains(largo, "El motivo no puede pasar de 300 caracteres.")
        self.assertContains(largo, "x" * 301)
        orden.refresh_from_db()
        self.assertEqual(orden.estado_orden, "a_realizar")

    def test_ext_8a_una_orden_que_ya_no_esta_a_realizar_vuelve_a_la_ficha_con_el_aviso(self):
        orden = self.planificada()
        self.cancelar(orden)
        abrir = self.client.get(self.url("mantenimiento_cancelar", orden.pk), follow=True)
        self.assertRedirects(abrir, self.url("mantenimiento_ficha", orden.pk))
        self.assertContains(abrir, "La orden ya no está a realizar: otra operación la canceló.")

    def test_regla_1_quien_solo_consulta_recibe_403_por_la_direccion_escrita_a_mano(self):
        orden = self.planificada()
        self.como(self.gerente)  # con un Agrónomo activo
        self.assertEqual(self.client.get(self.url("mantenimiento_cancelar", orden.pk)).status_code, 403)
        self.assertEqual(self.cancelar(orden).status_code, 403)
        orden.refresh_from_db()
        self.assertEqual(orden.estado_orden, "a_realizar")

    def test_regla_1_el_tecnico_no_puede_cancelar_ni_por_la_direccion_escrita_a_mano(self):
        orden = self.planificada()
        self.como(self.tecnico)
        self.assertEqual(self.client.get(self.url("mantenimiento_cancelar", orden.pk)).status_code, 403)
        self.assertEqual(self.cancelar(orden).status_code, 403)

    def test_regla_1_otro_agronomo_recibe_404_al_cancelar(self):
        self.sur()
        orden = self.planificada()
        self.como(self.pedro)
        self.assertEqual(self.client.get(self.url("mantenimiento_cancelar", orden.pk)).status_code, 404)

    # ---- la ficha del equipo (regla 5 de IOT-CNS-MNT) ----

    def ficha_del_equipo(self, equipo=None):
        return self.client.get(self.url("hardware_ficha", (equipo or self.actuador).pk))

    def test_regla_5_el_codigo_de_la_ficha_del_equipo_enlaza_a_la_ficha_de_la_orden(self):
        orden = self.planificada()
        self.assertContains(self.ficha_del_equipo(), f'href="{self.url("mantenimiento_ficha", orden.pk)}"')

    def test_regla_5_planificar_aparece_si_el_equipo_se_puede_incluir_y_lleva_el_equipo(self):
        respuesta = self.ficha_del_equipo()
        self.assertContains(respuesta, "Planificar mantenimiento")
        self.assertContains(respuesta, f"mantenimientos/planificar/?invernadero={self.norte.pk}&amp;equipo={self.actuador.pk}")

    def test_regla_5_planificar_no_aparece_con_una_orden_a_realizar_ni_con_el_equipo_dado_de_baja_ni_para_quien_solo_consulta(self):
        self.assertContains(self.ficha_del_equipo(), "Planificar mantenimiento")
        self.planificada()
        self.assertNotContains(self.ficha_del_equipo(), "Planificar mantenimiento")  # ya está en una orden a realizar
        baja = fabricas.sensor(self.sistema, "norte/viejo", estado="inactivo")
        self.assertNotContains(self.ficha_del_equipo(baja), "Planificar mantenimiento")
        libre = fabricas.sensor(self.sistema, "norte/humedad", variable="humedad")
        self.como(self.gerente)  # con un Agrónomo activo: solo consulta
        self.assertNotContains(self.ficha_del_equipo(libre), "Planificar mantenimiento")

    def test_regla_5_la_ficha_del_equipo_no_hace_consultas_de_mas_con_el_boton(self):
        """El botón sale de las órdenes que la ficha ya trae: con 1 y con 6 órdenes canceladas del equipo, las mismas consultas."""
        self.orden(estado="cancelada")
        pocas = self.consultas(lambda: self.ficha_del_equipo())
        for _ in range(5):
            self.orden(estado="cancelada")
        muchas = self.consultas(lambda: self.ficha_del_equipo())
        self.assertEqual(pocas, muchas)

    # ---- textos (D-109) ----

    def test_d109_ninguna_pantalla_nombra_tareas_ni_casos_de_uso_ni_decisiones(self):
        orden = self.planificada()
        automatica = self.automatica()
        paginas = [
            self.lista(),
            self.client.get(self.url("mantenimiento_ficha", orden.pk)),
            self.client.get(self.url("mantenimiento_ficha", automatica.pk)),
            self.client.get(self.url("mantenimiento_cancelar", orden.pk), headers=HTMX),
        ]
        for pagina in paginas:
            texto = re.sub(r"<(script|style)\b.*?</\1>|<[^>]+>", " ", self.html(pagina), flags=re.S)
            self.assertEqual(CODIGOS_INTERNOS.findall(texto), [])
