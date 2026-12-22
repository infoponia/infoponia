# Pruebas de UI-14 (D-01-ui puntos 4, 6 y 14): el marco del celular de campo (Capataz, Técnico y Transportista), las pantallas sin sesión y los
# portales. Este archivo crece por paso. Paso 1: el punto de extensión ``registrar_invernaderos_de_cuenta`` (regla A4 de D-37) y el texto
# ``lugar_de_trabajo`` que arma el procesador de contexto ``marco`` solo en el modo campo. Se aíslan con registrantes de prueba: el registrante
# real de `maestros` se prueba en ``maestros/tests/test_invernaderos_de_cuenta.py``. Paso 2: la cabecera de campo (ficha CabeceraCampo), el estado de la
# conexión y el pie. Paso 3: el menú de la cuenta en campo. Pasos 4 y 5: las pantallas sin sesión y los portales (``FirmaYMarcaTests``, más abajo).

import re
from pathlib import Path
from unittest import mock

from django.conf import settings
from django.template import engines
from django.test import RequestFactory, TestCase
from django.urls import reverse

from core import extensiones
from core.context_processors import marco
from core.extensiones import DatoDeCuenta, Identidad
from core.tests.fabricas import crear_capataz, crear_gerente
from maestros.tests.fabricas import (
    ConGeoref,
    asignar_transportista,
    crear_capataz_activo,
    crear_invernadero,
    crear_tecnico,
    crear_transportista,
)

BASE = Path(settings.BASE_DIR)


def _pedido(cuenta):
    """Un pedido de la cuenta, como el que recibe el procesador de contexto."""
    pedido = RequestFactory().get("/")
    pedido.user = cuenta
    return pedido


class PuntoDeExtensionDeInvernaderosTests(TestCase):
    """``registrar_invernaderos_de_cuenta`` e ``invernaderos_de_cuenta`` (UI-14 paso 1): igual a ``registrar_asignaciones_de_cuenta``."""

    def test_ui14_sin_registrantes_no_hay_invernaderos(self):
        """Sin ningún registrante, lista vacía."""
        with mock.patch.object(extensiones, "_INVERNADEROS_DE_CUENTA", []):
            self.assertEqual(extensiones.invernaderos_de_cuenta(crear_capataz()), [])

    def test_ui14_junta_los_nombres_de_todos_los_registrantes_en_el_orden_de_registro(self):
        """Los de cada registrante van uno detrás de otro, en el orden en que se registraron."""
        with mock.patch.object(extensiones, "_INVERNADEROS_DE_CUENTA", []):
            extensiones.registrar_invernaderos_de_cuenta(lambda cuenta: ["Norte"])
            extensiones.registrar_invernaderos_de_cuenta(lambda cuenta: ["Sur", "Este"])

            self.assertEqual(extensiones.invernaderos_de_cuenta(crear_capataz()), ["Norte", "Sur", "Este"])

    def test_ui14_registrar_dos_veces_la_misma_funcion_no_la_repite(self):
        """Idempotente: ``ready()`` puede correr más de una vez."""
        def registrante(cuenta):
            return ["Norte"]

        with mock.patch.object(extensiones, "_INVERNADEROS_DE_CUENTA", []):
            extensiones.registrar_invernaderos_de_cuenta(registrante)
            extensiones.registrar_invernaderos_de_cuenta(registrante)

            self.assertEqual(extensiones.invernaderos_de_cuenta(crear_capataz()), ["Norte"])


class LugarDeTrabajoTests(TestCase):
    """``lugar_de_trabajo`` del contexto del marco (UI-14 paso 1): uno, «Norte»; dos, «Norte y Sur»; más, «3 invernaderos»; ninguno, vacío."""

    def contexto(self, cuenta, nombres):
        """El contexto del marco con un solo registrante que devuelve ``nombres``; y las veces que se lo llamó."""
        llamadas = []

        def registrante(consultada):
            llamadas.append(consultada)
            return nombres

        with mock.patch.object(extensiones, "_INVERNADEROS_DE_CUENTA", [registrante]):
            return marco(_pedido(cuenta)), llamadas

    def test_ui14_con_uno_dice_su_nombre(self):
        """Un invernadero: su nombre."""
        contexto, _ = self.contexto(crear_capataz(), ["Norte"])
        self.assertEqual(contexto["lugar_de_trabajo"], "Norte")

    def test_ui14_con_dos_los_une_con_una_y(self):
        """Dos invernaderos: «Norte y Sur»."""
        contexto, _ = self.contexto(crear_capataz(), ["Norte", "Sur"])
        self.assertEqual(contexto["lugar_de_trabajo"], "Norte y Sur")

    def test_ui14_con_tres_o_mas_dice_cuantos_son(self):
        """Tres o más: «3 invernaderos», «4 invernaderos»; los nombres no entran en la cabecera."""
        capataz = crear_capataz()
        for nombres, esperado in ((["A", "B", "C"], "3 invernaderos"), (["A", "B", "C", "D"], "4 invernaderos")):
            with self.subTest(cantidad=len(nombres)):
                contexto, _ = self.contexto(capataz, nombres)
                self.assertEqual(contexto["lugar_de_trabajo"], esperado)

    def test_ui14_con_ninguno_queda_vacio_y_la_linea_no_muestra_el_invernadero(self):
        """Ninguno: texto vacío (la plantilla no escribe el invernadero)."""
        contexto, _ = self.contexto(crear_capataz(), [])
        self.assertEqual(contexto["lugar_de_trabajo"], "")

    def test_ui14_se_consulta_una_sola_vez_por_pedido(self):
        """Como la identidad (D-48): el resultado se guarda en el pedido y un segundo uso del procesador no vuelve a consultar."""
        llamadas = []

        def registrante(cuenta):
            llamadas.append(cuenta)
            return ["Norte"]

        pedido = _pedido(crear_capataz())
        with mock.patch.object(extensiones, "_INVERNADEROS_DE_CUENTA", [registrante]):
            primero, segundo = marco(pedido), marco(pedido)

        self.assertEqual(len(llamadas), 1)
        self.assertEqual(primero["lugar_de_trabajo"], segundo["lugar_de_trabajo"])

    def test_ui14_un_rol_de_oficina_no_consulta_nada_ni_recibe_el_dato(self):
        """El Gerente no está en el modo campo: el registrante no se llama y el contexto no trae ``lugar_de_trabajo``."""
        contexto, llamadas = self.contexto(crear_gerente(), ["Norte"])

        self.assertEqual(llamadas, [])
        self.assertNotIn("lugar_de_trabajo", contexto)


class DatoDeCuentaConMarcaTests(TestCase):
    """``DatoDeCuenta`` suma una ``marca`` opcional (UI-14, a pedido del estudiante el 21/12/2026): sin ella, todo sigue igual."""

    def test_ui14_la_marca_es_opcional_y_vale_vacio(self):
        """Las llamadas con tres valores, que son las de los demás registrantes, siguen funcionando."""
        dato = DatoDeCuenta("Vehículo", "AB 123 CD", "")
        self.assertEqual(dato.marca, "")
        self.assertEqual(dato, DatoDeCuenta("Vehículo", "AB 123 CD", "", ""))


def _cabecera(html):
    """El HTML de la cabecera de campo (``<header class="top cabecera-campo">``), o ``None`` si la página no la tiene."""
    coincidencia = re.search(r'<header class="top cabecera-campo">(.*?)</header>', html, re.S)
    return coincidencia.group(1) if coincidencia else None


def _css():
    return (BASE / "core/static/core/css/infoponia.css").read_text(encoding="utf-8")


def _regla(css, selector):
    """El cuerpo de la primera regla ``selector{...}`` de la hoja."""
    coincidencia = re.search(r"(?:^|[}/])\s*" + re.escape(selector) + r"\{([^}]*)\}", css)
    assert coincidencia, f"no hay una regla {selector}"
    return coincidencia.group(1)


class CabeceraDeCampoTests(ConGeoref, TestCase):
    """Paso 2 (ficha CabeceraCampo): la cabecera del celular de campo con la organización, la fecha, el invernadero y el estado de la conexión."""

    def pagina(self, cuenta, url=None):
        self.client.force_login(cuenta)
        return self.client.get(url or reverse("core:inicio")).content.decode()

    def test_ui14_el_capataz_ve_la_organizacion_la_fecha_el_invernadero_y_en_linea(self):
        """UI-14 paso 2: primera línea con la organización, la campana y el avatar; segunda con la fecha, «Norte» y «En línea»; sin menú lateral ni «Menú»."""
        capataz = crear_capataz_activo()
        crear_invernadero("Norte", capataz=capataz)
        self.client.force_login(capataz)
        respuesta = self.client.get(reverse("core:inicio"))
        html = respuesta.content.decode()
        cabecera = _cabecera(html)

        self.assertIsNotNone(cabecera)
        self.assertIn(respuesta.context["nombre_organizacion"], cabecera)
        self.assertIn('id="campana-boton"', cabecera)
        self.assertIn("data-menu-cuenta", cabecera)
        self.assertIn(f'<span class="l2-texto">{respuesta.context["fecha_larga"]} · Norte</span>', cabecera)
        self.assertRegex(cabecera, r'(?s)<span class="conexion" role="status" data-conexion>.*En línea')
        self.assertNotIn('<aside class="side">', html)
        self.assertNotIn("menu-celular", html)
        self.assertNotIn("<span>Menú</span>", html)

    def test_ui14_el_estado_de_conexion_es_un_status_con_los_dos_iconos_y_el_de_sin_conexion_oculto(self):
        """UI-14 paso 2: ``role="status"`` (el cambio se anuncia); el servidor dibuja «En línea» con su ícono y deja listo, oculto, el de «Sin conexión»."""
        cabecera = _cabecera(self.pagina(crear_capataz_activo()))

        self.assertIn('role="status" data-conexion', cabecera)
        self.assertRegex(cabecera, r"<span data-conexion-icono-en-linea><svg")
        self.assertRegex(cabecera, r"<span data-conexion-icono-sin-conexion hidden><svg")
        self.assertIn('<span data-conexion-texto>En línea</span>', cabecera)
        self.assertNotIn("Sin conexión", cabecera)

    def test_ui14_el_tecnico_y_el_transportista_ven_su_invernadero(self):
        """UI-14 paso 2: cada rol de campo, el suyo (el Transportista, por su fila)."""
        tecnico, transportista = crear_tecnico(), crear_transportista()
        crear_invernadero("Norte", tecnico=tecnico)
        asignar_transportista(transportista, crear_invernadero("Sur"))
        for cuenta, nombre in ((tecnico, "Norte"), (transportista, "Sur")):
            with self.subTest(rol=cuenta.rol):
                self.assertIn(f" · {nombre}</span>", _cabecera(self.pagina(cuenta)))

    def test_ui14_con_dos_invernaderos_dice_los_dos_y_con_tres_dice_cuantos_son(self):
        """UI-14 paso 2: «Norte y Sur»; con tres, «3 invernaderos»."""
        capataz = crear_capataz_activo()
        crear_invernadero("Norte", capataz=capataz)
        crear_invernadero("Sur", capataz=capataz)
        self.assertIn(" · Norte y Sur</span>", _cabecera(self.pagina(capataz)))

        crear_invernadero("Este", capataz=capataz)
        self.assertIn(" · 3 invernaderos</span>", _cabecera(self.pagina(capataz)))

    def test_ui14_sin_invernadero_o_con_uno_inactivo_la_linea_solo_trae_la_fecha(self):
        """UI-14 paso 2 y decisión del estudiante: un invernadero inactivo no se muestra para ningún rol; sin ninguno, la línea no lo nombra."""
        capataz = crear_capataz_activo()
        crear_invernadero("Viejo", capataz=capataz, activo=False)

        cabecera = _cabecera(self.pagina(capataz))

        self.assertNotIn("Viejo", cabecera)
        self.assertRegex(cabecera, r'<span class="l2-texto">[^<·]*</span>')

    def test_ui14_el_logo_es_la_imagen_si_hay_y_las_iniciales_si_no(self):
        """UI-14 paso 2: el recuadro del logo usa ``_logo.html`` (UI-13): las iniciales sin logo y la imagen con logo."""
        capataz = crear_capataz_activo()
        with mock.patch.object(extensiones, "_IDENTIDAD", [lambda: Identidad("Vivero Los Álamos", "", None)]):
            sin_logo = _cabecera(self.pagina(capataz))
        with mock.patch.object(extensiones, "_IDENTIDAD", [lambda: Identidad("Vivero Los Álamos", "", "/media/logos/l.webp")]):
            con_logo = _cabecera(self.pagina(capataz))

        self.assertIn('<div class="logo logo-iniciales" aria-hidden="true">VL</div>', sin_logo)
        self.assertIn('<div class="logo logo-imagen"><img src="/media/logos/l.webp" alt="" decoding="async"></div>', con_logo)
        self.assertNotIn("logo-imagen", sin_logo)

    def test_ui14_un_rol_de_oficina_no_recibe_la_cabecera_de_campo(self):
        """UI-14 paso 2: el Gerente conserva la barra superior de oficina, sin conexión ni segunda línea."""
        html = self.pagina(crear_gerente())

        self.assertIsNone(_cabecera(html))
        self.assertNotIn("data-conexion", html)
        self.assertNotIn("cabecera-campo", html)
        self.assertIn('<aside class="side">', html)

    def test_ui14_el_pie_de_campo_trae_la_version_y_no_el_estado_de_conexion(self):
        """UI-14 paso 2: el pie es el de la oficina, en una columna; «En línea» salió de ahí."""
        pie = re.search(r'<footer class="bot">(.*?)</footer>', self.pagina(crear_capataz_activo()), re.S).group(1)

        self.assertIn(f"InfoPonia · versión {settings.INFOPONIA_VERSION}", pie)
        self.assertNotIn("En línea", pie)

    def test_ui14_mi_perfil_en_campo_conserva_el_boton_volver_en_la_primera_linea(self):
        """UI-14 paso 2: el bloque ``boton_volver`` de Mi perfil sigue dentro de la cabecera de campo (antes de la organización)."""
        cabecera = _cabecera(self.pagina(crear_capataz_activo(), reverse("core:mi_perfil")))

        self.assertIn("back-btn", cabecera)
        self.assertLess(cabecera.index("back-btn"), cabecera.index('class="brand"'))


class CabeceraDeCampoEnLosEstaticosTests(TestCase):
    """Paso 2: lo que dice la hoja de estilos y el script (el cliente de Django no ve cómo se pinta ni corre JavaScript)."""

    def test_ui14_la_cabecera_usa_los_tokens_del_color_2_y_de_los_estados(self):
        """UI-14 paso 2 (ficha CabeceraCampo): fondo ``--org-marca``, esquina de hoja abajo, logo de 52 px, botones de 44 px, «En línea» en ``--estado-correcto`` y «Sin conexión» en ``--estado-critico``."""
        css = _css()
        cabecera = _regla(css, ".shell.field > header.cabecera-campo")
        self.assertIn("background:var(--org-marca)", cabecera)
        self.assertIn("border-radius:0 0 32px 6px", cabecera)
        self.assertIn("width:52px;height:52px", _regla(css, ".cabecera-campo .logo"))
        self.assertIn("min-width:var(--alto-toque-minimo)", _regla(css, ".cabecera-campo .icon-btn"))
        self.assertIn("height:var(--alto-toque-minimo)", _regla(css, ".cabecera-campo .acct"))
        self.assertIn("color:var(--estado-correcto)", _regla(css, ".cabecera-campo .conexion"))
        self.assertIn("color:var(--estado-critico)", _regla(css, ".cabecera-campo .conexion.sin"))

    def test_ui14_salio_el_pie_verde_y_el_punto_de_conexion(self):
        """UI-14 paso 2: el pie de campo es el componente Pie; la regla verde y el ``.sdot`` ya no están."""
        css = _css()
        self.assertNotIn(".sdot", css)
        self.assertNotIn(".field footer.bot", css)
        self.assertIn("flex-direction:column", _regla(css, ".shell.field > footer.bot"))

    def test_ui14_el_marco_de_campo_no_tiene_filas_fijas(self):
        """UI-14 paso 2: la cabecera y el pie crecen con su contenido; el contenido es lo que se desplaza."""
        self.assertRegex(_css(), r"\.shell\.field\{[^}]*grid-template-rows:auto minmax\(0,1fr\) auto")

    def test_ui14_el_script_escucha_online_y_offline_y_cambia_el_texto(self):
        """UI-14 paso 2: ``infoponia.js`` cambia «En línea» por «Sin conexión» con los eventos del navegador (sin JavaScript queda «En línea»)."""
        js = (BASE / "core/static/core/js/infoponia.js").read_text(encoding="utf-8")
        self.assertIn('window.addEventListener("online"', js)
        self.assertIn('window.addEventListener("offline"', js)
        self.assertIn('"Sin conexión"', js)
        self.assertIn("navigator.onLine", js)


class MenuDeLaCuentaEnCampoTests(ConGeoref, TestCase):
    """Paso 3: el menú de la cuenta (el ``pop``) del celular de campo trae «Inicio» y las secciones del rol."""

    def pop(self, cuenta):
        self.client.force_login(cuenta)
        html = self.client.get(reverse("core:inicio")).content.decode()
        return html[html.index('id="menu-cuenta"'):]

    def test_ui14_el_transportista_ve_mi_ruta_con_su_enlace_despues_de_inicio(self):
        """UI-14 paso 3: «Mi ruta» estaba registrada en ``menu_de`` pero no se veía; ahora está en el menú de la cuenta, arriba de «Cambiar de cuenta»."""
        pop = self.pop(crear_transportista())

        self.assertIn(f'<a class="pop-act" href="{reverse("comercial:ruta")}">', pop)
        self.assertIn("Mi ruta</a>", pop)
        self.assertLess(pop.index("Inicio</a>"), pop.index("Mi ruta</a>"))
        self.assertLess(pop.index("Mi ruta</a>"), pop.index("Cambiar de cuenta"))

    def test_ui14_el_capataz_y_el_tecnico_ven_solo_inicio(self):
        """UI-14 paso 3: sin entradas propias, solo el enlace fijo «Inicio» (a ``core:inicio``)."""
        for cuenta in (crear_capataz_activo(), crear_tecnico()):
            with self.subTest(rol=cuenta.rol):
                pop = self.pop(cuenta)
                self.assertIn(f'<a class="pop-act" href="{reverse("core:inicio")}"', pop)
                self.assertIn("Inicio</a>", pop)
                self.assertNotIn("Mi ruta", pop)

    def test_ui14_la_oficina_no_recibe_estas_entradas(self):
        """UI-14 paso 3: el Gerente tiene el menú lateral; su menú de la cuenta sigue con «Mi perfil» y «Cerrar sesión», sin «Inicio»."""
        pop = self.pop(crear_gerente())

        self.assertNotIn("Inicio</a>", pop)
        self.assertIn("Mi perfil</a>", pop)

    def test_ui14_cada_entrada_mide_44_px_como_minimo(self):
        """UI-14 paso 3: ``.pop-act`` mide ``--alto-toque-minimo`` y en campo 52 px."""
        css = _css()
        self.assertIn("min-height:var(--alto-toque-minimo)", _regla(css, ".pop-act"))
        self.assertIn("min-height:52px", _regla(css, ".field .acc-item,.field .pop-act"))


LEAFMARK = "M22 12h-4l-3 9L9 3l-3 9H2"  # el trazo del ícono ``leafmark`` (core/templatetags/iconos.py): el de antes, que ya no va en ningún marco externo


def _registrante(nombre="Vivero Los Álamos", logo=None):
    """Un registrante de identidad de prueba (``Identidad(nombre, color_principal, logo_url)``)."""
    return lambda: Identidad(nombre, "", logo)


def _compacto(html):
    """El HTML sin los espacios y saltos de línea entre etiquetas (``_logo.html`` deja uno tras su comentario)."""
    return re.sub(r">\s+<", "><", html)


class MarcaDeLasPantallasSinSesionTests(TestCase):
    """Paso 4: el ingreso y las demás pantallas sin sesión, con el logo de la organización, el color 4 y la firma de InfoPonia."""

    def pagina(self, url, **identidad):
        with mock.patch.object(extensiones, "_IDENTIDAD", [_registrante(**identidad)]):
            return _compacto(self.client.get(url).content.decode())

    def test_ui14_el_ingreso_sin_logo_muestra_las_iniciales_y_con_logo_la_imagen(self):
        """UI-14 paso 4 (D-01-ui punto 4): el recuadro blanco grande lleva las iniciales de la organización; con logo, la imagen."""
        url = reverse("core:iniciar_sesion")
        sin_logo = self.pagina(url)
        con_logo = self.pagina(url, logo="/media/logos/l.webp")

        self.assertIn('<div class="logo-org"><div class="logo logo-iniciales" aria-hidden="true">VL</div></div>', sin_logo)
        self.assertIn('<div class="logo-org"><div class="logo logo-imagen"><img src="/media/logos/l.webp" alt="" decoding="async"></div></div>', con_logo)
        self.assertNotIn("logo-imagen", sin_logo)
        self.assertNotIn(LEAFMARK, sin_logo + con_logo)

    def test_ui14_el_ingreso_dice_el_nombre_de_la_organizacion_y_ya_no_sistema_de_gestion(self):
        """UI-14 paso 4: el nombre va grande; sale «Sistema de gestión InfoPonia» de debajo del nombre, para no repetir la marca."""
        html = self.pagina(reverse("core:iniciar_sesion"))

        self.assertIn("<b>Vivero Los Álamos</b>", html)
        self.assertNotIn("Sistema de gestión InfoPonia", html)

    def test_ui14_la_firma_de_infoponia_esta_debajo_de_la_tarjeta_con_su_alt_y_la_version(self):
        """UI-14 paso 4: el logo de InfoPonia de 24 px de alto con ``alt="InfoPonia"``, y «versión X.Y.Z», centrados debajo de la tarjeta."""
        html = self.pagina(reverse("core:iniciar_sesion"))

        self.assertRegex(html, r'<img src="/static/core/marca/infoponia-logo\.svg\?v=\d+" alt="InfoPonia" height="24">')
        self.assertIn(f"<small>versión {settings.INFOPONIA_VERSION}</small>", html)
        self.assertGreater(html.index('class="firma-infoponia"'), html.index("</form>"))

    def test_ui14_todas_las_pantallas_sin_sesion_llevan_la_misma_marca_y_firma(self):
        """UI-14 paso 4: la marca está en la base, así que el ingreso, la recuperación y el 403 sin sesión la comparten."""
        for url in (reverse("core:iniciar_sesion"), reverse("core:recuperar_contrasena")):
            with self.subTest(url=url):
                html = self.pagina(url)
                self.assertIn('<div class="auth-brand">', html)
                self.assertIn('alt="InfoPonia"', html)

    def test_ui14_la_hoja_pinta_el_fondo_con_el_color_4_y_dimensiona_nombre_y_firma(self):
        """UI-14 paso 4: ``.auth`` usa ``--org-fondo``; el nombre mide 24 px y el logo de InfoPonia, 24 px de alto."""
        css = _css()
        self.assertIn("background:var(--org-fondo)", _regla(css, ".auth"))
        self.assertIn("font-size:24px", _regla(css, ".auth-brand b"))
        self.assertIn("height:24px", _regla(css, ".firma-infoponia img"))
        self.assertIn("font-size:12px", _regla(css, ".firma-infoponia small"))


class MarcaDeLosPortalesTests(TestCase):
    """Paso 5: los portales del cliente y del proveedor, con el mismo marco que el ingreso. Se arma la base con un contenido de prueba y los
    procesadores de contexto del sitio; las pantallas reales (con enlace válido) las recorre ``test_recorrido_ui14_campo_y_portales.py``."""

    PORTALES = (
        ("cliente", "comercial/cliente/base.html", "Su compra"),
        ("proveedor", "compras/proveedor/base.html", "Pedido de cotización"),
    )

    def portal(self, plantilla, **identidad):
        pedido = RequestFactory().get("/")
        codigo = "{% extends '" + plantilla + "' %}{% block contenido %}<p>Contenido de prueba</p>{% endblock %}"
        with mock.patch.object(extensiones, "_IDENTIDAD", [_registrante(**identidad)]):
            return _compacto(engines["django"].from_string(codigo).render({}, pedido))

    def test_ui14_cada_portal_muestra_las_iniciales_o_el_logo_el_nombre_el_subtitulo_y_la_firma(self):
        """UI-14 paso 5: sin logo, las iniciales; con logo, la imagen; nunca el ícono ``leafmark``. Nombre, subtítulo de hoy y firma al pie."""
        for nombre, plantilla, subtitulo in self.PORTALES:
            with self.subTest(portal=nombre):
                sin_logo = self.portal(plantilla)
                con_logo = self.portal(plantilla, logo="/media/logos/l.webp")

                self.assertIn('<div class="logo logo-iniciales" aria-hidden="true">VL</div>', sin_logo)
                self.assertIn('<div class="logo logo-imagen"><img src="/media/logos/l.webp" alt="" decoding="async"></div>', con_logo)
                for html in (sin_logo, con_logo):
                    self.assertIn("<b>Vivero Los Álamos</b>", html)
                    self.assertIn(f"<small>{subtitulo}</small>", html)
                    self.assertIn('alt="InfoPonia"', html)
                    self.assertIn(f"versión {settings.INFOPONIA_VERSION}", html)
                    self.assertNotIn(LEAFMARK, html)
                    self.assertGreater(html.index('class="firma-infoponia"'), html.index("Contenido de prueba"))

    def test_ui14_los_portales_siguen_con_el_fondo_de_marca_sin_tarjeta_angosta_ni_datos_de_sesion(self):
        """UI-14 paso 5 (D-65 punto 3 y D-88 punto 4): ``<div class="portal fondo-marca">``, sin la tarjeta de 420 px, sin menú, sin campana y sin avatar."""
        for nombre, plantilla, _ in self.PORTALES:
            with self.subTest(portal=nombre):
                html = self.portal(plantilla)

                self.assertIn('<div class="portal fondo-marca">', html)
                self.assertNotIn("auth-card", html)
                for de_sesion in ("campana-boton", "data-menu-cuenta", "menu-cuenta", "Cerrar sesión", '<aside class="side">'):
                    self.assertNotIn(de_sesion, html)

    def test_ui14_el_marco_de_los_portales_pasó_a_la_hoja_comun_y_las_de_cada_app_solo_traen_su_contenido(self):
        """UI-14 paso 5: ``.portal``, ``.portal-avisos`` y ``.portal-p`` están en ``infoponia.css``; ``comercial.css`` y ``compras.css`` ya no los definen
        (ni ``.portal-marca``) y conservan las reglas del contenido (``.portal-h``)."""
        comun = _css()
        self.assertRegex(comun, r"\.auth,\.portal\{[^}]*min-height:100vh")
        self.assertIn("max-width:880px", _regla(comun, ".portal-avisos"))
        self.assertIn("width:100%", _regla(comun, ".portal-p"))
        for ruta in ("comercial/static/comercial/css/comercial.css", "compras/static/compras/css/compras.css"):
            with self.subTest(ruta=ruta):
                css = (BASE / ruta).read_text(encoding="utf-8")
                for selector in (".portal{", ".portal-marca{", ".portal-avisos{", ".portal-p{"):
                    self.assertNotIn(selector, css)
                self.assertIn(".portal-h{", css)
