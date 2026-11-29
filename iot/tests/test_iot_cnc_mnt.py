# Pruebas de IOT-CNC-MNT · Concretar Mantenimiento Técnico (IOT-08b, paso 3; docs/casos_de_uso/iot/mantenimiento_manual.md, «IOT-CNC-MNT» y «Servicios»; D-111 puntos 9 a 14 y 17; D-68 punto 2; D-92; D-102).
# Se escribieron ANTES que el servicio (.claude/rules/pruebas.md, «Orden en servicios»). Las pantallas (``IotCncMntVistaTests``) se suman en el paso 6.
#
# Servicios que se prueban (iot/servicios/mantenimiento_manual.py), tomados del módulo dentro de cada prueba:
#   DatosDeConcrecion(fecha, trabajo, resultados, usados, agregados, estados_vistos=None)
#       ``fecha`` es una fecha o un texto ISO; ``resultados = {equipo_id: "funcionando" | "sin_reparar"}``; ``usados = {reserva_id: cantidad}``; ``agregados = [(insumo_invernadero_id, cantidad)]``.
#       ``estados_vistos = {equipo_id: estado}`` (opcional) es el estado de cada equipo que mostró el resumen: SOLO se compara con el de ahora (extensión 7b); ``None`` es «no vino» y no se compara.
#       ``DatosDeConcrecion.desde_post(post)`` lo arma del formulario (``resultado_<id>``, ``estado_<id>``, ``reserva``/``usado`` y ``agregado_insumo``/``agregado_cantidad`` como listas paralelas):
#       nunca lanza (ni ``IndexError``): lo que no cierra llega al servicio y se rechaza con su código.
#   datos_para_concretar(actor, orden_id) -> DatosParaConcretar(orden, equipos, reservas, agregables, hoy, fecha_minima, propuesta)
#       ``equipos`` son ``FilaDeEquipo`` (con ``equipo``, ``clase``, ``identificador``, ``nombre``, ``estado`` y ``sector``), ``reservas`` las ``ReservaInsumo`` «activas» de la orden y ``agregables`` los
#       ``FilaDeRepuesto`` (``insumo_invernadero``, ``nombre``, ``unidad``, ``libre``) habilitados y activos de «Repuestos de hardware» que NO están reservados en la orden y que tienen al menos un lote.
#   resumir_concrecion(actor, orden_id, datos) -> ResumenDeConcrecion(orden, fecha, trabajo, activados, siguen_activos, sin_reparar, nodo, repuestos, avisos)
#       ``activados``, ``siguen_activos`` y ``sin_reparar`` son listas de equipos (el nodo va aparte, en ``nodo``: no cambia de estado); ``repuestos`` son ``LineaDeUso`` con ``nombre``, ``unidad``, ``reservado``,
#       ``usado``, ``devuelto`` y ``faltante``; ``avisos`` son textos (5b).
#   concretar_mantenimiento(actor, orden_id, datos) -> ResultadoConcrecion(orden, bitacora, consumos, asientos, activados, sin_reparar)
# Errores: ``PermissionDenied`` (otros roles y cuentas inactivas, también la que se inactivó entre el resumen y la confirmación), ``Http404`` (``datos_para_concretar``: una orden de otro Técnico o inexistente),
#   ``ValidationError``: de campo y todos juntos (UI-06): ``fecha`` (``fecha_invalida``), ``trabajo`` (``trabajo_obligatorio``, ``trabajo_largo``), ``resultados`` (``resultado_incompleto``, ``comando_pendiente``),
#   ``usados`` (``cantidad_invalida``, ``repuesto_sin_stock_registrado``) y ``agregados`` (``cantidad_invalida``, ``repuesto_repetido``, ``repuesto_invalido``, ``repuesto_sin_stock_registrado``);
#   generales: ``orden_no_pendiente`` y ``orden_de_otro`` (extensión 1a: «Esta orden ya no está a tu cargo para concretar: {motivo}.»), ``ordenes_cambiaron`` (las reservas no son las del resumen),
#   ``equipos_cambiaron`` (7b). ``contabilidad_no_iniciada`` (``ErrorContable``) NO se atrapa (7a).
# Auditoría (D-36): UN registro ``concrecion_mantenimiento``; afectados la orden, la bitácora, los consumos, las reservas, los equipos que cambiaron, las alertas resueltas y los asientos; ``datos``:
#   ``fecha_del_trabajo`` (dd/mm/aaaa), ``trabajo_realizado``, ``equipos_funcionando`` y ``equipos_sin_reparar`` (referencias), ``repuestos_usados`` (una línea de texto por repuesto; NO ``repuestos``, que ya
#   significa «Repuestos reservados»), ``alertas_resueltas`` (si hubo); ``cambios``: ``estado``, ``fecha_resolucion_orden`` y, si cambió alguno, ``estado_hardware``.

import datetime
from decimal import Decimal
from unittest import mock

from django.core.exceptions import NON_FIELD_ERRORS, PermissionDenied
from django.http import Http404, QueryDict
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from contabilidad import cuentas
from contabilidad.errores import ErrorContable
from contabilidad.models import AsientoContable, EjercicioContable
from contabilidad.tests.fabricas import PlanDeCuentasMixin, ejercicio_abierto, iniciar_contabilidad_para_pruebas, verificar_invariantes_contables
from core.models import Notificacion, RegistroAuditoria
from inventario.categorias import REPUESTOS_DE_HARDWARE
from inventario.models import LoteInsumo
from inventario.servicios import stock
from inventario.tests import fabricas as fab_inventario
from iot.models import Comando, Hardware, MantenimientoTecnico
from iot.tests import fabricas
from iot.tests.test_iot_cns_mnt import Base, dias, hoy, mantenimiento
from maestros.models import Alerta
from maestros.servicios import alertas as api_alertas
from maestros.tests.fabricas import codigos_de, crear_sector, error_de
from produccion.models import Bitacora, Consumo, ReservaInsumo
from produccion.servicios import reservas as reservas_de_produccion

FUNCIONANDO, SIN_REPARAR = "funcionando", "sin_reparar"


class IotCncMntBase(PlanDeCuentasMixin, Base):
    """La escena de IOT-08a (Norte, Laura, el Técnico, el sistema, el nodo y el extractor activo) con el comando de la escena cancelado y la contabilidad iniciada hoy."""

    CON_EJERCICIO = True

    def setUp(self):
        super().setUp()
        self.comando_pendiente(False)
        self.sensor = fabricas.sensor(self.sistema, "norte/temperatura")
        self.ejercicio = iniciar_contabilidad_para_pruebas() if self.CON_EJERCICIO else None

    # ---- la escena ----

    def comando_pendiente(self, pendiente=True):
        """El comando de la escena queda pendiente (sin ``resuelto_en``) o cancelado (con él)."""
        if pendiente:
            Comando.objects.filter(pk=self.comando.pk).update(estado_comando="pendiente", resuelto_en=None)
        else:
            Comando.objects.filter(pk=self.comando.pk).update(estado_comando="cancelado", resuelto_en=timezone.now())

    def repuesto_con_unidad(self, nombre, unidad, precio, libre):
        """Un repuesto de «Repuestos de hardware» en Norte con una unidad y un precio de referencia dados, con ``libre`` en un lote."""
        insumo = fab_inventario.insumo(nombre, tipo=fab_inventario.categoria_del_sistema(REPUESTOS_DE_HARDWARE), unidad=unidad)
        existencia = fab_inventario.existencia(insumo, self.norte, precio=precio)
        if libre:
            fab_inventario.lote(existencia, libre)
        return existencia

    def orden_manual(self, equipos=None, repuestos=(), **extra):
        """Una orden planificada «a realizar» (reparación) con sus reservas ``[(existencia, cantidad)]``; las reservas quedan en ``self.reservas``."""
        extra.setdefault("agronomo", self.laura)
        extra.setdefault("tipo_mantenimiento", "reparacion")
        extra.setdefault("descripcion_orden", "El extractor hace ruido")
        orden = self.orden(equipos, **extra)
        self.reservas = [reservas_de_produccion.reservar(orden, existencia, Decimal(str(cantidad)), hoy()) for existencia, cantidad in repuestos]
        return orden

    def datos(self, orden, **cambios):
        """Lo que mandaría el formulario con todo bien: hoy, «funcionando» en cada equipo y lo reservado como usado."""
        usados = {r.pk: r.cantidad_reservada for r in ReservaInsumo.objects.filter(orden_id=orden.pk, estado="activa")}
        base = dict(fecha=hoy(), trabajo="Cambié el relé del extractor", resultados={e.pk: FUNCIONANDO for e in orden.hardware.all()}, usados=usados, agregados=[])
        return mantenimiento.DatosDeConcrecion(**(base | cambios))

    def concretar(self, orden, actor=None, **cambios):
        return mantenimiento.concretar_mantenimiento(actor or self.tecnico, orden.pk, self.datos(orden, **cambios))

    def resumir(self, orden, actor=None, **cambios):
        return mantenimiento.resumir_concrecion(actor or self.tecnico, orden.pk, self.datos(orden, **cambios))

    # ---- lo que se mira ----

    def estado(self, equipo):
        return Hardware.objects.get(pk=equipo.pk).estado_hardware

    def stock_de(self, existencia):
        return stock.stock_actual_de([existencia.pk])[existencia.pk]

    def consumos(self, orden):
        return list(Consumo.objects.filter(orden_id=orden.pk).order_by("pk"))

    def registro(self):
        return RegistroAuditoria.objects.filter(accion="concrecion_mantenimiento").latest("pk")

    def alerta_de_falla(self, equipo, tipo="iot_dispositivo_en_falla"):
        """Una alerta activa de falla del equipo (el extractor ya está «fuera de servicio» si la prueba lo pide)."""
        return api_alertas.asegurar_alerta_de_estado(self.norte.pk, tipo, f"hw:{equipo.pk}", "Falla de prueba")

    def fuera_de_servicio(self, *equipos):
        for equipo in equipos:
            Hardware.objects.filter(pk=equipo.pk).update(estado_hardware="fuera_de_servicio")

    def sin_rastro(self, orden, reservas=None):
        """Todo o nada: la orden sigue «a realizar» y no quedó bitácora, consumo, movimiento, reserva cerrada, asiento, registro de auditoría ni aviso."""
        orden = MantenimientoTecnico.objects.get(pk=orden.pk)
        self.assertEqual(orden.estado_orden, "a_realizar")
        self.assertIsNone(orden.fecha_resolucion_orden)
        self.assertIsNone(orden.registro_bitacora_id)
        self.assertFalse(Bitacora.objects.filter(tipo_evento="mantenimiento").exists())
        self.assertFalse(Consumo.objects.filter(orden_id=orden.pk).exists())
        self.assertEqual(ReservaInsumo.objects.filter(orden_id=orden.pk, estado="activa").count(), len(self.reservas if reservas is None else reservas))
        self.assertFalse(ReservaInsumo.objects.filter(orden_id=orden.pk).exclude(estado="activa").exists())
        self.assertFalse(AsientoContable.objects.exists())
        self.assertFalse(RegistroAuditoria.objects.filter(accion="concrecion_mantenimiento").exists())
        self.assertFalse(Notificacion.objects.filter(destinatario__in=[self.laura, self.gerente]).exists())


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Lo que arma el formulario
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


class IotCncMntDatosDelFormularioTests(IotCncMntBase):
    """``DatosDeConcrecion.desde_post`` y la robustez de la entrada: ningún formulario armado a mano da ``IndexError`` ni 500; todo termina en un ``ValidationError`` con código."""

    def post(self, orden, pares):
        """El ``QueryDict`` de un formulario: ``pares`` es una lista de ``(clave, valor)``; se agregan los resultados «funcionando» de los equipos de la orden salvo ``sin_resultados``."""
        post = QueryDict(mutable=True)
        for equipo in orden.hardware.all():
            post[f"resultado_{equipo.pk}"] = FUNCIONANDO
        post["fecha"] = f"{hoy():%Y-%m-%d}"
        post["trabajo"] = "Cambié el relé"
        for clave, valor in pares:
            post.appendlist(clave, valor)
        return mantenimiento.DatosDeConcrecion.desde_post(post)

    def intentar(self, orden, pares):
        return error_de(lambda: mantenimiento.concretar_mantenimiento(self.tecnico, orden.pk, self.post(orden, pares)))

    def test_regla_robustez_un_formulario_completo_se_concreta(self):
        """El camino feliz del formulario: las listas paralelas arman ``usados`` y ``agregados``."""
        rele, fusible = self.repuesto(libre=10), self.repuesto("Fusible", libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        extra = self.repuesto("Cable", libre=10)
        pares = [("reserva", str(self.reservas[0].pk)), ("usado", "2"), ("agregado_insumo", str(extra.pk)), ("agregado_cantidad", "1")]
        resultado = mantenimiento.concretar_mantenimiento(self.tecnico, orden.pk, self.post(orden, pares))
        self.assertEqual(sorted(c.cant_consumo for c in resultado.consumos), [Decimal("1.000"), Decimal("2.000")])
        self.assertEqual(self.stock_de(fusible), 10)

    def test_regla_robustez_usados_de_distinto_largo_da_cantidad_invalida_y_no_un_index_error(self):
        """Dos reservas y un solo «usado»: la fila que falta llega vacía y el servicio la rechaza con su código; no queda nada."""
        rele, fusible = self.repuesto(libre=10), self.repuesto("Fusible", libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2), (fusible, 1)])
        pares = [("reserva", str(self.reservas[0].pk)), ("reserva", str(self.reservas[1].pk)), ("usado", "2")]
        error = self.intentar(orden, pares)
        self.assertIn("cantidad_invalida", codigos_de(error, "usados"))
        self.sin_rastro(orden)

    def test_regla_robustez_mas_usados_que_reservas_tambien_se_rechaza(self):
        """Tres «usado» y dos «reserva»: la tercera fila no tiene reserva; se rechaza sin ``IndexError``."""
        rele, fusible = self.repuesto(libre=10), self.repuesto("Fusible", libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2), (fusible, 1)])
        pares = [("reserva", str(self.reservas[0].pk)), ("reserva", str(self.reservas[1].pk)), ("usado", "2"), ("usado", "1"), ("usado", "5")]
        error = self.intentar(orden, pares)
        self.assertTrue(codigos_de(error))
        self.sin_rastro(orden)

    def test_regla_robustez_cantidades_no_numericas_o_vacias_dan_cantidad_invalida(self):
        """Texto, vacío, coma decimal, infinito, NaN y notación enorme: ``cantidad_invalida`` en «usados», sin consumir nada."""
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        for valor in ("abc", "", "1,5", "Infinity", "-Infinity", "NaN", "1e999", "--2"):
            with self.subTest(valor=valor):
                error = self.intentar(orden, [("reserva", str(self.reservas[0].pk)), ("usado", valor)])
                self.assertIn("cantidad_invalida", codigos_de(error, "usados"))
                self.sin_rastro(orden)

    def test_regla_robustez_una_reserva_que_no_es_un_numero_da_ordenes_cambiaron(self):
        """Un id de reserva «abc» o vacío no es de la orden: ``ordenes_cambiaron``; no se consume nada."""
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        for valor in ("abc", "", "-1", "1e3"):
            with self.subTest(reserva=valor):
                error = self.intentar(orden, [("reserva", valor), ("usado", "2")])
                self.assertIn("ordenes_cambiaron", codigos_de(error, NON_FIELD_ERRORS))
                self.sin_rastro(orden)

    def test_regla_robustez_agregados_de_distinto_largo(self):
        """Un agregado con repuesto y sin cantidad: ``cantidad_invalida``; con cantidad y sin repuesto: ``repuesto_invalido``. Una fila vacía del todo se ignora."""
        extra = self.repuesto("Cable", libre=10)
        orden = self.orden_manual()
        sin_cantidad = self.intentar(orden, [("agregado_insumo", str(extra.pk))])
        self.assertIn("cantidad_invalida", codigos_de(sin_cantidad, "agregados"))
        sin_repuesto = self.intentar(orden, [("agregado_cantidad", "2")])
        self.assertIn("repuesto_invalido", codigos_de(sin_repuesto, "agregados"))
        self.sin_rastro(orden)
        resultado = mantenimiento.concretar_mantenimiento(self.tecnico, orden.pk, self.post(orden, [("agregado_insumo", ""), ("agregado_cantidad", "")]))
        self.assertEqual(resultado.consumos, [])

    def test_regla_robustez_un_agregado_con_un_id_que_no_es_un_numero(self):
        extra = self.repuesto("Cable", libre=10)
        orden = self.orden_manual()
        error = self.intentar(orden, [("agregado_insumo", "abc"), ("agregado_cantidad", "1")])
        self.assertIn("repuesto_invalido", codigos_de(error, "agregados"))
        self.assertEqual(self.stock_de(extra), 10)

    def test_regla_robustez_un_resultado_con_un_id_que_no_es_un_numero_se_ignora_y_falta_el_resultado(self):
        """``resultado_abc`` no es de ningún equipo: se ignora y el equipo real queda sin resultado (``resultado_incompleto``)."""
        orden = self.orden_manual()
        post = QueryDict(mutable=True)
        post.update({"fecha": f"{hoy():%Y-%m-%d}", "trabajo": "x", "resultado_abc": FUNCIONANDO})
        error = error_de(lambda: mantenimiento.concretar_mantenimiento(self.tecnico, orden.pk, mantenimiento.DatosDeConcrecion.desde_post(post)))
        self.assertIn("resultado_incompleto", codigos_de(error, "resultados"))

    def test_regla_robustez_un_formulario_vacio_da_todos_los_errores_juntos(self):
        """UI-06: sin nada, la fecha, el trabajo y los resultados se rechazan juntos."""
        orden = self.orden_manual()
        error = error_de(lambda: mantenimiento.concretar_mantenimiento(self.tecnico, orden.pk, mantenimiento.DatosDeConcrecion.desde_post(QueryDict(""))))
        self.assertEqual({"fecha", "trabajo", "resultados"}, set(error.error_dict))

    def test_regla_robustez_el_estado_visto_viaja_en_estado_id(self):
        """``estado_<id>`` arma ``estados_vistos`` (extensión 7b); sin esas claves queda ``None`` y no se compara."""
        orden = self.orden_manual()
        con = mantenimiento.DatosDeConcrecion.desde_post(QueryDict(f"estado_{self.actuador.pk}=activo"))
        self.assertEqual({int(k): v for k, v in con.estados_vistos.items()}, {self.actuador.pk: "activo"})
        self.assertIsNone(mantenimiento.DatosDeConcrecion.desde_post(QueryDict("")).estados_vistos)
        self.assertIsNotNone(orden)


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# La lectura del paso 2 y el resumen del paso 5
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


class IotCncMntLecturasTests(IotCncMntBase):
    """``datos_para_concretar`` (paso 2) y ``resumir_concrecion`` (paso 5)."""

    def test_paso_2_muestra_los_equipos_las_reservas_y_la_propuesta(self):
        """Paso 2: los equipos con su estado, las reservas activas, hoy, la fecha mínima (la de creación) y la propuesta (hoy; usado = reservado)."""
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(equipos=[self.actuador, self.sensor], repuestos=[(rele, 3)], fecha_creacion_orden=dias(-4))
        datos = mantenimiento.datos_para_concretar(self.tecnico, orden.pk)
        self.assertEqual({f.equipo.pk for f in datos.equipos}, {self.actuador.pk, self.sensor.pk})
        self.assertEqual([r.pk for r in datos.reservas], [self.reservas[0].pk])
        self.assertEqual((datos.hoy, datos.fecha_minima), (hoy(), dias(-4)))
        self.assertEqual(datos.propuesta.fecha, hoy())
        self.assertEqual(datos.propuesta.usados, {self.reservas[0].pk: Decimal("3")})

    def test_paso_2_los_agregables_son_los_habilitados_activos_de_la_categoria_con_lote_y_sin_reservar(self):
        """Regla 5: se pueden agregar repuestos NO reservados de «Repuestos de hardware», habilitados y activos en el invernadero, y (corregido por IOT-08b) con al menos un lote."""
        reservado = self.repuesto("Relé", libre=10)
        libre = self.repuesto("Fusible", libre=7)
        self.repuesto("Inactivo", libre=5, activo=False)
        self.repuesto("Otra categoría", libre=5, categoria="limpieza")
        self.repuesto("No habilitado", habilitado=False)
        otro_inv = self.sur()
        self.repuesto("De Sur", libre=5, invernadero=otro_inv)
        orden = self.orden_manual(repuestos=[(reservado, 1)])
        datos = mantenimiento.datos_para_concretar(self.tecnico, orden.pk)
        self.assertEqual([f.nombre for f in datos.agregables], ["Fusible"])
        self.assertEqual(datos.agregables[0].libre, Decimal("7"))
        self.assertIsNotNone(libre)

    def test_sin_lotes_a_el_repuesto_que_nunca_tuvo_un_lote_no_aparece_en_agregar_repuesto_usado(self):
        """Corrección de la regla 5b (D-111, IOT-08b): un repuesto habilitado sin ningún lote no se ofrece para agregar."""
        self.repuesto("Sin lotes", libre=0)
        agotado = self.repuesto("Agotado", libre=0)
        fab_inventario.lote(agotado, 0, ingresada=4)  # tuvo un lote que se consumió: SÍ se ofrece (su faltante se avisa)
        orden = self.orden_manual()
        nombres = [f.nombre for f in mantenimiento.datos_para_concretar(self.tecnico, orden.pk).agregables]
        self.assertEqual(nombres, ["Agotado"])

    def test_paso_2_otro_tecnico_recibe_404_y_otros_roles_permiso_denegado(self):
        self.sur()
        orden = self.orden_manual()
        with self.assertRaises(Http404):
            mantenimiento.datos_para_concretar(self.otro_tecnico, orden.pk)
        for cuenta in (self.laura, self.gerente, self.capataz):
            with self.subTest(cuenta=cuenta.email), self.assertRaises(PermissionDenied):
                mantenimiento.datos_para_concretar(cuenta, orden.pk)
        with self.assertRaises(Http404):
            mantenimiento.datos_para_concretar(self.tecnico, 999999)

    def test_ext_1a_una_orden_que_ya_no_esta_a_realizar_se_informa_con_su_motivo(self):
        """Extensión 1a: «Esta orden ya no está a tu cargo para concretar: {motivo}.» (cancelada, concretada)."""
        cancelada = self.orden_manual(estado="cancelada", motivo_cancelacion="Ya no hace falta")
        error = error_de(lambda: mantenimiento.datos_para_concretar(self.tecnico, cancelada.pk))
        self.assertEqual(codigos_de(error, NON_FIELD_ERRORS), ["orden_no_pendiente"])
        self.assertEqual(error.messages, ["Esta orden ya no está a tu cargo para concretar: se canceló («Ya no hace falta»)."])
        concretada = self.orden_manual(estado="concretada")
        self.assertEqual(error_de(lambda: mantenimiento.datos_para_concretar(self.tecnico, concretada.pk)).messages, ["Esta orden ya no está a tu cargo para concretar: ya se concretó."])

    def test_paso_2_una_cuenta_inactiva_recibe_permiso_denegado(self):
        orden = self.orden_manual()
        type(self.tecnico).objects.filter(pk=self.tecnico.pk).update(is_active=False)
        self.tecnico.refresh_from_db()
        with self.assertRaises(PermissionDenied):
            mantenimiento.datos_para_concretar(self.tecnico, orden.pk)

    def test_paso_2_no_hace_consultas_por_fila(self):
        """Las lecturas no consultan por fila: con más equipos y reservas cuesta lo mismo."""
        pocas = self.orden_manual(repuestos=[(self.repuesto("R1", libre=5), 1)])
        antes = self.consultas(lambda: mantenimiento.datos_para_concretar(self.tecnico, pocas.pk))
        sensores = [fabricas.sensor(self.sistema, f"norte/s{i}") for i in range(4)]
        muchas = self.orden_manual(equipos=sensores, repuestos=[(self.repuesto(f"R{i}", libre=5), 1) for i in range(2, 6)])
        despues = self.consultas(lambda: mantenimiento.datos_para_concretar(self.tecnico, muchas.pk))
        self.assertEqual(antes, despues)

    def test_paso_5_el_resumen_separa_los_equipos_por_resultado_y_estado(self):
        """Paso 5: qué equipos vuelven a funcionar (los que estaban fuera de servicio), cuáles siguen activos y cuáles quedan fuera de servicio; el nodo va aparte."""
        sensor_roto = fabricas.sensor(self.sistema, "norte/roto", estado="fuera_de_servicio")
        orden = self.orden_manual(equipos=[self.actuador, self.sensor, sensor_roto, self.nodo])
        resumen = self.resumir(orden, resultados={self.actuador.pk: SIN_REPARAR, self.sensor.pk: FUNCIONANDO, sensor_roto.pk: FUNCIONANDO, self.nodo.pk: SIN_REPARAR})
        self.assertEqual([e.pk for e in resumen.activados], [sensor_roto.pk])
        self.assertEqual([e.pk for e in resumen.siguen_activos], [self.sensor.pk])
        self.assertEqual([e.pk for e in resumen.sin_reparar], [self.actuador.pk])
        self.assertEqual(resumen.nodo.pk, self.nodo.pk)

    def test_paso_5_el_resumen_dice_lo_usado_lo_devuelto_y_el_faltante(self):
        """Paso 5: por repuesto, lo usado, lo que vuelve al stock y el faltante (lo que el stock registrado no cubre, extensión 5b)."""
        rele = self.repuesto("Relé", libre=3)
        fusible = self.repuesto("Fusible", libre=10)
        orden = self.orden_manual(repuestos=[(rele, 5), (fusible, 4)])
        usados = {self.reservas[0].pk: Decimal("5"), self.reservas[1].pk: Decimal("1")}
        resumen = self.resumir(orden, usados=usados)
        por_nombre = {linea.nombre: linea for linea in resumen.repuestos}
        self.assertEqual((por_nombre["Relé"].usado, por_nombre["Relé"].devuelto, por_nombre["Relé"].faltante), (Decimal("5"), Decimal("0"), Decimal("2")))
        self.assertEqual((por_nombre["Fusible"].usado, por_nombre["Fusible"].devuelto, por_nombre["Fusible"].faltante), (Decimal("1"), Decimal("3"), Decimal("0")))
        self.assertTrue(any("Relé" in aviso and "faltante de 2" in aviso for aviso in resumen.avisos))
        self.assertFalse(any("Fusible" in aviso for aviso in resumen.avisos))

    def test_paso_5_el_resumen_no_escribe_nada(self):
        """El resumen no bloquea ni escribe: ni bitácora, ni consumo, ni stock, ni auditoría, ni avisos."""
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        registros = RegistroAuditoria.objects.count()
        self.resumir(orden)
        self.sin_rastro(orden)
        self.assertEqual(RegistroAuditoria.objects.count(), registros)
        self.assertEqual(self.stock_de(rele), 10)
        self.assertEqual(self.estado(self.actuador), "activo")

    def test_ext_5a_el_resumen_rechaza_con_las_mismas_validaciones_y_todos_los_errores_juntos(self):
        """UI-06: fecha, trabajo, resultado y cantidad mal a la vez, todos en el mismo ``ValidationError``."""
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        error = error_de(lambda: self.resumir(orden, fecha=dias(1), trabajo="  ", resultados={}, usados={self.reservas[0].pk: Decimal("-1")}))
        self.assertEqual({"fecha", "trabajo", "resultados", "usados"}, set(error.error_dict))


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# IOT-CNC-MNT: postcondiciones, extensiones y reglas del servicio
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


class IotCncMntServicioTests(IotCncMntBase):
    """IOT-CNC-MNT: el servicio ``concretar_mantenimiento``."""

    # ---- postcondición a: la orden ----

    def test_post_a_la_orden_queda_concretada_con_la_fecha_de_resolucion_de_hoy(self):
        """Postcondición a: «concretada», con la fecha de resolución de HOY (aunque el trabajo se hizo antes) y sin motivo de cancelación."""
        orden = self.orden_manual(fecha_creacion_orden=dias(-6))
        resultado = self.concretar(orden, fecha=dias(-3))
        guardada = MantenimientoTecnico.objects.get(pk=orden.pk)
        self.assertEqual((guardada.estado_orden, guardada.fecha_resolucion_orden), ("concretada", hoy()))
        self.assertIsNone(guardada.motivo_cancelacion)
        self.assertEqual(resultado.orden.pk, orden.pk)

    def test_post_a_el_resultado_trae_lo_creado(self):
        """``ResultadoConcrecion`` trae la orden, la bitácora, los consumos, los asientos y los equipos activados y sin reparar."""
        rele = self.repuesto(libre=10)
        sensor_roto = fabricas.sensor(self.sistema, "norte/roto", estado="fuera_de_servicio")
        orden = self.orden_manual(equipos=[self.actuador, sensor_roto], repuestos=[(rele, 2)])
        resultado = self.concretar(orden, resultados={self.actuador.pk: SIN_REPARAR, sensor_roto.pk: FUNCIONANDO})
        self.assertEqual(resultado.bitacora.pk, MantenimientoTecnico.objects.get(pk=orden.pk).registro_bitacora_id)
        self.assertEqual(len(resultado.consumos), 1)
        self.assertEqual(len(resultado.asientos), 1)
        self.assertEqual([e.pk for e in resultado.activados], [sensor_roto.pk])
        self.assertEqual([e.pk for e in resultado.sin_reparar], [self.actuador.pk])

    # ---- postcondición b: la bitácora ----

    def test_post_b_crea_un_registro_de_bitacora_de_tipo_mantenimiento_enlazado_con_la_orden(self):
        """Postcondición b y R056: tipo «mantenimiento», fecha del hecho, el Técnico como responsable, el invernadero de la orden, sin lote ni etapa; enlazado en ``registro_bitacora``."""
        orden = self.orden_manual(fecha_creacion_orden=dias(-6))
        self.concretar(orden, fecha=dias(-2))
        registro = Bitacora.objects.get(tipo_evento="mantenimiento")
        self.assertEqual(Bitacora.objects.filter(tipo_evento="mantenimiento").count(), 1)
        self.assertEqual((registro.fecha_bitacora, registro.responsable_id, registro.invernadero_id), (dias(-2), self.tecnico.pk, self.norte.pk))
        self.assertIsNone(registro.lote_id)
        self.assertIsNone(registro.etapa_id)
        self.assertIsNotNone(registro.hora_bitacora)
        self.assertEqual(MantenimientoTecnico.objects.get(pk=orden.pk).registro_bitacora_id, registro.pk)

    def test_post_b_los_sectores_son_los_de_los_equipos_que_tienen_sector(self):
        """Postcondición b: los sectores de los equipos que tienen sector (el actuador, sin sector, no suma)."""
        sector_a, sector_b = crear_sector(self.norte, "Sector A"), crear_sector(self.norte, "Sector B")
        s1 = fabricas.sensor(self.sistema, "norte/s1", sector=sector_a)
        s2 = fabricas.sensor(self.sistema, "norte/s2", sector=sector_b)
        s3 = fabricas.sensor(self.sistema, "norte/s3", sector=sector_a)  # el mismo sector no se repite
        orden = self.orden_manual(equipos=[self.actuador, s1, s2, s3])
        self.concretar(orden)
        registro = Bitacora.objects.get(tipo_evento="mantenimiento")
        self.assertEqual({s.pk for s in registro.sectores.all()}, {sector_a.pk, sector_b.pk})

    def test_post_b_la_descripcion_dice_la_orden_el_tipo_el_trabajo_y_el_resultado_de_cada_equipo(self):
        """Postcondición b: «OT-0231 · Reparación: {trabajo}. Funcionando: {identificadores}. Sin reparar: {identificadores}.»"""
        orden = self.orden_manual(equipos=[self.actuador, self.sensor])
        self.concretar(orden, trabajo="Cambié el relé", resultados={self.actuador.pk: FUNCIONANDO, self.sensor.pk: SIN_REPARAR})
        descripcion = Bitacora.objects.get(tipo_evento="mantenimiento").descripcion_evento
        self.assertEqual(descripcion, f"{orden.codigo} · Reparación: Cambié el relé. Funcionando: norte/extractor. Sin reparar: norte/temperatura.")

    def test_post_b_la_descripcion_omite_la_parte_vacia(self):
        orden = self.orden_manual()
        self.concretar(orden, trabajo="Todo bien")
        self.assertEqual(Bitacora.objects.get(tipo_evento="mantenimiento").descripcion_evento, f"{orden.codigo} · Reparación: Todo bien. Funcionando: norte/extractor.")
        otra = self.orden_manual(equipos=[self.sensor])
        self.concretar(otra, trabajo="Sin arreglo", resultados={self.sensor.pk: SIN_REPARAR})
        self.assertEqual(Bitacora.objects.filter(tipo_evento="mantenimiento").latest("pk").descripcion_evento, f"{otra.codigo} · Reparación: Sin arreglo. Sin reparar: norte/temperatura.")

    def test_post_b_el_nodo_se_nombra_con_su_nombre_como_en_el_resto_del_iot(self):
        """El nodo se nombra con su nombre (``nombre_nodo``), como la ficha de la orden y el formulario de planificar (helper ``_identificador``), no con una tercera forma."""
        orden = self.orden_manual(equipos=[self.nodo, self.actuador])
        self.concretar(orden, resultados={self.nodo.pk: FUNCIONANDO, self.actuador.pk: FUNCIONANDO})
        descripcion = Bitacora.objects.get(tipo_evento="mantenimiento").descripcion_evento
        self.assertIn(self.nodo.nombre_nodo, descripcion)
        self.assertNotIn("Nodo central", descripcion)

    def test_post_b_la_descripcion_se_recorta_a_500_con_puntos_suspensivos(self):
        """Postcondición b: la descripción tiene a lo sumo 500 caracteres y, si se recortó, termina en «…»."""
        sensores = [fabricas.sensor(self.sistema, f"norte/sensor-con-un-identificador-largo-{i:02d}") for i in range(12)]
        orden = self.orden_manual(equipos=sensores)
        self.concretar(orden, trabajo="x" * 300, resultados={s.pk: FUNCIONANDO for s in sensores})
        descripcion = Bitacora.objects.get(tipo_evento="mantenimiento").descripcion_evento
        self.assertEqual(len(descripcion), 500)
        self.assertTrue(descripcion.endswith("…"))

    # ---- postcondición c: «quedó funcionando» ----

    def test_post_c_un_equipo_funcionando_que_estaba_fuera_de_servicio_pasa_a_activo_y_resuelve_sus_dos_alertas(self):
        """Postcondición c (regla 7 de IOT-MOD-HDW): vuelve a «activo» y sus alertas activas «dispositivo en falla» y «comando fallido» pasan a «resuelta»."""
        self.fuera_de_servicio(self.actuador)
        falla = self.alerta_de_falla(self.actuador)
        fallido = self.alerta_de_falla(self.actuador, "iot_comando_fallido")
        ajena = self.alerta_de_falla(self.sensor)
        orden = self.orden_manual()
        self.concretar(orden)
        self.assertEqual(self.estado(self.actuador), "activo")
        self.assertEqual([Alerta.objects.get(pk=a.pk).estado_alerta for a in (falla, fallido)], ["resuelta", "resuelta"])
        self.assertEqual(Alerta.objects.get(pk=ajena.pk).estado_alerta, "activa")  # la de otro equipo no se toca

    def test_post_c_un_equipo_funcionando_que_estaba_activo_sigue_igual(self):
        orden = self.orden_manual(equipos=[self.sensor])
        resultado = self.concretar(orden)
        self.assertEqual(self.estado(self.sensor), "activo")
        self.assertEqual(resultado.activados, [])

    # ---- postcondición d: «no se pudo reparar» ----

    def test_post_d_un_equipo_sin_reparar_que_estaba_activo_pasa_a_fuera_de_servicio(self):
        """Postcondición d: un sensor o un actuador «activo» que no se pudo reparar pasa a «fuera de servicio»."""
        orden = self.orden_manual(equipos=[self.actuador, self.sensor])
        self.concretar(orden, resultados={self.actuador.pk: SIN_REPARAR, self.sensor.pk: SIN_REPARAR})
        self.assertEqual((self.estado(self.actuador), self.estado(self.sensor)), ("fuera_de_servicio", "fuera_de_servicio"))

    def test_post_d_un_equipo_sin_reparar_que_ya_estaba_fuera_de_servicio_sigue_asi_con_sus_alertas_activas(self):
        """Postcondición d: queda «fuera de servicio» y sus alertas de falla siguen activas."""
        self.fuera_de_servicio(self.actuador)
        alerta = self.alerta_de_falla(self.actuador)
        orden = self.orden_manual()
        self.concretar(orden, resultados={self.actuador.pk: SIN_REPARAR})
        self.assertEqual(self.estado(self.actuador), "fuera_de_servicio")
        self.assertEqual(Alerta.objects.get(pk=alerta.pk).estado_alerta, "activa")

    def test_post_d_el_nodo_no_cambia_de_estado_con_ningun_resultado(self):
        """Regla 4: el nodo admite los dos resultados como dato de la bitácora, pero no cambia de estado."""
        for resultado in (FUNCIONANDO, SIN_REPARAR):
            with self.subTest(resultado=resultado):
                orden = self.orden_manual(equipos=[self.nodo])
                self.concretar(orden, resultados={self.nodo.pk: resultado})
                self.assertEqual(self.estado(self.nodo), "activo")
        self.assertIn("Sin reparar: ", Bitacora.objects.filter(tipo_evento="mantenimiento").latest("pk").descripcion_evento)

    def test_garantia_un_equipo_dado_de_baja_no_cambia_de_estado(self):
        """Garantía mínima: un equipo dado de baja (``inactivo``) no cambia de estado, diga lo que diga el resultado."""
        Hardware.objects.filter(pk=self.sensor.pk).update(estado_hardware="inactivo")
        orden = self.orden_manual(equipos=[self.sensor, self.actuador])
        self.concretar(orden, resultados={self.sensor.pk: FUNCIONANDO, self.actuador.pk: FUNCIONANDO})
        self.assertEqual(self.estado(self.sensor), "inactivo")

    def test_regla_7_un_equipo_que_no_se_pudo_reparar_no_se_da_de_baja_ni_mueve_stock_ni_asienta(self):
        """Regla 7: no hay baja, ni movimiento de stock, ni asiento por el equipo retirado."""
        orden = self.orden_manual()
        self.concretar(orden, resultados={self.actuador.pk: SIN_REPARAR})
        self.assertNotEqual(self.estado(self.actuador), "inactivo")
        self.assertFalse(AsientoContable.objects.exists())
        self.assertFalse(Consumo.objects.exists())

    # ---- regla 8: la orden automática ----

    def test_regla_8_una_orden_automatica_se_concreta_y_su_alerta_se_resuelve_si_el_actuador_quedo_funcionando(self):
        """Regla 8 (R048): la orden de un comando fallido se concreta como una manual y su alerta «comando fallido» se resuelve al quedar el actuador funcionando."""
        self.comando_pendiente(True)
        self.escalar()
        (orden,) = self.ordenes()
        alerta = Alerta.objects.get(pk=orden.alerta_id)
        self.assertEqual((alerta.estado_alerta, self.estado(self.actuador)), ("activa", "fuera_de_servicio"))
        self.concretar(orden, trabajo="Cambié el cable")
        self.assertEqual(MantenimientoTecnico.objects.get(pk=orden.pk).estado_orden, "concretada")
        self.assertEqual((Alerta.objects.get(pk=alerta.pk).estado_alerta, self.estado(self.actuador)), ("resuelta", "activo"))

    def test_regla_8_la_alerta_de_la_automatica_sigue_activa_si_el_actuador_no_se_pudo_reparar(self):
        self.comando_pendiente(True)
        self.escalar()
        (orden,) = self.ordenes()
        self.concretar(orden, resultados={self.actuador.pk: SIN_REPARAR})
        self.assertEqual(Alerta.objects.get(pk=orden.alerta_id).estado_alerta, "activa")
        self.assertEqual(self.estado(self.actuador), "fuera_de_servicio")

    def test_regla_8_una_automatica_puede_declarar_repuestos_no_reservados(self):
        """D-111 punto 17: la automática no tiene reservas; el Técnico declara los repuestos que usó."""
        fusible = self.repuesto("Fusible", libre=5)
        self.comando_pendiente(True)
        self.escalar()
        (orden,) = self.ordenes()
        resultado = self.concretar(orden, agregados=[(fusible.pk, Decimal("1"))])
        self.assertEqual(len(resultado.consumos), 1)
        self.assertEqual(self.stock_de(fusible), 4)

    # ---- postcondición e: consumos ----

    def test_post_e_crea_un_consumo_de_la_orden_por_repuesto_usado_con_su_monto_al_precio_de_referencia(self):
        """Postcondición e (R135): un consumo de la orden por repuesto usado mayor que 0, con ``monto = cantidad × precio de referencia``, fecha del hecho y el Técnico como responsable."""
        rele = self.repuesto_con_unidad("Relé", "unidad", "12.50", 10)
        fusible = self.repuesto_con_unidad("Fusible", "unidad", "3.00", 10)
        orden = self.orden_manual(repuestos=[(rele, 3), (fusible, 2)], fecha_creacion_orden=dias(-5))
        self.concretar(orden, fecha=dias(-1))
        por_insumo = {c.insumo_invernadero_id: c for c in self.consumos(orden)}
        self.assertEqual(set(por_insumo), {rele.pk, fusible.pk})
        self.assertEqual((por_insumo[rele.pk].cant_consumo, por_insumo[rele.pk].monto_consumo), (Decimal("3"), Decimal("37.50")))
        self.assertEqual((por_insumo[fusible.pk].cant_consumo, por_insumo[fusible.pk].monto_consumo), (Decimal("2"), Decimal("6.00")))
        consumo = por_insumo[rele.pk]
        self.assertEqual((consumo.fecha_consumo, consumo.fecha_bitacora, consumo.responsable_id, consumo.tipo_evento), (dias(-1), dias(-1), self.tecnico.pk, "consumo"))
        self.assertEqual(consumo.invernadero_id, self.norte.pk)

    def test_post_e_el_monto_redondea_la_mitad_hacia_arriba_a_dos_decimales(self):
        """Regla 6: 1,005 kg × $ 1,00 = $ 1,005 → $ 1,01 (mitad hacia arriba, no hacia el par)."""
        cable = self.repuesto_con_unidad("Cable", "kg", "1.00", 10)
        orden = self.orden_manual(repuestos=[(cable, "1.005")])
        self.concretar(orden)
        self.assertEqual(self.consumos(orden)[0].monto_consumo, Decimal("1.01"))

    def test_post_e_los_movimientos_descuentan_por_fefo(self):
        """Postcondición e: el consumo descuenta de los lotes que vencen antes (FEFO) con un movimiento «salida por consumo» por lote."""
        rele = self.repuesto(libre=0)
        primero = fab_inventario.lote(rele, 3, vence=dias(10))
        segundo = fab_inventario.lote(rele, 5, vence=dias(30))
        orden = self.orden_manual(repuestos=[(rele, 5)])
        self.concretar(orden)
        self.assertEqual(LoteInsumo.objects.get(pk=primero.pk).cantidad_disponible, 0)
        self.assertEqual(LoteInsumo.objects.get(pk=segundo.pk).cantidad_disponible, 3)
        (consumo,) = self.consumos(orden)
        self.assertEqual(consumo.movimientos_de_insumo.count(), 2)
        fab_inventario.verificar_invariantes(rele)

    def test_ext_5b_lo_que_los_lotes_no_cubren_sale_como_faltante_sin_lote_y_no_impide_concretar(self):
        """Postcondición e y extensión 5b: no se valida contra el stock; lo que los lotes no cubren queda como faltante sin lote y la orden se concreta."""
        rele = self.repuesto(libre=3)
        orden = self.orden_manual(repuestos=[(rele, 5)])
        self.concretar(orden)
        self.assertEqual(MantenimientoTecnico.objects.get(pk=orden.pk).estado_orden, "concretada")
        faltante = LoteInsumo.objects.get(insumo_invernadero=rele, es_faltante_sin_lote=True)
        self.assertEqual(faltante.cantidad_disponible, Decimal("-2"))
        self.assertEqual(self.stock_de(rele), Decimal("-2"))
        fab_inventario.verificar_invariantes(rele)

    def test_sin_lotes_c_un_repuesto_reservado_cuyo_stock_se_consumio_del_todo_no_da_error_y_se_concreta(self):
        """Corrección de la 5b: el repuesto TUVO un lote (hoy en 0, sin cantidad): es el faltante de la 5b, no el error de «nunca tuvo stock»."""
        rele = self.repuesto(libre=0)
        fab_inventario.lote(rele, 0, ingresada=10)
        orden = self.orden_manual(repuestos=[(rele, 4)])
        self.concretar(orden)
        self.assertEqual(MantenimientoTecnico.objects.get(pk=orden.pk).estado_orden, "concretada")
        self.assertEqual(LoteInsumo.objects.get(insumo_invernadero=rele, es_faltante_sin_lote=True).cantidad_disponible, Decimal("-4"))

    def test_sin_lotes_b_un_agregado_sin_ningun_lote_se_rechaza_y_no_queda_nada(self):
        """Corrección de la 5b (decisión del estudiante, 29/11/2026): por un POST armado a mano, un repuesto que NUNCA tuvo un lote da ``repuesto_sin_stock_registrado``, en el resumen y en la confirmación, y no queda nada."""
        sin_lotes = self.repuesto("Sin lotes", libre=0)
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        datos = dict(agregados=[(sin_lotes.pk, Decimal("1"))])
        for llamada in (lambda: self.resumir(orden, **datos), lambda: self.concretar(orden, **datos)):
            error = error_de(llamada)
            self.assertEqual(codigos_de(error, "agregados"), ["repuesto_sin_stock_registrado"])
            self.assertEqual(
                [e.message for e in error.error_dict["agregados"]],
                ["Sin lotes nunca tuvo stock registrado en este invernadero: pedile al Agrónomo que registre su ingreso, o quitalo de la lista y anotalo en el trabajo realizado."],
            )
            self.sin_rastro(orden)
        self.assertEqual(self.stock_de(rele), 10)
        self.assertEqual(self.estado(self.actuador), "activo")
        self.assertFalse(LoteInsumo.objects.filter(insumo_invernadero=sin_lotes).exists())

    def test_sin_lotes_un_repuesto_reservado_que_no_tiene_ningun_lote_tambien_se_rechaza_si_se_usa(self):
        """El mismo error vale para una reserva sin ningún lote (no debería existir, pero si existe no hay de dónde descontar): se rechaza en «usados»."""
        sin_lotes = self.repuesto("Sin lotes", libre=0)
        orden = self.orden_manual(repuestos=[(sin_lotes, 2)])
        error = error_de(lambda: self.concretar(orden))
        self.assertEqual(codigos_de(error, "usados"), ["repuesto_sin_stock_registrado"])
        self.sin_rastro(orden)

    # ---- postcondición f y regla 5: las reservas ----

    def test_post_f_usado_igual_a_lo_reservado_cierra_la_reserva_consumida_sin_devolver(self):
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 4)])
        self.concretar(orden)
        reserva = ReservaInsumo.objects.get(pk=self.reservas[0].pk)
        self.assertEqual((reserva.estado, reserva.cantidad_utilizada, reserva.cantidad_devuelta), ("consumida", Decimal("4"), Decimal("0")))
        self.assertEqual(self.consumos(orden)[0].cant_consumo, Decimal("4"))
        self.assertEqual(self.stock_de(rele), 6)

    def test_post_f_usado_menor_cierra_consumida_con_lo_usado_y_devuelve_el_resto(self):
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 4)])
        self.concretar(orden, usados={self.reservas[0].pk: Decimal("1")})
        reserva = ReservaInsumo.objects.get(pk=self.reservas[0].pk)
        self.assertEqual((reserva.estado, reserva.cantidad_utilizada, reserva.cantidad_devuelta), ("consumida", Decimal("1"), Decimal("3")))
        self.assertEqual(self.consumos(orden)[0].cant_consumo, Decimal("1"))
        self.assertEqual(self.stock_de(rele), 9)

    def test_post_f_usado_cero_cancela_la_reserva_sin_consumo(self):
        """Postcondición f: sin nada usado, la reserva queda «cancelada» (con lo utilizado y lo devuelto cargados) y no hay consumo."""
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 4)])
        resultado = self.concretar(orden, usados={self.reservas[0].pk: Decimal("0")})
        reserva = ReservaInsumo.objects.get(pk=self.reservas[0].pk)
        self.assertEqual((reserva.estado, reserva.cantidad_utilizada, reserva.cantidad_devuelta), ("cancelada", Decimal("0"), Decimal("4")))
        self.assertEqual((self.consumos(orden), resultado.consumos, resultado.asientos), ([], [], []))
        self.assertEqual(self.stock_de(rele), 10)

    def test_regla_5_usado_mayor_que_lo_reservado_topea_la_reserva_y_el_exceso_va_en_el_consumo(self):
        """Regla 5 (como D-68 punto 2): la reserva se cierra con utilizada = lo reservado y devuelta 0; el consumo es de lo usado, con el exceso."""
        rele = self.repuesto_con_unidad("Relé", "unidad", "10.00", 10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        self.concretar(orden, usados={self.reservas[0].pk: Decimal("5")})
        reserva = ReservaInsumo.objects.get(pk=self.reservas[0].pk)
        self.assertEqual((reserva.estado, reserva.cantidad_utilizada, reserva.cantidad_devuelta), ("consumida", Decimal("2"), Decimal("0")))
        (consumo,) = self.consumos(orden)
        self.assertEqual((consumo.cant_consumo, consumo.monto_consumo), (Decimal("5"), Decimal("50.00")))
        self.assertEqual(self.stock_de(rele), 5)

    def test_regla_5_un_repuesto_agregado_sin_reserva_genera_su_consumo(self):
        """Regla 5: un repuesto no reservado de la categoría, habilitado y activo, se declara con su cantidad."""
        fusible = self.repuesto_con_unidad("Fusible", "unidad", "4.00", 10)
        orden = self.orden_manual()
        resultado = self.concretar(orden, agregados=[(fusible.pk, Decimal("3"))])
        (consumo,) = resultado.consumos
        self.assertEqual((consumo.insumo_invernadero_id, consumo.cant_consumo, consumo.monto_consumo), (fusible.pk, Decimal("3"), Decimal("12.00")))
        self.assertFalse(ReservaInsumo.objects.filter(orden_id=orden.pk).exists())
        self.assertEqual(self.stock_de(fusible), 7)

    def test_post_f_ninguna_reserva_de_una_orden_concretada_queda_activa(self):
        rele, fusible = self.repuesto(libre=10), self.repuesto("Fusible", libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2), (fusible, 2)])
        self.concretar(orden, usados={self.reservas[0].pk: Decimal("2"), self.reservas[1].pk: Decimal("0")})
        self.assertFalse(ReservaInsumo.objects.filter(orden_id=orden.pk, estado="activa").exists())

    # ---- postcondición g: asientos ----

    def test_post_g_el_asiento_es_debe_gastos_de_mantenimiento_haber_insumos_en_stock_por_el_monto_con_la_fecha_del_hecho(self):
        """Postcondición g (D-111 punto 13): Debe 5.1.08 / Haber 1.1.04 por el monto del consumo, con la fecha del hecho; el consumo es el origen."""
        rele = self.repuesto_con_unidad("Relé", "unidad", "12.50", 10)
        ejercicio_abierto(inicio=dias(-30))  # reemplaza al de la escena (que empieza hoy): la fecha del hecho cae DENTRO del ejercicio
        orden = self.orden_manual(repuestos=[(rele, 3)], fecha_creacion_orden=dias(-3))
        resultado = self.concretar(orden, fecha=dias(-1))
        (consumo,) = resultado.consumos
        asiento = AsientoContable.objects.get(origen_id=consumo.pk)
        self.assertEqual(asiento.fecha_asiento, dias(-1))
        movimientos = sorted((m.cuenta.codigo_cuenta, m.tipo_movimiento, m.importe_movimiento) for m in asiento.movimientos.select_related("cuenta"))
        self.assertEqual(movimientos, sorted([(cuentas.INSUMOS_EN_STOCK, "H", Decimal("37.50")), (cuentas.GASTOS_DE_MANTENIMIENTO_DE_HARDWARE, "D", Decimal("37.50"))]))
        self.assertEqual(resultado.asientos, [asiento])
        self.assertEqual(asiento.descripcion_asiento, consumo.descripcion_evento[:300])
        verificar_invariantes_contables()

    def test_post_g_un_asiento_por_consumo(self):
        """Regla 1 de ``docs/api/asientos.md``: un origen, un asiento; con dos repuestos, dos asientos y dos números correlativos."""
        rele, fusible = self.repuesto(libre=10), self.repuesto("Fusible", libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        resultado = self.concretar(orden, agregados=[(fusible.pk, Decimal("1"))])
        self.assertEqual(len(resultado.consumos), 2)
        self.assertEqual(sorted(a.numero_asiento for a in resultado.asientos), [1, 2])
        self.assertEqual(AsientoContable.objects.count(), 2)
        verificar_invariantes_contables()

    def test_post_g_sin_asiento_si_el_monto_es_cero_con_cero_centavos(self):
        """H11: un consumo cuyo monto redondea a $ 0,00 (0,001 kg × $ 0,01) se crea y no tiene asiento ni error. (La base exige precio mayor que cero: un repuesto «de precio $ 0» no existe.)"""
        cable = self.repuesto_con_unidad("Cable", "kg", "0.01", 10)
        orden = self.orden_manual(repuestos=[(cable, "0.001")])
        resultado = self.concretar(orden)
        (consumo,) = resultado.consumos
        self.assertEqual(consumo.monto_consumo, Decimal("0.00"))
        self.assertEqual((resultado.asientos, AsientoContable.objects.count()), ([], 0))

    def test_post_g_sin_repuestos_ningun_asiento(self):
        orden = self.orden_manual()
        resultado = self.concretar(orden)
        self.assertEqual((resultado.consumos, resultado.asientos), ([], []))
        self.assertFalse(AsientoContable.objects.exists())

    def test_ext_h10_una_fecha_del_hecho_anterior_al_ejercicio_se_asienta_con_la_fecha_de_hoy_y_la_nota(self):
        """H10 y D-102: la fecha del hecho (desde la creación de la orden) puede ser anterior al primer ejercicio; el asiento automático NO se rechaza: va con la fecha de HOY y la nota «Fecha del hecho…»; el consumo y la bitácora conservan la fecha del hecho. Mismo criterio que ``asientos_de_produccion``."""
        rele = self.repuesto_con_unidad("Relé", "unidad", "10.00", 10)
        orden = self.orden_manual(repuestos=[(rele, 2)], fecha_creacion_orden=dias(-10))
        self.assertEqual(self.ejercicio.fecha_inicio_ejercicio, hoy())  # el ejercicio empieza hoy: dias(-5) es anterior al primer ejercicio
        resultado = self.concretar(orden, fecha=dias(-5))
        (consumo,) = resultado.consumos
        self.assertEqual((consumo.fecha_consumo, consumo.fecha_bitacora), (dias(-5), dias(-5)))
        self.assertEqual(Bitacora.objects.get(tipo_evento="mantenimiento").fecha_bitacora, dias(-5))
        (asiento,) = resultado.asientos
        self.assertEqual(asiento.fecha_asiento, hoy())
        self.assertIn(f"Fecha del hecho: {dias(-5):%d/%m/%Y} (anterior al primer ejercicio); se registra con la fecha de hoy.", asiento.descripcion_asiento)
        verificar_invariantes_contables()

    # ---- postcondición h: alertas de stock ----

    def test_post_h_se_reevaluan_las_alertas_de_stock_de_cada_repuesto_tocado(self):
        """Postcondición h: si lo usado deja el stock bajo el mínimo, nace la alerta «insumo bajo el mínimo»; si el stock queda consistente, se resuelve la «stock inconsistente»."""
        rele = self.repuesto(libre=10)
        type(rele).objects.filter(pk=rele.pk).update(cant_min_insumo=Decimal("5"))
        orden = self.orden_manual(repuestos=[(rele, 8)])
        self.concretar(orden)
        activas = Alerta.objects.filter(estado_alerta="activa", tipo_alerta="inv_insumo_bajo_minimo")
        self.assertEqual(activas.count(), 1)

    def test_post_h_una_reserva_cancelada_libera_la_inconsistencia_y_resuelve_la_alerta(self):
        """Regla 3 de ``docs/api/stock.md``: cerrar reservas reevalúa las alertas del insumo (la «stock inconsistente» se resuelve «cualquiera sea la operación que lo logre»)."""
        rele = self.repuesto(libre=2)
        orden = self.orden_manual(repuestos=[(rele, 5)])  # lo reservado supera el stock: inconsistente
        from inventario.servicios import alertas_de_stock

        alertas_de_stock.reevaluar_alertas_del_insumo(rele.pk)
        self.assertTrue(Alerta.objects.filter(estado_alerta="activa", tipo_alerta="inv_stock_inconsistente").exists())
        self.concretar(orden, usados={self.reservas[0].pk: Decimal("0")})
        self.assertFalse(Alerta.objects.filter(estado_alerta="activa", tipo_alerta="inv_stock_inconsistente").exists())

    # ---- postcondición i: avisos ----

    def test_post_i_el_agronomo_recibe_el_aviso_con_el_resultado(self):
        """Postcondición i y D-111 punto 14: título «Se concretó la orden OT-0231», detalle «{Técnico}: {trabajo}»; el Técnico no se avisa a sí mismo."""
        orden = self.orden_manual()
        self.concretar(orden, trabajo="Cambié el relé")
        aviso = Notificacion.objects.get(destinatario=self.laura)
        self.assertEqual(aviso.titulo, f"Se concretó la orden {orden.codigo}")
        self.assertEqual(aviso.detalle, "Tomás Quiroga: Cambié el relé")
        self.assertFalse(Notificacion.objects.filter(destinatario=self.tecnico).exists())
        self.assertFalse(Notificacion.objects.filter(destinatario=self.gerente).exists())  # con Agrónomo activo, solo él

    def test_post_i_sin_agronomo_activo_el_aviso_va_a_los_gerentes_activos(self):
        self.laura_inactiva()
        orden = self.orden_manual()
        self.concretar(orden)
        self.assertEqual(Notificacion.objects.filter(destinatario=self.gerente).count(), 1)
        self.assertFalse(Notificacion.objects.filter(destinatario=self.laura).exists())

    def test_post_i_si_un_equipo_no_se_pudo_reparar_el_aviso_dice_los_dos_caminos(self):
        """Postcondición i: «{identificadores} no se pudieron reparar: dalos de baja desde su ficha o planificá un reemplazo.»"""
        orden = self.orden_manual(equipos=[self.actuador, self.sensor])
        self.concretar(orden, trabajo="Sin arreglo", resultados={self.actuador.pk: SIN_REPARAR, self.sensor.pk: FUNCIONANDO})
        detalle = Notificacion.objects.get(destinatario=self.laura).detalle
        self.assertEqual(detalle, "Tomás Quiroga: Sin arreglo norte/extractor no se pudieron reparar: dalos de baja desde su ficha o planificá un reemplazo.")

    # ---- postcondición j: auditoría ----

    def test_post_j_un_solo_registro_con_todo_lo_creado_y_cambiado(self):
        """Postcondición j (D-36): UN registro ``concrecion_mantenimiento`` con la orden, la bitácora, los consumos, las reservas, los equipos que cambiaron, las alertas resueltas y los asientos."""
        rele = self.repuesto(libre=10)
        self.fuera_de_servicio(self.actuador)
        alerta = self.alerta_de_falla(self.actuador)
        orden = self.orden_manual(equipos=[self.actuador, self.sensor], repuestos=[(rele, 2)])
        resultado = self.concretar(orden, resultados={self.actuador.pk: FUNCIONANDO, self.sensor.pk: SIN_REPARAR})
        self.assertEqual(RegistroAuditoria.objects.filter(accion="concrecion_mantenimiento").count(), 1)
        registro = self.registro()
        self.assertEqual(registro.usuario_id, self.tecnico.pk)
        afectados = {(a["modelo"], a["id"]) for a in registro.afectados}
        esperados = {
            ("iot.mantenimientotecnico", orden.pk),
            ("produccion.bitacora", resultado.bitacora.pk),
            ("produccion.consumo", resultado.consumos[0].pk),
            ("produccion.reservainsumo", self.reservas[0].pk),
            ("contabilidad.asientocontable", resultado.asientos[0].pk),
            ("maestros.alerta", alerta.pk),
            (self.actuador._meta.label_lower, self.actuador.pk),
            (self.sensor._meta.label_lower, self.sensor.pk),
        }
        self.assertEqual(afectados, esperados)
        self.assertEqual([a["id"] for a in registro.detalle["datos"]["alertas_resueltas"]], [alerta.pk])

    def test_post_j_los_datos_y_los_cambios_del_registro(self):
        rele = self.repuesto("Relé 5 V", libre=10)
        fusible = self.repuesto("Fusible", libre=10)
        orden = self.orden_manual(equipos=[self.actuador, self.sensor], repuestos=[(rele, 3)], fecha_creacion_orden=dias(-2))
        self.concretar(orden, fecha=dias(-1), trabajo="Cambié el relé", resultados={self.actuador.pk: FUNCIONANDO, self.sensor.pk: SIN_REPARAR}, usados={self.reservas[0].pk: Decimal("2")}, agregados=[(fusible.pk, Decimal("1"))])
        detalle = self.registro().detalle
        datos = detalle["datos"]
        self.assertEqual((datos["fecha_del_trabajo"], datos["trabajo_realizado"]), (f"{dias(-1):%d/%m/%Y}", "Cambié el relé"))
        self.assertEqual([r["id"] for r in datos["equipos_funcionando"]], [self.actuador.pk])
        self.assertEqual([r["id"] for r in datos["equipos_sin_reparar"]], [self.sensor.pk])
        self.assertEqual(datos["repuestos_usados"], ["Relé 5 V: usado 2 unidad, devuelto 1 unidad", "Fusible: usado 1 unidad (sin reserva)"])
        self.assertNotIn("repuestos", datos)  # «repuestos» ya significa «Repuestos reservados» (IOT-08a)
        self.assertEqual(detalle["cambios"]["estado"], {"antes": "a_realizar", "despues": "concretada"})
        self.assertEqual(detalle["cambios"]["fecha_resolucion_orden"], {"antes": None, "despues": f"{hoy():%d/%m/%Y}"})
        self.assertEqual(
            detalle["cambios"]["estado_hardware"],
            {"antes": ["norte/temperatura: Activo"], "despues": ["norte/temperatura: Fuera de servicio"]},
        )

    def test_post_j_cada_clave_del_registro_tiene_su_etiqueta_y_sin_cambios_de_estado_no_hay_clave(self):
        """Las claves nuevas tienen etiqueta en ``RegistroAuditoria.ETIQUETAS`` (la pantalla no muestra la clave tal cual) y ninguna reusa una con otro sentido."""
        orden = self.orden_manual()
        self.concretar(orden)
        detalle = self.registro().detalle
        for clave in (*detalle["datos"], *detalle["cambios"]):
            self.assertIn(clave, RegistroAuditoria.ETIQUETAS, clave)
        self.assertNotIn("estado_hardware", detalle["cambios"])  # ningún equipo cambió
        filas = {fila[0] for fila in self.registro().filas_de_datos()}
        self.assertTrue({"Fecha del trabajo", "Trabajo realizado", "Equipos que quedaron funcionando", "Repuestos usados"} <= filas)

    # ---- regla 1: quién ----

    def test_regla_1_el_tecnico_asignado_con_la_cuenta_activa_concreta(self):
        orden = self.orden_manual()
        self.assertEqual(self.concretar(orden).orden.estado_orden, "concretada")

    def test_regla_1_otro_tecnico_no_concreta_una_orden_ajena(self):
        """Regla 1 y extensión 1a: la orden no es de este Técnico («se le asignó a otro Técnico»); no se registra nada."""
        self.sur()
        orden = self.orden_manual()
        for llamada in (lambda: self.concretar(orden, actor=self.otro_tecnico), lambda: self.resumir(orden, actor=self.otro_tecnico)):
            error = error_de(llamada)
            self.assertEqual(codigos_de(error, NON_FIELD_ERRORS), ["orden_de_otro"])
            self.assertEqual(error.messages, ["Esta orden ya no está a tu cargo para concretar: se le asignó a otro Técnico."])
        self.sin_rastro(orden)

    def test_regla_1_el_agronomo_el_gerente_y_otros_roles_no_concretan(self):
        """Regla 1: el Agrónomo y el Gerente cierran una orden cancelándola o volviendo a activar el equipo; concretar es del Técnico."""
        orden = self.orden_manual()
        for cuenta in (self.laura, self.gerente, self.capataz):
            for llamada in (mantenimiento.concretar_mantenimiento, mantenimiento.resumir_concrecion):
                with self.subTest(cuenta=cuenta.email, llamada=llamada.__name__), self.assertRaises(PermissionDenied):
                    llamada(cuenta, orden.pk, self.datos(orden))
        self.sin_rastro(orden)

    def test_regla_1_el_tecnico_con_la_cuenta_inactiva_no_concreta(self):
        orden = self.orden_manual()
        type(self.tecnico).objects.filter(pk=self.tecnico.pk).update(is_active=False)
        self.tecnico.refresh_from_db()
        with self.assertRaises(PermissionDenied):
            self.concretar(orden)
        self.sin_rastro(orden)

    def test_regla_1_la_cuenta_que_queda_inactiva_entre_el_resumen_y_la_confirmacion_no_concreta(self):
        """Después de bloquear se vuelve a verificar que quien actúa siga activo (``docs/patrones/bloqueos.md``): el objeto en memoria sigue «activo», la base no."""
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        self.resumir(orden)  # el resumen se muestra con la cuenta activa
        type(self.tecnico).objects.filter(pk=self.tecnico.pk).update(is_active=False)  # sin refresh_from_db: el actor de la confirmación todavía dice is_active
        self.assertTrue(self.tecnico.is_active)
        with self.assertRaises(PermissionDenied):
            self.concretar(orden)
        self.sin_rastro(orden)
        self.assertEqual(self.stock_de(rele), 10)

    # ---- extensión 1a ----

    def test_ext_1a_una_orden_cancelada_no_se_concreta_y_dice_por_que(self):
        orden = self.orden_manual(estado="cancelada", motivo_cancelacion="Ya no hace falta")
        error = error_de(lambda: self.concretar(orden))
        self.assertEqual(codigos_de(error, NON_FIELD_ERRORS), ["orden_no_pendiente"])
        self.assertEqual(error.messages, ["Esta orden ya no está a tu cargo para concretar: se canceló («Ya no hace falta»)."])
        self.assertFalse(Bitacora.objects.filter(tipo_evento="mantenimiento").exists())

    def test_ext_1a_una_orden_ya_concretada_no_se_concreta_dos_veces(self):
        """Garantía mínima: una orden se concreta una sola vez; la segunda no cambia nada."""
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        self.concretar(orden)
        error = error_de(lambda: self.concretar(orden))
        self.assertEqual(error.messages, ["Esta orden ya no está a tu cargo para concretar: ya se concretó."])
        self.assertEqual((Bitacora.objects.filter(tipo_evento="mantenimiento").count(), len(self.consumos(orden)), AsientoContable.objects.count()), (1, 1, 1))
        self.assertEqual(self.stock_de(rele), 8)

    def test_ext_1a_una_orden_traspasada_a_otro_tecnico_no_se_concreta(self):
        """Extensión 1a: el Gerente asignó otro Técnico entre el resumen y la confirmación (traspaso de IOT-07)."""
        self.sur()
        orden = self.orden_manual()
        self.resumir(orden)
        MantenimientoTecnico.objects.filter(pk=orden.pk).update(tecnico_id=self.otro_tecnico.pk)
        error = error_de(lambda: self.concretar(orden))
        self.assertEqual(codigos_de(error, NON_FIELD_ERRORS), ["orden_de_otro"])
        self.sin_rastro(orden)

    # ---- reglas 2 a 5 y extensión 5a ----

    def test_regla_2_la_fecha_va_desde_la_creacion_de_la_orden_hasta_hoy(self):
        """Regla 2: obligatoria, desde la fecha de creación de la orden hasta hoy (los dos extremos valen)."""
        orden = self.orden_manual(fecha_creacion_orden=dias(-4))
        for fecha in (dias(-5), dias(1), None, "", "29/11/2026", "2026-13-40", "ayer"):
            with self.subTest(fecha=fecha):
                self.assertEqual(codigos_de(error_de(lambda: self.concretar(orden, fecha=fecha)), "fecha"), ["fecha_invalida"])
        self.sin_rastro(orden)
        self.concretar(orden, fecha=dias(-4))
        otra = self.orden_manual(fecha_creacion_orden=dias(-4))
        self.concretar(otra, fecha=hoy().isoformat())  # un texto ISO también vale

    def test_regla_3_el_trabajo_es_obligatorio_de_1_a_300_caracteres_sin_espacios_al_borde(self):
        orden = self.orden_manual()
        for trabajo in ("", "   ", None):
            with self.subTest(trabajo=trabajo):
                self.assertEqual(codigos_de(error_de(lambda: self.concretar(orden, trabajo=trabajo)), "trabajo"), ["trabajo_obligatorio"])
        self.assertEqual(codigos_de(error_de(lambda: self.concretar(orden, trabajo="x" * 301)), "trabajo"), ["trabajo_largo"])
        self.assertEqual(codigos_de(error_de(lambda: self.concretar(orden, trabajo=" " + "x" * 301)), "trabajo"), ["trabajo_largo"])  # 301 sin los espacios del borde
        self.sin_rastro(orden)
        self.concretar(orden, trabajo="  " + "x" * 300 + "  ")  # sin los espacios del borde son 300: vale
        self.assertEqual(MantenimientoTecnico.objects.get(pk=orden.pk).estado_orden, "concretada")

    def test_regla_4_el_resultado_es_obligatorio_para_cada_equipo_y_no_admite_otros(self):
        """Regla 4: falta un equipo, sobra uno ajeno o el valor no es «funcionando» ni «sin_reparar»: ``resultado_incompleto``."""
        orden = self.orden_manual(equipos=[self.actuador, self.sensor])
        ajeno = fabricas.sensor(self.sistema, "norte/ajeno")
        casos = {
            "falta uno": {self.actuador.pk: FUNCIONANDO},
            "sobra uno ajeno": {self.actuador.pk: FUNCIONANDO, self.sensor.pk: FUNCIONANDO, ajeno.pk: FUNCIONANDO},
            "valor inválido": {self.actuador.pk: FUNCIONANDO, self.sensor.pk: "mas_o_menos"},
            "vacío": {self.actuador.pk: FUNCIONANDO, self.sensor.pk: ""},
            "ninguno": {},
        }
        for nombre, resultados in casos.items():
            with self.subTest(caso=nombre):
                self.assertIn("resultado_incompleto", codigos_de(error_de(lambda: self.concretar(orden, resultados=resultados)), "resultados"))
        self.sin_rastro(orden)

    def test_regla_5_las_cantidades_usadas_son_cero_o_mas_con_los_decimales_de_la_unidad(self):
        """Regla 5: el usado es 0 o más (puede pasar lo reservado), con los decimales que admite la unidad (los «unidad» son enteros)."""
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        for valor in (Decimal("-1"), Decimal("1.5"), "x", None):
            with self.subTest(usado=valor):
                self.assertIn("cantidad_invalida", codigos_de(error_de(lambda: self.concretar(orden, usados={self.reservas[0].pk: valor})), "usados"))
        self.sin_rastro(orden)

    def test_regla_5_un_agregado_es_mayor_que_cero_no_se_repite_ni_esta_ya_reservado(self):
        rele, fusible = self.repuesto(libre=10), self.repuesto("Fusible", libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        self.assertIn("cantidad_invalida", codigos_de(error_de(lambda: self.concretar(orden, agregados=[(fusible.pk, Decimal("0"))])), "agregados"))
        self.assertIn("cantidad_invalida", codigos_de(error_de(lambda: self.concretar(orden, agregados=[(fusible.pk, Decimal("-1"))])), "agregados"))
        self.assertIn("repuesto_repetido", codigos_de(error_de(lambda: self.concretar(orden, agregados=[(fusible.pk, Decimal("1")), (fusible.pk, Decimal("2"))])), "agregados"))
        self.assertIn("repuesto_repetido", codigos_de(error_de(lambda: self.concretar(orden, agregados=[(rele.pk, Decimal("1"))])), "agregados"))  # ya está reservado en la orden
        self.sin_rastro(orden)

    def test_regla_5_un_agregado_es_de_la_categoria_habilitado_y_activo_en_el_invernadero(self):
        """Regla 5: un repuesto de otra categoría, no habilitado, inactivo, deshabilitado en el invernadero o de otro invernadero da ``repuesto_invalido``."""
        otra_categoria = self.repuesto("Detergente", libre=5, categoria="limpieza")
        inactivo = self.repuesto("Inactivo", libre=5, activo=False)
        deshabilitado = self.repuesto("Deshabilitado", libre=5)
        type(deshabilitado).objects.filter(pk=deshabilitado.pk).update(estado_insumo_invernadero="inactivo")
        de_sur = self.repuesto("De Sur", libre=5, invernadero=self.sur())
        orden = self.orden_manual()
        for existencia in (otra_categoria, inactivo, deshabilitado, de_sur):
            with self.subTest(repuesto=existencia.insumo.nombre_insumo):
                self.assertIn("repuesto_invalido", codigos_de(error_de(lambda: self.concretar(orden, agregados=[(existencia.pk, Decimal("1"))])), "agregados"))
        self.assertIn("repuesto_invalido", codigos_de(error_de(lambda: self.concretar(orden, agregados=[(999999, Decimal("1"))])), "agregados"))
        self.sin_rastro(orden)

    def test_ext_5a_todos_los_errores_de_campo_vienen_juntos(self):
        """Extensión 5a y UI-06: cada error junto a su campo, todos a la vez."""
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        error = error_de(lambda: self.concretar(orden, fecha=dias(2), trabajo="", resultados={}, usados={self.reservas[0].pk: Decimal("-3")}, agregados=[(999999, Decimal("1"))]))
        self.assertEqual({"fecha", "trabajo", "resultados", "usados", "agregados"}, set(error.error_dict))
        self.sin_rastro(orden)

    # ---- extensión 5c ----

    def test_ext_5c_un_actuador_activo_sin_reparar_con_un_comando_pendiente_espera_su_resultado(self):
        """Extensión 5c: no se puede dejar fuera de servicio un actuador activo con un comando pendiente (como IOT-MOD-HDW y planificar con «sacar de servicio»)."""
        self.comando_pendiente(True)
        orden = self.orden_manual()
        error = error_de(lambda: self.concretar(orden, resultados={self.actuador.pk: SIN_REPARAR}))
        self.assertEqual(codigos_de(error, "resultados"), ["comando_pendiente"])
        self.assertIn("norte/extractor tiene un comando pendiente", error.error_dict["resultados"][0].message)
        self.sin_rastro(orden)
        self.assertEqual(self.estado(self.actuador), "activo")
        self.concretar(orden, resultados={self.actuador.pk: FUNCIONANDO})  # «funcionando» con un comando pendiente sigue igual: el actuador queda como estaba

    # ---- extensión 7b y reservas ----

    def test_ext_7b_un_equipo_que_cambio_de_estado_entre_el_resumen_y_la_confirmacion_no_se_concreta(self):
        """Extensión 7b: el resumen muestra el estado de cada equipo (``estados_vistos``); si cambió, no se registra nada y se informa."""
        orden = self.orden_manual()
        vistos = {self.actuador.pk: "activo"}
        self.resumir(orden)
        self.fuera_de_servicio(self.actuador)  # otra operación lo sacó de servicio
        error = error_de(lambda: self.concretar(orden, estados_vistos=vistos))
        self.assertEqual(codigos_de(error, NON_FIELD_ERRORS), ["equipos_cambiaron"])
        self.assertIn("norte/extractor", error.messages[0])
        self.sin_rastro(orden)
        self.assertEqual(self.estado(self.actuador), "fuera_de_servicio")

    def test_ext_7b_sin_estados_vistos_no_se_compara(self):
        orden = self.orden_manual()
        self.fuera_de_servicio(self.actuador)
        self.assertEqual(self.concretar(orden, estados_vistos=None).orden.estado_orden, "concretada")

    def test_ext_7b_la_orden_cancelada_entre_el_resumen_y_la_confirmacion_no_se_concreta(self):
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        self.resumir(orden)
        from iot.servicios import mantenimiento as api_cancelacion

        api_cancelacion.cancelar_mantenimiento(self.laura, orden.pk, "Ya no hace falta")
        error = error_de(lambda: self.concretar(orden))
        self.assertEqual(codigos_de(error, NON_FIELD_ERRORS), ["orden_no_pendiente"])
        self.assertFalse(Bitacora.objects.filter(tipo_evento="mantenimiento").exists())
        self.assertFalse(Consumo.objects.exists())
        self.assertEqual(ReservaInsumo.objects.get(pk=self.reservas[0].pk).estado, "cancelada")  # la cerró la cancelación, no la concreción
        self.assertEqual(self.stock_de(rele), 10)

    def test_ext_7b_un_comando_pendiente_que_aparece_despues_del_resumen_se_rechaza(self):
        orden = self.orden_manual()
        resultados = {self.actuador.pk: SIN_REPARAR}
        self.resumir(orden, resultados=resultados)
        self.comando_pendiente(True)
        self.assertEqual(codigos_de(error_de(lambda: self.concretar(orden, resultados=resultados)), "resultados"), ["comando_pendiente"])
        self.sin_rastro(orden)

    def test_ext_7b_las_reservas_que_ya_no_son_las_del_resumen_se_rechazan_y_no_se_consume_nada(self):
        """Las reservas de la orden cambiaron (una se canceló): ``ordenes_cambiaron``, sin consumir lo que sí llegó."""
        rele, fusible = self.repuesto(libre=10), self.repuesto("Fusible", libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2), (fusible, 1)])
        datos_del_resumen = self.datos(orden)
        reservas_de_produccion.cancelar(self.reservas[1])
        error = error_de(lambda: mantenimiento.concretar_mantenimiento(self.tecnico, orden.pk, datos_del_resumen))
        self.assertEqual(codigos_de(error, NON_FIELD_ERRORS), ["ordenes_cambiaron"])
        self.assertFalse(Consumo.objects.exists())
        self.assertEqual(ReservaInsumo.objects.get(pk=self.reservas[0].pk).estado, "activa")
        self.assertEqual(self.stock_de(rele), 10)

    def test_ext_7b_falta_una_reserva_en_los_datos_tambien_es_ordenes_cambiaron(self):
        rele, fusible = self.repuesto(libre=10), self.repuesto("Fusible", libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2), (fusible, 1)])
        error = error_de(lambda: self.concretar(orden, usados={self.reservas[0].pk: Decimal("2")}))
        self.assertEqual(codigos_de(error, NON_FIELD_ERRORS), ["ordenes_cambiaron"])
        self.sin_rastro(orden)

    # ---- seguridad: la reserva tiene que ser de la orden ----

    def test_seguridad_el_id_de_una_reserva_de_otra_orden_se_rechaza_y_no_se_consume_nada(self):
        """El id de reserva que llega por POST tiene que pertenecer a la orden: con el de una reserva de OTRA orden (aun del mismo Técnico) se rechaza y no se consume ni se cierra nada, ni en la ajena ni en la propia."""
        rele, fusible = self.repuesto(libre=10), self.repuesto("Fusible", libre=10)
        propia = self.orden_manual(repuestos=[(rele, 2)])
        reservas_propias = list(self.reservas)
        ajena = self.orden_manual(equipos=[self.sensor], repuestos=[(fusible, 3)])
        reserva_ajena = self.reservas[0]
        for usados in ({reserva_ajena.pk: Decimal("3")}, {reservas_propias[0].pk: Decimal("2"), reserva_ajena.pk: Decimal("3")}):
            with self.subTest(usados=sorted(usados)):
                error = error_de(lambda: self.concretar(propia, usados=usados))
                self.assertEqual(codigos_de(error, NON_FIELD_ERRORS), ["ordenes_cambiaron"])
        self.assertEqual(ReservaInsumo.objects.get(pk=reserva_ajena.pk).estado, "activa")
        self.assertEqual(ReservaInsumo.objects.get(pk=reservas_propias[0].pk).estado, "activa")
        self.assertFalse(Consumo.objects.exists())
        self.assertEqual((self.stock_de(rele), self.stock_de(fusible)), (10, 10))
        self.assertFalse(AsientoContable.objects.exists())
        self.assertEqual(MantenimientoTecnico.objects.get(pk=ajena.pk).estado_orden, "a_realizar")

    # ---- todo o nada ----

    def test_garantia_un_fallo_forzado_despues_del_asiento_no_deja_nada(self):
        """Garantía mínima: la orden, la bitácora, los consumos, los movimientos de stock, los asientos, los cambios de estado, las alertas y el log se registran juntos o no se registra nada."""
        rele = self.repuesto(libre=10)
        self.fuera_de_servicio(self.actuador)
        alerta = self.alerta_de_falla(self.actuador)
        orden = self.orden_manual(equipos=[self.actuador, self.sensor], repuestos=[(rele, 2)])
        original = RegistroAuditoria.objects.registrar

        def falla_al_auditar_la_concrecion(*args, **kwargs):
            if kwargs.get("accion") == RegistroAuditoria.Accion.CONCRECION_MANTENIMIENTO:
                raise RuntimeError("fallo forzado después del asiento")
            return original(*args, **kwargs)

        with mock.patch.object(RegistroAuditoria.objects, "registrar", side_effect=falla_al_auditar_la_concrecion), self.assertRaises(RuntimeError):
            self.concretar(orden, resultados={self.actuador.pk: FUNCIONANDO, self.sensor.pk: SIN_REPARAR})
        self.sin_rastro(orden)
        self.assertFalse(AsientoContable.objects.exists())
        self.assertEqual(self.stock_de(rele), 10)
        self.assertEqual(LoteInsumo.objects.get(insumo_invernadero=rele).cantidad_disponible, 10)
        self.assertEqual((self.estado(self.actuador), self.estado(self.sensor)), ("fuera_de_servicio", "activo"))
        self.assertEqual(Alerta.objects.get(pk=alerta.pk).estado_alerta, "activa")
        self.assertEqual(self.ejercicio.__class__.objects.get(pk=self.ejercicio.pk).ultimo_numero_asiento, 0)


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Extensión 7a: sin ejercicio no hay asiento (CON-05)
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


class IotCncMntSinContabilidadTests(IotCncMntBase):
    """Extensión 7a y precondición c: con repuestos con precio y la contabilidad no iniciada, no se concreta (``contabilidad_no_iniciada``, que NO se atrapa); sin repuestos o con monto $ 0,00, sí.
    Va acá y no en ``contabilidad/tests/test_contabilidad_no_iniciada.py`` (como dice la tarea): A1 de D-37 no deja que ``contabilidad`` importe ``iot`` y los demás casos de uso con asiento hicieron lo mismo."""

    CON_EJERCICIO = False

    def test_ext_7a_con_repuestos_con_precio_y_sin_ejercicio_no_se_concreta(self):
        """Extensión 7a: ``ErrorContable`` ``contabilidad_no_iniciada`` (no se atrapa: lo atiende el middleware); no queda la orden concretada, ni el consumo, ni el stock descontado, ni nada."""
        rele = self.repuesto(libre=10)
        fusible = self.repuesto("Fusible", libre=10)
        self.fuera_de_servicio(self.actuador)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        with self.assertRaises(ErrorContable) as contexto:
            self.concretar(orden, agregados=[(fusible.pk, Decimal("1"))])
        self.assertEqual(contexto.exception.codigo, "contabilidad_no_iniciada")
        self.sin_rastro(orden)
        self.assertEqual((self.stock_de(rele), self.stock_de(fusible)), (10, 10))
        self.assertEqual(self.estado(self.actuador), "fuera_de_servicio")  # el cambio de estado también se deshizo
        self.assertFalse(EjercicioContable.objects.exists())

    def test_ext_7a_con_repuestos_de_monto_cero_se_concreta_sin_asiento(self):
        """El monto $ 0,00 (la base no admite un precio de referencia $ 0: sale por redondeo) no tiene asiento (H11)… pero ``registrar_asiento_automatico`` pide el ejercicio igual; por eso se concreta sin tocarlo."""
        cable = self.repuesto_con_unidad("Cable", "kg", "0.01", 10)
        orden = self.orden_manual(repuestos=[(cable, "0.001")])
        resultado = self.concretar(orden)
        self.assertEqual((resultado.orden.estado_orden, resultado.asientos), ("concretada", []))
        self.assertEqual(self.consumos(orden)[0].monto_consumo, Decimal("0.00"))

    def test_ext_7a_con_repuestos_reservados_pero_sin_usar_nada_se_concreta(self):
        """Sin consumo no hay asiento: con todo lo reservado devuelto, no hace falta el ejercicio."""
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        self.assertEqual(self.concretar(orden, usados={self.reservas[0].pk: Decimal("0")}).orden.estado_orden, "concretada")

    def test_ext_7a_sin_repuestos_se_concreta_igual(self):
        orden = self.orden_manual()
        resultado = self.concretar(orden)
        self.assertEqual((resultado.orden.estado_orden, resultado.asientos), ("concretada", []))
        self.assertFalse(AsientoContable.objects.exists())

    def test_ext_7a_con_el_ejercicio_iniciado_se_concreta_con_su_asiento(self):
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        iniciar_contabilidad_para_pruebas()
        resultado = self.concretar(orden)
        self.assertEqual((resultado.orden.estado_orden, len(resultado.asientos)), ("concretada", 1))
        verificar_invariantes_contables()

    def test_ext_7a_el_resumen_no_pide_el_ejercicio(self):
        """El resumen no asienta: se puede ver sin ejercicio (el rechazo es al confirmar)."""
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        self.assertEqual(len(self.resumir(orden).repuestos), 1)


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# IOT-CNS-MNT, reglas 3 y 4: la ficha de una orden concretada y el botón «Concretar»
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


class IotCncMntFichaTests(IotCncMntBase):
    """La ficha de una orden concretada (regla 3 de IOT-CNS-MNT): el trabajo y el resultado de cada equipo salen del registro de auditoría ``concrecion_mantenimiento`` (el modelo no tiene dónde guardarlos); la fecha y el
    Técnico, de la bitácora. ``FichaDeMantenimiento`` suma ``bitacora``, ``consumos``, ``trabajo`` y ``resultados`` (``{equipo_id: texto}``)."""

    def bitacora_a_mano(self, **extra):
        datos = dict(invernadero=self.norte, fecha_bitacora=dias(-1), hora_bitacora=datetime.time(10, 30), tipo_evento="mantenimiento", responsable=self.tecnico, descripcion_evento="OT-9999 · Reparación: Cambié el cable. Funcionando: norte/extractor.")
        return Bitacora.objects.create(**(datos | extra))

    def test_la_ficha_de_una_concretada_muestra_el_trabajo_y_el_resultado_de_cada_equipo_de_la_auditoria(self):
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(equipos=[self.actuador, self.sensor], repuestos=[(rele, 2)], fecha_creacion_orden=dias(-3))
        self.concretar(orden, fecha=dias(-1), trabajo="Cambié el relé", resultados={self.actuador.pk: FUNCIONANDO, self.sensor.pk: SIN_REPARAR})
        ficha = mantenimiento.ficha_de_mantenimiento(self.laura, orden.pk)
        self.assertEqual(ficha.trabajo, "Cambié el relé")
        self.assertEqual(ficha.resultados, {self.actuador.pk: "Quedó funcionando", self.sensor.pk: "No se pudo reparar"})
        self.assertEqual((ficha.bitacora.fecha_bitacora, ficha.bitacora.responsable_id), (dias(-1), self.tecnico.pk))
        self.assertEqual(len(ficha.consumos), 1)
        self.assertEqual([r.estado for r in ficha.reservas], ["consumida"])
        self.assertEqual((ficha.puede_cancelar, ficha.puede_concretar), (False, False))

    def test_la_ficha_no_depende_del_estado_actual_de_los_equipos(self):
        """El resultado va guardado como referencias: no cambia si el equipo se da de baja o cambia de estado después, y nunca muestra el estado actual como si fuera el resultado."""
        orden = self.orden_manual(equipos=[self.actuador, self.sensor])
        self.concretar(orden, resultados={self.actuador.pk: FUNCIONANDO, self.sensor.pk: FUNCIONANDO})
        Hardware.objects.filter(pk=self.sensor.pk).update(estado_hardware="inactivo")
        self.fuera_de_servicio(self.actuador)
        ficha = mantenimiento.ficha_de_mantenimiento(self.laura, orden.pk)
        self.assertEqual(ficha.resultados, {self.actuador.pk: "Quedó funcionando", self.sensor.pk: "Quedó funcionando"})

    def test_la_ficha_sin_registro_de_auditoria_muestra_la_descripcion_de_la_bitacora_en_lugar_del_trabajo(self):
        """Si falta el registro de auditoría, el trabajo es la descripción del registro de bitácora (R056); los resultados no se saben: «—»."""
        orden = self.orden(estado="concretada", registro_bitacora=self.bitacora_a_mano())
        ficha = mantenimiento.ficha_de_mantenimiento(self.laura, orden.pk)
        self.assertEqual(ficha.trabajo, "OT-9999 · Reparación: Cambié el cable. Funcionando: norte/extractor.")
        self.assertEqual(ficha.resultados, {self.actuador.pk: "—"})

    def test_la_ficha_sin_auditoria_ni_bitacora_muestra_un_guion(self):
        orden = self.orden(estado="concretada")
        ficha = mantenimiento.ficha_de_mantenimiento(self.laura, orden.pk)
        self.assertEqual((ficha.trabajo, ficha.resultados, ficha.bitacora, ficha.consumos), ("—", {self.actuador.pk: "—"}, None, []))

    def test_la_ficha_de_una_a_realizar_no_trae_trabajo_ni_bitacora(self):
        ficha = mantenimiento.ficha_de_mantenimiento(self.laura, self.orden_manual().pk)
        self.assertEqual((ficha.bitacora, ficha.consumos), (None, []))

    def test_regla_4_el_tecnico_asignado_con_la_cuenta_activa_puede_concretar_una_orden_a_realizar(self):
        """Regla 4: «Concretar» para el Técnico asignado con la cuenta activa; solo si la orden está «a realizar»."""
        orden = self.orden_manual()
        ficha = mantenimiento.ficha_de_mantenimiento(self.tecnico, orden.pk)
        self.assertEqual((ficha.puede_concretar, ficha.puede_cancelar), (True, False))
        self.concretar(orden)
        self.assertFalse(mantenimiento.ficha_de_mantenimiento(self.tecnico, orden.pk).puede_concretar)
        cancelada = self.orden_manual(estado="cancelada", motivo_cancelacion="x")
        self.assertFalse(mantenimiento.ficha_de_mantenimiento(self.tecnico, cancelada.pk).puede_concretar)

    def test_regla_4_el_agronomo_y_el_gerente_no_ven_concretar(self):
        orden = self.orden_manual()
        for cuenta in (self.laura, self.gerente):
            self.assertFalse(mantenimiento.ficha_de_mantenimiento(cuenta, orden.pk).puede_concretar)


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Agregados de la revisión del paso 3 (29/11/2026)
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


class IotCncMntRevisionTests(IotCncMntBase):
    """Pruebas que pidió la revisión del paso 3: el mensaje de 1a no revela datos, los destinatarios del aviso, 5c con un actuador fuera de servicio, el resumen que no escribe y el doble toque."""

    def test_ext_1a_el_mensaje_de_una_orden_reasignada_no_revela_datos_de_la_orden(self):
        """Extensión 1a: «se le asignó a otro Técnico» no nombra al otro Técnico, ni el código, la descripción, el invernadero o los equipos de la orden."""
        self.sur()
        orden = self.orden_manual(descripcion_orden="Descripción reservada de la orden")
        MantenimientoTecnico.objects.filter(pk=orden.pk).update(tecnico_id=self.otro_tecnico.pk)
        error = error_de(lambda: self.concretar(orden))
        self.assertEqual(error.messages, ["Esta orden ya no está a tu cargo para concretar: se le asignó a otro Técnico."])
        for dato in (self.otro_tecnico.email, "Rosa", "Paz", orden.codigo, "Descripción reservada", "Norte", "norte/extractor"):
            self.assertNotIn(dato, error.messages[0])

    def test_ext_1a_el_mensaje_de_una_orden_que_nunca_fue_del_tecnico_tampoco_revela_datos(self):
        """Quien nunca tuvo la orden (otro Técnico) recibe el mismo mensaje genérico: no sirve para averiguar nada de ella."""
        self.sur()
        orden = self.orden_manual(descripcion_orden="Descripción reservada de la orden")
        error = error_de(lambda: self.concretar(orden, actor=self.otro_tecnico))
        self.assertEqual(error.messages, ["Esta orden ya no está a tu cargo para concretar: se le asignó a otro Técnico."])
        self.assertNotIn(orden.codigo, error.messages[0])

    def test_post_i_sin_agronomo_activo_recibe_el_unico_gerente_activo_y_no_uno_inactivo(self):
        """Postcondición i y D-111 punto 14: sin Agrónomo activo, el aviso va a los Gerentes activos. D-09 (``un_solo_gerente_activo``) permite uno solo: un Gerente anterior, ya inactivo, no recibe nada."""
        from core.tests.fabricas import crear_gerente

        self.laura_inactiva()
        anterior = crear_gerente("gerente.anterior@infoponia.com", activo=False)
        orden = self.orden_manual()
        self.concretar(orden)
        self.assertEqual(Notificacion.objects.filter(destinatario=self.gerente).count(), 1)
        self.assertFalse(Notificacion.objects.filter(destinatario=anterior).exists())
        self.assertFalse(Notificacion.objects.filter(destinatario=self.laura).exists())

    def test_post_i_sin_agronomo_ni_gerente_activo_se_concreta_sin_aviso_y_sin_error(self):
        self.laura_inactiva()
        type(self.gerente).objects.filter(pk=self.gerente.pk).update(is_active=False)
        orden = self.orden_manual()
        resultado = self.concretar(orden)
        self.assertEqual(resultado.orden.estado_orden, "concretada")
        self.assertFalse(Notificacion.objects.exists())

    def test_ext_5c_un_actuador_que_ya_estaba_fuera_de_servicio_y_no_se_pudo_reparar_no_cambia_ni_da_comando_pendiente(self):
        """Extensión 5c: solo cuenta para un actuador ACTIVO; uno que ya estaba fuera de servicio sigue así aunque tenga un comando pendiente."""
        self.fuera_de_servicio(self.actuador)
        self.comando_pendiente(True)
        orden = self.orden_manual()
        resultado = self.concretar(orden, resultados={self.actuador.pk: SIN_REPARAR})
        self.assertEqual(self.estado(self.actuador), "fuera_de_servicio")
        self.assertEqual(resultado.orden.estado_orden, "concretada")

    def test_paso_5_el_resumen_completo_no_escribe_nada_de_nada(self):
        """El resumen (paso 5) con repuestos, equipos que cambiarían de estado y un faltante: no deja consumo, reserva cerrada, asiento, cambio de estado, aviso ni auditoría."""
        rele = self.repuesto(libre=1)
        self.fuera_de_servicio(self.actuador)
        orden = self.orden_manual(equipos=[self.actuador, self.sensor], repuestos=[(rele, 3)])
        registros = RegistroAuditoria.objects.count()
        self.resumir(orden, resultados={self.actuador.pk: FUNCIONANDO, self.sensor.pk: SIN_REPARAR})
        self.sin_rastro(orden)
        self.assertEqual(RegistroAuditoria.objects.count(), registros)
        self.assertEqual((self.estado(self.actuador), self.estado(self.sensor)), ("fuera_de_servicio", "activo"))
        self.assertFalse(Notificacion.objects.exists())
        self.assertFalse(LoteInsumo.objects.filter(es_faltante_sin_lote=True).exists())
        self.assertEqual(self.stock_de(rele), 1)

    def test_garantia_el_doble_toque_no_duplica_consumos_asientos_ni_avisos(self):
        """Garantía mínima («una orden se concreta una sola vez»): la segunda confirmación da ``orden_no_pendiente`` («ya se concretó») y no duplica nada."""
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        self.concretar(orden)
        error = error_de(lambda: self.concretar(orden))
        self.assertEqual(codigos_de(error, NON_FIELD_ERRORS), ["orden_no_pendiente"])
        self.assertEqual(error.messages, ["Esta orden ya no está a tu cargo para concretar: ya se concretó."])
        self.assertEqual(len(self.consumos(orden)), 1)
        self.assertEqual(AsientoContable.objects.count(), 1)
        self.assertEqual(Notificacion.objects.filter(destinatario=self.laura).count(), 1)
        self.assertEqual(RegistroAuditoria.objects.filter(accion="concrecion_mantenimiento").count(), 1)
        self.assertEqual(self.stock_de(rele), 8)

    def test_sin_lotes_un_repuesto_reservado_sin_ningun_lote_con_usado_cero_se_concreta(self):
        """Con usado 0 no hay de dónde descontar nada: no hay error, la reserva se cancela y la orden se concreta."""
        sin_lotes = self.repuesto("Sin lotes", libre=0)
        orden = self.orden_manual(repuestos=[(sin_lotes, 2)])
        self.concretar(orden, usados={self.reservas[0].pk: Decimal("0")})
        self.assertEqual(MantenimientoTecnico.objects.get(pk=orden.pk).estado_orden, "concretada")
        self.assertEqual(ReservaInsumo.objects.get(pk=self.reservas[0].pk).estado, "cancelada")



# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# El nodo en la auditoría y la ficha, y la robustez de las vistas de IOT-08a frente a «²» (pedidos de la revisión del paso 4)
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


class IotCncMntNodoEnLaFichaTests(IotCncMntBase):
    """El nodo no cambia de estado (regla 4), pero su resultado SÍ queda en el registro de auditoría (``equipos_funcionando`` / ``equipos_sin_reparar``) para que la ficha le muestre su «Resultado»."""

    def test_post_j_el_nodo_quedo_funcionando_figura_en_la_auditoria_y_en_la_ficha(self):
        orden = self.orden_manual(equipos=[self.nodo, self.actuador])
        resultado = self.concretar(orden, resultados={self.nodo.pk: FUNCIONANDO, self.actuador.pk: FUNCIONANDO})
        datos = self.registro().detalle["datos"]
        self.assertIn(self.nodo.pk, [r["id"] for r in datos["equipos_funcionando"]])
        self.assertNotIn(self.nodo.pk, [r["id"] for r in datos["equipos_sin_reparar"]])
        self.assertEqual(mantenimiento.ficha_de_mantenimiento(self.laura, orden.pk).resultados[self.nodo.pk], "Quedó funcionando")
        self.assertEqual(resultado.activados, [])  # no cambió de estado

    def test_post_j_el_nodo_sin_reparar_figura_en_la_auditoria_y_en_la_ficha_aunque_no_este_en_el_resultado(self):
        """No se pudo reparar: queda en ``equipos_sin_reparar`` y en la ficha, pero NO en ``ResultadoConcrecion.sin_reparar`` (no cambió de estado) ni entre los afectados del registro."""
        orden = self.orden_manual(equipos=[self.nodo])
        resultado = self.concretar(orden, resultados={self.nodo.pk: SIN_REPARAR})
        registro = self.registro()
        self.assertEqual([r["id"] for r in registro.detalle["datos"]["equipos_sin_reparar"]], [self.nodo.pk])
        self.assertEqual(mantenimiento.ficha_de_mantenimiento(self.laura, orden.pk).resultados[self.nodo.pk], "No se pudo reparar")
        self.assertEqual(resultado.sin_reparar, [])
        self.assertNotIn(self.nodo._meta.label_lower, {a["modelo"] for a in registro.afectados})
        self.assertEqual(self.estado(self.nodo), "activo")


class IotCncMntRobustezDeLasVistasTests(IotCncMntBase):
    """Una URL o un POST con «²» (un dígito para ``str.isdigit`` pero no para ``int``) responde como un valor inválido cualquiera, nunca con un 500 (código de IOT-08a: ``views_mantenimiento.py`` y ``datos_para_planificar``)."""

    def setUp(self):
        super().setUp()
        self.client.force_login(self.laura)
        self.planificar = reverse("iot:mantenimiento_planificar") + f"?invernadero={self.norte.pk}"

    def test_la_pagina_de_la_lista_con_un_digito_raro_es_la_primera(self):
        """``_numero`` (línea 46): ``?pagina=²`` vale como una página que no es un número: la primera."""
        respuesta = self.client.get(reverse("iot:mantenimientos") + f"?invernadero={self.norte.pk}&pagina=%C2%B2")
        self.assertEqual(respuesta.status_code, 200)

    def test_el_equipo_pedido_con_un_digito_raro_no_se_preelige(self):
        """``_datos_del_formulario`` (línea 157) y ``datos_para_planificar``: ``?equipo=²`` no es un equipo: el formulario abre sin ninguno tildado."""
        respuesta = self.client.get(self.planificar + "&equipo=%C2%B2")
        self.assertEqual(respuesta.status_code, 200)
        self.assertNotContains(respuesta, " checked")

    def test_proponer_un_repuesto_con_un_equipo_de_digito_raro_no_da_500(self):
        """``_propuesta_en_filas`` (línea 148): un equipo «²» tildado a mano se ignora; no hay propuesta."""
        respuesta = self.client.post(self.planificar, {"accion": "proponer", "tipo": "reemplazo", "equipos": ["%C2%B2".replace("%C2%B2", "²"), str(self.actuador.pk)]})
        self.assertEqual(respuesta.status_code, 200)

    def test_quitar_un_repuesto_con_una_posicion_de_digito_raro_no_quita_nada_ni_da_500(self):
        """``_redibujar_repuestos`` (línea 217): ``quitar_²`` no es una posición: no quita ninguna fila."""
        respuesta = self.client.post(self.planificar, {"quitar_²": "1", "repuesto_insumo": [""], "repuesto_cantidad": ["3"]})
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, 'value="3"')



# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Pantallas (IOT-08b, paso 6): «Concretar» en la ficha y en el Inicio, la página de concretar con su resumen, la ficha de una concretada y la bitácora
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

import re
from pathlib import Path

from django.contrib.messages import get_messages

from core.tests.fabricas import crear_capataz
from produccion.servicios import bitacora as servicio_de_bitacora

HTMX_ENCABEZADO = {"HTTP_HX_REQUEST": "true"}


class IotCncMntVistaTests(IotCncMntBase):
    """Integración con el cliente de Django. Lo que solo un navegador ve (CSRF y Origin, JavaScript, el tamaño real a 360 px) va como paso de «navegador real» en la «Verificación a mano»."""

    def setUp(self):
        super().setUp()
        self.client.force_login(self.tecnico)

    def url(self, orden, nombre="mantenimiento_concretar"):
        return reverse(f"iot:{nombre}", args=[orden.pk])

    def formulario(self, orden, accion="resumen", **extra):
        """Lo que manda el navegador: todo bien (hoy, «funcionando» en cada equipo, lo reservado como usado); ``extra`` pisa o suma claves."""
        datos = {"accion": accion, "fecha": hoy().isoformat(), "trabajo": "Cambié el relé del extractor"}
        for equipo in orden.hardware.all():
            datos[f"resultado_{equipo.pk}"] = FUNCIONANDO
            datos[f"estado_{equipo.pk}"] = equipo.estado_hardware
        reservas = list(ReservaInsumo.objects.filter(orden_id=orden.pk, estado="activa").order_by("pk"))
        datos["reserva"] = [str(r.pk) for r in reservas]
        datos["usado"] = [str(r.cantidad_reservada.normalize()) for r in reservas]
        return datos | extra

    def mensajes(self, respuesta):
        return [m.message for m in get_messages(respuesta.wsgi_request)]

    # ---- permisos de cada URL ----

    def test_permisos_el_tecnico_de_la_orden_abre_la_pagina(self):
        orden = self.orden_manual()
        self.assertEqual(self.client.get(self.url(orden)).status_code, 200)

    def test_permisos_otro_tecnico_recibe_404_y_los_demas_roles_403(self):
        self.sur()
        orden = self.orden_manual()
        self.client.force_login(self.otro_tecnico)
        self.assertEqual(self.client.get(self.url(orden)).status_code, 404)
        for cuenta in (self.laura, self.gerente, self.capataz):
            with self.subTest(cuenta=cuenta.email):
                self.client.force_login(cuenta)
                self.assertEqual(self.client.get(self.url(orden)).status_code, 403)
                self.assertEqual(self.client.post(self.url(orden), self.formulario(orden, "confirmar")).status_code, 403)
        self.sin_rastro(orden)

    def test_permisos_sin_sesion_va_al_ingreso_y_un_metodo_que_no_es_get_ni_post_da_405(self):
        orden = self.orden_manual()
        self.client.logout()
        respuesta = self.client.get(self.url(orden))
        self.assertEqual(respuesta.status_code, 302)
        self.assertIn("iniciar-sesion", respuesta["Location"])
        self.client.force_login(self.tecnico)
        self.assertEqual(self.client.put(self.url(orden)).status_code, 405)

    def test_ext_1a_una_orden_que_ya_no_esta_a_su_cargo_lo_manda_al_inicio_con_el_aviso(self):
        orden = self.orden_manual(estado="cancelada", motivo_cancelacion="Ya no hace falta")
        for respuesta in (self.client.get(self.url(orden)), self.client.post(self.url(orden), self.formulario(orden, "confirmar"))):
            self.assertRedirects(respuesta, reverse("core:inicio"), fetch_redirect_response=False)
            self.assertEqual(self.mensajes(respuesta)[-1], "Esta orden ya no está a tu cargo para concretar: se canceló («Ya no hace falta»).")  # [-1]: los avisos de los dos pedidos se acumulan

    # ---- la ficha y el Inicio ----

    def test_regla_4_la_ficha_del_tecnico_trae_el_boton_concretar_y_la_del_agronomo_no(self):
        orden = self.orden_manual()
        ficha = self.client.get(self.url(orden, "mantenimiento_ficha"))
        self.assertContains(ficha, f'href="{self.url(orden)}"')
        self.assertContains(ficha, ">Concretar</a>")
        self.assertNotContains(ficha, "Cancelar orden")
        self.client.force_login(self.laura)
        ficha = self.client.get(self.url(orden, "mantenimiento_ficha"))
        self.assertNotContains(ficha, ">Concretar</a>")
        self.assertContains(ficha, "Cancelar orden")

    def test_regla_4_el_inicio_del_tecnico_lleva_a_la_ficha_con_ver_y_concretar(self):
        orden = self.orden_manual()
        inicio = self.client.get(reverse("core:inicio"))
        self.assertContains(inicio, "Ver y concretar")
        self.assertContains(inicio, f'href="{self.url(orden, "mantenimiento_ficha")}"')
        self.assertContains(inicio, "Cuando termines el trabajo, entrá a la orden y tocá «Concretar».")

    # ---- el formulario ----

    def test_pantalla_el_formulario_trae_la_fecha_de_hoy_el_trabajo_y_lo_reservado_como_usado(self):
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 3)])
        html = self.client.get(self.url(orden)).content.decode()
        self.assertIn(f'value="{hoy():%Y-%m-%d}"', html)
        self.assertIn(f'max="{hoy():%Y-%m-%d}"', html)
        self.assertIn('name="trabajo"', html)
        self.assertIn(f'<input type="hidden" name="reserva" value="{self.reservas[0].pk}">', html)
        self.assertRegex(html, r'name="usado"[^>]*value="3"')
        self.assertIn("Reservado: 3 unidad", html)

    def test_celular_cada_equipo_trae_dos_opciones_grandes_como_tarjetas_sin_ninguna_marcada(self):
        """Dos opciones por equipo, de la misma clase de tarjeta que «Nueva orden» (``bigopt`` con ``opt``), sin ninguna marcada de entrada (el resultado es obligatorio) y con el efecto de cada una dicho."""
        orden = self.orden_manual(equipos=[self.actuador, self.sensor])
        html = self.client.get(self.url(orden)).content.decode()
        for equipo in (self.actuador, self.sensor):
            self.assertEqual(len(re.findall(rf'<input type="radio" name="resultado_{equipo.pk}" value="(funcionando|sin_reparar)">', html)), 2)
        self.assertEqual(html.count('class="bigopt dos"'), 2)
        self.assertEqual(html.count('<label class="opt">'), 4)
        self.assertNotIn(" checked", html.split('id="formulario-de-concretar"')[1].split("Otros repuestos usados")[0])
        for texto in ("Quedó funcionando", "No se pudo reparar", "Sigue activo.", "Queda fuera de servicio y se le avisa al responsable del IoT."):
            self.assertIn(texto, html)
        self.assertIn('role="radiogroup"', html)

    def test_celular_las_tarjetas_son_de_una_columna_a_360_px_y_de_dos_desde_480_px(self):
        """Lee la hoja de estilos (el ancho real a 360 px se mira en el navegador): una columna por defecto, dos desde 480 px, tarjetas de al menos 56 px de alto y el círculo del radio tocable."""
        css = (Path(__file__).resolve().parent.parent / "static" / "iot" / "css" / "iot.css").read_text(encoding="utf-8")
        self.assertIn("@media(min-width:480px){.bigopt.dos{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}}", css)
        self.assertIn(".bigopt.dos .opt{min-height:56px", css)
        self.assertNotIn("opcion-grande", css)  # no se creó un componente nuevo: se reutilizó ``bigopt``/``opt``
        self.assertIn(".bigopt .opt:has(input:checked)", css)

    def test_inv02_nada_se_valida_mientras_se_escribe_y_los_botones_de_repuestos_no_validan(self):
        """INV-02: ningún campo dispara un pedido al escribir o cambiar; «Agregar repuesto usado» y «Quitar» solo redibujan sus filas (``hx-swap="innerHTML show:none"``, ``data-sin-envio-en-curso``)."""
        extra = self.repuesto("Fusible", libre=5)
        orden = self.orden_manual()
        html = self.client.post(self.url(orden), self.formulario(orden, "agregar", agregado_insumo=[str(extra.pk)], agregado_cantidad=["1"])).content.decode()
        formulario = html.split('id="formulario-de-concretar"')[1].split("</form>")[0]  # el marco de la página tiene el suyo (la campana): se mira solo el formulario
        self.assertNotIn("hx-trigger", formulario)
        self.assertEqual(html.count('hx-swap="innerHTML show:none"'), 3)  # dos «Quitar» (la fila que mandé y la agregada) y «Agregar repuesto usado»
        self.assertEqual(html.count("data-sin-envio-en-curso"), 3)

    def test_pantalla_agregar_y_quitar_con_htmx_devuelven_solo_los_repuestos_sin_validar(self):
        extra = self.repuesto("Fusible", libre=5)
        orden = self.orden_manual()
        # el formulario trae el trabajo vacío: agregar NO lo valida
        respuesta = self.client.post(self.url(orden), self.formulario(orden, "agregar", trabajo=""), **HTMX_ENCABEZADO)
        html = respuesta.content.decode()
        self.assertEqual(respuesta.status_code, 200)
        self.assertNotIn("<html", html)
        self.assertNotIn('class="err"', html)
        self.assertIn("Agregar repuesto usado", html)
        self.assertEqual(html.count('name="agregado_insumo"'), 1)
        con_dos = self.client.post(self.url(orden), self.formulario(orden, "agregar", agregado_insumo=[str(extra.pk)], agregado_cantidad=["2"]), **HTMX_ENCABEZADO).content.decode()
        self.assertEqual(con_dos.count('name="agregado_insumo"'), 2)
        sin_la_primera = self.client.post(self.url(orden), self.formulario(orden, "resumen", quitar_0="1", agregado_insumo=[str(extra.pk)], agregado_cantidad=["2"]), **HTMX_ENCABEZADO).content.decode()
        self.assertEqual(sin_la_primera.count('name="agregado_insumo"'), 0)

    def test_pantalla_sin_javascript_agregar_recarga_la_pagina_entera_con_lo_escrito(self):
        orden = self.orden_manual()
        html = self.client.post(self.url(orden), self.formulario(orden, "agregar", trabajo="Algo escrito")).content.decode()
        self.assertIn("<html", html)
        self.assertIn("Algo escrito", html)
        self.assertEqual(html.count('name="agregado_insumo"'), 1)

    def test_pantalla_los_agregables_son_solo_los_que_tienen_stock_registrado(self):
        self.repuesto("Sin lotes", libre=0)
        self.repuesto("Con stock", libre=4)
        orden = self.orden_manual()
        html = self.client.post(self.url(orden), self.formulario(orden, "agregar"), **HTMX_ENCABEZADO).content.decode()
        self.assertIn("Con stock", html)
        self.assertNotIn("Sin lotes", html)

    # ---- el resumen y la confirmación ----

    def test_flujo_sin_javascript_resumen_y_confirmacion_concretan_la_orden(self):
        """El flujo con el formulario común (sin JavaScript): «Ver resumen» muestra el resumen con el estado de cada equipo oculto; «Concretar» concreta y vuelve al Inicio con «Se concretó la orden OT-0231.»."""
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(equipos=[self.actuador, self.sensor], repuestos=[(rele, 2)])
        resumen = self.client.post(self.url(orden), self.formulario(orden, "resumen", **{f"resultado_{self.sensor.pk}": SIN_REPARAR}))
        html = resumen.content.decode()
        self.assertContains(resumen, "Revisá antes de concretar")
        self.assertIn(f'<input type="hidden" name="estado_{self.actuador.pk}" value="activo">', html)
        self.assertIn("norte/temperatura", html.split("Quedan fuera de servicio")[1])
        self.assertEqual(html.count("data-llevar-vista"), 1)
        self.assertFalse(Consumo.objects.exists())  # el resumen no registra nada
        datos = self.formulario(orden, "confirmar", **{f"resultado_{self.sensor.pk}": SIN_REPARAR})
        final = self.client.post(self.url(orden), datos)
        self.assertRedirects(final, reverse("core:inicio"), fetch_redirect_response=False)
        self.assertEqual(self.mensajes(final), [f"Se concretó la orden {orden.codigo}."])
        self.assertEqual(MantenimientoTecnico.objects.get(pk=orden.pk).estado_orden, "concretada")
        self.assertEqual((self.estado(self.actuador), self.estado(self.sensor)), ("activo", "fuera_de_servicio"))

    def test_flujo_con_htmx_el_resumen_y_la_confirmacion_son_los_mismos(self):
        orden = self.orden_manual()
        resumen = self.client.post(self.url(orden), self.formulario(orden, "resumen"), **HTMX_ENCABEZADO)
        self.assertContains(resumen, "Revisá antes de concretar")
        final = self.client.post(self.url(orden), self.formulario(orden, "confirmar"), **HTMX_ENCABEZADO)
        self.assertEqual(final.status_code, 302)
        self.assertEqual(MantenimientoTecnico.objects.get(pk=orden.pk).estado_orden, "concretada")

    def test_pantalla_cambiar_datos_vuelve_al_formulario_con_lo_escrito(self):
        orden = self.orden_manual()
        html = self.client.post(self.url(orden), self.formulario(orden, "editar", trabajo="Mi trabajo")).content.decode()
        self.assertIn("Mi trabajo", html)
        self.assertIn(f'name="resultado_{self.actuador.pk}" value="funcionando" checked', html)
        self.assertNotIn("Revisá antes de concretar", html)

    def test_pantalla_el_resumen_avisa_el_faltante_y_nombra_al_responsable(self):
        rele = self.repuesto(libre=1)
        orden = self.orden_manual(repuestos=[(rele, 3)])
        html = self.client.post(self.url(orden), self.formulario(orden, "resumen")).content.decode()
        self.assertIn("El stock registrado de Relé 5 V no alcanza: quedará un faltante de 2.", html)
        self.assertIn("Avisale al Agrónomo para que ajuste el stock.", html)
        self.assertIn(self.laura.get_full_name() or self.laura.email, html.split("Aviso a")[1])

    def test_pantalla_el_resumen_nombra_al_nodo_con_su_nombre_y_dice_que_no_cambia_de_estado(self):
        orden = self.orden_manual(equipos=[self.nodo])
        html = self.client.post(self.url(orden), self.formulario(orden, "resumen", **{f"resultado_{self.nodo.pk}": SIN_REPARAR})).content.decode()
        self.assertIn(self.nodo.nombre_nodo, html)
        self.assertIn("No se pudo reparar", html)
        self.assertIn("el nodo no cambia de estado", html)

    # ---- UI-06: errores y resumen a la vista ----

    def test_ui06_los_errores_van_juntos_junto_a_su_campo_y_solo_el_primero_lleva_la_vista(self):
        orden = self.orden_manual()
        respuesta = self.client.post(self.url(orden), {"accion": "resumen", "fecha": "", "trabajo": ""})
        html = respuesta.content.decode()
        self.assertEqual(respuesta.status_code, 200)
        for texto in ("Indicá cuándo hiciste el trabajo", "Describí el trabajo realizado.", "Indicá cómo quedó cada equipo."):
            self.assertIn(texto, html)
        self.assertEqual(html.count("data-llevar-vista"), 1)
        self.assertRegex(html, r'class="err" data-llevar-vista tabindex="-1">Indicá cuándo hiciste el trabajo')

    def test_ui06_un_formulario_a_medias_da_errores_y_no_un_500(self):
        """Listas de distinto largo y valores raros: la página responde con el error del servicio (robustez de la entrada)."""
        rele = self.repuesto(libre=10)
        orden = self.orden_manual(repuestos=[(rele, 2)])
        respuesta = self.client.post(self.url(orden), self.formulario(orden, "resumen", usado=[], agregado_insumo=["²"], agregado_cantidad=["x", "y"]))
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, "indicá la cantidad usada")
        self.assertContains(respuesta, "Elegí un repuesto de «Repuestos de hardware»")

    def test_ext_7b_si_cambio_el_estado_de_un_equipo_vuelve_al_formulario_con_el_aviso_y_lo_cargado(self):
        orden = self.orden_manual()
        self.fuera_de_servicio(self.actuador)  # entre el resumen y la confirmación (el formulario trae «activo»)
        respuesta = self.client.post(self.url(orden), self.formulario(orden, "confirmar", **{f"estado_{self.actuador.pk}": "activo", "trabajo": "Lo que escribí"}))
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, "Mientras confirmabas cambió el estado de norte/extractor.")
        self.assertContains(respuesta, "Lo que escribí")
        self.sin_rastro(orden)

    def test_ext_1a_si_la_cancelaron_entre_el_resumen_y_la_confirmacion_vuelve_al_inicio_con_el_aviso(self):
        from iot.servicios import mantenimiento as api_cancelacion

        orden = self.orden_manual()
        api_cancelacion.cancelar_mantenimiento(self.laura, orden.pk, "Ya no hace falta")
        respuesta = self.client.post(self.url(orden), self.formulario(orden, "confirmar"))
        self.assertRedirects(respuesta, reverse("core:inicio"), fetch_redirect_response=False)
        self.assertIn("se canceló", self.mensajes(respuesta)[0])

    # ---- la ficha de una orden concretada ----

    def test_regla_3_la_ficha_de_una_concretada_muestra_trabajo_resultado_repuestos_y_consumos(self):
        rele = self.repuesto_con_unidad("Relé 5 V", "unidad", "1500.50", 10)
        orden = self.orden_manual(equipos=[self.actuador, self.sensor], repuestos=[(rele, 2)])
        self.concretar(orden, trabajo="Cambié el relé", resultados={self.actuador.pk: FUNCIONANDO, self.sensor.pk: SIN_REPARAR}, usados={self.reservas[0].pk: Decimal("1")})
        html = self.client.get(self.url(orden, "mantenimiento_ficha")).content.decode()
        for texto in ("Trabajo realizado", "Cambié el relé", "Quedó funcionando", "No se pudo reparar", "Repuestos consumidos", "$ 1.500,50", "Usado", "Devuelto"):
            self.assertIn(texto, html)
        self.assertNotIn(">Concretar</a>", html)  # ya está concretada
        self.assertNotIn("Cancelar orden", html)

    def test_regla_3_la_ficha_sin_auditoria_muestra_la_descripcion_de_la_bitacora_y_guiones(self):
        bitacora = Bitacora.objects.create(
            invernadero=self.norte, fecha_bitacora=dias(-1), hora_bitacora=datetime.time(9, 0), tipo_evento="mantenimiento", responsable=self.tecnico, descripcion_evento="OT-9999 · Reparación: Texto de la bitácora."
        )
        orden = self.orden(estado="concretada", registro_bitacora=bitacora)
        html = self.client.get(self.url(orden, "mantenimiento_ficha")).content.decode()
        self.assertIn("OT-9999 · Reparación: Texto de la bitácora.", html)
        self.assertIn('data-rotulo="Resultado">—', html)

    # ---- la bitácora del invernadero ----

    def test_la_bitacora_lista_el_registro_y_su_filtro_tiene_mantenimiento_tecnico(self):
        """Postcondición b y D-111 punto 11: el registro se lista en la bitácora del invernadero y su filtro por tipo ofrece «Mantenimiento técnico»."""
        orden = self.orden_manual()
        self.concretar(orden, trabajo="Cambié el relé")
        self.assertIn(("mantenimiento", "Mantenimiento técnico"), servicio_de_bitacora.TIPOS_DE_FILTRO)
        pagina = servicio_de_bitacora.consultar_bitacora(self.laura, self.norte.pk, servicio_de_bitacora.FiltrosDeBitacora(tipo="mantenimiento"))
        (registro,) = [r for dia in pagina.dias for r in dia.registros]
        self.assertEqual(registro.tipo_texto, "Mantenimiento técnico")
        self.assertIn("Cambié el relé", registro.descripcion)
        otros = servicio_de_bitacora.consultar_bitacora(self.laura, self.norte.pk, servicio_de_bitacora.FiltrosDeBitacora(tipo="siembra"))
        self.assertEqual([r for dia in otros.dias for r in dia.registros], [])


class IotCncMntVentanaSinContabilidadTests(IotCncMntBase):
    """Extensión 7a por la vista: la ventana de «contabilidad no iniciada» la arma el middleware de ``contabilidad`` y, para un Técnico, dice a quién avisar (ajuste 3 de la revisión)."""

    CON_EJERCICIO = False
    TEXTO_DEL_TECNICO = "La contabilidad no está iniciada. Pedile al Contador o al Gerente que la inicie. La operación no se registró."

    def setUp(self):
        super().setUp()
        self.client.force_login(self.tecnico)
        rele = self.repuesto(libre=10)
        self.orden_a_concretar = self.orden_manual(repuestos=[(rele, 2)])
        self.datos = {"accion": "confirmar", "fecha": hoy().isoformat(), "trabajo": "Cambié el relé", f"resultado_{self.actuador.pk}": FUNCIONANDO, "reserva": [str(self.reservas[0].pk)], "usado": ["2"]}
        self.url = reverse("iot:mantenimiento_concretar", args=[self.orden_a_concretar.pk])

    def test_ext_7a_con_htmx_el_tecnico_ve_la_ventana_sin_boton_y_no_se_registra_nada(self):
        respuesta = self.client.post(self.url, self.datos, **HTMX_ENCABEZADO)
        html = respuesta.content.decode()
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual((respuesta["HX-Retarget"], respuesta["HX-Reswap"]), ("body", "beforeend"))
        self.assertIn("Falta iniciar la contabilidad", html)
        self.assertIn(self.TEXTO_DEL_TECNICO, html)
        self.assertNotIn("Iniciar ejercicio", html)  # el Técnico no inicia el ejercicio: se lo pide al Contador
        self.sin_rastro(self.orden_a_concretar)

    def test_ext_7a_sin_htmx_el_tecnico_ve_la_pagina_con_el_mismo_texto_y_sin_boton(self):
        respuesta = self.client.post(self.url, self.datos)
        self.assertContains(respuesta, "Falta iniciar la contabilidad")
        self.assertContains(respuesta, self.TEXTO_DEL_TECNICO)
        self.assertNotContains(respuesta, "Iniciar ejercicio")
        self.sin_rastro(self.orden_a_concretar)

    def test_ext_7a_sin_repuestos_con_precio_se_concreta_igual_aunque_no_haya_ejercicio(self):
        otra = self.orden_manual(equipos=[self.sensor])
        datos = {"accion": "confirmar", "fecha": hoy().isoformat(), "trabajo": "Limpié el sensor", f"resultado_{self.sensor.pk}": FUNCIONANDO}
        respuesta = self.client.post(reverse("iot:mantenimiento_concretar", args=[otra.pk]), datos)
        self.assertEqual(respuesta.status_code, 302)
        self.assertEqual(MantenimientoTecnico.objects.get(pk=otra.pk).estado_orden, "concretada")
