# UI-11 (ronda «Rediseño 1», D-01-ui): la ventana de «Cancelar compra-venta» va fuera de <main>. `abrirVentana` vuelve inertes `header`,
# `aside`, `main` y `footer`: un contenedor dentro de `main` hace que «Confirmar cancelación» no se pueda tocar (COM-CNL-CVT).
from html.parser import HTMLParser

from django.test import TestCase, override_settings
from django.urls import reverse

from comercial.models import CompraVenta
from comercial.servicios import compra_ventas
from comercial.tests.fabricas import escenario_comercial, venta_con_todo
from contabilidad.tests.fabricas import PlanDeCuentasMixin
from inventario.tests.fabricas import ConDatosDeInventario

HTMX = {"HTTP_HX_REQUEST": "true"}


class _Estructura(HTMLParser):
    """Dónde está cada elemento: cuántos `<main>` tiene abiertos cuando aparece el `id` buscado y los `<form>` de la página con su `action`."""

    def __init__(self, id_buscado):
        super().__init__()
        self.id_buscado = id_buscado
        self.main_abiertos = 0
        self.main_al_encontrarlo = None
        self.formularios = []

    def handle_starttag(self, etiqueta, atributos):
        atributos = dict(atributos)
        if etiqueta == "main":
            self.main_abiertos += 1
        if etiqueta == "form":
            self.formularios.append(atributos.get("action"))
        if atributos.get("id") == self.id_buscado:
            self.main_al_encontrarlo = self.main_abiertos

    def handle_endtag(self, etiqueta):
        if etiqueta == "main":
            self.main_abiertos -= 1


def estructura(respuesta, id_buscado):
    lector = _Estructura(id_buscado)
    lector.feed(respuesta.content.decode())
    return lector


@override_settings(CORREO_CONFIGURADO=True)
class CancelarCompraVentaVentanaTests(PlanDeCuentasMixin, ConDatosDeInventario, TestCase):
    """UI-11 paso 1 (COM-CNL-CVT): el contenedor de la ventana está fuera de <main>; el resumen sigue igual."""

    def setUp(self):
        self.e = escenario_comercial()
        self.v = venta_con_todo(self.e)
        self.client.force_login(self.e.vendedor)

    def test_ui11_el_contenedor_de_la_ventana_esta_fuera_de_main(self):
        """UI-11 paso 1: `#ventana-confirmar` existe en la pantalla de cancelar y no está dentro de <main>."""
        pagina = estructura(self.client.get(reverse("comercial:compra_venta_cancelar", args=[self.v.venta.pk])), "ventana-confirmar")
        self.assertIsNotNone(pagina.main_al_encontrarlo, "Falta #ventana-confirmar")
        self.assertEqual(pagina.main_al_encontrarlo, 0, "#ventana-confirmar quedó dentro de <main>")

    def test_ui11_el_boton_sigue_apuntando_al_contenedor(self):
        """UI-11 paso 1: el `hx-target` de «Revisar y cancelar» no cambia."""
        respuesta = self.client.get(reverse("comercial:compra_venta_cancelar", args=[self.v.venta.pk]))
        self.assertContains(respuesta, 'hx-target="#ventana-confirmar"')

    def test_ui11_el_resumen_con_htmx_trae_la_ventana_y_el_mismo_formulario_de_confirmacion(self):
        """UI-11 paso 1: el pedido `revisar/` con HX-Request devuelve la ventana (`data-ventana`) y un formulario que envía al mismo `action` de hoy."""
        huella = compra_ventas.datos_de_cancelacion(self.e.vendedor, self.v.venta.pk).huella
        respuesta = self.client.post(
            reverse("comercial:compra_venta_cancelar_revisar", args=[self.v.venta.pk]),
            {"motivo": "cliente_desistio", "huella": huella},
            **HTMX,
        )
        self.assertContains(respuesta, "data-ventana")
        self.assertContains(respuesta, "Confirmar cancelación")
        accion = reverse("comercial:compra_venta_cancelar", args=[self.v.venta.pk])
        self.assertIn(accion, estructura(respuesta, "ventana-titulo").formularios)

    def test_ui11_sin_poder_cancelar_no_hay_contenedor(self):
        """UI-11 paso 1: con una venta que ya no se puede cancelar la pantalla avisa y, como hoy, no trae el contenedor de la ventana."""
        huella = compra_ventas.datos_de_cancelacion(self.e.vendedor, self.v.venta.pk).huella
        self.client.post(reverse("comercial:compra_venta_cancelar", args=[self.v.venta.pk]), {"motivo": "cliente_desistio", "huella": huella})
        self.assertEqual(CompraVenta.objects.get(pk=self.v.venta.pk).estado_venta, "cancelada")
        respuesta = self.client.get(reverse("comercial:compra_venta_cancelar", args=[self.v.venta.pk]))
        self.assertEqual(respuesta.status_code, 200)
        self.assertNotContains(respuesta, 'id="ventana-confirmar"')
