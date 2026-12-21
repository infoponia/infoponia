# Recorrido de UI-11 (ronda «Rediseño 1», D-01-ui; `docs/patrones/verificacion_a_mano.md`, D-96): de punta a punta, con el cliente de Django, las dos
# ventanas que había que mover fuera de <main>.
# - COM-CNL-CVT: el Vendedor cancela una compra-venta (con HTMX: la ventana; sin él: la página del resumen) y la venta queda cancelada.
# - PROD-MOD-VAR (regla 5): el Agrónomo modifica una variedad con rangos incompatibles, ve «Revise antes de guardar» y sale por «Volver a revisar»
#   y por «Guardar igual», con el POST que arma el navegador para un botón con `form=`.
# No reemplaza la «Verificación a mano»: el cliente de Django no ve el `inert`, el foco, Esc ni el JavaScript.
from html.parser import HTMLParser

from django.test import TestCase, override_settings
from django.urls import reverse

from comercial.models import CompraVenta
from comercial.servicios import compra_ventas
from comercial.tests.fabricas import escenario_comercial, venta_con_todo
from contabilidad.tests.fabricas import PlanDeCuentasMixin
from inventario.extensiones import UsoDeVariedad
from inventario.tests.fabricas import (
    ConDatosDeInventario,
    usos_de_variedad_de_prueba,
    variedad_con_semilla,
    variedades_presentes_de_prueba,
)
from inventario.tests.test_prod_mod_var import datos_de
from inventario.tests.test_variedades_vistas import VistasDeVariedadesBase, post_de

HTMX = {"HTTP_HX_REQUEST": "true"}


class _Formularios(HTMLParser):
    """Lo que el navegador enviaría: por cada `<form>`, su `id`, su `action` y los campos con nombre (ocultos, de texto y los marcados). Además,
    dónde está la ventana (`data-ventana`) y los botones de envío con `form=` que la página trae, para armar el POST de un botón con `form=`."""

    def __init__(self):
        super().__init__()
        self.formularios = []
        self._abiertos = []
        self.main = 0
        self.ventana_en_main = self.ventana_en_form = None
        self._div_de_ventana = 0
        self.botones_de_ventana = []  # atributos de cada botón de envío dentro de la ventana

    def handle_starttag(self, etiqueta, atributos):
        atributos = dict(atributos)
        if etiqueta == "main":
            self.main += 1
        elif etiqueta == "form":
            formulario = {"id": atributos.get("id"), "action": atributos.get("action"), "campos": {}}
            self.formularios.append(formulario)
            self._abiertos.append(formulario)
        if "data-ventana" in atributos:
            self.ventana_en_main, self.ventana_en_form, self._div_de_ventana = self.main, len(self._abiertos), 1
        elif self._div_de_ventana and etiqueta == "div":
            self._div_de_ventana += 1
        if self._div_de_ventana and etiqueta == "button" and atributos.get("type") == "submit":
            self.botones_de_ventana.append(atributos)
        if etiqueta == "input" and self._abiertos and atributos.get("name"):
            if atributos.get("type") in ("radio", "checkbox") and "checked" not in atributos:
                return
            self._abiertos[-1]["campos"][atributos["name"]] = atributos.get("value", "")

    def handle_endtag(self, etiqueta):
        if etiqueta == "main":
            self.main -= 1
        elif etiqueta == "form" and self._abiertos:
            self._abiertos.pop()
        elif self._div_de_ventana and etiqueta == "div":
            self._div_de_ventana -= 1

    def formulario(self, **filtro):
        """El primer formulario cuyo `id` o `action` coincide."""
        for f in self.formularios:
            if all(f[k] == v for k, v in filtro.items()):
                return f
        raise AssertionError(f"No hay un formulario {filtro}: {[(f['id'], f['action']) for f in self.formularios]}")


def leer(respuesta):
    lector = _Formularios()
    lector.feed(respuesta.content.decode())
    return lector


@override_settings(CORREO_CONFIGURADO=True)
class RecorridoDeVentanasTests(PlanDeCuentasMixin, ConDatosDeInventario, TestCase):
    """UI-11 paso 5 (COM-CNL-CVT): cancelar una compra-venta, con HTMX y sin él."""

    def setUp(self):
        self.e = escenario_comercial()
        self.client.force_login(self.e.vendedor)

    def _a_revisar(self, venta, **extra):
        """Como el navegador: abre la pantalla de cancelar, elige el motivo y toca «Revisar y cancelar» (el formulario de la página)."""
        pantalla = leer(self.client.get(reverse("comercial:compra_venta_cancelar", args=[venta.pk])))
        self.assertEqual(pantalla.main, 0)
        formulario = pantalla.formulario(action=reverse("comercial:compra_venta_cancelar_revisar", args=[venta.pk]))
        envio = {**formulario["campos"], "motivo": "cliente_desistio", "descripcion": "Ya no lo necesita"}
        return self.client.post(formulario["action"], envio, **extra)

    def test_recorrido_de_cancelar_con_htmx_confirma_desde_la_ventana(self):
        """Con HX-Request llega solo la ventana; su formulario (el de «Confirmar cancelación») cancela la venta."""
        v = venta_con_todo(self.e)
        # 1. La pantalla trae el contenedor de la ventana fuera de <main>.
        pantalla = self.client.get(reverse("comercial:compra_venta_cancelar", args=[v.venta.pk]))
        self.assertContains(pantalla, 'id="ventana-confirmar"')
        # 2. «Revisar y cancelar»: la ventana con su resumen, que no escribe.
        respuesta = self._a_revisar(v.venta, **HTMX)
        ventana = leer(respuesta)
        self.assertContains(respuesta, "Confirmar cancelación")
        self.assertEqual(CompraVenta.objects.get(pk=v.venta.pk).estado_venta, "abierta")
        # 3. «Confirmar cancelación»: el POST del formulario de la ventana.
        formulario = ventana.formulario(action=reverse("comercial:compra_venta_cancelar", args=[v.venta.pk]))
        self.assertEqual(formulario["campos"]["motivo"], "cliente_desistio")
        with self.captureOnCommitCallbacks(execute=True):
            hecha = self.client.post(formulario["action"], formulario["campos"], follow=True)
        self.assertRedirects(hecha, reverse("comercial:compra_venta", args=[v.venta.pk]))
        self.assertIn(f"{v.venta.codigo} cancelada.", " ".join(m.message for m in hecha.context["messages"]))
        venta = CompraVenta.objects.get(pk=v.venta.pk)
        self.assertEqual((venta.estado_venta, venta.motivo_cancelacion_venta), ("cancelada", "cliente_desistio"))

    def test_recorrido_de_cancelar_sin_htmx_confirma_desde_la_pagina_del_resumen(self):
        """Sin JavaScript el resumen es una página: «Volver» deja la pantalla con lo elegido y «Confirmar cancelación» cancela."""
        v = venta_con_todo(self.e)
        respuesta = self._a_revisar(v.venta)
        pagina = leer(respuesta)
        self.assertContains(respuesta, "Resumen de la cancelación")
        self.assertNotContains(respuesta, "data-ventana")
        formulario = pagina.formulario(action=reverse("comercial:compra_venta_cancelar", args=[v.venta.pk]))
        # «Volver» (name=volver): vuelve a la pantalla de cancelar con el motivo elegido y no cancela.
        vuelta = self.client.post(formulario["action"], {**formulario["campos"], "volver": "1"})
        self.assertContains(vuelta, "Cancelar")
        self.assertRegex(vuelta.content.decode(), r'value="cliente_desistio" checked')
        self.assertEqual(CompraVenta.objects.get(pk=v.venta.pk).estado_venta, "abierta")
        # «Confirmar cancelación»: cancela.
        with self.captureOnCommitCallbacks(execute=True):
            self.client.post(formulario["action"], formulario["campos"])
        self.assertEqual(CompraVenta.objects.get(pk=v.venta.pk).estado_venta, "cancelada")

    def test_recorrido_de_cancelar_una_venta_ya_cancelada_no_ofrece_la_ventana(self):
        """Una venta que ya no se puede cancelar muestra el aviso, sin contenedor de ventana ni formulario de cancelación."""
        v = venta_con_todo(self.e)
        huella = compra_ventas.datos_de_cancelacion(self.e.vendedor, v.venta.pk).huella
        self.client.post(reverse("comercial:compra_venta_cancelar", args=[v.venta.pk]), {"motivo": "cliente_desistio", "huella": huella})
        pantalla = self.client.get(reverse("comercial:compra_venta_cancelar", args=[v.venta.pk]))
        self.assertNotContains(pantalla, 'id="ventana-confirmar"')


class RecorridoDeVentanasDeVariedadesTests(VistasDeVariedadesBase):
    """UI-11 paso 5 (PROD-MOD-VAR regla 5): «Revise antes de guardar» con «Volver a revisar» y con «Guardar igual», como Agrónomo."""

    def _hasta_la_ventana(self):
        """El Agrónomo cambia la temperatura de «Crespa» a un rango que no es compatible con «Romana» (que convive con ella en Norte): «Revisar»
        y después «Guardar cambios» desde el resumen. Devuelve la página de la ventana ya leída."""
        cambios = datos_de(self.variedad, temp_ambiente_min="19", temp_ambiente_max="20")
        resumen = leer(self.client.post(self.url("variedad"), post_de(cambios, accion="revisar")))
        self.assertIsNone(resumen.ventana_en_main, "El resumen todavía no trae la advertencia")
        formulario = resumen.formulario(id="form-resumen-variedad")
        return leer(self.client.post(self.url("variedad"), {**formulario["campos"], "accion": "guardar"}))

    def _contexto(self):
        otra = variedad_con_semilla(self.cultivo, "Romana", temp_ambiente_min="10", temp_ambiente_max="12")
        uso = {self.variedad.pk: UsoDeVariedad(True, 1, 0, frozenset({self.norte.pk}))}
        return usos_de_variedad_de_prueba(uso), variedades_presentes_de_prueba({self.norte.pk: {self.variedad.pk, otra.pk}})

    def _enviar_el_boton(self, pagina, valor):
        """El POST de un botón con `form=`: los campos del formulario que nombra más el `name` y el `value` del botón."""
        boton = next(b for b in pagina.botones_de_ventana if b.get("value") == valor)
        formulario = pagina.formulario(id=boton["form"])
        return self.client.post(formulario["action"], {**formulario["campos"], boton["name"]: boton["value"]})

    def test_recorrido_de_modificar_una_variedad_con_la_ventana(self):
        """La ventana sale de <main> y del <form>; «Volver a revisar» no guarda y vuelve al formulario; «Guardar igual» guarda."""
        usos, presentes = self._contexto()
        with usos, presentes:
            # 1. «Revise antes de guardar»: la ventana fuera de <main> y del <form>, con sus dos botones apuntando al formulario del resumen.
            pagina = self._hasta_la_ventana()
            self.assertEqual((pagina.ventana_en_main, pagina.ventana_en_form), (0, 0))
            self.assertEqual(sorted(b["value"] for b in pagina.botones_de_ventana), ["guardar_igual", "volver"])
            # 2. «Volver a revisar»: vuelve al formulario con lo escrito y no guarda.
            vuelta = self._enviar_el_boton(pagina, "volver")
            self.assertEqual(vuelta.status_code, 200)
            self.assertContains(vuelta, "Modificar variedad")
            self.assertContains(vuelta, 'value="19"')
            self.variedad.refresh_from_db()
            self.assertNotEqual(str(self.variedad.temp_ambiente_min), "19.00")
            # 3. Otra vez hasta la ventana y «Guardar igual»: guarda y vuelve a Cultivos.
            guardada = self._enviar_el_boton(self._hasta_la_ventana(), "guardar_igual")
            self.assertRedirects(guardada, reverse("maestros:cultivos"))
        self.variedad.refresh_from_db()
        self.assertEqual((str(self.variedad.temp_ambiente_min), str(self.variedad.temp_ambiente_max)), ("19.00", "20.00"))
