# Recorrido de IOT-08a (paso 6; D-96, docs/patrones/verificacion_a_mano.md): planificar y consultar un mantenimiento técnico de punta a punta con el cliente de prueba de Django, como lo haría una persona, por rol y por estado.
# No reemplaza la «Verificación a mano»: lo que solo ve un navegador (CSRF y Origin, JavaScript, el aspecto y el celular) va como paso de «navegador real». Fuentes: docs/casos_de_uso/iot/mantenimiento_manual.md
# (IOT-PNF-MNT e IOT-CNS-MNT), docs/casos_de_uso/iot/mantenimiento_automatico.md («Cancelar la orden desde la ficha») y D-111.
#
# 1. La lista de «Mantenimiento» está vacía y el Agrónomo ve «Planificar mantenimiento».
# 2. El Agrónomo planifica un reemplazo de un sensor: cambia el tipo (el servidor propone el repuesto del equipo, sin validar), marca «Sacar de servicio», prueba un error, ve el resumen y confirma.
# 3. La orden queda «a realizar» con su reserva, el sensor fuera de servicio, el aviso al Técnico y UN registro de auditoría. La ficha y la lista la muestran; la ficha del equipo enlaza a la orden.
# 4. El Técnico la ve en su Inicio y entra a su ficha por «Ver» (sin acciones ni el menú del IoT); la lista y la cancelación no son suyas.
# 5. El Agrónomo la cancela desde la ficha de la orden: se liberan los repuestos, el sensor SIGUE fuera de servicio y el Técnico recibe el aviso; la ficha del equipo vuelve a ofrecer «Planificar».
# 6. Sin Agrónomo activo, el Gerente planifica otra orden (queda sin Agrónomo; la ficha dice quién la planificó). Con un Agrónomo activo, el Gerente solo consulta: no ve botones y, por la dirección, vuelve a la lista con el aviso.

import re
from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from core.models import Notificacion, RegistroAuditoria
from iot.models import Hardware, MantenimientoTecnico
from iot.tests import fabricas
from iot.tests.test_iot_cns_mnt import VistasBase
from produccion.models import ReservaInsumo

HTMX = {"HX-Request": "true"}


class RecorridoDePlanificarMantenimientoTests(VistasBase, TestCase):
    """De punta a punta: planificar, consultar, ver como Técnico, cancelar y volver a planificar."""

    def setUp(self):
        super().setUp()
        self.relé = self.repuesto("Relé 5 V", libre=6)
        self.sensor = fabricas.sensor(self.sistema, "norte/temperatura")
        Hardware.objects.filter(pk=self.sensor.pk).update(insumo=self.relé.insumo)  # el repuesto del sensor es el relé: un reemplazo lo propone

    def estado(self, equipo):
        return Hardware.objects.get(pk=equipo.pk).estado_hardware

    def enviar(self, accion, **campos):
        datos = {
            "equipos": [str(self.sensor.pk)], "tipo": "reemplazo", "prioridad": "alta", "fecha_programada": (timezone.localdate() + timedelta(days=2)).isoformat(),
            "descripcion": "El sensor de temperatura marca valores imposibles", "tecnico_id": str(self.tecnico.pk), "accion": accion,
        } | campos
        return self.client.post(self.url("mantenimiento_planificar", invernadero=self.norte.pk), {k: v for k, v in datos.items() if v is not None})

    def test_flujo_principal_planificar_consultar_ver_como_tecnico_cancelar_y_volver_a_planificar(self):
        sensor = self.sensor

        # 1. Mantenimiento está vacío y el Agrónomo ve el botón (IOT-CNS-MNT regla 2; D-30).
        lista = self.lista()
        self.assertContains(lista, "Todavía no hay órdenes de mantenimiento en este invernadero.")
        self.assertContains(lista, "Planificar mantenimiento")

        # 2a. El formulario (IOT-PNF-MNT pasos 1 y 2): el Técnico del invernadero, los equipos y los repuestos con su libre.
        formulario = self.client.get(self.url("mantenimiento_planificar", invernadero=self.norte.pk))
        for texto in ("Tomás Quiroga", "norte/temperatura", "norte/extractor", "Ver resumen"):
            self.assertContains(formulario, texto)

        # 2b. Cambiar el tipo a «Reemplazo» NO valida (INV-02): el servidor propone una unidad del insumo del sensor aunque falten datos.
        refrescado = self.enviar("refrescar", descripcion="", prioridad="")
        self.assertEqual(refrescado.status_code, 200)
        self.assertNotContains(refrescado, "Describí el problema.")
        self.assertRegex(refrescado.content.decode(), rf'<option value="{self.relé.pk}" selected>Relé 5 V')

        # 2c. «Ver resumen» sin descripción: el error va junto a su campo y lleva la vista (extensión 5a, UI-06); no se registra nada.
        con_error = self.enviar("resumen", descripcion="", repuesto_insumo=[str(self.relé.pk)], repuesto_cantidad=["1"])
        self.assertContains(con_error, "Describí el problema.")
        self.assertEqual(con_error.content.decode().count("data-llevar-vista"), 1)
        self.assertEqual(MantenimientoTecnico.objects.count(), 0)

        # 2d. El resumen (paso 5): qué se planifica, con el repuesto y qué deja de hacer el sensor sacado de servicio.
        resumen = self.enviar("resumen", repuesto_insumo=[str(self.relé.pk)], repuesto_cantidad=["1"], sacar_de_servicio="on")
        for texto in ("Revisá la orden", "Reemplazo", "Relé 5 V: 1 unidad", "dejará de generar alertas"):
            self.assertContains(resumen, texto)
        self.assertEqual(resumen.content.decode().count("data-llevar-vista"), 1)
        self.assertEqual(self.estado(sensor), "activo")  # el resumen no cambia nada

        # 3. Confirmar (pasos 6 y 7): ficha de la orden con «Se planificó la orden OT-… para {Técnico}».
        confirmada = self.enviar("confirmar", repuesto_insumo=[str(self.relé.pk)], repuesto_cantidad=["1"], sacar_de_servicio="on")
        orden = MantenimientoTecnico.objects.get()
        self.assertEqual(confirmada["Location"], self.url("mantenimiento_ficha", orden.pk))
        ficha = self.client.get(confirmada["Location"])
        self.assertContains(ficha, f"Se planificó la orden {orden.codigo} para Tomás Quiroga.")
        for texto in ("Reemplazo", "Alta", "Orden planificada", self.laura.get_full_name(), "Relé 5 V", "Cancelar orden"):
            self.assertContains(ficha, texto)
        self.assertEqual((orden.estado_orden, orden.agronomo_id, orden.tecnico_id), ("a_realizar", self.laura.pk, self.tecnico.pk))
        reserva = ReservaInsumo.objects.get(orden_id=orden.pk)
        self.assertEqual((reserva.estado, reserva.cantidad_reservada), ("activa", 1))
        self.assertEqual(self.estado(sensor), "fuera_de_servicio")  # postcondición c
        self.assertEqual(Notificacion.objects.filter(destinatario=self.tecnico).count(), 1)
        self.assertEqual(RegistroAuditoria.objects.filter(accion="planificacion_mantenimiento").count(), 1)

        # 3b. La lista y la ficha del equipo (reglas 2 y 5 de IOT-CNS-MNT).
        lista = self.lista()
        self.assertContains(lista, orden.codigo)
        self.assertContains(lista, "Planificada")
        ficha_del_sensor = self.client.get(self.url("hardware_ficha", sensor.pk))
        self.assertContains(ficha_del_sensor, f'href="{self.url("mantenimiento_ficha", orden.pk)}"')
        self.assertNotContains(ficha_del_sensor, "Planificar mantenimiento")  # ya está en una orden a realizar
        # y planificar el mismo equipo otra vez se rechaza con el código de la orden (extensión 5c)
        repetida = self.enviar("resumen", repuesto_insumo=[str(self.relé.pk)], repuesto_cantidad=["1"])
        self.assertContains(repetida, f"ya está en la orden {orden.codigo}, a realizar.")

        # 4. El Técnico: el Inicio, «Ver» y la ficha (sin acciones ni menú del IoT); la lista y la cancelación no son suyas.
        self.como(self.tecnico)
        inicio = self.client.get(reverse("core:inicio"))
        self.assertContains(inicio, orden.codigo)
        enlace = re.search(r'href="(/iot/mantenimientos/\d+/)"', inicio.content.decode()).group(1)
        ficha_del_tecnico = self.client.get(enlace)
        self.assertEqual(ficha_del_tecnico.status_code, 200)
        self.assertNotContains(ficha_del_tecnico, "Cancelar orden")
        self.assertNotContains(ficha_del_tecnico, 'aria-label="Secciones de IoT"')
        self.assertEqual(self.lista().status_code, 403)
        self.assertEqual(self.client.post(self.url("mantenimiento_cancelar", orden.pk), {"motivo": "x"}).status_code, 403)

        # 5. El Agrónomo cancela desde la ficha de la orden (D-111, punto 16): la ventana, sin el aviso de la alerta; confirmar.
        self.como(self.laura)
        ventana = self.client.get(self.url("mantenimiento_cancelar", orden.pk), headers=HTMX)
        self.assertContains(ventana, "Cancelar la orden")
        self.assertNotContains(ventana, "sigue activa")
        cancelada = self.client.post(self.url("mantenimiento_cancelar", orden.pk), {"motivo": "El sensor se calibró solo"}, follow=True)
        self.assertRedirects(cancelada, self.url("mantenimiento_ficha", orden.pk))
        self.assertContains(cancelada, f"{orden.codigo} cancelada.")
        self.assertContains(cancelada, "El sensor se calibró solo")
        self.assertEqual(ReservaInsumo.objects.get(orden_id=orden.pk).estado, "cancelada")
        self.assertEqual(self.estado(sensor), "fuera_de_servicio")  # el equipo conserva su estado (D-111, punto 5)
        self.assertEqual(Notificacion.objects.filter(destinatario=self.tecnico, titulo__endswith="cancelada").count(), 1)
        # el repuesto vuelve a estar libre y el equipo se puede volver a planificar (D-111, punto 7)
        ficha_del_sensor = self.client.get(self.url("hardware_ficha", sensor.pk))
        self.assertContains(ficha_del_sensor, "Planificar mantenimiento")
        self.assertContains(self.lista(estado="cancelada"), orden.codigo)

        # 6a. Sin Agrónomo activo, el Gerente planifica otra orden: queda sin Agrónomo y la ficha dice quién la planificó.
        self.laura_inactiva()
        self.como(self.gerente)
        self.assertContains(self.lista(), "Planificar mantenimiento")
        revision = self.enviar("confirmar", tipo="revision", prioridad="media", equipos=[str(self.actuador.pk)], descripcion="Revisión del extractor")
        otra = MantenimientoTecnico.objects.exclude(pk=orden.pk).get()
        self.assertEqual(revision["Location"], self.url("mantenimiento_ficha", otra.pk))
        self.assertIsNone(otra.agronomo_id)
        self.assertContains(self.client.get(revision["Location"]), self.gerente.get_full_name())

        # 6b. Con un Agrónomo activo el Gerente solo consulta: sin botones y, por la dirección, la lista con el aviso (nunca un 403).
        type(self.laura).objects.filter(pk=self.laura.pk).update(is_active=True)
        self.assertNotContains(self.lista(), "Planificar mantenimiento")
        self.assertNotContains(self.client.get(self.url("mantenimiento_ficha", otra.pk)), "Cancelar orden")
        seguido = self.client.get(self.url("mantenimiento_planificar", invernadero=self.norte.pk), follow=True)
        self.assertRedirects(seguido, self.url("mantenimientos", invernadero=self.norte.pk))
        self.assertContains(seguido, "Solo consultás el IoT de este invernadero: lo opera su Agrónomo.")
