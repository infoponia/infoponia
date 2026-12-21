# UI-11 (ronda «Rediseño 1», D-01-ui): la ventana «Revise antes de guardar» de variedades (PROD-MOD-VAR, regla 5) va fuera de <main> y fuera del
# <form>, porque `abrirVentana` vuelve inertes `header`, `aside`, `main` y `footer`. Sus botones envían el formulario del resumen con `form=`.
from html.parser import HTMLParser

from django.urls import reverse

from inventario.extensiones import UsoDeVariedad
from inventario.tests.fabricas import usos_de_variedad_de_prueba, variedad_con_semilla, variedades_presentes_de_prueba
from inventario.tests.test_variedades_vistas import VistasDeVariedadesBase, post_de


class _LectorDeLaPagina(HTMLParser):
    """Lee el resumen: dónde está la ventana (`data-ventana`) respecto de `<main>` y de `<form>`, los botones de envío de la ventana con su
    `form`, y los campos del formulario (ocultos y de los botones del propio formulario) para rearmar el POST como lo hace el navegador."""

    def __init__(self):
        super().__init__()
        self.main = 0
        self.formularios = []  # pila de `id` de los <form> abiertos
        self.ids_de_formularios = []
        self.ventana_main = self.ventana_form = None
        self.en_ventana = 0
        self.botones_de_la_ventana = []  # (name, value, form)
        self.campos = {}  # id del formulario -> {name: value} de los inputs que contiene

    def handle_starttag(self, etiqueta, atributos):
        atributos = dict(atributos)
        if etiqueta == "main":
            self.main += 1
        elif etiqueta == "form":
            self.formularios.append(atributos.get("id"))
            self.ids_de_formularios.append(atributos.get("id"))
            self.campos.setdefault(atributos.get("id"), {})
        if "data-ventana" in atributos:
            self.ventana_main, self.ventana_form, self.en_ventana = self.main, len(self.formularios), 1
        elif self.en_ventana and etiqueta == "div":
            self.en_ventana += 1
        if self.en_ventana and etiqueta == "button" and atributos.get("type") == "submit":
            self.botones_de_la_ventana.append((atributos.get("name"), atributos.get("value"), atributos.get("form")))
        if etiqueta == "input" and self.formularios and atributos.get("name") and not self.en_ventana:
            self.campos[self.formularios[-1]][atributos["name"]] = atributos.get("value", "")

    def handle_endtag(self, etiqueta):
        if etiqueta == "main":
            self.main -= 1
        elif etiqueta == "form":
            self.formularios.pop()
        elif self.en_ventana and etiqueta == "div":
            self.en_ventana -= 1


def leer(respuesta):
    lector = _LectorDeLaPagina()
    lector.feed(respuesta.content.decode())
    return lector


class VentanaDeVariedadesTests(VistasDeVariedadesBase):
    """UI-11 paso 2 (PROD-MOD-VAR regla 5): la advertencia de rangos incompatibles."""

    def _con_incompatibilidad(self):
        """Devuelve los cambios y el contexto de pruebas que hacen que «Guardar» pida confirmar la advertencia (como en `test_variedades_vistas`)."""
        otra = variedad_con_semilla(self.cultivo, "Romana", temp_ambiente_min="10", temp_ambiente_max="12")
        uso = {self.variedad.pk: UsoDeVariedad(True, 1, 0, frozenset({self.norte.pk}))}
        return (
            datos_cambiados(self),
            usos_de_variedad_de_prueba(uso),
            variedades_presentes_de_prueba({self.norte.pk: {self.variedad.pk, otra.pk}}),
        )

    def test_ui11_la_ventana_esta_fuera_de_main_y_del_form_y_sus_botones_llevan_form(self):
        """UI-11 paso 2: con incompatibilidades, la ventana no está dentro de <main> ni de un <form>, y cada botón de envío lleva el `form` del
        formulario del resumen, que existe."""
        cambios, usos, presentes = self._con_incompatibilidad()
        with usos, presentes:
            pagina = leer(self.enviar(self.url("variedad"), cambios, "guardar"))
        self.assertIsNotNone(pagina.ventana_main, "No apareció la ventana «Revise antes de guardar»")
        self.assertEqual(pagina.ventana_main, 0, "La ventana quedó dentro de <main>")
        self.assertEqual(pagina.ventana_form, 0, "La ventana quedó dentro de un <form>")
        self.assertEqual(
            sorted((n, v) for n, v, _ in pagina.botones_de_la_ventana), [("accion", "guardar_igual"), ("accion", "volver")]
        )
        for nombre, valor, formulario in pagina.botones_de_la_ventana:
            self.assertIn(formulario, pagina.ids_de_formularios, f"El botón {valor} apunta a un formulario que no existe: {formulario}")
            self.assertTrue(formulario)

    def test_ui11_sin_incompatibilidades_no_hay_ventana(self):
        """UI-11 paso 2: sin la advertencia, el resumen no trae ventana (como hoy)."""
        pagina = leer(self.enviar(self.url("variedad"), datos_cambiados(self), "revisar"))
        self.assertIsNone(pagina.ventana_main)

    def test_ui11_el_boton_de_la_ventana_envia_el_mismo_post_y_guarda_igual(self):
        """UI-11 paso 2: el POST que arma el navegador con `form=` (los campos del formulario más el `name`/`value` del botón «Guardar igual»)
        guarda la variedad, como antes con el botón dentro del <form>."""
        cambios, usos, presentes = self._con_incompatibilidad()
        with usos, presentes:
            pagina = leer(self.enviar(self.url("variedad"), cambios, "guardar"))
            formulario = next(i for i in pagina.ids_de_formularios if i == "form-resumen-variedad")
            envio = dict(pagina.campos[formulario])
            envio["accion"] = "guardar_igual"
            self.client.post(self.url("variedad"), envio)
        self.variedad.refresh_from_db()
        self.assertEqual(str(self.variedad.temp_ambiente_min), "19.00")

    def test_ui11_volver_a_revisar_desde_la_ventana_no_guarda(self):
        """UI-11 paso 2: «Volver a revisar» (`accion=volver`) vuelve al formulario sin guardar."""
        cambios, usos, presentes = self._con_incompatibilidad()
        with usos, presentes:
            pagina = leer(self.enviar(self.url("variedad"), cambios, "guardar"))
            envio = dict(pagina.campos["form-resumen-variedad"])
            envio["accion"] = "volver"
            respuesta = self.client.post(self.url("variedad"), envio)
        self.assertEqual(respuesta.status_code, 200)
        self.variedad.refresh_from_db()
        self.assertNotEqual(str(self.variedad.temp_ambiente_min), "19.00")


def datos_cambiados(caso):
    """Los datos de la variedad con una temperatura que choca con «Romana» (la misma de `test_regla_5_la_advertencia_de_rangos…`)."""
    from inventario.tests.test_prod_mod_var import datos_de

    return datos_de(caso.variedad, temp_ambiente_min="19", temp_ambiente_max="20")
