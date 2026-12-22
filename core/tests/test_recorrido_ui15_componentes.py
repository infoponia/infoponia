# Recorrido de UI-15 (componentes comunes; D-01-ui puntos 7 a 10; `docs/patrones/verificacion_a_mano.md`). Con el cliente de Django, el Gerente hace de punta a punta lo que tocan los dos componentes que
# esta tarea aplica de una vez: la paginación (abre Clientes con 51 y pasa de página con los filtros puestos, hasta la última) y la ventana de vincular cuenta de «Mi perfil» (la abre con y sin HTMX y la
# cierra), y un error de `core` llega a la página como un aviso de error (`data-tipo="error"`, sin temporizador). El Capataz también recorre la lista (no ve Clientes: 403, sin botón que lleve ahí).
# No reemplaza la «Verificación a mano»: el cliente de Django no ve cómo se pinta nada, ni el temporizador y la pausa del aviso, ni el selector abierto, ni el resumen en vivo, ni la pantalla entera del celular.

import re
from html import unescape

from django.test import TestCase
from django.urls import reverse

from comercial.tests.fabricas import cliente
from core.models import Vendedor
from core.tests.fabricas import CLAVE, crear_capataz, crear_cuenta, crear_gerente


def _enlaces_de_numeros(html):
    """Los `href` de los números de página (`.pag` con `aria-label="Página N"` o texto numérico), sin entidades."""
    return [unescape(h) for h in re.findall(r'<a class="pag"[^>]*href="([^"]*)"', html)]


class RecorridoDeUi15ComponentesTests(TestCase):
    """UI-15: paginación común, ventana común y aviso de error, por rol."""

    @classmethod
    def setUpTestData(cls):
        # 51 clientes activos y 4 inactivos: la lista pagina de a 50 (`POR_PAGINA`), así que son 2 páginas con el filtro «activo» (50 y 1) y también sin filtro (50 y 5).
        for n in range(51):
            cliente(razon_social=f"Verdulería Número {n:02d} S.R.L.")
        for n in range(4):
            cliente(razon_social=f"Almacén Inactivo {n:02d} S.A.", activo=False)

    HTMX = {"HX-Request": "true"}

    def test_el_gerente_pasa_de_pagina_en_clientes_con_los_filtros_puestos(self):
        """Gerente: Clientes con 51 activos (y 4 inactivos) muestra «55 clientes» y los números de página; con el filtro «activo» y una página 2, los enlaces conservan `estado=activo` y el parámetro `pagina`, la actual lleva
        `aria-current="page"` y en la última no hay enlace «Siguiente»."""
        self.client.force_login(crear_gerente())
        primera = self.client.get(reverse("comercial:clientes"))
        self.assertEqual(primera.status_code, 200)
        self.assertContains(primera, "55 clientes")
        self.assertContains(primera, 'aria-current="page"')
        self.assertNotRegex(primera.content.decode(), r'<a [^>]*>Anterior</a>')  # primera página: el «Anterior» está atenuado, no es un enlace
        self.assertRegex(primera.content.decode(), r'<a [^>]*>Siguiente</a>')

        filtrada = self.client.get(reverse("comercial:clientes"), {"estado": "activo"})
        self.assertContains(filtrada, "51 clientes")
        enlaces = _enlaces_de_numeros(filtrada.content.decode())
        self.assertTrue(enlaces)
        for href in enlaces:
            self.assertIn("estado=activo", href)
            self.assertIn("pagina=", href)

        ultima = self.client.get(reverse("comercial:clientes"), {"estado": "activo", "pagina": 2})
        texto = ultima.content.decode()
        self.assertContains(ultima, "Página 2 de 2")
        self.assertRegex(texto, r'<a [^>]*>Anterior</a>')
        self.assertNotRegex(texto, r'<a [^>]*>Siguiente</a>')
        self.assertIn('<span class="pag pag-inactiva" aria-hidden="true">Siguiente</span>', texto)

    def test_el_gerente_abre_la_ventana_de_vincular_y_la_cierra(self):
        """Gerente: «Mi perfil» ofrece «Vincular cuenta»; la ventana común se abre sola con HTMX y dentro de Mi perfil sin JavaScript, con «Cancelar» que la cierra (`data-cerrar-ventana`) y el botón de
        la acción apuntando al formulario; cerrarla no vincula nada: Mi perfil sigue sin cuentas."""
        self.client.force_login(crear_gerente())
        perfil = self.client.get(reverse("core:mi_perfil"))
        self.assertContains(perfil, "Vincular cuenta")

        sola = self.client.get(reverse("core:vincular_cuenta"), headers=self.HTMX).content.decode()
        entera = self.client.get(reverse("core:vincular_cuenta")).content.decode()
        for html in (sola, entera):
            self.assertIn('class="modal ventana', html)
            self.assertIn('role="dialog"', html)
            self.assertIn('aria-modal="true"', html)
            self.assertIn("data-cerrar-ventana", html)
            self.assertIn('form="formulario-vincular"', html)
            self.assertIn('id="formulario-vincular"', html)
        self.assertNotIn("<html", sola)  # con HTMX llega solo la ventana
        self.assertIn("<html", entera)  # sin JavaScript, Mi perfil con la ventana abierta

        despues = self.client.get(reverse("core:mi_perfil"))  # «cerrar» no manda nada al servidor: no cambió nada
        self.assertContains(despues, "Todavía no vinculaste ninguna cuenta.")

    def test_un_error_del_formulario_de_core_llega_como_aviso_de_error(self):
        """Gerente: enviar «Cambiar foto» sin elegir una imagen vuelve a Mi perfil con el mensaje de error de Django dibujado como `data-aviso data-tipo="error"`, que `infoponia.js` muestra como aviso
        de error (sin temporizador, `role="alert"`); un envío correcto de otra pantalla no lleva ese tipo. Vincular con una contraseña equivocada deja su error junto al formulario y no vincula nada."""
        crear_cuenta(Vendedor, email="vendedor@infoponia.com", nombre="Vera", apellido="Sáenz")
        self.client.force_login(crear_gerente())

        respuesta = self.client.post(reverse("core:cambiar_mi_foto"), follow=True)
        html = respuesta.content.decode()
        self.assertRedirects(respuesta, reverse("core:mi_perfil"))
        self.assertRegex(html, r'data-aviso data-tipo="error"')
        self.assertIn("Elegí una imagen para tu foto de perfil.", html)

        vincular = self.client.post(reverse("core:vincular_cuenta"), {"email": "vendedor@infoponia.com", "contrasena": CLAVE + "x"}, follow=True)
        self.assertEqual(vincular.status_code, 200)
        self.assertContains(vincular, "No pudimos vincular la cuenta")
        self.assertNotContains(vincular, "Cuenta vinculada")

    def test_el_capataz_no_ve_clientes_ni_un_enlace_que_lleve_ahi(self):
        """Capataz (marco de campo): `Clientes` da 403 y el marco no ofrece un enlace a esa lista (D-30: ningún botón lleva a un 403)."""
        self.client.force_login(crear_capataz())
        self.assertEqual(self.client.get(reverse("comercial:clientes")).status_code, 403)
        inicio = self.client.get(reverse("core:inicio"), follow=True)
        self.assertNotIn(reverse("comercial:clientes"), inicio.content.decode())

    def test_la_hoja_y_el_script_del_aviso_estan_en_la_pagina(self):
        """El marco carga `infoponia.js` (el aviso breve) y `resumen.js` con versión y `defer` en una pantalla con sesión."""
        self.client.force_login(crear_gerente())
        html = self.client.get(reverse("core:mi_perfil")).content.decode()
        self.assertRegex(html, r'<script src="[^"]*core/js/infoponia\.js[^"]*" defer></script>')
        self.assertRegex(html, r'<script src="[^"]*core/js/resumen\.js[^"]*" defer></script>')
