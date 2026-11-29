# Pruebas de IOT-PNF-MNT · Planificar Mantenimiento Técnico (IOT-08a, paso 3; docs/casos_de_uso/iot/mantenimiento_manual.md, «IOT-PNF-MNT» y «Servicios»; D-111 puntos 2 a 8 y 15; D-79 punto 9; D-73 punto 5).
# Se escribieron ANTES que el servicio (.claude/rules/pruebas.md, «Orden en servicios»). Las lecturas (datos del formulario, lista y ficha) están en test_iot_cns_mnt.py.
#
# Servicios que se prueban (iot/servicios/mantenimiento_manual.py), tomados del módulo dentro de cada prueba:
#   DatosDeMantenimiento(invernadero_id, equipo_ids, tipo, prioridad, fecha_programada, descripcion, repuestos, sacar_de_servicio=False, tecnico_id=None)
#       ``repuestos = [(insumo_invernadero_id, cantidad)]`` (``Decimal`` o texto); ``fecha_programada`` es una fecha o un texto ISO; ``tecnico_id`` (opcional) es el Técnico que mostró el resumen: SOLO se
#       compara con el del invernadero ya bloqueado (extensión 7a) y nunca se usa para asignar. ``DatosDeMantenimiento.desde_post(post, invernadero_id)`` lo arma del formulario.
#   resumir_planificacion(actor, datos) -> ResumenDePlanificacion(invernadero, tecnico, tecnico_inactivo, equipos, tipo_texto, prioridad_texto, fecha_programada, descripcion, repuestos, fuera_de_servicio, avisos)
#       Paso 5: las mismas validaciones que ``planificar_mantenimiento`` sin bloquear ni escribir; los errores, todos juntos (UI-06). ``repuestos`` son ``LineaDeRepuesto(insumo_invernadero, nombre, unidad, cantidad, libre)``
#       con el libre A LA FECHA PROGRAMADA; ``fuera_de_servicio`` son los equipos que pasarían a «fuera de servicio»; ``avisos`` son textos (la cuenta del Técnico inactiva).
#   planificar_mantenimiento(actor, datos) -> MantenimientoTecnico        (todo o nada: la orden, las reservas, los cambios de estado, el aviso y el log)
# Errores: ``PermissionDenied`` (otros roles y cuentas inactivas), ``Http404`` (invernadero fuera del alcance de consulta), ``ValidationError``:
#   de campo (todos juntos): ``equipos`` (``equipos_obligatorios``, ``equipo_no_disponible``, ``equipo_en_otra_orden``, ``calibracion_solo_sensores``), ``tipo`` (``tipo_invalido``), ``prioridad`` (``prioridad_invalida``),
#   ``fecha_programada`` (``fecha_invalida``), ``descripcion`` (``descripcion_obligatoria``, ``descripcion_larga``), ``repuestos`` (``reemplazo_sin_repuestos``, ``repuesto_invalido``, ``repuesto_repetido``,
#   ``cantidad_invalida``, ``stock_insuficiente``), ``sacar_de_servicio`` (``comando_pendiente``);
#   generales: ``fuera_de_alcance`` (regla 1, también al empezar y vuelto a verificar DESPUÉS de bloquear), ``sin_sistema``, ``sin_tecnico`` (2a) y ``cambio_simultaneo`` (7a: el Técnico cambió).
# Auditoría (D-36): UN registro ``planificacion_mantenimiento``; entidad la orden; afectados la orden, sus reservas y los equipos que cambiaron de estado; ``datos``: ``invernadero``, ``tecnico``,
#   ``equipos_de_la_orden`` (referencias), ``tipo_mantenimiento``, ``prioridad_orden``, ``fecha_programada_orden`` (dd/mm/aaaa), ``repuestos`` (texto «Relé 5 V: 2 unidad») y, si hubo, ``fuera_de_servicio`` (referencias);
#   y, si hubo, ``cambios.estado_hardware`` de los equipos que pasaron a «fuera de servicio». («equipos» ya existe en ``ETIQUETAS`` con otro sentido: baja del sistema.)
# Aviso al Técnico (solo con la cuenta activa): título «Nueva orden de mantenimiento OT-0231»; detalle «{Tipo} de {equipos} en {invernadero}, para el {dd/mm/aaaa}. Prioridad {alta|media|baja}.», hasta 500.

import re
from datetime import timedelta
from decimal import Decimal
from unittest import mock

from django.core.exceptions import NON_FIELD_ERRORS, PermissionDenied
from django.http import Http404
from django.utils import timezone

from core.models import Notificacion, RegistroAuditoria
from iot.models import Actuador, Comando, Hardware, MantenimientoTecnico, Sensor, SistemaIoT
from iot.tests import fabricas
from iot.tests.test_iot_cns_mnt import Base, dias, hoy, mantenimiento
from maestros.servicios import alertas as api_alertas
from maestros.tests.fabricas import codigos_de, crear_agronomo, error_de
from produccion.models import OrdenTrabajo, ReservaInsumo


class IotPnfMntBase(Base):
    """La escena de las lecturas, con el comando de la escena ya cancelado (el actuador no tiene un comando pendiente salvo que la prueba lo pida)."""

    def setUp(self):
        super().setUp()
        self.comando_pendiente(False)
        self.sensor = fabricas.sensor(self.sistema, "norte/temperatura")

    def comando_pendiente(self, pendiente=True):
        """El comando de la escena queda pendiente (sin ``resuelto_en``) o cancelado (con él): ``resuelto_en`` es nulo si y solo si está pendiente."""
        if pendiente:
            Comando.objects.filter(pk=self.comando.pk).update(estado_comando="pendiente", resuelto_en=None)
        else:
            Comando.objects.filter(pk=self.comando.pk).update(estado_comando="cancelado", resuelto_en=timezone.now())

    def datos(self, **cambios):
        base = dict(
            invernadero_id=self.norte.pk,
            equipo_ids=[self.actuador.pk],
            tipo="revision",
            prioridad="media",
            fecha_programada=dias(2),
            descripcion="El extractor hace ruido al arrancar",
            repuestos=[],
            sacar_de_servicio=False,
            tecnico_id=None,
        )
        return mantenimiento.DatosDeMantenimiento(**(base | cambios))

    def planificar(self, actor=None, **cambios):
        return mantenimiento.planificar_mantenimiento(actor or self.laura, self.datos(**cambios))

    def resumir(self, actor=None, **cambios):
        return mantenimiento.resumir_planificacion(actor or self.laura, self.datos(**cambios))

    def ordenes(self):
        return list(MantenimientoTecnico.objects.order_by("pk"))

    def nada_nuevo(self, antes=0):
        """No quedó ni orden, ni reserva, ni registro de planificación, ni aviso (todo o nada)."""
        self.assertEqual(len(self.ordenes()), antes)
        self.assertEqual(ReservaInsumo.objects.count(), 0)
        self.assertFalse(RegistroAuditoria.objects.filter(accion="planificacion_mantenimiento").exists())
        self.assertFalse(Notificacion.objects.filter(destinatario=self.tecnico).exists())

    def estado(self, equipo):
        return Hardware.objects.get(pk=equipo.pk).estado_hardware

    def registro(self):
        return RegistroAuditoria.objects.filter(accion="planificacion_mantenimiento").latest("pk")

    def texto_de_error(self, error, campo):
        return [e.message for e in error.error_dict[campo]]


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Postcondiciones a a e
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


class IotPnfMntServicioTests(IotPnfMntBase):
    """IOT-PNF-MNT: postcondiciones, extensiones y reglas del servicio."""

    # ---- postcondición a: la orden ----

    def test_post_a_crea_la_orden_con_todos_sus_campos(self):
        """Postcondición a: «a realizar», creada hoy, con la fecha programada, la descripción, la prioridad y el tipo, para el Técnico del invernadero y con los equipos elegidos."""
        orden = self.planificar(equipo_ids=[self.actuador.pk, self.sensor.pk], tipo="reparacion", prioridad="alta", fecha_programada=dias(5), descripcion="Cambiar el relé")
        orden = MantenimientoTecnico.objects.get(pk=orden.pk)
        self.assertEqual(orden.tipo_orden, OrdenTrabajo.Tipo.MANTENIMIENTO)
        self.assertEqual(orden.estado_orden, "a_realizar")
        self.assertEqual((orden.invernadero_id, orden.tecnico_id), (self.norte.pk, self.tecnico.pk))
        self.assertEqual((orden.tipo_mantenimiento, orden.prioridad_orden), ("reparacion", "alta"))
        self.assertEqual((orden.fecha_creacion_orden, orden.fecha_programada_orden), (hoy(), dias(5)))
        self.assertEqual(orden.descripcion_orden, "Cambiar el relé")
        self.assertEqual({e.pk for e in orden.hardware.all()}, {self.actuador.pk, self.sensor.pk})
        self.assertIsNone(orden.alerta)
        self.assertIsNone(orden.fecha_resolucion_orden)
        self.assertIsNone(orden.motivo_cancelacion)

    def test_post_a_el_numero_es_correlativo_y_el_codigo_tiene_formato(self):
        primera = self.planificar()
        segunda = self.planificar(equipo_ids=[self.sensor.pk])
        self.assertRegex(primera.codigo, r"^OT-\d{4,}$")
        self.assertGreater(segunda.numero, primera.numero)

    def test_post_a_si_planifica_un_agronomo_queda_como_quien_la_planifico(self):
        self.assertEqual(self.planificar().agronomo_id, self.laura.pk)

    def test_post_a_si_planifica_el_gerente_el_agronomo_queda_nulo(self):
        """R046 en 0..1 (D-111, punto 2): sin Agrónomo activo planifica el Gerente y la persona real queda en la auditoría."""
        self.laura_inactiva()
        orden = self.planificar(actor=self.gerente)
        self.assertIsNone(MantenimientoTecnico.objects.get(pk=orden.pk).agronomo_id)
        self.assertEqual(self.registro().usuario_id, self.gerente.pk)
        self.assertEqual(mantenimiento.ficha_de_mantenimiento(self.gerente, orden.pk).planifico, self.gerente.get_full_name())  # el cruce de «quién la planificó»

    def test_post_a_la_descripcion_se_guarda_sin_espacios_al_borde(self):
        self.assertEqual(self.planificar(descripcion="   Revisar el cableado   ").descripcion_orden, "Revisar el cableado")

    def test_post_a_se_puede_planificar_para_hoy(self):
        self.assertEqual(self.planificar(fecha_programada=hoy()).fecha_programada_orden, hoy())

    def test_post_a_la_fecha_puede_venir_como_texto_iso(self):
        self.assertEqual(self.planificar(fecha_programada=dias(3).isoformat()).fecha_programada_orden, dias(3))

    def test_post_a_con_el_sistema_desconectado_se_planifica(self):
        SistemaIoT.objects.filter(pk=self.sistema.pk).update(estado_sistema="desconectado")
        self.assertEqual(self.planificar().estado_orden, "a_realizar")

    def test_post_a_se_puede_incluir_un_equipo_fuera_de_servicio_y_el_nodo(self):
        Actuador.objects.filter(pk=self.actuador.pk).update(estado_hardware="fuera_de_servicio")
        orden = self.planificar(equipo_ids=[self.actuador.pk, self.nodo.pk])
        self.assertEqual({e.pk for e in orden.hardware.all()}, {self.actuador.pk, self.nodo.pk})

    # ---- postcondición b: los repuestos ----

    def test_post_b_reserva_cada_repuesto_activa_con_su_cantidad_y_la_fecha_de_hoy(self):
        relé, fusible = self.repuesto("Relé 5 V", libre=10), self.repuesto("Fusible", libre=5)
        orden = self.planificar(tipo="reparacion", repuestos=[(relé.pk, Decimal("2")), (fusible.pk, "3")])
        reservas = list(ReservaInsumo.objects.filter(orden_id=orden.pk).order_by("pk"))
        self.assertEqual([(r.insumo_invernadero_id, r.cantidad_reservada, r.estado, r.fecha_reserva) for r in reservas], [(relé.pk, Decimal("2"), "activa", hoy()), (fusible.pk, Decimal("3"), "activa", hoy())])
        self.assertTrue(all(r.cantidad_utilizada is None and r.cantidad_devuelta is None for r in reservas))

    def test_post_b_sin_repuestos_no_se_crea_ninguna_reserva(self):
        self.planificar()
        self.assertEqual(ReservaInsumo.objects.count(), 0)

    def test_post_b_el_libre_baja_con_la_reserva(self):
        relé = self.repuesto(libre=10)
        self.planificar(repuestos=[(relé.pk, Decimal("4"))])
        libre = {f.insumo_invernadero.pk: f.libre for f in mantenimiento.datos_para_planificar(self.laura, self.norte.pk).repuestos}[relé.pk]
        self.assertEqual(libre, Decimal("6"))

    # ---- postcondición c: sacar de servicio ----

    def test_post_c_sacar_de_servicio_pasa_los_activos_a_fuera_de_servicio(self):
        self.planificar(equipo_ids=[self.actuador.pk, self.sensor.pk], sacar_de_servicio=True)
        self.assertEqual((self.estado(self.actuador), self.estado(self.sensor)), ("fuera_de_servicio", "fuera_de_servicio"))

    def test_post_c_sin_marcar_no_cambia_el_estado(self):
        self.planificar(equipo_ids=[self.actuador.pk, self.sensor.pk])
        self.assertEqual((self.estado(self.actuador), self.estado(self.sensor)), ("activo", "activo"))

    def test_post_c_los_que_ya_estaban_fuera_de_servicio_y_el_nodo_no_cambian(self):
        Sensor.objects.filter(pk=self.sensor.pk).update(estado_hardware="fuera_de_servicio")
        self.planificar(equipo_ids=[self.sensor.pk, self.nodo.pk], sacar_de_servicio=True)
        self.assertEqual((self.estado(self.sensor), self.estado(self.nodo)), ("fuera_de_servicio", "activo"))
        self.assertNotIn("fuera_de_servicio", self.registro().detalle["datos"])  # nada cambió: no hay clave ni «cambios»
        self.assertNotIn("cambios", self.registro().detalle)

    # ---- postcondición d: el aviso al Técnico ----

    def test_post_d_el_tecnico_recibe_la_orden(self):
        orden = self.planificar(equipo_ids=[self.actuador.pk, self.sensor.pk], tipo="reemplazo", prioridad="alta", fecha_programada=dias(5), repuestos=[(self.repuesto().pk, "2")])
        aviso = Notificacion.objects.get(destinatario=self.tecnico)
        self.assertEqual(aviso.titulo, f"Nueva orden de mantenimiento {orden.codigo}")
        self.assertEqual(aviso.detalle, f"Reemplazo de norte/extractor, norte/temperatura en Norte, para el {dias(5):%d/%m/%Y}. Prioridad alta.")

    def test_post_d_nadie_mas_recibe_un_aviso(self):
        self.planificar()
        self.assertEqual(list(Notificacion.objects.values_list("destinatario_id", flat=True)), [self.tecnico.pk])

    def test_post_d_el_aviso_no_pasa_de_500_caracteres(self):
        muchos = [fabricas.sensor(self.sistema, f"norte/sensor-con-un-identificador-largo-{i:03d}-" + "x" * 20) for i in range(14)]
        self.planificar(equipo_ids=[e.pk for e in muchos])
        detalle = Notificacion.objects.get(destinatario=self.tecnico).detalle
        self.assertLessEqual(len(detalle), 500)
        self.assertTrue(detalle.endswith("…"))

    def test_ext_2b_con_la_cuenta_del_tecnico_inactiva_se_planifica_sin_avisar(self):
        """Extensión 2b: la orden se asigna igual; en el paso 7 no se notifica."""
        type(self.tecnico).objects.filter(pk=self.tecnico.pk).update(is_active=False)
        orden = self.planificar()
        self.assertEqual(orden.tecnico_id, self.tecnico.pk)
        self.assertFalse(Notificacion.objects.filter(destinatario=self.tecnico).exists())

    # ---- postcondición e: la auditoría ----

    def test_post_e_un_solo_registro_con_la_orden_las_reservas_y_los_equipos_que_cambiaron(self):
        relé = self.repuesto(libre=10)
        Sensor.objects.filter(pk=self.sensor.pk).update(estado_hardware="fuera_de_servicio")
        orden = self.planificar(equipo_ids=[self.actuador.pk, self.sensor.pk], tipo="reemplazo", prioridad="alta", fecha_programada=dias(5), repuestos=[(relé.pk, Decimal("2"))], sacar_de_servicio=True)
        self.assertEqual(RegistroAuditoria.objects.filter(accion="planificacion_mantenimiento").count(), 1)
        registro = self.registro()
        reserva = ReservaInsumo.objects.get(orden_id=orden.pk)
        afectados = {(a["modelo"], a["id"]) for a in registro.afectados}
        self.assertEqual(afectados, {("iot.mantenimientotecnico", orden.pk), ("produccion.reservainsumo", reserva.pk), (self.actuador._meta.label_lower, self.actuador.pk)})  # el sensor no cambió: no es afectado
        datos = registro.detalle["datos"]
        self.assertEqual([r["id"] for r in datos["equipos_de_la_orden"]], sorted([self.actuador.pk, self.sensor.pk]))
        self.assertEqual((datos["invernadero"]["id"], datos["tecnico"]["id"]), (self.norte.pk, self.tecnico.pk))
        self.assertEqual((datos["tipo_mantenimiento"], datos["prioridad_orden"], datos["fecha_programada_orden"]), ("reemplazo", "alta", f"{dias(5):%d/%m/%Y}"))
        self.assertEqual(datos["repuestos"], ["Relé 5 V: 2 unidad"])
        self.assertEqual([r["id"] for r in datos["fuera_de_servicio"]], [self.actuador.pk])
        self.assertEqual(registro.detalle["cambios"]["estado_hardware"], {"antes": [f"{self.actuador.identificador_equipo}: Activo"], "despues": [f"{self.actuador.identificador_equipo}: Fuera de servicio"]})

    def test_post_e_sin_repuestos_ni_cambios_de_estado_el_registro_es_corto(self):
        self.planificar()
        datos = self.registro().detalle["datos"]
        self.assertEqual(datos["repuestos"], [])
        self.assertNotIn("fuera_de_servicio", datos)

    def test_post_e_los_textos_de_la_auditoria_son_legibles(self):
        """Las claves nuevas y sus valores tienen etiqueta en ``ETIQUETAS`` / ``VALORES_VISIBLES`` (la pantalla no muestra la clave tal cual)."""
        self.planificar(tipo="calibracion", equipo_ids=[self.sensor.pk])
        claves = {fila[0] for fila in self.registro().filas_de_datos()}
        self.assertIn("Tipo de mantenimiento", claves)
        self.assertIn("Equipos de la orden", claves)
        self.assertIn("Repuestos reservados", claves)
        self.assertNotIn("tipo_mantenimiento", claves)

    # ---- regla 1: quién planifica ----

    def test_regla_1_el_gerente_con_agronomo_activo_solo_consulta(self):
        error = error_de(lambda: self.planificar(actor=self.gerente))
        self.assertEqual(codigos_de(error, NON_FIELD_ERRORS), ["fuera_de_alcance"])
        self.nada_nuevo()

    def test_regla_1_el_gerente_sin_agronomo_activo_planifica(self):
        self.laura_inactiva()
        self.assertEqual(self.planificar(actor=self.gerente).estado_orden, "a_realizar")

    def test_regla_1_el_agronomo_de_otro_invernadero_recibe_404(self):
        self.sur()
        with self.assertRaises(Http404):
            self.planificar(actor=self.pedro)
        self.nada_nuevo()

    def test_regla_1_el_tecnico_y_otros_roles_reciben_permiso_denegado(self):
        for cuenta in (self.tecnico, self.capataz):
            with self.subTest(cuenta=cuenta.email), self.assertRaises(PermissionDenied):
                self.planificar(actor=cuenta)
        self.nada_nuevo()

    def test_regla_1_una_cuenta_inactiva_recibe_permiso_denegado(self):
        self.laura_inactiva()
        self.laura.refresh_from_db()
        with self.assertRaises(PermissionDenied):
            self.planificar()
        self.nada_nuevo()

    # ---- extensiones 2a, 5a ----

    def test_ext_2a_sin_tecnico_asignado_no_se_planifica(self):
        type(self.norte).objects.filter(pk=self.norte.pk).update(tecnico=None)
        error = error_de(self.planificar)
        self.assertEqual(codigos_de(error, NON_FIELD_ERRORS), ["sin_tecnico"])
        self.assertIn("Técnico", error.messages[0])
        self.nada_nuevo()

    def test_precondicion_b_sin_sistema_iot_vigente_no_se_planifica(self):
        SistemaIoT.objects.filter(pk=self.sistema.pk).update(estado_sistema="inactivo")
        self.assertEqual(codigos_de(error_de(self.planificar), NON_FIELD_ERRORS), ["sin_sistema"])
        self.nada_nuevo()

    def test_ext_5a_regla_2_sin_equipos(self):
        self.assertEqual(codigos_de(error_de(lambda: self.planificar(equipo_ids=[])), "equipos"), ["equipos_obligatorios"])

    def test_ext_5a_regla_2_tipo_invalido_o_vacio(self):
        for tipo in ("", None, "limpieza"):
            with self.subTest(tipo=tipo):
                self.assertEqual(codigos_de(error_de(lambda: self.planificar(tipo=tipo)), "tipo"), ["tipo_invalido"])

    def test_ext_5a_regla_2_prioridad_invalida_o_vacia(self):
        for prioridad in ("", None, "urgente"):
            with self.subTest(prioridad=prioridad):
                self.assertEqual(codigos_de(error_de(lambda: self.planificar(prioridad=prioridad)), "prioridad"), ["prioridad_invalida"])

    def test_ext_5a_regla_2_la_fecha_no_puede_ser_anterior_a_hoy_ni_estar_vacia_ni_mal_escrita(self):
        for fecha in (dias(-1), "", None, "mañana", "2026-13-45"):
            with self.subTest(fecha=fecha):
                self.assertEqual(codigos_de(error_de(lambda: self.planificar(fecha_programada=fecha)), "fecha_programada"), ["fecha_invalida"])

    def test_ext_5a_regla_2_descripcion_obligatoria_sin_espacios_al_borde(self):
        for descripcion in ("", "    ", None):
            with self.subTest(descripcion=descripcion):
                self.assertEqual(codigos_de(error_de(lambda: self.planificar(descripcion=descripcion)), "descripcion"), ["descripcion_obligatoria"])

    def test_ext_5a_regla_2_descripcion_de_hasta_500_caracteres(self):
        self.assertEqual(self.planificar(descripcion="x" * 500).descripcion_orden, "x" * 500)
        self.assertEqual(codigos_de(error_de(lambda: self.planificar(descripcion="x" * 501)), "descripcion"), ["descripcion_larga"])

    def test_ext_5a_todos_los_errores_se_muestran_juntos(self):
        error = error_de(lambda: self.planificar(equipo_ids=[], tipo="", prioridad="", fecha_programada=dias(-1), descripcion=""))
        self.assertEqual(set(error.error_dict), {"equipos", "tipo", "prioridad", "fecha_programada", "descripcion"})
        self.nada_nuevo()

    # ---- regla 4: los equipos ----

    def test_regla_4_un_equipo_dado_de_baja_no_se_puede_incluir(self):
        baja = fabricas.sensor(self.sistema, "norte/viejo", estado="inactivo")
        self.assertEqual(codigos_de(error_de(lambda: self.planificar(equipo_ids=[baja.pk])), "equipos"), ["equipo_no_disponible"])
        self.nada_nuevo()

    def test_regla_4_un_equipo_de_otro_invernadero_o_que_no_existe_no_se_puede_incluir(self):
        self.sur()
        ajeno = fabricas.sensor(self.sur_sistema, "sur/temperatura")
        for equipo_id in (ajeno.pk, 999999, "abc"):
            with self.subTest(equipo_id=equipo_id):
                self.assertEqual(codigos_de(error_de(lambda: self.planificar(equipo_ids=[equipo_id])), "equipos"), ["equipo_no_disponible"])
        self.nada_nuevo()

    def test_regla_4_un_equipo_repetido_se_incluye_una_sola_vez(self):
        orden = self.planificar(equipo_ids=[self.actuador.pk, self.actuador.pk])
        self.assertEqual(orden.hardware.count(), 1)

    def test_ext_5c_un_equipo_en_otra_orden_a_realizar_informa_su_codigo(self):
        otra = fabricas.mantenimiento_tecnico(self.norte, self.tecnico, [self.sensor])
        error = error_de(lambda: self.planificar(equipo_ids=[self.actuador.pk, self.sensor.pk]))
        self.assertEqual(codigos_de(error, "equipos"), ["equipo_en_otra_orden"])
        self.assertIn(otra.codigo, self.texto_de_error(error, "equipos")[0])
        self.assertEqual(len(self.ordenes()), 1)

    def test_ext_5c_una_orden_concretada_o_cancelada_no_ocupa_al_equipo(self):
        for estado in ("concretada", "cancelada"):
            with self.subTest(estado=estado):
                libre = fabricas.sensor(self.sistema)
                fabricas.mantenimiento_tecnico(self.norte, self.tecnico, [libre], estado=estado)
                self.assertEqual(self.planificar(equipo_ids=[libre.pk]).estado_orden, "a_realizar")

    def test_ext_5c_la_orden_automatica_tambien_ocupa_al_equipo(self):
        """La regla es de las dos (D-111, punto 4): la automática del comando fallido y la manual."""
        fabricas.mantenimiento_tecnico(self.norte, self.tecnico, [self.actuador], agronomo=None)
        self.assertEqual(codigos_de(error_de(self.planificar), "equipos"), ["equipo_en_otra_orden"])

    # ---- regla 5: calibración ----

    def test_regla_5_la_calibracion_incluye_solo_sensores(self):
        self.assertEqual(self.planificar(tipo="calibracion", equipo_ids=[self.sensor.pk]).tipo_mantenimiento, "calibracion")

    def test_regla_5_la_calibracion_con_un_actuador_o_el_nodo_se_rechaza(self):
        for no_sensor in (self.actuador, self.nodo):
            with self.subTest(clase=no_sensor.clase):
                error = error_de(lambda: self.planificar(tipo="calibracion", equipo_ids=[self.sensor.pk, no_sensor.pk]))
                self.assertEqual(codigos_de(error, "equipos"), ["calibracion_solo_sensores"])
        self.nada_nuevo()

    # ---- regla 6: los repuestos ----

    def test_regla_6_los_repuestos_son_opcionales_salvo_en_un_reemplazo(self):
        for tipo in ("revision", "reparacion", "calibracion", "mantenimiento_general"):
            with self.subTest(tipo=tipo):
                libre = fabricas.sensor(self.sistema)
                self.assertEqual(self.planificar(tipo=tipo, equipo_ids=[libre.pk]).estado_orden, "a_realizar")

    def test_regla_6_un_reemplazo_sin_repuestos_se_rechaza(self):
        self.assertEqual(codigos_de(error_de(lambda: self.planificar(tipo="reemplazo")), "repuestos"), ["reemplazo_sin_repuestos"])
        self.nada_nuevo()

    def test_regla_6_un_reemplazo_con_su_repuesto_se_planifica(self):
        relé = self.repuesto(libre=3)
        orden = self.planificar(tipo="reemplazo", repuestos=[(relé.pk, "1")])
        self.assertEqual(ReservaInsumo.objects.filter(orden_id=orden.pk).count(), 1)

    def test_regla_6_un_repuesto_de_otra_categoria_se_rechaza(self):
        ajeno = self.repuesto("Detergente", categoria="limpieza")
        self.assertEqual(codigos_de(error_de(lambda: self.planificar(repuestos=[(ajeno.pk, "1")])), "repuestos"), ["repuesto_invalido"])
        self.nada_nuevo()

    def test_regla_6_un_repuesto_inactivo_no_habilitado_de_otro_invernadero_o_inexistente_se_rechaza(self):
        self.sur()
        inactivo = self.repuesto("Existencia inactiva")
        type(inactivo).objects.filter(pk=inactivo.pk).update(estado_insumo_invernadero="inactivo")
        de_sur = self.repuesto("De Sur", invernadero=self.sur_inv)
        for repuesto_id in (inactivo.pk, de_sur.pk, 999999):
            with self.subTest(repuesto_id=repuesto_id):
                self.assertEqual(codigos_de(error_de(lambda: self.planificar(repuestos=[(repuesto_id, "1")])), "repuestos"), ["repuesto_invalido"])
        self.nada_nuevo()

    def test_regla_6_un_repuesto_repetido_se_rechaza(self):
        relé = self.repuesto(libre=10)
        self.assertEqual(codigos_de(error_de(lambda: self.planificar(repuestos=[(relé.pk, "1"), (relé.pk, "2")])), "repuestos"), ["repuesto_repetido"])
        self.nada_nuevo()

    def test_regla_6_la_cantidad_debe_ser_mayor_que_cero_y_valida_para_su_unidad(self):
        relé = self.repuesto(libre=10)
        for cantidad in ("0", "-1", "", "abc", "1.5", None):
            with self.subTest(cantidad=cantidad):
                self.assertEqual(codigos_de(error_de(lambda: self.planificar(repuestos=[(relé.pk, cantidad)])), "repuestos"), ["cantidad_invalida"])
        self.nada_nuevo()

    def test_ext_5b_un_repuesto_que_no_alcanza_informa_el_libre_la_fecha_y_lo_pedido(self):
        relé = self.repuesto("Relé 5 V", libre=10)
        error = error_de(lambda: self.planificar(fecha_programada=dias(4), repuestos=[(relé.pk, "11")]))
        self.assertEqual(codigos_de(error, "repuestos"), ["stock_insuficiente"])
        self.assertEqual(self.texto_de_error(error, "repuestos"), [f"Relé 5 V: hay 10 libres para el {dias(4):%d/%m/%Y}, pediste 11."])
        self.nada_nuevo()

    def test_ext_5b_se_puede_reservar_exactamente_el_libre(self):
        relé = self.repuesto(libre=10)
        self.planificar(repuestos=[(relé.pk, "10")])
        self.assertEqual(ReservaInsumo.objects.get().cantidad_reservada, Decimal("10"))

    def test_ext_5b_lo_ya_reservado_por_otra_orden_no_esta_libre(self):
        relé = self.repuesto(libre=10)
        self.planificar(equipo_ids=[self.sensor.pk], repuestos=[(relé.pk, "8")])
        error = error_de(lambda: self.planificar(repuestos=[(relé.pk, "5")]))
        self.assertEqual(codigos_de(error, "repuestos"), ["stock_insuficiente"])
        self.assertEqual(len(self.ordenes()), 1)

    def test_ext_5b_y_5a_se_muestran_juntos(self):
        relé = self.repuesto(libre=1)
        error = error_de(lambda: self.planificar(descripcion="", repuestos=[(relé.pk, "5")]))
        self.assertEqual(set(error.error_dict), {"descripcion", "repuestos"})

    # ---- regla 7: sacar de servicio ----

    def test_regla_7_con_un_actuador_con_comando_pendiente_no_se_puede_sacar_de_servicio(self):
        """Extensión 5d: «{actuador} tiene un comando pendiente: esperá su resultado o cancelalo antes de sacarlo de servicio.»"""
        self.comando_pendiente()
        error = error_de(lambda: self.planificar(sacar_de_servicio=True))
        self.assertEqual(codigos_de(error, "sacar_de_servicio"), ["comando_pendiente"])
        self.assertEqual(self.texto_de_error(error, "sacar_de_servicio"), ["norte/extractor tiene un comando pendiente: esperá su resultado o cancelalo antes de sacarlo de servicio."])
        self.nada_nuevo()
        self.assertEqual(self.estado(self.actuador), "activo")

    def test_regla_7_sin_marcar_un_comando_pendiente_no_impide_planificar(self):
        self.comando_pendiente()
        self.assertEqual(self.planificar().estado_orden, "a_realizar")

    def test_regla_7_un_actuador_ya_fuera_de_servicio_con_comando_pendiente_no_impide_nada(self):
        self.comando_pendiente()
        Actuador.objects.filter(pk=self.actuador.pk).update(estado_hardware="fuera_de_servicio")
        self.assertEqual(self.planificar(sacar_de_servicio=True).estado_orden, "a_realizar")

    # ---- extensión 7a: lo que cambia entre el resumen y la confirmación ----

    def test_ext_7a_otra_operacion_reservo_el_repuesto(self):
        relé = self.repuesto(libre=10)
        datos = self.datos(repuestos=[(relé.pk, "6")])
        mantenimiento.resumir_planificacion(self.laura, datos)  # el resumen estaba bien
        self.planificar(equipo_ids=[self.sensor.pk], repuestos=[(relé.pk, "6")])  # otra operación se llevó el stock
        error = error_de(lambda: mantenimiento.planificar_mantenimiento(self.laura, datos))
        self.assertEqual(codigos_de(error, "repuestos"), ["stock_insuficiente"])
        self.assertEqual(len(self.ordenes()), 1)

    def test_ext_7a_otra_operacion_incluyo_al_equipo_en_otra_orden(self):
        datos = self.datos()
        mantenimiento.resumir_planificacion(self.laura, datos)
        fabricas.mantenimiento_tecnico(self.norte, self.tecnico, [self.actuador])
        self.assertEqual(codigos_de(error_de(lambda: mantenimiento.planificar_mantenimiento(self.laura, datos)), "equipos"), ["equipo_en_otra_orden"])
        self.assertEqual(len(self.ordenes()), 1)

    def test_ext_7a_el_tecnico_cambio_entre_el_resumen_y_la_confirmacion(self):
        """El resumen mostró al Técnico de siempre (``tecnico_id``) y el invernadero tiene otro ahora: no se registra nada."""
        self.sur()
        datos = self.datos(tecnico_id=self.tecnico.pk)
        type(self.norte).objects.filter(pk=self.norte.pk).update(tecnico=self.otro_tecnico)
        error = error_de(lambda: mantenimiento.planificar_mantenimiento(self.laura, datos))
        self.assertEqual(codigos_de(error, NON_FIELD_ERRORS), ["cambio_simultaneo"])
        self.nada_nuevo()
        self.assertFalse(Notificacion.objects.filter(destinatario=self.otro_tecnico).exists())

    def test_ext_7a_un_tecnico_ajeno_en_el_formulario_no_se_usa_para_asignar(self):
        """Ajuste a del estudiante: ``tecnico_id`` solo se COMPARA con el del invernadero ya bloqueado. Con el de otro, ``cambio_simultaneo`` y ninguna orden a su nombre."""
        self.sur()
        error = error_de(lambda: self.planificar(tecnico_id=self.otro_tecnico.pk))
        self.assertEqual(codigos_de(error, NON_FIELD_ERRORS), ["cambio_simultaneo"])
        self.assertFalse(MantenimientoTecnico.objects.filter(tecnico=self.otro_tecnico).exists())
        self.nada_nuevo()
        self.assertFalse(Notificacion.objects.filter(destinatario=self.otro_tecnico).exists())

    def test_ext_7a_con_el_tecnico_del_resumen_se_planifica(self):
        self.assertEqual(self.planificar(tecnico_id=self.tecnico.pk).tecnico_id, self.tecnico.pk)

    def test_ext_7a_un_tecnico_que_no_es_un_numero_tambien_es_cambio_simultaneo(self):
        self.assertEqual(codigos_de(error_de(lambda: self.planificar(tecnico_id="abc")), NON_FIELD_ERRORS), ["cambio_simultaneo"])

    def test_ext_7a_el_actor_dejo_de_operar_el_iot_del_invernadero(self):
        """El Gerente opera Norte (Laura inactiva); entre el resumen y los bloqueos, Laura vuelve a estar activa: se vuelve a verificar DESPUÉS de bloquear (``fuera_de_alcance``)."""
        self.laura_inactiva()
        original = api_alertas.bloquear_invernadero_para_alertas

        def bloquear_y_reactivar(invernadero_id):
            invernadero = original(invernadero_id)
            type(self.laura).objects.filter(pk=self.laura.pk).update(is_active=True)
            type(invernadero).objects.filter(pk=invernadero.pk).update(agronomo=self.laura)
            invernadero.refresh_from_db()
            return invernadero

        with mock.patch.object(api_alertas, "bloquear_invernadero_para_alertas", side_effect=bloquear_y_reactivar):
            error = error_de(lambda: self.planificar(actor=self.gerente))
        self.assertEqual(codigos_de(error, NON_FIELD_ERRORS), ["fuera_de_alcance"])
        self.nada_nuevo()

    def test_ext_7a_el_actor_quedo_inactivo_entre_el_resumen_y_la_confirmacion(self):
        """Precondición a después de bloquear (``_actor_sigue_activo``): la cuenta se dio de baja mientras se esperaba. Se simula dando de baja a Laura justo después de leer lo previo."""
        import importlib

        modulo = importlib.import_module("iot.servicios.mantenimiento_manual")
        original = modulo._sistema_vigente

        def leer_y_dar_de_baja(invernadero_id):
            sistema = original(invernadero_id)
            type(self.laura).objects.filter(pk=self.laura.pk).update(is_active=False)
            return sistema

        with mock.patch.object(modulo, "_sistema_vigente", side_effect=leer_y_dar_de_baja), self.assertRaises(PermissionDenied):
            self.planificar()
        self.nada_nuevo()

    def test_ext_7a_el_sistema_iot_se_dio_de_baja_entre_el_resumen_y_la_confirmacion(self):
        """Precondición b vuelta a verificar DESPUÉS de bloquear: el sistema pasó a «inactivo» mientras se esperaba el bloqueo del invernadero."""
        original = api_alertas.bloquear_invernadero_para_alertas

        def bloquear_y_dar_de_baja_el_sistema(invernadero_id):
            invernadero = original(invernadero_id)
            SistemaIoT.objects.filter(pk=self.sistema.pk).update(estado_sistema="inactivo")
            return invernadero

        with mock.patch.object(api_alertas, "bloquear_invernadero_para_alertas", side_effect=bloquear_y_dar_de_baja_el_sistema):
            error = error_de(self.planificar)
        self.assertEqual(codigos_de(error, NON_FIELD_ERRORS), ["sin_sistema"])
        self.nada_nuevo()

    def test_ext_7a_un_tecnico_vacio_en_el_formulario_es_cambio_simultaneo(self):
        """Con un Técnico asignado, un ``tecnico_id`` vacío (el campo llegó sin valor) no coincide con el del invernadero. Sin el campo (``None``) no se compara."""
        self.assertEqual(codigos_de(error_de(lambda: self.planificar(tecnico_id="")), NON_FIELD_ERRORS), ["cambio_simultaneo"])
        self.nada_nuevo()
        self.assertEqual(self.planificar(tecnico_id=None).estado_orden, "a_realizar")

    def test_regla_9_la_fecha_en_otro_formato_no_es_iso(self):
        for fecha in ("05/12/2026", "5-12-2026", "2026/12/05", " "):
            with self.subTest(fecha=fecha):
                self.assertEqual(codigos_de(error_de(lambda: self.planificar(fecha_programada=fecha)), "fecha_programada"), ["fecha_invalida"])

    def test_regla_2_no_hay_maximo_de_anticipacion_para_la_fecha_programada(self):
        """La regla 2 del extracto solo dice «desde hoy»: no fija un máximo."""
        self.assertEqual(self.planificar(fecha_programada=dias(3650)).fecha_programada_orden, dias(3650))

    def test_regla_9_una_orden_para_ayer_se_rechaza_y_para_hoy_se_acepta_en_el_resumen(self):
        self.assertEqual(codigos_de(error_de(lambda: self.resumir(fecha_programada=dias(-1))), "fecha_programada"), ["fecha_invalida"])
        self.assertEqual(self.resumir(fecha_programada=hoy()).fecha_programada, hoy())

    # ---- todo o nada (D-22) ----

    def test_todo_o_nada_un_fallo_en_el_aviso_no_deja_ni_la_orden_ni_las_reservas_ni_el_cambio_de_estado(self):
        relé = self.repuesto(libre=10)
        with mock.patch("core.notificaciones.notificar_a_varios", side_effect=RuntimeError("falla el aviso")), self.assertRaises(RuntimeError):
            self.planificar(repuestos=[(relé.pk, "2")], sacar_de_servicio=True)
        self.nada_nuevo()
        self.assertEqual(self.estado(self.actuador), "activo")

    def test_todo_o_nada_un_fallo_en_la_auditoria_no_deja_nada(self):
        relé = self.repuesto(libre=10)
        with mock.patch.object(RegistroAuditoria.objects, "registrar", side_effect=RuntimeError("falla el log")), self.assertRaises(RuntimeError):
            self.planificar(repuestos=[(relé.pk, "2")], sacar_de_servicio=True)
        self.nada_nuevo()
        self.assertEqual(self.estado(self.actuador), "activo")

    def test_todo_o_nada_el_numero_de_orden_no_cambia_el_libre_si_falla(self):
        relé = self.repuesto(libre=10)
        error_de(lambda: self.planificar(repuestos=[(relé.pk, "11")]))
        libre = {f.insumo_invernadero.pk: f.libre for f in mantenimiento.datos_para_planificar(self.laura, self.norte.pk).repuestos}[relé.pk]
        self.assertEqual(libre, Decimal("10"))


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# El resumen (paso 5)
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


class IotPnfMntResumenTests(IotPnfMntBase):
    """Paso 5 de IOT-PNF-MNT: el resumen valida igual que planificar, no escribe y junta los errores."""

    def test_flujo_principal_el_resumen_trae_lo_que_se_confirma(self):
        relé = self.repuesto("Relé 5 V", libre=10)
        resumen = self.resumir(equipo_ids=[self.actuador.pk, self.sensor.pk], tipo="reemplazo", prioridad="alta", fecha_programada=dias(5), repuestos=[(relé.pk, "2")], sacar_de_servicio=True)
        self.assertEqual(resumen.invernadero.pk, self.norte.pk)
        self.assertEqual(resumen.tecnico.pk, self.tecnico.pk)
        self.assertEqual([e.pk for e in resumen.equipos], sorted([self.actuador.pk, self.sensor.pk]))
        self.assertEqual((resumen.tipo_texto, resumen.prioridad_texto, resumen.fecha_programada), ("Reemplazo", "Alta", dias(5)))
        self.assertEqual([(l.nombre, l.unidad, l.cantidad, l.libre) for l in resumen.repuestos], [("Relé 5 V", "unidad", Decimal("2"), Decimal("10"))])
        self.assertEqual({e.pk for e in resumen.fuera_de_servicio}, {self.actuador.pk, self.sensor.pk})
        self.assertEqual(resumen.avisos, [])

    def test_flujo_principal_el_resumen_no_escribe_nada(self):
        relé = self.repuesto(libre=10)
        self.resumir(repuestos=[(relé.pk, "2")], sacar_de_servicio=True)
        self.nada_nuevo()
        self.assertEqual(self.estado(self.actuador), "activo")
        self.assertFalse(Notificacion.objects.exists())

    def test_regla_7_el_resumen_lista_solo_los_que_pasarian_a_fuera_de_servicio(self):
        Sensor.objects.filter(pk=self.sensor.pk).update(estado_hardware="fuera_de_servicio")
        resumen = self.resumir(equipo_ids=[self.actuador.pk, self.sensor.pk, self.nodo.pk], sacar_de_servicio=True)
        self.assertEqual([e.pk for e in resumen.fuera_de_servicio], [self.actuador.pk])
        self.assertEqual(self.resumir(equipo_ids=[self.actuador.pk]).fuera_de_servicio, [])  # sin marcar, ninguno

    def test_regla_6_el_libre_del_resumen_es_el_de_la_fecha_programada(self):
        relé = self.repuesto(libre=10)
        self.planificar(equipo_ids=[self.sensor.pk], repuestos=[(relé.pk, "3")])
        self.assertEqual(self.resumir(repuestos=[(relé.pk, "2")]).repuestos[0].libre, Decimal("7"))

    def test_ext_5a_el_resumen_junta_todos_los_errores(self):
        relé = self.repuesto(libre=1)
        # La cantidad 0 es un error de repuestos que no depende de la fecha: con una fecha inválida no hay contra qué medir el stock (5b).
        error = error_de(lambda: self.resumir(equipo_ids=[], tipo="", prioridad="", fecha_programada=dias(-1), descripcion="", repuestos=[(relé.pk, "0")]))
        self.assertEqual(set(error.error_dict), {"equipos", "tipo", "prioridad", "fecha_programada", "descripcion", "repuestos"})

    def test_ext_5b_5c_y_5d_tambien_se_ven_en_el_resumen(self):
        relé = self.repuesto(libre=1)
        fabricas.mantenimiento_tecnico(self.norte, self.tecnico, [self.sensor])
        self.comando_pendiente()
        error = error_de(lambda: self.resumir(equipo_ids=[self.actuador.pk, self.sensor.pk], repuestos=[(relé.pk, "5")], sacar_de_servicio=True))
        self.assertEqual(set(error.error_dict), {"equipos", "repuestos", "sacar_de_servicio"})

    def test_ext_2a_el_resumen_sin_tecnico_se_rechaza(self):
        type(self.norte).objects.filter(pk=self.norte.pk).update(tecnico=None)
        self.assertEqual(codigos_de(error_de(self.resumir), NON_FIELD_ERRORS), ["sin_tecnico"])

    def test_ext_2b_el_resumen_avisa_que_la_cuenta_del_tecnico_esta_inactiva(self):
        type(self.tecnico).objects.filter(pk=self.tecnico.pk).update(is_active=False)
        resumen = self.resumir()
        self.assertTrue(resumen.tecnico_inactivo)
        self.assertEqual(len(resumen.avisos), 1)
        self.assertIn("inactiva", resumen.avisos[0])

    def test_regla_1_el_resumen_es_de_quien_opera(self):
        self.assertEqual(codigos_de(error_de(lambda: self.resumir(actor=self.gerente)), NON_FIELD_ERRORS), ["fuera_de_alcance"])
        with self.assertRaises(PermissionDenied):
            self.resumir(actor=self.tecnico)
        self.sur()
        with self.assertRaises(Http404):
            self.resumir(actor=self.pedro)


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Los datos del formulario
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


class IotPnfMntDesdePostTests(IotPnfMntBase):
    """``DatosDeMantenimiento.desde_post``: lo que llega del formulario, tal cual y sin validar (valida el servicio)."""

    def post(self, **campos):
        from django.http import QueryDict

        consulta = QueryDict(mutable=True)
        for clave, valor in campos.items():
            consulta.setlist(clave, valor if isinstance(valor, list) else [valor])
        return consulta

    def test_flujo_principal_arma_los_datos_del_formulario(self):
        datos = mantenimiento.DatosDeMantenimiento.desde_post(
            self.post(
                equipos=[str(self.actuador.pk), str(self.sensor.pk)], tipo="reemplazo", prioridad="alta", fecha_programada="2026-12-05", descripcion=" Cambiar ",
                repuesto_insumo=["7", "8"], repuesto_cantidad=["2", "1"], sacar_de_servicio="on", tecnico_id=str(self.tecnico.pk),
            ),
            self.norte.pk,
        )
        self.assertEqual(datos.invernadero_id, self.norte.pk)
        self.assertEqual([str(i) for i in datos.equipo_ids], [str(self.actuador.pk), str(self.sensor.pk)])
        self.assertEqual((datos.tipo, datos.prioridad, datos.fecha_programada, datos.descripcion), ("reemplazo", "alta", "2026-12-05", " Cambiar "))
        self.assertEqual([(str(i), str(c)) for i, c in datos.repuestos], [("7", "2"), ("8", "1")])
        self.assertTrue(datos.sacar_de_servicio)
        self.assertEqual(str(datos.tecnico_id), str(self.tecnico.pk))

    def test_flujo_principal_un_formulario_vacio_da_datos_vacios(self):
        datos = mantenimiento.DatosDeMantenimiento.desde_post(self.post(), self.norte.pk)
        self.assertEqual((list(datos.equipo_ids), datos.tipo, datos.prioridad, datos.descripcion, list(datos.repuestos), datos.sacar_de_servicio, datos.tecnico_id), ([], "", "", "", [], False, None))

    def test_regla_6_una_fila_de_repuesto_sin_nada_se_ignora_y_una_a_medias_se_conserva(self):
        datos = mantenimiento.DatosDeMantenimiento.desde_post(self.post(repuesto_insumo=["", "7", ""], repuesto_cantidad=["", "", "3"]), self.norte.pk)
        self.assertEqual([(str(i), str(c)) for i, c in datos.repuestos], [("7", ""), ("", "3")])  # la a medias la rechaza el servicio (repuesto_invalido / cantidad_invalida)

    def planificar_desde(self, **campos):
        """El camino completo: del formulario a ``planificar_mantenimiento`` (con los campos válidos de siempre, salvo lo que se pise)."""
        base = dict(equipos=[str(self.actuador.pk)], tipo="revision", prioridad="media", fecha_programada=dias(2).isoformat(), descripcion="Revisar el extractor")
        datos = mantenimiento.DatosDeMantenimiento.desde_post(self.post(**(base | campos)), self.norte.pk)
        return mantenimiento.planificar_mantenimiento(self.laura, datos)

    def test_regla_6_cantidades_distintas_de_filas_nunca_dan_un_error_inesperado(self):
        """Pedido del estudiante: listas de distinto largo, valores no numéricos o vacíos → ``ValidationError`` con código del campo ``repuestos``, nunca ``IndexError`` ni un 500. Cada caso, por el camino completo."""
        relé = str(self.repuesto(libre=10).pk)
        otro = str(self.repuesto("Fusible", libre=10).pk)
        casos = {
            "insumo sin cantidad (lista de cantidades más corta)": ({"repuesto_insumo": [relé], "repuesto_cantidad": []}, {"cantidad_invalida"}),
            "cantidad sin insumo (lista de insumos más corta)": ({"repuesto_insumo": [], "repuesto_cantidad": ["3"]}, {"repuesto_invalido"}),
            "tres insumos y una cantidad": ({"repuesto_insumo": [relé, otro, "999999"], "repuesto_cantidad": ["2"]}, {"cantidad_invalida", "repuesto_invalido"}),
            "una cantidad de más": ({"repuesto_insumo": [relé], "repuesto_cantidad": ["2", "5"]}, {"repuesto_invalido"}),
            "insumo no numérico": ({"repuesto_insumo": ["abc"], "repuesto_cantidad": ["2"]}, {"repuesto_invalido"}),
            "cantidad no numérica": ({"repuesto_insumo": [relé], "repuesto_cantidad": ["abc"]}, {"cantidad_invalida"}),
            "cantidad vacía": ({"repuesto_insumo": [relé], "repuesto_cantidad": [""]}, {"cantidad_invalida"}),
            "insumo vacío con cantidad": ({"repuesto_insumo": [""], "repuesto_cantidad": ["2"]}, {"repuesto_invalido"}),
            "cantidad no finita": ({"repuesto_insumo": [relé], "repuesto_cantidad": ["NaN"]}, {"cantidad_invalida"}),
            "cantidad infinita": ({"repuesto_insumo": [relé], "repuesto_cantidad": ["Infinity"]}, {"cantidad_invalida"}),
            "insumo negativo": ({"repuesto_insumo": ["-4"], "repuesto_cantidad": ["1"]}, {"repuesto_invalido"}),
        }
        for nombre, (campos, esperados) in casos.items():
            with self.subTest(caso=nombre):
                error = error_de(lambda: self.planificar_desde(**campos))
                self.assertEqual(set(codigos_de(error, "repuestos")), esperados)
        self.assertEqual(ReservaInsumo.objects.count(), 0)

    def test_regla_6_las_filas_vacias_del_formulario_no_son_un_error(self):
        """Una fila que el formulario deja en blanco (sin insumo ni cantidad) se ignora: planificar sin repuestos es válido (opcional salvo en un reemplazo)."""
        orden = self.planificar_desde(repuesto_insumo=["", ""], repuesto_cantidad=["", ""])
        self.assertEqual(ReservaInsumo.objects.filter(orden_id=orden.pk).count(), 0)

    def test_regla_6_el_resumen_tambien_rechaza_las_filas_mal_formadas(self):
        relé = str(self.repuesto(libre=10).pk)
        datos = mantenimiento.DatosDeMantenimiento.desde_post(
            self.post(equipos=[str(self.actuador.pk)], tipo="revision", prioridad="media", fecha_programada=dias(2).isoformat(), descripcion="Revisar", repuesto_insumo=[relé, "x"], repuesto_cantidad=["2"]),
            self.norte.pk,
        )
        error = error_de(lambda: mantenimiento.resumir_planificacion(self.laura, datos))
        self.assertEqual(set(codigos_de(error, "repuestos")), {"repuesto_invalido"})

    def test_regla_7_la_casilla_desmarcada_es_falso(self):
        self.assertFalse(mantenimiento.DatosDeMantenimiento.desde_post(self.post(), self.norte.pk).sacar_de_servicio)


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Con la orden automática, la cancelación y el traspaso (IOT-07 no cambia)
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------


class IotPnfMntConLasOtrasOrdenesTests(IotPnfMntBase):
    """Lo que no tiene que cambiar de IOT-07 frente a una orden planificada (D-111, puntos 5 y 17; D-79, punto 9)."""

    def test_ext_4b4b_un_actuador_en_una_orden_planificada_no_recibe_otra_del_comando_fallido(self):
        """IOT-RSV-CMD 4b.4b: si el actuador ya está en una orden «a realizar» (aunque sea planificada), el comando fallido no crea otra."""
        self.comando_pendiente()
        planificada = self.planificar()
        self.escalar()
        ordenes = self.ordenes()
        self.assertEqual([o.pk for o in ordenes], [planificada.pk])
        self.assertIsNone(MantenimientoTecnico.objects.get(pk=planificada.pk).alerta)  # la alerta nueva no se asocia a ella: ya tiene la suya (la manual, ninguna)

    def test_d111_punto_5_cancelar_una_planificada_cancela_sus_reservas_y_el_equipo_sigue_fuera_de_servicio(self):
        from iot.servicios import mantenimiento as api

        relé = self.repuesto(libre=10)
        orden = self.planificar(repuestos=[(relé.pk, "4")], sacar_de_servicio=True)
        api.cancelar_mantenimiento(self.laura, orden.pk, "Ya no hace falta")
        self.assertEqual(MantenimientoTecnico.objects.get(pk=orden.pk).estado_orden, "cancelada")
        self.assertEqual(ReservaInsumo.objects.get(orden_id=orden.pk).estado, "cancelada")
        self.assertEqual(self.estado(self.actuador), "fuera_de_servicio")  # conserva su estado (postcondición j)
        libre = {f.insumo_invernadero.pk: f.libre for f in mantenimiento.datos_para_planificar(self.laura, self.norte.pk).repuestos}[relé.pk]
        self.assertEqual(libre, Decimal("10"))  # el stock vuelve a estar libre

    def test_d111_punto_7_se_puede_volver_a_planificar_despues_de_cancelar(self):
        from iot.servicios import mantenimiento as api

        orden = self.planificar()
        api.cancelar_mantenimiento(self.laura, orden.pk, "Cambió el plan")
        self.assertEqual(self.planificar().estado_orden, "a_realizar")

    def test_d79_punto_9_el_traspaso_del_tecnico_pasa_tambien_las_planificadas(self):
        from iot.servicios import mantenimiento as api

        self.sur()
        orden = self.planificar()
        api.traspasar_mantenimientos(self.gerente, self.norte, "tecnico", self.tecnico, self.otro_tecnico)
        self.assertEqual(MantenimientoTecnico.objects.get(pk=orden.pk).tecnico_id, self.otro_tecnico.pk)

    def test_d111_punto_5_volver_a_activar_el_equipo_ofrece_cancelar_la_planificada(self):
        """Regla 8 de IOT-MOD-HDW: una orden planificada se trata como la automática al volver a activar el equipo."""
        from iot.servicios import hardware as api

        orden = self.planificar(sacar_de_servicio=True)
        filas = api.ordenes_al_volver_a_activar(Actuador.objects.get(pk=self.actuador.pk))
        self.assertEqual([f.orden.pk for f in filas], [orden.pk])
        api.volver_a_activar(self.laura, self.actuador.pk, {orden.pk: "cancelar"})
        self.assertEqual(MantenimientoTecnico.objects.get(pk=orden.pk).estado_orden, "cancelada")
        self.assertEqual(self.estado(self.actuador), "activo")

    def test_d111_la_orden_planificada_no_aparece_en_la_bandeja_ni_en_las_listas_de_produccion(self):
        """D-79, punto 1: los mantenimientos no se muestran en las listas de ``produccion``."""
        from produccion.servicios import ordenes

        self.planificar()
        self.assertEqual(list(ordenes.lista_de_ordenes(self.laura, ordenes.FiltrosDeOrdenes())), [])


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Las pantallas de IOT-PNF-MNT (paso 5): «Planificar mantenimiento», su resumen y la confirmación
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

import re  # noqa: E402

from django.urls import reverse  # noqa: E402

from iot.tests.test_iot_cns_mnt import CODIGOS_INTERNOS, HTMX, VistasBase  # noqa: E402


class IotPnfMntVistaTests(VistasBase, IotPnfMntBase):
    """IOT-PNF-MNT: el formulario, el resumen y la confirmación con el cliente de prueba (el navegador real va en la «Verificación a mano»)."""

    def ruta(self, **consulta):
        return self.url("mantenimiento_planificar", **({"invernadero": self.norte.pk} | consulta))

    def pedir(self, **consulta):
        return self.client.get(self.ruta(**consulta))

    def enviar(self, accion="resumen", cabeceras=None, **campos):
        """POST del formulario con datos válidos de siempre (el actuador, una revisión) salvo lo que se pise. ``campos`` con ``None`` quita el campo."""
        datos = dict(
            equipos=[str(self.actuador.pk)], tipo="revision", prioridad="media", fecha_programada=dias(2).isoformat(), descripcion="El extractor hace ruido",
            tecnico_id=str(self.tecnico.pk), accion=accion,
        )
        datos |= campos
        datos = {k: v for k, v in datos.items() if v is not None}
        return self.client.post(self.ruta(), datos, headers=cabeceras or {})

    def marcas(self, respuesta):
        return self.html(respuesta).count("data-llevar-vista")

    # ---- permisos y alcance ----

    def test_regla_1_planifican_el_agronomo_a_cargo_y_el_gerente_sin_agronomo_activo(self):
        self.assertEqual(self.pedir().status_code, 200)
        self.laura_inactiva()
        self.como(self.gerente)
        self.assertEqual(self.pedir().status_code, 200)

    def test_regla_1_el_gerente_con_agronomo_activo_vuelve_a_la_lista_con_el_aviso_nunca_un_403(self):
        """Pedido del estudiante: el servicio da ``PermissionDenied``, pero la vista lo atrapa y avisa con vuelta a la lista."""
        self.como(self.gerente)
        for respuesta in (self.pedir(), self.enviar()):
            self.assertEqual(respuesta.status_code, 302)
            self.assertEqual(respuesta["Location"], self.url("mantenimientos", invernadero=self.norte.pk))
        seguido = self.client.get(self.ruta(), follow=True)
        self.assertContains(seguido, "Solo consultás el IoT de este invernadero: lo opera su Agrónomo.")
        self.assertEqual(MantenimientoTecnico.objects.count(), 0)

    def test_regla_1_el_tecnico_y_el_capataz_reciben_403_y_sin_sesion_se_pide_ingresar(self):
        for cuenta in (self.tecnico, self.capataz):
            with self.subTest(cuenta=cuenta.email):
                self.como(cuenta)
                self.assertEqual(self.pedir().status_code, 403)
                self.assertEqual(self.enviar().status_code, 403)
        self.client.logout()
        self.assertEqual(self.pedir().status_code, 302)

    def test_regla_1_el_agronomo_de_otro_invernadero_recibe_404_y_el_metodo_no_permitido_405(self):
        self.sur()
        self.assertEqual(self.pedir(invernadero=self.sur_inv.pk).status_code, 404)
        self.assertEqual(self.client.delete(self.ruta()).status_code, 405)

    # ---- el formulario ----

    def test_flujo_principal_el_formulario_trae_el_tecnico_los_equipos_y_los_campos(self):
        html = self.html(self.pedir())
        for texto in ("Tomás Quiroga", "norte/extractor", "norte/temperatura", "Nodo de prueba", "Sensores", "Actuadores", "Nodo central", "Tipo de mantenimiento", "Prioridad", "Fecha programada", "Descripción del problema", "Sacar de servicio los equipos ahora", "Ver resumen"):
            self.assertIn(texto, html)
        self.assertIn(f'value="{hoy().isoformat()}"', html)  # la fecha de entrada es hoy
        self.assertIn(f'min="{hoy().isoformat()}"', html)
        self.assertNotRegex(html, r'name="sacar_de_servicio"[^>]*checked')  # desmarcada
        self.assertEqual(self.marcas(self.pedir()), 0)  # la carga inicial no lleva la vista

    def test_flujo_principal_pedir_desde_la_ficha_de_un_equipo_lo_deja_tildado(self):
        html = self.html(self.pedir(equipo=self.sensor.pk))
        self.assertRegex(html, rf'id="equipo-{self.sensor.pk}" name="equipos" value="{self.sensor.pk}" checked')
        self.assertNotRegex(html, rf'id="equipo-{self.actuador.pk}" name="equipos" value="{self.actuador.pk}" checked')

    def test_ext_2a_sin_tecnico_informa_el_camino_y_no_ofrece_el_formulario(self):
        type(self.norte).objects.filter(pk=self.norte.pk).update(tecnico=None)
        html = self.html(self.pedir())
        self.assertIn("El invernadero no tiene Técnico: asignale uno modificando el invernadero para poder planificar.", html)
        self.assertIn(reverse("maestros:invernadero_modificar", args=[self.norte.pk]), html)
        self.assertNotIn('id="formulario-de-planificar"', html)

    def test_precondicion_b_sin_sistema_iot_informa_el_camino_y_no_ofrece_el_formulario(self):
        SistemaIoT.objects.filter(pk=self.sistema.pk).update(estado_sistema="inactivo")
        html = self.html(self.pedir())
        self.assertIn("no tiene un sistema IoT activo o desconectado", html)
        self.assertNotIn('id="formulario-de-planificar"', html)

    def test_ext_2c_sin_equipos_que_incluir_informa_el_camino_y_no_ofrece_el_formulario(self):
        self.orden([self.actuador, self.sensor, self.nodo])
        html = self.html(self.pedir())
        self.assertIn("No hay equipos que se puedan incluir", html)
        self.assertIn("estado=a_realizar", html)  # el enlace a las órdenes a realizar
        self.assertNotIn('id="formulario-de-planificar"', html)

    def test_ext_2b_con_la_cuenta_del_tecnico_inactiva_el_formulario_lo_avisa_y_deja_planificar(self):
        type(self.tecnico).objects.filter(pk=self.tecnico.pk).update(is_active=False)
        html = self.html(self.pedir())
        self.assertIn("está inactiva: verá la orden cuando se reactive", html)
        self.assertIn('id="formulario-de-planificar"', html)

    def test_regla_6_sin_repuestos_habilitados_lo_dice(self):
        self.assertIn("no tiene repuestos de hardware habilitados", self.html(self.pedir()))

    def test_regla_6_los_repuestos_se_ofrecen_con_su_libre_de_hoy(self):
        self.repuesto("Relé 5 V", libre=7)
        self.assertIn("Relé 5 V · libres hoy: 7 unidad", self.html(self.client.post(self.ruta(), {"accion": "agregar"})))

    # ---- el flujo completo: resumen y confirmación ----

    def test_flujo_principal_ver_resumen_muestra_la_orden_y_lleva_la_vista(self):
        relé = self.repuesto("Relé 5 V", libre=10)
        respuesta = self.enviar(equipos=[str(self.actuador.pk), str(self.sensor.pk)], tipo="reemplazo", prioridad="alta", repuesto_insumo=[str(relé.pk)], repuesto_cantidad=["2"], sacar_de_servicio="on")
        html = self.html(respuesta)
        self.assertEqual(self.marcas(respuesta), 1)
        for texto in ("Revisá la orden", "Tomás Quiroga", "Reemplazo", "Alta", "norte/extractor", "norte/temperatura", "El extractor hace ruido", "Relé 5 V: 2 unidad", "dejará de generar alertas", "no recibirá comandos", "Planificar", "Cambiar datos"):
            self.assertIn(texto, html)
        self.assertEqual(MantenimientoTecnico.objects.count(), 0)  # el resumen no escribe
        self.assertRegex(html, rf'name="tecnico_id" value="{self.tecnico.pk}"')

    def test_flujo_principal_confirmar_planifica_y_va_a_la_ficha_con_el_aviso(self):
        """El flujo completo sin HTMX y con HTMX: redirige a la ficha de la orden, avisa quién recibe la orden y la orden queda «a realizar»."""
        for cabeceras in (None, HTMX):
            with self.subTest(htmx=bool(cabeceras)):
                libres = fabricas.sensor(self.sistema)
                respuesta = self.enviar(accion="confirmar", cabeceras=cabeceras, equipos=[str(libres.pk)])
                orden = MantenimientoTecnico.objects.latest("pk")
                self.assertRedirects(respuesta, self.url("mantenimiento_ficha", orden.pk), fetch_redirect_response=False)
                seguido = self.client.get(respuesta["Location"])
                self.assertContains(seguido, f"Se planificó la orden {orden.codigo} para Tomás Quiroga.")
                self.assertEqual((orden.estado_orden, orden.tecnico_id, orden.agronomo_id), ("a_realizar", self.tecnico.pk, self.laura.pk))

    def test_flujo_principal_el_gerente_sin_agronomo_activo_planifica(self):
        self.laura_inactiva()
        self.como(self.gerente)
        respuesta = self.enviar(accion="confirmar")
        orden = MantenimientoTecnico.objects.get()
        self.assertEqual(respuesta["Location"], self.url("mantenimiento_ficha", orden.pk))
        self.assertIsNone(orden.agronomo_id)

    def test_flujo_principal_cambiar_datos_vuelve_al_formulario_con_lo_escrito(self):
        html = self.html(self.enviar(accion="editar", descripcion="Cambiar el relé", prioridad="baja", sacar_de_servicio="on"))
        self.assertIn('id="formulario-de-planificar"', html)
        self.assertIn("Cambiar el relé", html)
        self.assertRegex(html, r'<option value="baja" selected>')
        self.assertRegex(html, r'name="sacar_de_servicio"[^>]*checked')
        self.assertRegex(html, rf'id="equipo-{self.actuador.pk}" name="equipos" value="{self.actuador.pk}" checked')

    # ---- errores junto a cada campo, sin perder lo cargado (extensión 5a y UI-06) ----

    def test_ext_5a_cada_error_va_junto_a_su_campo_el_primero_lleva_la_vista_y_se_conserva_lo_cargado(self):
        respuesta = self.enviar(equipos=None, tipo="", prioridad="", descripcion="", fecha_programada=dias(-1).isoformat())
        html = self.html(respuesta)
        for texto in ("Elegí al menos un equipo.", "Elegí el tipo de mantenimiento.", "Elegí la prioridad.", "La fecha programada no puede ser anterior a hoy.", "Describí el problema."):
            self.assertIn(texto, html)
        self.assertEqual(self.marcas(respuesta), 1)
        self.assertRegex(html, rf'<div class="err" data-llevar-vista tabindex="-1">Elegí al menos un equipo\.')  # el primero que se ve
        self.assertIn(f'value="{dias(-1).isoformat()}"', html)  # la fecha escrita se conserva
        self.assertNotIn("Revisá la orden", html)

    def test_ext_5a_un_solo_error_de_campo_conserva_los_demas_datos(self):
        html = self.html(self.enviar(descripcion="", prioridad="alta"))
        self.assertIn("Describí el problema.", html)
        self.assertRegex(html, r'<option value="alta" selected>')
        self.assertRegex(html, rf'id="equipo-{self.actuador.pk}" name="equipos" value="{self.actuador.pk}" checked')

    def test_ext_5b_un_repuesto_que_no_alcanza_se_ve_junto_a_los_repuestos_con_lo_escrito(self):
        relé = self.repuesto("Relé 5 V", libre=3)
        respuesta = self.enviar(repuesto_insumo=[str(relé.pk)], repuesto_cantidad=["8"])
        html = self.html(respuesta)
        self.assertIn(f"Relé 5 V: hay 3 libres para el {dias(2):%d/%m/%Y}, pediste 8.", html)
        self.assertRegex(html, r'name="repuesto_cantidad"[^>]*value="8"')
        self.assertEqual(self.marcas(respuesta), 1)

    def test_ext_5c_5d_un_equipo_ocupado_y_un_comando_pendiente_se_ven_en_el_formulario(self):
        otra = fabricas.mantenimiento_tecnico(self.norte, self.tecnico, [self.sensor])
        self.comando_pendiente()
        html = self.html(self.enviar(equipos=[str(self.actuador.pk), str(self.sensor.pk)], sacar_de_servicio="on"))
        self.assertIn(f"ya está en la orden {otra.codigo}, a realizar.", html)
        self.assertIn("tiene un comando pendiente: esperá su resultado o cancelalo antes de sacarlo de servicio.", html)

    def test_regla_6_las_filas_de_repuesto_mal_formadas_dan_errores_y_nunca_un_500(self):
        relé = self.repuesto(libre=10)
        for insumos, cantidades, texto in (
            (["abc"], ["1"], "Elegí un repuesto de «Repuestos de hardware»"),
            ([str(relé.pk)], [], "indicá una cantidad mayor que cero"),
            ([], ["3"], "Elegí un repuesto de «Repuestos de hardware»"),
            ([str(relé.pk)], ["NaN"], "indicá una cantidad mayor que cero"),
        ):
            with self.subTest(insumos=insumos, cantidades=cantidades):
                respuesta = self.enviar(repuesto_insumo=insumos, repuesto_cantidad=cantidades)
                self.assertEqual(respuesta.status_code, 200)
                self.assertContains(respuesta, texto)

    # ---- INV-02: el redibujo de los repuestos no valida ----

    def test_inv02_cambiar_el_tipo_con_htmx_solo_redibuja_los_repuestos_sin_validar(self):
        """Con campos inválidos (sin descripción, sin prioridad) cambiar el tipo no muestra ningún error, no mueve la vista y devuelve solo el fragmento."""
        respuesta = self.enviar(accion="refrescar", cabeceras=HTMX, tipo="reemplazo", descripcion="", prioridad="")
        html = self.html(respuesta)
        self.assertEqual(respuesta.status_code, 200)
        self.assertNotIn("<html", html)
        self.assertIn("Repuestos", html)
        for error in ("Describí el problema.", "Elegí la prioridad.", "Elegí al menos un equipo."):
            self.assertNotIn(error, html)
        self.assertEqual(self.marcas(respuesta), 0)
        self.assertEqual(MantenimientoTecnico.objects.count(), 0)

    def test_inv02_el_selector_del_tipo_y_los_botones_de_repuestos_no_validan_ni_deshabilitan_el_guardado(self):
        """El HTML: el tipo redibuja ``#repuestos`` con ``show:none`` y ``data-sin-envio-en-curso``; «Agregar repuesto», «Quitar» y «Proponer» también (D-29, INV-02)."""
        relé = self.repuesto(libre=5)
        html = self.html(self.enviar(accion="agregar", tipo="reemplazo", repuesto_insumo=[str(relé.pk)], repuesto_cantidad=["1"]))
        for nombre in ("refrescar", "agregar", "proponer"):
            self.assertIn(f'"accion": "{nombre}"', html)
        self.assertGreaterEqual(html.count('hx-swap="innerHTML show:none"'), 4)
        self.assertGreaterEqual(html.count("data-sin-envio-en-curso"), 4)
        self.assertNotIn('hx-trigger="input', html)
        self.assertNotRegex(html, r'hx-trigger="[^"]*keyup')

    def test_inv02_agregar_un_repuesto_suma_una_fila_y_quitar_la_saca_sin_validar(self):
        relé = self.repuesto(libre=5)
        base = dict(repuesto_insumo=[str(relé.pk)], repuesto_cantidad=["2"], descripcion="")
        agregado = self.html(self.enviar(accion="agregar", cabeceras=HTMX, **base))
        self.assertEqual(agregado.count('name="repuesto_insumo"'), 2)
        self.assertNotIn("Describí el problema.", agregado)
        quitado = self.html(self.client.post(self.ruta(), {"quitar_0": "1", "repuesto_insumo": [str(relé.pk)], "repuesto_cantidad": ["2"]}, headers=HTMX))
        self.assertEqual(quitado.count('name="repuesto_insumo"'), 0)

    def test_inv02_sin_javascript_los_botones_recargan_la_pagina_con_lo_escrito_sin_validar(self):
        html = self.html(self.enviar(accion="agregar", descripcion="", prioridad="alta"))
        self.assertIn("<html", html)
        self.assertNotIn("Describí el problema.", html)
        self.assertRegex(html, r'<option value="alta" selected>')
        self.assertEqual(self.html(self.enviar(accion="agregar", descripcion="")).count('data-llevar-vista'), 0)

    def test_regla_6_con_reemplazo_el_servidor_carga_la_propuesta_de_un_repuesto_por_equipo(self):
        relé = self.repuesto("Relé 5 V", libre=5)
        Hardware.objects.filter(pk__in=[self.actuador.pk, self.sensor.pk]).update(insumo=relé.insumo)
        html = self.html(self.enviar(accion="refrescar", cabeceras=HTMX, tipo="reemplazo", equipos=[str(self.actuador.pk), str(self.sensor.pk)]))
        self.assertRegex(html, rf'<option value="{relé.pk}" selected>Relé 5 V')
        self.assertRegex(html, r'name="repuesto_cantidad"[^>]*value="2"')

    def test_regla_6_proponer_un_repuesto_por_equipo_avisa_los_que_no_tienen_el_suyo_habilitado(self):
        html = self.html(self.enviar(accion="proponer", cabeceras=HTMX, tipo="reemplazo"))
        self.assertIn("no tiene su repuesto habilitado en este invernadero", html)
        self.assertIn("norte/extractor", html)

    def test_regla_6_proponer_solo_aparece_con_el_tipo_reemplazo(self):
        self.assertNotIn("Proponer un repuesto por equipo", self.html(self.enviar(accion="agregar", tipo="revision")))
        self.assertIn("Proponer un repuesto por equipo", self.html(self.enviar(accion="agregar", tipo="reemplazo")))

    # ---- extensión 7a: lo que cambia entre el resumen y la confirmación ----

    def test_ext_7a_si_el_tecnico_cambio_vuelve_al_formulario_con_lo_cargado_y_no_registra_nada(self):
        self.sur()
        type(self.norte).objects.filter(pk=self.norte.pk).update(tecnico=self.otro_tecnico)
        respuesta = self.enviar(accion="confirmar", descripcion="Revisar el cableado")
        html = self.html(respuesta)
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("cambió el Técnico del invernadero", html)
        self.assertIn("Revisar el cableado", html)
        self.assertEqual(MantenimientoTecnico.objects.count(), 0)

    def test_ext_7a_si_otra_operacion_se_llevo_el_repuesto_se_informa_junto_a_los_repuestos(self):
        relé = self.repuesto("Relé 5 V", libre=5)
        self.planificar(equipo_ids=[self.sensor.pk], repuestos=[(relé.pk, "4")])
        html = self.html(self.enviar(accion="confirmar", repuesto_insumo=[str(relé.pk)], repuesto_cantidad=["4"]))
        self.assertIn("hay 1 libres", html)
        self.assertEqual(MantenimientoTecnico.objects.count(), 1)

    def test_ext_7a_si_el_actor_dejo_de_operar_vuelve_a_la_lista_con_el_aviso(self):
        self.laura_inactiva()
        self.como(self.gerente)
        original = api_alertas.bloquear_invernadero_para_alertas

        def bloquear_y_reactivar(invernadero_id):
            invernadero = original(invernadero_id)
            type(self.laura).objects.filter(pk=self.laura.pk).update(is_active=True)
            type(invernadero).objects.filter(pk=invernadero.pk).update(agronomo=self.laura)
            invernadero.refresh_from_db()
            return invernadero

        with mock.patch.object(api_alertas, "bloquear_invernadero_para_alertas", side_effect=bloquear_y_reactivar):
            respuesta = self.enviar(accion="confirmar")
        self.assertEqual(respuesta.status_code, 302)
        self.assertEqual(respuesta["Location"], self.url("mantenimientos", invernadero=self.norte.pk))
        self.assertContains(self.client.get(respuesta["Location"]), "Ya no operás el IoT de este invernadero")
        self.assertEqual(MantenimientoTecnico.objects.count(), 0)

    # ---- textos (D-109) y envío en curso (D-29) ----

    def test_d109_ninguna_pantalla_de_planificar_nombra_tareas_ni_casos_de_uso_ni_decisiones(self):
        relé = self.repuesto(libre=5)
        paginas = [
            self.pedir(),
            self.enviar(),  # resumen
            self.enviar(descripcion=""),  # con errores
            self.enviar(accion="agregar", tipo="reemplazo"),
            self.enviar(repuesto_insumo=[str(relé.pk)], repuesto_cantidad=["2"], sacar_de_servicio="on"),
        ]
        for pagina in paginas:
            texto = re.sub(r"<(script|style)\b.*?</\1>|<[^>]+>", " ", self.html(pagina), flags=re.S)
            self.assertEqual(CODIGOS_INTERNOS.findall(texto), [])

    def test_d29_los_botones_de_confirmar_dicen_su_verbo(self):
        self.assertIn('data-enviando="Calculando…"', self.html(self.pedir()))
        self.assertIn('data-enviando="Planificando…"', self.html(self.enviar()))

    def test_la_pantalla_tiene_un_solo_titulo_principal_y_cada_campo_su_etiqueta(self):
        html = self.html(self.pedir())
        self.assertEqual(html.count("<h1"), 1)
        for campo in ("tipo", "prioridad", "fecha_programada", "descripcion", "sacar_de_servicio"):
            self.assertRegex(html, rf'<label[^>]*for="{campo}"')
