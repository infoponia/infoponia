# Pruebas de UI-07 (D-109; UX-26 y UX-28) en `comercial`: el portal público del cliente muestra «Quejas» y «No recibí» por partes (el HTML del servidor trae las dos, con `data-parte`; el
# script `comercial/js/confirmacion.js` oculta la que no corresponde, y eso se verifica a mano en el navegador) y «Nueva compra-venta» no muestra «$ 0,00» como monto sin calcular.
# Se usan las `Base` y los datos de las pruebas de vista de cada pantalla. Nada de lo que hace el servidor cambia: los envíos de hoy dan el mismo resultado.

import re

from django.test import Client
from django.urls import reverse

from comercial.models import EnlaceCliente, Entrega, Queja
from comercial.tests import test_compra_ventas_vistas as t_ventas
from comercial.tests import test_confirmacion_vistas as t_confirmacion
from produccion.tests.fabricas import lote_maduro, variedad_con_stock

HTMX = {"HTTP_HX_REQUEST": "true"}
PORTAL = t_confirmacion.PORTAL
RADIOS = ("conforme", "con_quejas", "no_recibi")


def valores_de(html, atributo, etiqueta):
    """Los valores del `atributo` de cada `<etiqueta …>` del HTML."""
    return re.findall(rf"<{etiqueta}\b[^<>]*\b{atributo}=\"([^\"]*)\"", html)


class PortalPorPartesVistaTests(t_confirmacion.Base):
    """UX-26 (D-109): el respaldo sin JavaScript sigue igual (todo a la vista) y el script se carga con `static_v`; los envíos de hoy no cambian."""

    def setUp(self):
        super().setUp()
        self.e_, self.enlace, self.token = self.nueva()

    def pagina(self):
        return t_confirmacion.texto(self.abrir(self.token))

    def test_ui07_el_html_del_servidor_trae_las_tres_opciones_y_las_dos_partes(self):
        """Sin JavaScript todo queda a la vista como hoy: las tres opciones, «Quejas» y «No recibí», ninguna con `hidden`."""
        html = self.pagina()
        self.assertEqual([v for v in valores_de(html, "value", "input") if v in RADIOS], list(RADIOS))
        for rotulo in ("Quejas", "No recibí la entrega"):
            self.assertIn(f'aria-label="{rotulo}"', html)
        self.assertNotRegex(html, r"<[^<>]*\bdata-parte\b[^<>]*\bhidden\b")

    def test_ui07_cada_data_parte_coincide_con_el_value_de_su_radio(self):
        """Guarda contra un error de una letra: si un `data-parte` no es igual al `value` de un radio de la misma página, el script lo dejaría siempre oculto."""
        html = self.pagina()
        partes = valores_de(html, "data-parte", "section")
        radios = [v for v in valores_de(html, "value", "input") if v in RADIOS]
        self.assertEqual(sorted(partes), ["con_quejas", "no_recibi"])
        for parte in partes:
            self.assertIn(parte, radios)
        self.assertEqual(valores_de(html, "name", "input").count("respuesta"), 3)
        for sufijo in ("con_quejas", "no_recibi"):  # y el bloque que cada opción pide por HTMX trae el mismo `data-parte`
            fragmento = t_confirmacion.texto(self.anonimo.post(PORTAL, {"accion": "redibujar", "respuesta": sufijo}, **HTMX))
            self.assertEqual(valores_de(fragmento, "data-parte", "section"), [sufijo])

    def test_ui07_el_script_se_carga_con_static_v_solo_en_el_formulario(self):
        """El script va con `{% static_v %}` (D-29); el resumen y el fragmento de HTMX no lo traen."""
        html = self.pagina()
        self.assertRegex(html, r'<script src="[^"]*comercial/js/confirmacion\.js\?v=[^"]+" defer></script>')
        resumen = t_confirmacion.texto(self.anonimo.post(PORTAL, {"accion": "revisar", "respuesta": "conforme"}))
        self.assertNotIn("confirmacion.js", resumen)
        self.assertNotIn("confirmacion.js", t_confirmacion.texto(self.anonimo.post(PORTAL, {"accion": "redibujar", "respuesta": "conforme"}, **HTMX)))

    def test_ui07_el_script_no_hace_pedidos_ni_valida(self):
        """El script solo muestra y oculta: sin `fetch`, `XMLHttpRequest`, `htmx.ajax`, `submit` ni `checkValidity`, y sin tocar `name`."""
        from pathlib import Path

        from django.contrib.staticfiles import finders

        codigo = Path(finders.find("comercial/js/confirmacion.js")).read_text(encoding="utf-8")
        for prohibido in ("fetch(", "XMLHttpRequest", "htmx.ajax", "submit", "checkValidity", 'setAttribute("name"'):
            self.assertNotIn(prohibido, codigo)
        self.assertNotRegex(codigo, r"\.name\s*=[^=]")  # lee `name` para saber qué campo cambió, pero nunca lo asigna
        self.assertIn("hidden", codigo)

    def test_ui07_los_tres_envios_de_hoy_dan_el_mismo_resultado(self):
        """Conforme: el servidor registra lo mismo que antes (la entrega confirmada, ninguna queja y el enlace usado)."""
        self.abrir(self.token)
        conforme = self.anonimo.post(PORTAL, {"accion": "confirmar", "respuesta": "conforme"}, follow=True)
        self.assertContains(conforme, "Gracias")
        self.assertEqual((Entrega.objects.get(pk=self.e_.pk).estado_confirmacion_cliente, Queja.objects.count()), ("confirmado", 0))
        self.assertEqual(EnlaceCliente.objects.get(pk=self.enlace.pk).estado, "usado")

    def test_ui07_con_quejas_y_no_recibi_registran_como_antes(self):
        """Con quejas: una queja con su motivo; no recibí: la entrega queda «no confirmado»; cada una usa su enlace."""
        e1, enlace1, token1 = self.nueva()
        web1 = Client()
        self.abrir(token1, web1)
        linea = self.lineas(e1)[:1]
        web1.post(PORTAL, {"accion": "confirmar", "respuesta": "con_quejas", "queja_otro": "1", "lineas_otro": linea, "motivo_otro": "Faltó el remito."}, follow=True)
        self.assertEqual(list(Queja.objects.filter(entrega=e1).values_list("tipo_queja", flat=True)), ["otro"])
        self.assertEqual(EnlaceCliente.objects.get(pk=enlace1.pk).estado, "usado")
        e2, enlace2, token2 = self.nueva()
        web2 = Client()
        self.abrir(token2, web2)
        web2.post(PORTAL, {"accion": "confirmar", "respuesta": "no_recibi", "motivo_no_recibi": "No llegó."}, follow=True)
        self.assertEqual(Entrega.objects.get(pk=e2.pk).estado_confirmacion_cliente, "no_confirmado")
        self.assertEqual(EnlaceCliente.objects.get(pk=enlace2.pk).estado, "usado")


# ---- UX-28: «Nueva compra-venta» no muestra «$ 0,00» como monto sin calcular ----

AYUDA = "Se calcula al tocar «Actualizar»."


def bloque_del_monto(respuesta):
    """El HTML del resumen lateral «Monto estimado» (el `<div class="monto">`)."""
    return re.search(r'<div class="monto">.*?</div>', respuesta.content.decode(), re.S).group(0)


def ayuda_visible(respuesta):
    """¿Se ve la ayuda del resumen (`<p class="hint">`)? La de los renglones es solo para lectores de pantalla (`.sr`)."""
    return f'<p class="hint">{AYUDA}</p>' in respuesta.content.decode()


class MontoSinCalcularVistaTests(t_ventas.BaseDeVistas):
    """D-109 punto 10 (UX-28): sin calcular, «—» y la ayuda; calculado, el monto de hoy. Solo presentación: no hay recálculo por escritura (INV-02)."""

    def setUp(self):
        super().setUp()
        self.client.force_login(self.e.vendedor)
        self.nueva = reverse("comercial:compra_venta_nueva")
        self.calcular = reverse("comercial:compra_venta_calcular")

    def test_ui07_la_pantalla_inicial_no_dice_cero_pesos(self):
        """Con un renglón en blanco no hay nada que calcular: monto «—» con la ayuda, sin «$ 0,00»."""
        pagina = self.client.get(self.nueva)
        monto = bloque_del_monto(pagina)
        self.assertNotIn("$ 0,00", monto)
        self.assertIn("—", monto)
        self.assertTrue(ayuda_visible(pagina))
        self.assertNotContains(pagina, "$ 0,00")

    def test_ui07_con_la_variedad_elegida_y_sin_cantidad_sigue_en_raya(self):
        """El subtotal del renglón cargado sin cantidad ni precio es «—» (con la ayuda para lectores de pantalla) y el resumen no suma un cero."""
        datos = self.post_de_venta(**{"renglon-0-cantidad": "", "renglon-0-precio": ""})
        pagina = self.client.post(self.calcular, datos, **HTMX)
        self.assertNotIn("$ 0,00", bloque_del_monto(pagina))
        self.assertNotContains(pagina, "$ 0,00")
        self.assertRegex(pagina.content.decode(), r'<td class="right nowrap mono">—<span class="sr"> ' + re.escape(AYUDA) + r"</span></td>")
        self.assertTrue(ayuda_visible(pagina))

    def test_ui07_la_ayuda_visible_va_una_sola_vez_aunque_haya_varios_renglones(self):
        """Con dos renglones sin calcular, la ayuda visible está una vez (en el resumen) y no alarga la pantalla en cada renglón."""
        datos = self.post_de_venta(**{"renglon-0-cantidad": "", "renglon-0-precio": "", "renglon-1-variedad": str(self.e.variedad.pk)})
        pagina = self.client.post(self.calcular, {**datos, "agregar_renglon": "1"}, **HTMX)
        self.assertEqual(pagina.content.decode().count(f'<p class="hint">{AYUDA}</p>'), 1)

    def test_ui07_despues_de_actualizar_dice_el_monto(self):
        """Con cantidad y precio válidos, «Actualizar» (con HTMX y sin JavaScript) muestra el monto y ya no la ayuda."""
        for extra in ({"HTTP_HX_REQUEST": "true"}, {}):
            with self.subTest(htmx=bool(extra)):
                destino = self.calcular if extra else self.nueva
                pagina = self.client.post(destino, {**self.post_de_venta(), "actualizar": "1"}, **extra)
                self.assertIn("$ 45.015,00", bloque_del_monto(pagina))
                self.assertFalse(ayuda_visible(pagina))
                self.assertRegex(pagina.content.decode(), r'<td class="right nowrap mono">\$ 45\.015,00</td>')

    def test_ui07_una_cantidad_o_un_precio_invalidos_dejan_la_raya(self):
        """Un renglón con cantidad o precio inválidos no tiene subtotal: el monto queda «—» (no una suma parcial ni cero)."""
        for campo, valor in (("cantidad", "abc"), ("cantidad", "0"), ("precio", "gratis"), ("precio", "0")):
            with self.subTest(campo=campo, valor=valor):
                pagina = self.client.post(self.calcular, {**self.post_de_venta(**{f"renglon-0-{campo}": valor}), "actualizar": "1"}, **HTMX)
                monto = bloque_del_monto(pagina)
                self.assertNotIn("$", monto)
                self.assertIn("—", monto)
                self.assertTrue(ayuda_visible(pagina))

    def test_ui07_un_renglon_valido_y_otro_incompleto_no_muestran_una_suma_parcial(self):
        """Con un renglón calculado y otro cargado sin cantidad, el monto es «—»: una suma parcial sería otro monto falso. El renglón completo sí muestra su subtotal."""
        otra, _ = variedad_con_stock(self.e, "Rúcula 07")
        lote_maduro(self.e, 100, variedad=otra)
        datos = self.post_de_venta(**{"renglon-1-variedad": str(otra.pk), "renglon-1-cantidad": "", "renglon-1-precio": ""})
        pagina = self.client.post(self.calcular, {**datos, "actualizar": "1"}, **HTMX)
        self.assertNotIn("$", bloque_del_monto(pagina))
        self.assertTrue(ayuda_visible(pagina))
        html = pagina.content.decode()
        self.assertIn('<td class="right nowrap mono">$ 45.015,00</td>', html)
        self.assertIn('<td class="right nowrap mono">—<span class="sr">', html)

    def test_ui07_la_ventana_de_confirmacion_sigue_diciendo_el_monto(self):
        """La ventana de «Revisar y registrar» no cambia: trae el monto real (la fuente del monto, que la pantalla no calculada ya no contradice)."""
        ventana = self.client.post(reverse("comercial:compra_venta_revisar"), self.post_de_venta(), **HTMX)
        self.assertContains(ventana, "$ 45.015,00")
