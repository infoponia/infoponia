# Pruebas de UI-10 (D-112): «Nueva orden» (la página nueva, `produccion:nueva_orden`), la cabecera de «Producción» con tres acciones, «Nuevo registro» (antes «Registrar en bitácora») con el
# lote existente sumado y el «volver» de la bitácora. Son pruebas de vistas con el cliente de Django: las reglas de negocio ya se prueban en los servicios; acá, quién ve qué (D-30: ningún
# botón lleva a un 403) y que cada opción lleva a la pantalla de siempre. Las entradas de `comercial` se prueban con el registrante REAL y con uno falso (como las pruebas de COM-04a).

import re
from unittest import mock

from django.test import TestCase
from django.urls import reverse

from core.tests.fabricas import crear_gerente
from inventario.tests.fabricas import ConDatosDeInventario
from produccion import extensiones
from produccion.extensiones import EntradasDeComercial
from maestros.tests.fabricas import crear_invernadero
from produccion.servicios import registrantes
from produccion.tests.fabricas import invernadero_con_produccion, lote_activo

# Códigos internos que ningún texto visible debe nombrar (D-109 punto 7): tareas («UI-10»), casos de uso («PROD-PNF-SMB») y decisiones («D-112»).
CODIGOS_INTERNOS = re.compile(r"\b(?:[A-Z]{2,4}-\d{2}[a-z0-9]*|[A-Z]{3,4}-[A-Z]{3}-[A-Z]{3}|D-\d{2,3})\b")


def texto_visible(html):
    """El texto de una página sin etiquetas, comentarios, `<script>` ni `<style>` (lo bastante bueno para buscar códigos internos)."""
    html = re.sub(r"<!--.*?-->|<script.*?</script>|<style.*?</style>", " ", html, flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))


def enlaces_de_opciones(html):
    """Los `href` de las opciones grandes (`a.opt`) de una página, en orden."""
    return re.findall(r'<a class="opt" href="([^"]+)"', html)


def con_entradas(planificar_cosecha=None, envasado=None):
    """Un registrante falso de `comercial`: devuelve esas entradas para cualquier cuenta (sin él, `entradas_de_comercial` da todo `None`)."""
    entradas = EntradasDeComercial(planificar_cosecha, None, envasado)
    return mock.patch.object(extensiones, "_ENTRADAS_DE_COMERCIAL", [lambda usuario: entradas])


class Base(ConDatosDeInventario, TestCase):
    def setUp(self):
        self.e = invernadero_con_produccion()
        self.gerente = crear_gerente()

    def entrar(self, cuenta):
        self.client.force_login(cuenta)

    def pagina(self, ruta, **parametros):
        return self.client.get(reverse(ruta), parametros).content.decode()


class NuevaOrdenVistaTests(Base):
    """D-112 puntos 1 y 2: «Nueva orden» ofrece Siembra y Transición siempre, y Cosecha y Envasado solo si `comercial` los ofrece."""

    url = property(lambda self: reverse("produccion:nueva_orden"))

    def test_d112_la_ruta_es_ordenes_nueva(self):
        """D-112 punto 2: la única ruta nueva es `produccion:nueva_orden`, en `ordenes/nueva/`."""
        self.assertEqual(self.url, "/produccion/ordenes/nueva/")

    def test_d112_el_agronomo_ve_siembra_y_transicion_sin_las_entradas_de_comercial(self):
        """Punto 2: Siembra y Transición de etapa van siempre; sin las entradas de `comercial` no hay Cosecha, Envasado ni el subtítulo."""
        self.entrar(self.e.agronomo)
        with con_entradas():
            respuesta = self.client.get(self.url)
        self.assertEqual(respuesta.status_code, 200)
        html = respuesta.content.decode()
        self.assertEqual(enlaces_de_opciones(html), [reverse("produccion:nueva_siembra"), reverse("produccion:nueva_transicion")])
        for texto in ("Siembra", "Transición de etapa", "Sembrar una variedad en sectores libres de un invernadero, con sus insumos reservados.",
                      "Pasar las plantas de un lote a su etapa siguiente.", "Las entregas y las cosechas de los contratos las planifica InfoPonia sola."):
            self.assertIn(texto, html)
        for ausente in ("Cosecha", "Envasado", "Órdenes que ya existen"):
            self.assertNotIn(ausente, html)

    def test_d112_con_las_entradas_de_comercial_suma_cosecha_y_envasado_aparte(self):
        """Punto 2: Cosecha va tras la Transición; Envasado, bajo el subtítulo «Órdenes que ya existen», con la ayuda al final."""
        self.entrar(self.e.agronomo)
        with con_entradas("/comercial/cosechas/planificar/", "/comercial/envasado/"):
            html = self.client.get(self.url).content.decode()
        self.assertEqual(
            enlaces_de_opciones(html),
            [reverse("produccion:nueva_siembra"), reverse("produccion:nueva_transicion"), "/comercial/cosechas/planificar/", "/comercial/envasado/"],
        )
        self.assertIn("Cosechar un lote que llegó a la maduración.", html)
        self.assertIn("Reservar los envases de las entregas a realizar.", html)
        self.assertLess(html.index("Cosechar un lote"), html.index("Órdenes que ya existen"))
        self.assertLess(html.index("Órdenes que ya existen"), html.index("Reservar los envases"))
        self.assertLess(html.index("Reservar los envases"), html.index("las planifica InfoPonia sola"))

    def test_d112_solo_cosecha_sin_envasado_no_muestra_el_subtitulo(self):
        """Punto 2: el subtítulo «Órdenes que ya existen» va solo si hay Envasado."""
        self.entrar(self.e.agronomo)
        with con_entradas("/comercial/cosechas/planificar/", None):
            html = self.client.get(self.url).content.decode()
        self.assertIn("Cosechar un lote", html)
        self.assertNotIn("Órdenes que ya existen", html)
        self.assertNotIn("Reservar los envases", html)

    def test_d112_con_el_registrante_real_cada_opcion_abre(self):
        """D-30: ningún botón lleva a un 403. Con el registrante real de `comercial`, las cuatro opciones del Agrónomo abren con 200."""
        self.entrar(self.e.agronomo)
        enlaces = enlaces_de_opciones(self.client.get(self.url).content.decode())
        self.assertEqual(len(enlaces), 4, enlaces)
        self.assertEqual(enlaces[0], reverse("produccion:nueva_siembra"))
        self.assertEqual(enlaces[1], reverse("produccion:nueva_transicion"))
        self.assertEqual(enlaces[2], reverse("comercial:cosecha_planificar"))
        self.assertEqual(enlaces[3], reverse("comercial:envasado"))
        for enlace in enlaces:
            self.assertEqual(self.client.get(enlace).status_code, 200, enlace)

    def test_d112_el_volver_lleva_a_produccion(self):
        self.entrar(self.e.agronomo)
        html = self.client.get(self.url).content.decode()
        self.assertIn(f'<a class="back" href="{reverse("produccion:ordenes")}">', html)
        self.assertRegex(html, r"</svg>\s*Producción</a>")
        self.assertIn("<h1>Nueva orden</h1>", html)
        self.assertIn("<title>Nueva orden · InfoPonia</title>", html)

    def test_d112_el_gerente_recibe_404_como_en_nueva_siembra(self):
        """D-30 y D-112 punto 2: igual que `nueva_siembra`, el Gerente obtiene 404 (en GET y en HEAD)."""
        self.entrar(self.gerente)
        self.assertEqual(self.client.get(reverse("produccion:nueva_siembra")).status_code, 404)
        self.assertEqual(self.client.get(self.url).status_code, 404)
        self.assertEqual(self.client.head(self.url).status_code, 404)

    def test_d112_el_capataz_recibe_403_y_sin_sesion_va_al_ingreso(self):
        self.entrar(self.e.capataz)
        self.assertEqual(self.client.get(self.url).status_code, 403)
        self.client.logout()
        respuesta = self.client.get(self.url)
        self.assertEqual(respuesta.status_code, 302)
        self.assertTrue(respuesta["Location"].startswith(reverse("core:iniciar_sesion")), respuesta["Location"])

    def test_d112_es_solo_lectura_y_no_admite_post(self):
        self.entrar(self.e.agronomo)
        self.assertEqual(self.client.post(self.url, {}).status_code, 405)

    def test_d112_los_textos_no_nombran_codigos_internos(self):
        """D-109 punto 7: ningún texto visible nombra una tarea, un caso de uso ni una decisión."""
        self.entrar(self.e.agronomo)
        with con_entradas("/comercial/cosechas/planificar/", "/comercial/envasado/"):
            html = self.client.get(self.url).content.decode()
        self.assertEqual(CODIGOS_INTERNOS.findall(texto_visible(html)), [])


class CabeceraDeProduccionTests(Base):
    """D-112 punto 1: la cabecera de «Producción» queda con tres acciones para el Agrónomo y una («Bitácora») para el Gerente."""

    VIEJAS = ("Nueva siembra", "Nueva transición", "Planificar cosecha", "Registrar lote existente", "Registrar en bitácora", "Envasado")

    def botones(self, html):
        """Los botones de la cabecera: `[(clases, href, texto)]` del bloque `page-h`."""
        cabecera = html[html.index('<div class="page-h">'):html.index("</div>", html.index('<div class="page-h">'))]
        return [(c, h, re.sub(r"<[^>]+>|\s+", " ", t).strip()) for c, h, t in re.findall(r'<a class="([^"]+)" href="([^"]+)">(.*?)</a>', cabecera, flags=re.S)]

    def test_d112_el_agronomo_ve_tres_acciones_en_ese_orden(self):
        self.entrar(self.e.agronomo)
        self.assertEqual(
            self.botones(self.pagina("produccion:ordenes")),
            [
                ("btn btn-primary", reverse("produccion:nueva_orden"), "Nueva orden"),
                ("btn btn-ghost", reverse("produccion:registrar"), "Nuevo registro"),
                ("btn btn-ghost", reverse("produccion:bitacora"), "Bitácora"),
            ],
        )

    def test_d112_el_agronomo_no_ve_las_acciones_que_se_mudaron(self):
        """Punto 1: ninguno de los siete botones de antes sigue en la cabecera, aunque `comercial` ofrezca cosecha y envasado y haya un invernadero para un lote existente."""
        self.entrar(self.e.agronomo)
        with con_entradas("/comercial/cosechas/planificar/", "/comercial/envasado/"):
            html = self.pagina("produccion:ordenes")
        cabecera = html[html.index('<div class="page-h">'):html.index("</div>", html.index('<div class="page-h">'))]
        for vieja in self.VIEJAS:
            self.assertNotIn(vieja, cabecera)
        for ruta in ("nueva_siembra", "nueva_transicion", "registrar_lote_existente"):
            self.assertNotIn(reverse(f"produccion:{ruta}"), cabecera)

    def test_d112_el_gerente_ve_solo_bitacora(self):
        """Punto 1: el Gerente, como hoy, ve solo «Bitácora»."""
        self.entrar(self.gerente)
        html = self.pagina("produccion:ordenes")
        self.assertEqual(self.botones(html), [("btn btn-ghost", reverse("produccion:bitacora"), "Bitácora")])
        self.assertNotIn(reverse("produccion:nueva_orden"), html)
        self.assertNotIn(reverse("produccion:registrar"), html)

    def test_d112_la_lista_con_htmx_sigue_devolviendo_solo_la_tabla(self):
        """D-109 punto 2: el filtro con HTMX reemplaza solo la tabla; la cabecera no viaja."""
        self.entrar(self.e.agronomo)
        parcial = self.client.get(reverse("produccion:ordenes"), HTTP_HX_REQUEST="true").content.decode()
        self.assertNotIn("<html", parcial)
        self.assertNotIn("Nueva orden", parcial.replace("desde «Nueva orden»", ""))

    def test_d112_el_estado_vacio_manda_a_nueva_orden_solo_al_agronomo(self):
        """El estado vacío de la lista nombra «Nueva orden» solo a quien tiene ese botón: el Gerente no lo tiene y lee «Probá con otros filtros.»."""
        self.entrar(self.e.agronomo)
        html = self.pagina("produccion:ordenes")
        self.assertIn("No hay órdenes con esos filtros", html)
        self.assertIn("Probá con otros filtros o planificá una orden desde «Nueva orden».", html)
        self.assertNotIn("siembra nueva", html)
        self.entrar(self.gerente)
        html = self.pagina("produccion:ordenes")
        self.assertIn("Probá con otros filtros.", html)
        self.assertNotIn("Nueva orden", html)


class NuevoRegistroVistaTests(Base):
    """D-112 puntos 3 y 4: «Nuevo registro» (`produccion:registrar`, antes «Registrar en bitácora») suma «Lote existente» para el Agrónomo, con la misma condición que tenía el botón de la lista."""

    LOTE_EXISTENTE = property(lambda self: reverse("produccion:registrar_lote_existente"))

    def test_d112_el_titulo_y_los_volver_dicen_nuevo_registro(self):
        """Punto 3: cambian el título, el `<title>` y el texto de los tres «volver» que llevan a esta página (merma, aplicación y otro evento)."""
        self.entrar(self.e.agronomo)
        html = self.pagina("produccion:registrar")
        self.assertIn("<h1>Nuevo registro</h1>", html)
        self.assertIn("<title>Nuevo registro · InfoPonia</title>", html)
        self.assertNotIn("Registrar en bitácora", html)
        for ruta in ("registrar_merma", "registrar_aplicacion", "registrar_evento"):
            volver = re.search(r'<a class="back" href="([^"]+)">(.*?)</a>', self.pagina(f"produccion:{ruta}"), flags=re.S)
            self.assertEqual(volver.group(1), reverse("produccion:registrar"), ruta)
            self.assertEqual(re.sub(r"<[^>]+>|\s+", " ", volver.group(2)).strip(), "Nuevo registro", ruta)

    def test_d112_el_agronomo_con_un_invernadero_disponible_ve_las_cuatro_opciones(self):
        """Punto 3: Merma, Aplicación de insumos, Otro evento y, al final, Lote existente."""
        self.entrar(self.e.agronomo)
        html = self.pagina("produccion:registrar")
        self.assertEqual(
            enlaces_de_opciones(html),
            [reverse("produccion:registrar_merma"), reverse("produccion:registrar_aplicacion"), reverse("produccion:registrar_evento"), self.LOTE_EXISTENTE],
        )
        self.assertIn("Un lote que ya estaba en cultivo antes de poner en marcha InfoPonia.", html)

    def test_d112_sin_un_invernadero_disponible_no_ofrece_lote_existente(self):
        """Punto 3: con una siembra normal concretada en el invernadero (PRD-05, extensión 2a) la opción no se ofrece; las otras tres siguen."""
        lote_activo(self.e, cantidad=5)
        self.entrar(self.e.agronomo)
        html = self.pagina("produccion:registrar")
        self.assertEqual(len(enlaces_de_opciones(html)), 3)
        self.assertNotIn(self.LOTE_EXISTENTE, html)
        self.assertNotIn("Lote existente", html)

    def test_d112_con_un_invernadero_elegido_y_disponible_el_enlace_lo_lleva(self):
        """Decisión del 29/11/2026 (afina el punto 3): `?invernadero=` va solo si el elegido está entre los disponibles para un lote existente."""
        self.entrar(self.e.agronomo)
        html = self.pagina("produccion:registrar", invernadero=self.e.invernadero.pk)
        self.assertEqual(enlaces_de_opciones(html)[-1], f"{self.LOTE_EXISTENTE}?invernadero={self.e.invernadero.pk}")

    def test_d112_con_un_invernadero_elegido_no_disponible_el_enlace_va_sin_parametro_y_abre_sin_error(self):
        """Decisión del 29/11/2026: el Agrónomo tiene otro invernadero disponible, pero eligió uno con una siembra normal concretada. El enlace va sin parámetro (se elige en el paso siguiente) y la
        pantalla de destino abre con 200, sin errores y con el invernadero libre en la lista."""
        otro = crear_invernadero("Invernadero Libre", agronomo=self.e.agronomo)
        lote_activo(self.e, cantidad=5)  # `self.e.invernadero` ya no admite un lote existente
        self.entrar(self.e.agronomo)
        html = self.pagina("produccion:registrar", invernadero=self.e.invernadero.pk)
        enlace = enlaces_de_opciones(html)[-1]
        self.assertEqual(enlace, self.LOTE_EXISTENTE)
        respuesta = self.client.get(enlace)
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.context["errores"], {})
        self.assertIn(otro.nombre_invernadero, respuesta.content.decode())
        # Y si el elegido es el libre, sí lleva el parámetro.
        html = self.pagina("produccion:registrar", invernadero=otro.pk)
        self.assertEqual(enlaces_de_opciones(html)[-1], f"{self.LOTE_EXISTENTE}?invernadero={otro.pk}")

    def test_d112_el_capataz_ve_tres_opciones_y_vuelve_a_mis_ordenes(self):
        """Punto 4: el Capataz no cambia: las tres de siempre (nunca Lote existente) y su «volver» a «Mis órdenes»."""
        self.entrar(self.e.capataz)
        html = self.pagina("produccion:registrar")
        self.assertEqual(
            enlaces_de_opciones(html), [reverse("produccion:registrar_merma"), reverse("produccion:registrar_aplicacion"), reverse("produccion:registrar_evento")]
        )
        self.assertNotIn("Lote existente", html)
        self.assertIn(f'<a class="back" href="{reverse("produccion:bandeja")}">', html)
        self.assertRegex(html, r"</svg>\s*Mis órdenes</a>")

    def test_d112_el_gerente_recibe_404_y_el_agronomo_vuelve_a_produccion(self):
        self.entrar(self.gerente)
        self.assertEqual(self.client.get(reverse("produccion:registrar")).status_code, 404)
        self.entrar(self.e.agronomo)
        self.assertIn(f'<a class="back" href="{reverse("produccion:ordenes")}">', self.pagina("produccion:registrar"))

    def test_d112_los_textos_no_nombran_codigos_internos(self):
        self.entrar(self.e.agronomo)
        self.assertEqual(CODIGOS_INTERNOS.findall(texto_visible(self.pagina("produccion:registrar"))), [])


class VolverDeLaBitacoraTests(Base):
    """D-112 punto 5: la bitácora tiene su «volver» a «Producción», para el Agrónomo y el Gerente (los dos únicos que la abren)."""

    def test_d112_el_agronomo_y_el_gerente_ven_el_volver_a_produccion(self):
        for cuenta in (self.e.agronomo, self.gerente):
            self.entrar(cuenta)
            html = self.pagina("produccion:bitacora")
            self.assertIn(f'<a class="back" href="{reverse("produccion:ordenes")}">', html, cuenta)
            self.assertRegex(html, r"</svg>\s*Producción</a>")
            self.assertLess(html.index('class="back"'), html.index("<h1>Bitácora</h1>"))  # arriba del título

    def test_d112_el_volver_sigue_con_un_invernadero_elegido(self):
        self.entrar(self.e.agronomo)
        self.assertIn(f'<a class="back" href="{reverse("produccion:ordenes")}">', self.pagina("produccion:bitacora", invernadero=self.e.invernadero.pk))

    def test_d112_la_pestana_de_la_ficha_del_invernadero_no_cambia(self):
        """Punto 5: la pestaña «Bitácora» de la ficha (`_bitacora_listado.html`) no lleva «volver»: el enlace es de la página, no del parcial."""
        for cuenta in (self.e.agronomo, self.gerente):
            self.assertNotIn('class="back"', registrantes.pestana_de_bitacora(cuenta, self.e.invernadero))

    def test_d112_la_respuesta_de_htmx_no_lleva_el_volver(self):
        """El filtro de la bitácora con HTMX devuelve solo los resultados (D-109 punto 2): sin «volver»."""
        self.entrar(self.e.agronomo)
        parcial = self.client.get(reverse("produccion:bitacora"), {"invernadero": self.e.invernadero.pk}, HTTP_HX_REQUEST="true").content.decode()
        self.assertNotIn('class="back"', parcial)
