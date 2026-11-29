# Recorrido de UI-07 (D-96, docs/patrones/verificacion_a_mano.md) con el cliente de Django: lo que haría una persona, por rol y por estado. No reemplaza la «Verificación a mano»: mostrar y ocultar las partes
# del portal es JavaScript (`comercial/js/confirmacion.js`) y el ancho de un celular es de un navegador; acá se verifica lo que el servidor entrega y que los envíos de hoy dan el mismo resultado.
#
# Portal del cliente (UX-26, D-65): 1. abre el enlace (la URL queda sin token) y ve las tres opciones y las dos partes, cada `data-parte` igual al `value` de su opción, con el script. 2. Elige «con quejas»
# (HTMX): vuelve solo «Quejas». 3. Revisa sin motivo: error y el formulario con lo elegido. 4. Revisa con motivo: el resumen (sin el script). 5. «Cambiar la respuesta» vuelve al formulario. 6. Envía: pantalla final,
# la queja registrada y el enlace usado; un segundo envío no sirve. 7. Otro enlace, «no recibí».
# Nueva compra-venta (UX-28, D-109 punto 10): 1. el Vendedor abre la pantalla: «—» y la ayuda, sin «$ 0,00». 2. Elige la variedad: sigue en «—». 3. Cantidad inválida y «Actualizar»: «—». 4. Corrige y «Actualizar»: el
# monto. 5. «Revisar y registrar»: la ventana dice el mismo monto. 6. Confirma: la ficha. 7. El Gerente ve lo mismo; el Agrónomo recibe 403.

from django.test import Client
from django.urls import reverse

from comercial.models import CompraVenta, EnlaceCliente, Entrega, Queja
from comercial.tests import test_compra_ventas_vistas as t_ventas
from comercial.tests import test_confirmacion_vistas as t_confirmacion
from comercial.tests.test_ui07_portal_y_monto import ayuda_visible, bloque_del_monto, valores_de

HTMX = {"HTTP_HX_REQUEST": "true"}
PORTAL = t_confirmacion.PORTAL
LISTO = t_confirmacion.LISTO
texto = t_confirmacion.texto


class RecorridoDePortalPorPartesTests(t_confirmacion.Base):
    """UX-26: de punta a punta, como el cliente, sin cuenta."""

    def test_recorrido_del_cliente_con_quejas_y_sin_recibir(self):
        e, enlace, token = self.nueva()
        # ---- 1. Abre el enlace del correo: la URL queda sin el token y la página trae todo (respaldo sin JavaScript) ----
        final = self.abrir(token)
        self.assertEqual(final.redirect_chain, [(PORTAL, 302)])
        html = texto(final)
        radios = [v for v in valores_de(html, "value", "input") if v in ("conforme", "con_quejas", "no_recibi")]
        self.assertEqual(radios, ["conforme", "con_quejas", "no_recibi"])
        self.assertEqual(sorted(valores_de(html, "data-parte", "section")), ["con_quejas", "no_recibi"])  # cada parte, igual al value de su opción
        self.assertTrue(set(valores_de(html, "data-parte", "section")) <= set(radios))
        self.assertIn("comercial/js/confirmacion.js", html)
        self.assertNotIn(token, html)
        # ---- 2. Elige «con quejas» (HTMX): vuelve solo el bloque de las quejas, sin validar ----
        fragmento = texto(self.anonimo.post(PORTAL, {"accion": "redibujar", "respuesta": "con_quejas"}, **HTMX))
        self.assertEqual(valores_de(fragmento, "data-parte", "section"), ["con_quejas"])
        self.assertNotIn("es obligatorio", fragmento)
        # ---- 3. «Revisar y enviar» sin motivo: el error por campo y el formulario con lo elegido ----
        linea = self.lineas(e)[0]
        sin_motivo = texto(self.anonimo.post(PORTAL, {"accion": "revisar", "respuesta": "con_quejas", "queja_otro": "1", "lineas_otro": [linea], "motivo_otro": ""}))
        self.assertIn("El motivo es obligatorio para este tipo de queja.", sin_motivo)
        self.assertIn("comercial/js/confirmacion.js", sin_motivo)
        self.assertIn(f'value="{linea}" checked', sin_motivo)
        # ---- 4. Con motivo: el resumen (una página aparte, sin el script de las partes) ----
        datos = {"respuesta": "con_quejas", "queja_otro": "1", "lineas_otro": [linea], "motivo_otro": "Faltó el remito."}
        resumen = texto(self.anonimo.post(PORTAL, {"accion": "revisar", **datos}))
        self.assertIn("Revise su respuesta", resumen)
        self.assertNotIn("confirmacion.js", resumen)
        # ---- 5. «Cambiar la respuesta» vuelve al formulario con lo que había elegido ----
        vuelta = texto(self.anonimo.post(PORTAL, {"accion": "cambiar", **datos}))
        self.assertIn('name="queja_otro" value="1" checked', vuelta)
        self.assertIn("Faltó el remito.", vuelta)
        # ---- 6. Envía: pantalla final, la queja y el enlace usado; el segundo envío no sirve ----
        self.anonimo.post(PORTAL, {"accion": "confirmar", **datos}, follow=True)
        self.assertEqual(Queja.objects.filter(entrega=e).count(), 1)
        self.assertEqual(EnlaceCliente.objects.get(pk=enlace.pk).estado, "usado")
        self.assertEqual(self.anonimo.get(LISTO).status_code, 200)
        repetido = texto(self.anonimo.post(PORTAL, {"accion": "confirmar", **datos}))
        self.assertNotIn("confirmacion.js", repetido)
        self.assertEqual(Queja.objects.filter(entrega=e).count(), 1)
        # ---- 7. Otra entrega: «no recibí» con su motivo ----
        e2, enlace2, token2 = self.nueva()
        otro = Client()
        self.abrir(token2, otro)
        no_recibi = {"respuesta": "no_recibi", "motivo_no_recibi": "No llegó nada."}
        self.assertEqual(valores_de(texto(otro.post(PORTAL, {"accion": "redibujar", "respuesta": "no_recibi"}, **HTMX)), "data-parte", "section"), ["no_recibi"])
        self.assertIn("no recibió", texto(otro.post(PORTAL, {"accion": "revisar", **no_recibi})))
        otro.post(PORTAL, {"accion": "confirmar", **no_recibi}, follow=True)
        self.assertEqual(EnlaceCliente.objects.get(pk=enlace2.pk).estado, "usado")
        self.assertEqual(Entrega.objects.get(pk=e2.pk).estado_confirmacion_cliente, "no_confirmado")


class RecorridoDeMontoDeCompraVentaTests(t_ventas.BaseDeVistas):
    """UX-28: de punta a punta, como el Vendedor y el Gerente."""

    def test_recorrido_del_vendedor_del_monto_en_raya_al_monto_calculado(self):
        calcular = reverse("comercial:compra_venta_calcular")
        self.client.force_login(self.e.vendedor)
        # ---- 1. Abre «Nueva compra-venta»: «—» y la ayuda, nunca «$ 0,00» ----
        inicial = self.client.get(reverse("comercial:compra_venta_nueva"))
        self.assertNotIn("$ 0,00", inicial.content.decode())
        self.assertIn("—", bloque_del_monto(inicial))
        self.assertTrue(ayuda_visible(inicial))
        # ---- 2. Elige la variedad (HTMX, sin cantidad ni precio): sigue en «—» ----
        sin_cantidad = self.post_de_venta(**{"renglon-0-cantidad": "", "renglon-0-precio": ""})
        elegida = self.client.post(calcular, sin_cantidad, **HTMX)
        self.assertNotIn("$ 0,00", elegida.content.decode())
        self.assertTrue(ayuda_visible(elegida))
        # ---- 3. Escribe una cantidad inválida y toca «Actualizar»: «—», con el error en el renglón ----
        invalida = self.client.post(calcular, {**self.post_de_venta(**{"renglon-0-cantidad": "treinta"}), "actualizar": "1"}, **HTMX)
        self.assertNotIn("$", bloque_del_monto(invalida))
        self.assertIn("Ingresá un número entero de plantas.", invalida.content.decode())
        # ---- 4. La corrige y toca «Actualizar»: el monto (con HTMX y, sin JavaScript, con la página entera) ----
        con_htmx = self.client.post(calcular, {**self.post_de_venta(), "actualizar": "1"}, **HTMX)
        sin_js = self.client.post(reverse("comercial:compra_venta_nueva"), {**self.post_de_venta(), "actualizar": "1"})
        for respuesta in (con_htmx, sin_js):
            self.assertIn("$ 45.015,00", bloque_del_monto(respuesta))
            self.assertFalse(ayuda_visible(respuesta))
        self.assertIn("<html", sin_js.content.decode())
        # ---- 5. «Revisar y registrar»: la ventana dice el mismo monto ----
        ventana = self.client.post(reverse("comercial:compra_venta_revisar"), self.post_de_venta(), **HTMX)
        self.assertContains(ventana, "$ 45.015,00")
        # ---- 6. Confirma: la ficha de la venta con el mismo monto ----
        confirmada = self.client.post(reverse("comercial:compra_venta_nueva"), {**self.post_de_venta(), "confirmar": "1"})
        venta = CompraVenta.objects.exclude(pk=self.ajena.pk).get()
        self.assertRedirects(confirmada, reverse("comercial:compra_venta", args=[venta.pk]), fetch_redirect_response=False)
        self.assertContains(self.client.get(reverse("comercial:compra_venta", args=[venta.pk])), "$ 45.015,00")

    def test_recorrido_por_rol_el_gerente_ve_lo_mismo_y_el_agronomo_no_entra(self):
        nueva = reverse("comercial:compra_venta_nueva")
        self.client.force_login(self.gerente)
        pagina = self.client.get(nueva)
        self.assertNotIn("$ 0,00", pagina.content.decode())
        self.assertTrue(ayuda_visible(pagina))
        calculada = self.client.post(reverse("comercial:compra_venta_calcular"), {**self.post_de_venta(vendedor=str(self.e.vendedor.pk)), "actualizar": "1"}, **HTMX)
        self.assertIn("$ 45.015,00", bloque_del_monto(calculada))
        self.client.force_login(self.e.agronomo)
        self.assertEqual(self.client.get(nueva).status_code, 403)
        self.assertEqual(self.client.post(reverse("comercial:compra_venta_calcular"), self.post_de_venta(), **HTMX).status_code, 403)
