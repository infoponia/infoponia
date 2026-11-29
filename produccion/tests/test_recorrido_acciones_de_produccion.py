# Recorrido de UI-10 (D-112; UX-37 y UX-38) con el cliente de Django (D-96; docs/patrones/verificacion_a_mano.md): lo que haría una persona, por rol y por estado, siguiendo los enlaces de la
# pantalla (no las URL de memoria). El Agrónomo entra a «Producción», toca «Nueva orden» → «Siembra», vuelve, toca «Nuevo registro» → «Lote existente», entra a «Bitácora» y vuelve con «Producción»;
# el Gerente ve solo «Bitácora»; el Capataz no ve esta página y, en «Nuevo registro», ve las tres opciones de siempre. No reemplaza la «Verificación a mano» del estudiante: lo que solo un navegador ve
# (el ancho de la cabecera a 1366 y a 360 px, el CSRF real, `Origin`, JavaScript) va como paso de «navegador real» en el «Cierre» de la tarea.

import re
from html import unescape

from django.test import TestCase
from django.urls import reverse

from core.tests.fabricas import crear_gerente
from inventario.tests.fabricas import ConDatosDeInventario
from produccion.tests.fabricas import invernadero_con_produccion, lote_activo


def enlaces(html):
    """`{texto visible: href}` de todos los enlaces de la página (si un texto se repite, queda el primero)."""
    resultado = {}
    for href, interior in re.findall(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', html, flags=re.S):
        texto = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", unescape(interior))).strip()
        resultado.setdefault(texto, href)
    return resultado


def titulo(html):
    return re.search(r"<h1>(.*?)</h1>", html, flags=re.S).group(1).strip()


class RecorridoDeAccionesDeProduccionTests(ConDatosDeInventario, TestCase):
    def setUp(self):
        self.e = invernadero_con_produccion()
        self.gerente = crear_gerente()

    def ir(self, ruta, esperado=200):
        """Sigue un enlace (o una URL) y comprueba el código; devuelve el HTML."""
        respuesta = self.client.get(ruta)
        self.assertEqual(respuesta.status_code, esperado, ruta)
        return respuesta.content.decode()

    def test_recorrido_de_las_acciones_de_produccion_por_rol_y_por_estado(self):
        # 1. El Agrónomo entra a «Producción»: tres acciones y ninguna de las siete de antes.
        self.client.force_login(self.e.agronomo)
        produccion = self.ir(reverse("produccion:ordenes"))
        cabecera = enlaces(produccion[produccion.index('<div class="page-h">'):produccion.index("</div>", produccion.index('<div class="page-h">'))])
        self.assertEqual(list(cabecera), ["Nueva orden", "Nuevo registro", "Bitácora"])

        # 2. «Nueva orden»: Siembra, Transición, Cosecha y Envasado (el registrante real de `comercial`); cada opción abre. «Siembra» llega a «Nueva siembra».
        nueva_orden = self.ir(cabecera["Nueva orden"])
        self.assertEqual(titulo(nueva_orden), "Nueva orden")
        opciones = enlaces(nueva_orden)
        for texto in ("Siembra", "Transición de etapa", "Cosecha", "Envasado"):
            self.assertIn(texto, " ".join(opciones), texto)
        self.assertEqual(titulo(self.ir(next(h for t, h in opciones.items() if t.startswith("Siembra")))), "Nueva siembra")
        for texto, href in opciones.items():
            if texto.startswith(("Transición", "Cosecha", "Envasado")):
                self.ir(href)  # D-30: ninguna opción lleva a un 403
        # 2a. «Producción» (el «volver» de la página) la devuelve a la lista.
        self.assertEqual(titulo(self.ir(opciones["Producción"])), "Producción")

        # 3. «Nuevo registro»: las cuatro opciones; «Lote existente» abre la carga.
        nuevo_registro = self.ir(cabecera["Nuevo registro"])
        self.assertEqual(titulo(nuevo_registro), "Nuevo registro")
        registros = enlaces(nuevo_registro)
        lote_existente = next(h for t, h in registros.items() if t.startswith("Lote existente"))
        self.assertEqual(titulo(self.ir(lote_existente)), "Registrar lote existente")
        for texto, href in registros.items():
            if texto.startswith(("Merma", "Aplicación", "Otro evento")):
                self.assertIn("Nuevo registro", enlaces(self.ir(href)))  # el «volver» de cada una dice «Nuevo registro»

        # 4. «Bitácora» y de vuelta con «Producción».
        bitacora = self.ir(cabecera["Bitácora"])
        self.assertEqual(titulo(bitacora), "Bitácora")
        self.assertEqual(titulo(self.ir(enlaces(bitacora)["Producción"])), "Producción")

        # 5. Por estado: con una siembra normal concretada, «Lote existente» ya no se ofrece (PRD-05) y las otras tres siguen.
        lote_activo(self.e, cantidad=5)
        registros = enlaces(self.ir(reverse("produccion:registrar")))
        self.assertFalse([t for t in registros if t.startswith("Lote existente")])
        self.assertEqual(len([t for t in registros if t.startswith(("Merma", "Aplicación", "Otro evento"))]), 3)

        # 6. El Gerente ve solo «Bitácora»: no tiene «Nueva orden» ni «Nuevo registro» (404, como «Nueva siembra»); en la bitácora tiene su «volver».
        self.client.force_login(self.gerente)
        produccion = self.ir(reverse("produccion:ordenes"))
        cabecera = enlaces(produccion[produccion.index('<div class="page-h">'):produccion.index("</div>", produccion.index('<div class="page-h">'))])
        self.assertEqual(list(cabecera), ["Bitácora"])
        for ruta in ("produccion:nueva_orden", "produccion:registrar", "produccion:nueva_siembra"):
            self.ir(reverse(ruta), 404)
        self.assertEqual(titulo(self.ir(enlaces(self.ir(cabecera["Bitácora"]))["Producción"])), "Producción")

        # 7. El Capataz no ve «Producción» ni «Nueva orden» (403); en «Nuevo registro» ve las tres de siempre y vuelve a «Mis órdenes».
        self.client.force_login(self.e.capataz)
        self.ir(reverse("produccion:ordenes"), 403)
        self.ir(reverse("produccion:nueva_orden"), 403)
        registros = enlaces(self.ir(reverse("produccion:registrar")))
        self.assertFalse([t for t in registros if t.startswith("Lote existente")])
        self.assertEqual(len([t for t in registros if t.startswith(("Merma", "Aplicación", "Otro evento"))]), 3)
        self.assertEqual(registros["Mis órdenes"], reverse("produccion:bandeja"))

        # 8. Sin sesión, todo va al ingreso.
        self.client.logout()
        for ruta in ("produccion:nueva_orden", "produccion:registrar", "produccion:bitacora"):
            self.assertEqual(self.client.get(reverse(ruta)).status_code, 302, ruta)
