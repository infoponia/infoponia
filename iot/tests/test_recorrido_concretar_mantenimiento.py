# Recorrido de IOT-08b (paso 7; D-96, docs/patrones/verificacion_a_mano.md): concretar un mantenimiento técnico de punta a punta con el cliente de prueba de Django, como lo haría una persona, por rol y por estado.
# No reemplaza la «Verificación a mano»: lo que solo ve un navegador (CSRF y Origin, JavaScript, el aspecto a 360 px) va como paso de «navegador real». Fuentes: docs/casos_de_uso/iot/mantenimiento_manual.md
# (IOT-CNC-MNT e IOT-CNS-MNT) y D-111.
#
# 1. Un comando falla en su último intento: nace la orden automática, el actuador queda fuera de servicio y su alerta «comando fallido» activa; el Técnico la ve en su Inicio.
# 2. El Técnico entra por «Ver y concretar», abre «Concretar», marca «Quedó funcionando», agrega un repuesto que no estaba reservado, ve el resumen y concreta: el actuador vuelve a «activo» sin la alerta,
#    el repuesto sale del stock y queda su asiento (Debe 5.1.08 / Haber 1.1.04). El Agrónomo recibe el aviso.
# 3. El Agrónomo planifica un reemplazo de dos sensores con dos repuestos (los saca de servicio).
# 4. El Técnico lo concreta con un sensor «Quedó funcionando» y el otro «No se pudo reparar»: uno vuelve a «activo», el otro sigue fuera de servicio; el Agrónomo recibe el aviso con los dos caminos.
# 5. El Contador ve los dos asientos en la cuenta 5.1.08 del libro y el saldo de la cuenta.
# 6. La bitácora del invernadero muestra los dos registros con el filtro «Mantenimiento técnico»; la ficha de cada orden concretada detalla el trabajo, el resultado de cada equipo y los consumos.

from datetime import timedelta
from decimal import Decimal

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from contabilidad.tests.fabricas import verificar_invariantes_contables
from core.models import Contador, Notificacion
from core.tests.fabricas import crear_cuenta
from iot.models import Hardware, MantenimientoTecnico
from iot.tests import fabricas
from iot.tests.test_iot_cnc_mnt import IotCncMntBase
from maestros.models import Alerta
from produccion.models import Bitacora, Consumo


class RecorridoDeConcretarMantenimientoTests(IotCncMntBase, TestCase):
    """De punta a punta: la orden automática, la planificada, el Técnico que concreta las dos, el Agrónomo, el Contador y la bitácora."""

    def setUp(self):
        super().setUp()
        self.contador = crear_cuenta(Contador, email="contador@infoponia.com")
        self.fusible = self.repuesto_con_unidad("Fusible", "unidad", "10.00", 20)
        self.rele = self.repuesto_con_unidad("Relé 5 V", "unidad", "35.50", 20)
        self.cable = self.repuesto_con_unidad("Cable", "unidad", "4.00", 20)
        self.sensor_a = fabricas.sensor(self.sistema, "norte/sensor-a")
        self.sensor_b = fabricas.sensor(self.sistema, "norte/sensor-b")

    def como(self, cuenta):
        self.client.force_login(cuenta)

    def url(self, nombre, *args):
        return reverse(f"iot:{nombre}", args=args)

    def formulario(self, orden, accion, resultados, **extra):
        datos = {"accion": accion, "fecha": timezone.localdate().isoformat(), "trabajo": "Cambié lo que había que cambiar"}
        for equipo in orden.hardware.all():
            datos[f"resultado_{equipo.pk}"] = resultados[equipo.pk]
            datos[f"estado_{equipo.pk}"] = Hardware.objects.get(pk=equipo.pk).estado_hardware
        return datos | extra

    def test_flujo_principal_la_orden_automatica_el_reemplazo_los_asientos_del_contador_y_la_bitacora(self):
        # 1. Un comando falla y crea la orden automática.
        self.comando_pendiente(True)
        self.escalar()
        (automatica,) = self.ordenes()
        alerta = Alerta.objects.get(pk=automatica.alerta_id)
        self.assertEqual((alerta.estado_alerta, self.estado(self.actuador)), ("activa", "fuera_de_servicio"))

        # 2a. El Técnico la ve en su Inicio y entra por «Ver y concretar».
        self.como(self.tecnico)
        inicio = self.client.get(reverse("core:inicio"))
        self.assertContains(inicio, automatica.codigo)
        self.assertContains(inicio, "Ver y concretar")
        ficha = self.client.get(self.url("mantenimiento_ficha", automatica.pk))
        self.assertContains(ficha, "Orden automática: un comando falló en todos sus intentos")
        self.assertContains(ficha, f'href="{self.url("mantenimiento_concretar", automatica.pk)}"')

        # 2b. «Concretar»: dos opciones por equipo; «Quedó funcionando» y un repuesto que no estaba reservado (sin validar al agregar, INV-02).
        pagina = self.client.get(self.url("mantenimiento_concretar", automatica.pk))
        self.assertContains(pagina, "Quedó funcionando")
        self.assertContains(pagina, "Vuelve a activo y se resuelven sus alertas de falla.")
        resultados = {self.actuador.pk: "funcionando"}
        agregado = {"agregado_insumo": [str(self.fusible.pk)], "agregado_cantidad": ["2"]}
        agregando = self.client.post(self.url("mantenimiento_concretar", automatica.pk), self.formulario(automatica, "agregar", resultados, trabajo="", **agregado), HTTP_HX_REQUEST="true")
        self.assertEqual(agregando.status_code, 200)
        self.assertNotContains(agregando, "Describí el trabajo realizado.")

        # 2c. «Ver resumen» y «Concretar».
        resumen = self.client.post(self.url("mantenimiento_concretar", automatica.pk), self.formulario(automatica, "resumen", resultados, **agregado))
        for texto in ("Revisá antes de concretar", "Fusible: usado 2 unidad", "no estaba reservado", "norte/extractor"):
            self.assertContains(resumen, texto)
        self.assertEqual(MantenimientoTecnico.objects.get(pk=automatica.pk).estado_orden, "a_realizar")  # el resumen no registra nada
        concretada = self.client.post(self.url("mantenimiento_concretar", automatica.pk), self.formulario(automatica, "confirmar", resultados, **agregado))
        self.assertEqual(concretada["Location"], reverse("core:inicio"))
        self.assertContains(self.client.get(concretada["Location"]), f"Se concretó la orden {automatica.codigo}.")
        self.assertEqual((self.estado(self.actuador), Alerta.objects.get(pk=alerta.pk).estado_alerta), ("activo", "resuelta"))
        self.assertEqual(self.stock_de(self.fusible), 18)
        (consumo,) = Consumo.objects.filter(orden_id=automatica.pk)
        self.assertEqual(consumo.monto_consumo, Decimal("20.00"))
        self.assertNotContains(self.client.get(reverse("core:inicio")), automatica.codigo)  # ya no está «a realizar»

        # 2d. El Agrónomo recibió el aviso.
        self.como(self.laura)
        avisos = Notificacion.objects.filter(destinatario=self.laura).order_by("pk")
        self.assertEqual([a.titulo for a in avisos], [f"Se concretó la orden {automatica.codigo}"])

        # 3. El Agrónomo planifica un reemplazo de dos sensores con dos repuestos y los saca de servicio.
        planificar = self.url("mantenimiento_planificar") + f"?invernadero={self.norte.pk}"
        datos = {
            "accion": "confirmar", "equipos": [str(self.sensor_a.pk), str(self.sensor_b.pk)], "tipo": "reemplazo", "prioridad": "alta", "fecha_programada": timezone.localdate().isoformat(),
            "descripcion": "Los dos sensores miden mal", "tecnico_id": str(self.tecnico.pk), "sacar_de_servicio": "on",
            "repuesto_insumo": [str(self.rele.pk), str(self.cable.pk)], "repuesto_cantidad": ["1", "1"],
        }
        self.assertEqual(self.client.post(planificar, datos).status_code, 302)
        reemplazo = MantenimientoTecnico.objects.exclude(pk=automatica.pk).get()
        self.assertEqual((self.estado(self.sensor_a), self.estado(self.sensor_b)), ("fuera_de_servicio", "fuera_de_servicio"))

        # 4. El Técnico lo concreta: un sensor «Quedó funcionando» y el otro «No se pudo reparar» (los repuestos reservados, usados enteros).
        self.como(self.tecnico)
        resultados = {self.sensor_a.pk: "funcionando", self.sensor_b.pk: "sin_reparar"}
        pagina = self.client.get(self.url("mantenimiento_concretar", reemplazo.pk))
        self.assertContains(pagina, "Reservado: 1 unidad")
        confirmacion = self.formulario(reemplazo, "confirmar", resultados, **{"reserva": [str(r.pk) for r in reemplazo.reservas.order_by("pk")], "usado": ["1", "1"]})
        resumen = self.client.post(self.url("mantenimiento_concretar", reemplazo.pk), confirmacion | {"accion": "resumen"})
        self.assertContains(resumen, "Vuelven a funcionar")
        self.assertContains(resumen, "Quedan fuera de servicio")
        self.client.post(self.url("mantenimiento_concretar", reemplazo.pk), confirmacion)
        self.assertEqual((self.estado(self.sensor_a), self.estado(self.sensor_b)), ("activo", "fuera_de_servicio"))
        self.assertEqual((self.stock_de(self.rele), self.stock_de(self.cable)), (19, 19))

        # 4b. El Agrónomo recibe el aviso con los dos caminos.
        aviso = Notificacion.objects.filter(destinatario=self.laura).latest("pk")
        self.assertEqual(aviso.titulo, f"Se concretó la orden {reemplazo.codigo}")
        self.assertIn("norte/sensor-b no se pudieron reparar: dalos de baja desde su ficha o planificá un reemplazo.", aviso.detalle)

        # 5. El Contador ve los dos asientos de la cuenta 5.1.08 en el libro (20,00 + 35,50 + 4,00 = 59,50 de Debe).
        self.como(self.contador)
        libro = self.client.get(reverse("contabilidad:libro"), {"vista": "cuenta", "cuenta": "5.1.08"})
        self.assertContains(libro, "Gastos de Mantenimiento de Hardware")
        for monto in ("$ 20,00", "$ 35,50", "$ 4,00", "$ 59,50"):
            self.assertContains(libro, monto)
        verificar_invariantes_contables()

        # 6a. La bitácora del invernadero muestra los dos registros con el filtro «Mantenimiento técnico».
        self.como(self.laura)
        bitacora = self.client.get(reverse("produccion:bitacora"), {"invernadero": self.norte.pk, "tipo": "mantenimiento"})
        self.assertContains(bitacora, "Mantenimiento técnico")
        self.assertContains(bitacora, automatica.codigo)
        self.assertContains(bitacora, reemplazo.codigo)
        self.assertEqual(Bitacora.objects.filter(tipo_evento="mantenimiento").count(), 2)

        # 6b. La ficha de la orden concretada detalla el trabajo, el resultado de cada equipo y los consumos.
        ficha = self.client.get(self.url("mantenimiento_ficha", reemplazo.pk))
        for texto in ("Trabajo realizado", "Cambié lo que había que cambiar", "Quedó funcionando", "No se pudo reparar", "Repuestos consumidos", "Relé 5 V", "$ 35,50"):
            self.assertContains(ficha, texto)
        self.assertNotContains(ficha, ">Concretar</a>")

        # 7. Una orden concretada no se concreta otra vez: el doble toque lleva al Inicio con «ya se concretó» y no duplica nada.
        self.como(self.tecnico)
        repetido = self.client.post(self.url("mantenimiento_concretar", reemplazo.pk), confirmacion)
        self.assertEqual(repetido["Location"], reverse("core:inicio"))
        self.assertEqual(Consumo.objects.filter(orden_id=reemplazo.pk).count(), 2)
