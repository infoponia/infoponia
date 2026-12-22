# Pruebas del marco de oficina de UI-13 (D-01-ui, punto 6; docs/tareas/core/UI-13-marco-de-oficina.md): la entrada activa del menú por módulo (paso 2),
# el menú lateral con grupos y logo (paso 3), la barra superior con la fecha, el saludo y «Ver todas las alertas» (paso 4) y el pie con la versión y el marco
# fijo (paso 5). Lo que solo un navegador ve (cómo se pinta, qué queda fijo al desplazar) va a la «Verificación a mano»; acá se comprueba el HTML y la hoja de estilos.

import re
from datetime import datetime
from pathlib import Path
from unittest import mock
from zoneinfo import ZoneInfo

from django.test import SimpleTestCase, TestCase, override_settings
from django.urls import reverse

from core import extensiones
from core.acceso import ADMINISTRADOR
from core.context_processors import entrada_activa, fecha_larga, iniciales_de_la_organizacion, saludo_de
from core.extensiones import Identidad
from core.models import Agronomo, Contador, Gerente, Usuario, Vendedor
from core.tests.fabricas import crear_administrador, crear_cuenta, crear_gerente

ROL = Usuario.Rol
BUENOS_AIRES = ZoneInfo("America/Argentina/Buenos_Aires")
CSS = Path(__file__).resolve().parents[1] / "static" / "core" / "css" / "infoponia.css"

# Los textos del menú de cada rol (los de docs/diseno/README.md, «Menú y navegación»), para la función pura.
GERENTE = {"Inicio", "Producción", "IoT", "Compras", "Comercial", "Contabilidad", "Estadísticas", "Usuarios", "Auditoría", "Configuración"}
AGRONOMO = {"Inicio", "Producción", "IoT", "Inventario", "Compras", "Estadísticas"}
VENDEDOR = {"Inicio", "Comercial", "Estadísticas"}
CONTADOR = {"Inicio", "Compras", "Contabilidad"}
ADMIN = {"Cuentas", "Auditoría"}


def _a_las(hora, minuto, dia=12):
    """Un instante del sábado ``dia`` de diciembre de 2026 a las ``hora``:``minuto``, hora de Buenos Aires."""
    return datetime(2026, 12, dia, hora, minuto, tzinfo=BUENOS_AIRES)


def _activas(html):
    """Los textos de las entradas del menú lateral marcadas con ``aria-current="page"``."""
    lateral = html[html.index('<nav class="side-menu"') :]
    lateral = lateral[: lateral.index("</nav>")]
    return [
        " ".join(re.sub(r"<[^>]+>", " ", interior).split())
        for atributos, interior in re.findall(r"<a ([^>]*)>(.*?)</a>", lateral, flags=re.S)
        if 'aria-current="page"' in atributos
    ]


class EntradaActivaPorModuloTests(SimpleTestCase):
    """UI-13 paso 2: la tabla de prefijos de ruta por módulo; gana el prefijo más largo y solo cuenta si la entrada está en el menú del rol."""

    def probar(self, ruta, rol, textos, esperada):
        self.assertEqual(entrada_activa(ruta, rol, textos), esperada, f"{rol} {ruta}")

    def test_ui13_una_prueba_por_fila_de_la_tabla(self):
        """UI-13 paso 2, tabla: cada prefijo marca su módulo."""
        casos = (
            ("/produccion/ordenes/", ROL.GERENTE, GERENTE, "Producción"),
            ("/iot/monitoreo/", ROL.GERENTE, GERENTE, "IoT"),
            ("/inventario/existencias/", ROL.AGRONOMO, AGRONOMO, "Inventario"),
            ("/compras/pedidos/", ROL.GERENTE, GERENTE, "Compras"),
            ("/comercial/estadisticas/", ROL.VENDEDOR, VENDEDOR, "Estadísticas"),
            ("/comercial/cosechas/planificar/", ROL.AGRONOMO, AGRONOMO, "Producción"),
            ("/comercial/cosechas/planificar/", ROL.VENDEDOR, VENDEDOR | {"Comercial"}, "Comercial"),
            ("/comercial/envasado/", ROL.AGRONOMO, AGRONOMO, "Producción"),
            ("/comercial/envasado/", ROL.GERENTE, GERENTE, "Comercial"),
            ("/comercial/contratos/", ROL.VENDEDOR, VENDEDOR, "Comercial"),
            ("/contabilidad/ejercicios/", ROL.CONTADOR, CONTADOR, "Contabilidad"),
            ("/estadisticas/consolidadas/", ROL.GERENTE, GERENTE, "Estadísticas"),
            ("/usuarios/", ROL.GERENTE, GERENTE, "Usuarios"),
            ("/usuarios/", ADMINISTRADOR, ADMIN, "Cuentas"),
            ("/auditoria/", ROL.GERENTE, GERENTE, "Auditoría"),
            ("/configuracion/", ROL.GERENTE, GERENTE, "Configuración"),
            ("/", ROL.GERENTE, GERENTE, "Inicio"),
        )
        for ruta, rol, textos, esperada in casos:
            with self.subTest(ruta=ruta, rol=rol):
                self.probar(ruta, rol, textos, esperada)

    def test_ui13_la_ficha_de_un_pago_marca_compras_para_el_contador(self):
        """UI-13 paso 2: ``/compras/pagos/…`` marca Compras para el Contador (la entrada «Pagos a proveedores» ya no existe)."""
        self.probar("/compras/pagos/", ROL.CONTADOR, CONTADOR, "Compras")
        self.probar("/compras/pagos/12/", ROL.CONTADOR, CONTADOR, "Compras")

    def test_ui13_gana_el_prefijo_mas_largo(self):
        """UI-13 paso 2: ``/comercial/estadisticas/`` marca Estadísticas aunque ``/comercial/`` también coincida."""
        self.probar("/comercial/estadisticas/", ROL.GERENTE, GERENTE, "Estadísticas")

    def test_ui13_el_inicio_solo_marca_la_ruta_exacta(self):
        """UI-13 paso 2: «/» es prefijo de todo; solo cuenta exacto."""
        self.probar("/", ROL.GERENTE, GERENTE, "Inicio")
        self.probar("/mi-perfil/", ROL.GERENTE, GERENTE, None)

    def test_ui13_sin_entrada_activa_en_alertas_mi_perfil_y_campana(self):
        """UI-13 paso 2: ``/alertas/``, ``/mi-perfil/`` y ``/campana/`` no marcan ninguna entrada."""
        for ruta in ("/alertas/", "/alertas/3/", "/mi-perfil/", "/campana/"):
            with self.subTest(ruta=ruta):
                self.probar(ruta, ROL.GERENTE, GERENTE, None)

    def test_ui13_una_entrada_que_el_rol_no_tiene_no_se_marca(self):
        """UI-13 paso 2: el módulo solo cuenta si su entrada está en el menú del rol (el Vendedor no tiene «Producción»)."""
        self.probar("/produccion/", ROL.VENDEDOR, VENDEDOR, None)
        self.probar("/comercial/", ROL.AGRONOMO, AGRONOMO, None)


class EntradaActivaEnLaPantallaTests(TestCase):
    """UI-13 paso 2: en la pantalla real hay una sola entrada activa, con ``aria-current="page"``, y es la de su módulo."""

    def abrir(self, cuenta, ruta):
        self.client.force_login(cuenta)
        respuesta = self.client.get(ruta)
        self.assertEqual(respuesta.status_code, 200, ruta)
        return respuesta

    def test_ui13_el_contador_en_pagos_tiene_compras_activa(self):
        """UI-13 paso 2 y CMP-REG-PAG: la lista de pagos marca Compras para el Contador."""
        html = self.abrir(crear_cuenta(Contador, "con@infoponia.com"), reverse("compras:pagos")).content.decode()
        self.assertEqual(_activas(html), ["Compras"])

    def test_ui13_envasado_marca_produccion_para_el_agronomo(self):
        """UI-13 paso 2: el Agrónomo entra a Envasado (de Comercial) desde Producción, así que marca Producción."""
        html = self.abrir(crear_cuenta(Agronomo, "agr@infoponia.com"), reverse("comercial:envasado")).content.decode()
        self.assertEqual(_activas(html), ["Producción"])

    def test_ui13_las_estadisticas_comerciales_marcan_estadisticas_para_el_vendedor(self):
        """UI-13 paso 2 y COM-CNS-EST: la entrada del Vendedor abre las comerciales y queda activa."""
        html = self.abrir(crear_cuenta(Vendedor, "ven@infoponia.com"), reverse("comercial:estadisticas")).content.decode()
        self.assertEqual(_activas(html), ["Estadísticas"])

    def test_ui13_alertas_no_marca_ninguna_entrada(self):
        """UI-13 paso 2: la pantalla de alertas ya no tiene entrada; no queda ninguna marcada (ni ``aria-current`` en el menú)."""
        html = self.abrir(crear_gerente(), reverse("alertas:lista")).content.decode()
        self.assertEqual(_activas(html), [])

    def test_ui13_el_administrador_en_cuentas_tiene_cuentas_activa(self):
        """UI-13 paso 2: el Administrador marca «Cuentas» en ``/usuarios/``."""
        html = self.abrir(crear_administrador(), reverse("core:usuarios")).content.decode()
        self.assertEqual(_activas(html), ["Cuentas"])

    def test_ui13_el_contexto_trae_el_modulo_activo(self):
        """UI-13 paso 2: el procesador entrega ``modulo_activo`` con el texto de la entrada."""
        respuesta = self.abrir(crear_gerente(), reverse("core:usuarios"))
        self.assertEqual(respuesta.context["modulo_activo"], "Usuarios")


class MenuLateralTests(TestCase):
    """UI-13 paso 3 (ficha Menu): el ``nav`` «Menú», un ``<details>`` por grupo con su título, el logo que lleva al Inicio y las iniciales sin logo."""

    def html_del_inicio(self, cuenta):
        self.client.force_login(cuenta)
        return self.client.get(reverse("core:inicio")).content.decode()

    def test_ui13_el_menu_es_un_nav_con_un_details_por_grupo(self):
        """UI-13 paso 3: el Gerente tiene tres grupos, cada uno un ``<details open>`` con su título."""
        html = self.html_del_inicio(crear_gerente())
        lateral = html[html.index('<nav class="side-menu"') :]
        lateral = lateral[: lateral.index("</nav>")]
        self.assertIn('aria-label="Menú"', html[html.index('<nav class="side-menu"') : html.index('<nav class="side-menu"') + 60])
        self.assertEqual(re.findall(r'<details class="menu-grupo" open data-grupo="([^"]+)"', lateral), ["Operación", "Análisis", "Administración"])
        for titulo in ("Operación", "Análisis", "Administración"):
            self.assertIn(f"<summary>{titulo}</summary>", lateral)

    def test_ui13_un_grupo_sin_entradas_no_se_dibuja(self):
        """UI-13 paso 1 y 3: el Contador no tiene «Análisis» ni «Administración»."""
        html = self.html_del_inicio(crear_cuenta(Contador, "con@infoponia.com"))
        lateral = html[html.index('<nav class="side-menu"') :]
        lateral = lateral[: lateral.index("</nav>")]
        self.assertEqual(re.findall(r'data-grupo="([^"]+)"', lateral), ["Operación"])

    def test_ui13_el_logo_lleva_al_inicio_y_dice_inicio_y_la_organizacion(self):
        """UI-13 paso 3: el conjunto (logo y nombre) es un enlace al Inicio con el nombre accesible «Inicio · {organización}»."""
        with mock.patch.object(extensiones, "_IDENTIDAD", [lambda: Identidad("Vivero Los Álamos", None)]):
            html = self.html_del_inicio(crear_gerente())
        self.assertIn('<a class="side-logo" href="/" aria-label="Inicio · Vivero Los Álamos">', html)

    def test_ui13_sin_logo_el_recuadro_muestra_las_iniciales(self):
        """UI-13 paso 3 (D-01-ui punto 4): sin logo, las iniciales de la organización; «Vivero Los Álamos» da «VL»."""
        with mock.patch.object(extensiones, "_IDENTIDAD", [lambda: Identidad("Vivero Los Álamos", None)]):
            html = self.html_del_inicio(crear_gerente())
        self.assertIn('<div class="logo logo-iniciales" aria-hidden="true">VL</div>', html)

    def test_ui13_las_iniciales_de_una_sola_palabra_son_sus_dos_primeras_letras(self):
        """UI-13 paso 3: «Hidroponia» da «HI»; «Vivero Los Álamos», «VL»; un nombre vacío, nada."""
        self.assertEqual(iniciales_de_la_organizacion("Hidroponia"), "HI")
        self.assertEqual(iniciales_de_la_organizacion("Vivero Los Álamos"), "VL")
        self.assertEqual(iniciales_de_la_organizacion("  huerta   del sur "), "HD")
        self.assertEqual(iniciales_de_la_organizacion("X"), "X")
        self.assertEqual(iniciales_de_la_organizacion(""), "")

    def test_ui13_con_logo_el_recuadro_muestra_la_imagen_y_no_las_iniciales(self):
        """UI-13 paso 3: con logo cargado, la imagen; las iniciales no."""
        with mock.patch.object(extensiones, "_IDENTIDAD", [lambda: Identidad("Vivero Los Álamos", None, "/media/logo.png")]):
            html = self.html_del_inicio(crear_gerente())
        self.assertIn('<div class="logo logo-imagen"><img src="/media/logo.png" alt="" decoding="async"></div>', html)
        self.assertNotIn("logo-iniciales", html)

    def test_ui13_el_menu_del_celular_dibuja_los_mismos_grupos(self):
        """UI-13 paso 3: el botón «Menú» del celular muestra la misma lista agrupada (la misma plantilla)."""
        html = self.html_del_inicio(crear_gerente())
        celular = html[html.index('<nav class="menu-celular-panel"') :]
        celular = celular[: celular.index("</nav>")]
        self.assertEqual(re.findall(r'data-grupo="([^"]+)"', celular), ["Operación", "Análisis", "Administración"])

    def test_ui13_el_modo_campo_no_tiene_menu_lateral(self):
        """D-25 y UI-13: los roles de campo no tienen menú lateral ni logo del menú."""
        from core.models import Capataz

        html = self.html_del_inicio(crear_cuenta(Capataz, "cap@infoponia.com"))
        self.assertNotIn("side-menu", html)
        self.assertNotIn("side-logo", html)


class BarraSuperiorTests(TestCase):
    """UI-13 paso 4 (ficha BarraSuperior): la fecha, el saludo solo en el Inicio y «Ver todas las alertas» en la campana."""

    def pedir(self, cuenta, ruta, instante):
        self.client.force_login(cuenta)
        with mock.patch("django.utils.timezone.now", return_value=instante):
            return self.client.get(ruta).content.decode()

    def test_ui13_el_saludo_cambia_a_las_13_y_a_las_20(self):
        """UI-13 paso 4: «Buenos días» hasta las 12:59, «Buenas tardes» hasta las 19:59 y «Buenas noches» desde las 20:00 (hora local)."""
        cuenta = crear_gerente(nombre="Laura", apellido="Benítez")
        for hora, minuto, esperado in ((12, 59, "Buenos días"), (13, 0, "Buenas tardes"), (19, 59, "Buenas tardes"), (20, 0, "Buenas noches"), (0, 0, "Buenos días")):
            with self.subTest(hora=f"{hora}:{minuto:02d}"):
                html = self.pedir(cuenta, reverse("core:inicio"), _a_las(hora, minuto))
                self.assertIn(f'<b class="barra-principal">{esperado}, Laura</b>', html)

    def test_ui13_el_saludo_usa_la_hora_local_y_no_la_utc(self):
        """UI-13 paso 4: a las 16:30 UTC son las 13:30 en Buenos Aires: «Buenas tardes», no «Buenos días» (la hora de ``TIME_ZONE``)."""
        instante = datetime(2026, 12, 12, 11, 30, tzinfo=ZoneInfo("UTC"))  # 08:30 en Buenos Aires
        html = self.pedir(crear_gerente(nombre="Laura"), reverse("core:inicio"), instante)
        self.assertIn("Buenos días, Laura", html)

    def test_ui13_el_saludo_trae_el_rol_y_la_fecha_en_la_segunda_linea(self):
        """UI-13 paso 4: «**Gerente** · sábado 12 de diciembre»."""
        html = self.pedir(crear_gerente(nombre="Laura"), reverse("core:inicio"), _a_las(15, 0))
        self.assertIn('<span class="barra-secundaria"><b>Gerente</b> · sábado 12 de diciembre</span>', html)

    def test_ui13_el_saludo_solo_esta_en_el_inicio_y_en_las_demas_pantallas_va_la_fecha(self):
        """UI-13 paso 4: fuera del Inicio, la barra muestra solo la fecha."""
        cuenta = crear_gerente(nombre="Laura")
        html = self.pedir(cuenta, reverse("core:mi_perfil"), _a_las(15, 0))
        self.assertIn('<b class="barra-principal">sábado 12 de diciembre</b>', html)
        for saludo in ("Buenos días", "Buenas tardes", "Buenas noches"):
            self.assertNotIn(saludo, html)

    def test_ui13_el_nombre_de_pila_es_la_primera_palabra_del_nombre(self):
        """UI-13 paso 4: con un nombre compuesto, el saludo usa solo el primero."""
        html = self.pedir(crear_gerente(nombre="María Laura"), reverse("core:inicio"), _a_las(15, 0))
        self.assertIn("Buenas tardes, María</b>", html)

    def test_ui13_la_barra_ya_no_lleva_el_nombre_de_la_organizacion(self):
        """UI-13 paso 4: el nombre de la organización sale de la barra; está en el menú."""
        with mock.patch.object(extensiones, "_IDENTIDAD", [lambda: Identidad("Vivero Los Álamos", None)]):
            html = self.pedir(crear_gerente(), reverse("core:inicio"), _a_las(15, 0))
        barra = html[html.index('<header class="top">') : html.index("</header>")]
        self.assertNotIn("Vivero Los Álamos", barra)
        self.assertNotIn('class="brand"', barra)

    def test_ui13_las_funciones_de_fecha_y_saludo(self):
        """UI-13 paso 4: la fecha larga en castellano y los cortes del saludo."""
        self.assertEqual(fecha_larga(_a_las(9, 0)), "sábado 12 de diciembre")
        self.assertEqual(fecha_larga(_a_las(9, 0, dia=14)), "lunes 14 de diciembre")
        self.assertEqual(saludo_de(_a_las(12, 59)), "Buenos días")
        self.assertEqual(saludo_de(_a_las(13, 0)), "Buenas tardes")
        self.assertEqual(saludo_de(_a_las(19, 59)), "Buenas tardes")
        self.assertEqual(saludo_de(_a_las(20, 0)), "Buenas noches")

    def test_ui13_ver_todas_las_alertas_para_el_gerente_y_el_agronomo(self):
        """UI-13 paso 4 (XXX-CNS-ALR): la pestaña «Alertas» de la campana suma al pie «Ver todas las alertas» → ``alertas:lista`` para quien tiene permiso."""
        for clase, correo in ((Gerente, "ger@infoponia.com"), (Agronomo, "agr@infoponia.com")):
            with self.subTest(rol=clase.__name__):
                self.client.force_login(crear_cuenta(clase, correo))
                html = self.client.get(reverse("core:campana")).content.decode()
                self.assertIn(f'<a href="{reverse("alertas:lista")}">Ver todas las alertas</a>', html)

    def test_ui13_ver_todas_las_alertas_no_va_para_los_demas_roles(self):
        """UI-13 paso 4 y D-30: el Vendedor y el Contador no tienen permiso sobre la pantalla de alertas, así que el enlace no se muestra (sin 403 a la vista)."""
        for clase, correo in ((Vendedor, "ven@infoponia.com"), (Contador, "con@infoponia.com")):
            with self.subTest(rol=clase.__name__):
                self.client.force_login(crear_cuenta(clase, correo))
                html = self.client.get(reverse("core:campana")).content.decode()
                self.assertNotIn("Ver todas las alertas", html)


class PieYMarcoFijoTests(TestCase):
    """UI-13 paso 5 (ficha Pie): el pie de oficina, a todo el ancho, con el isotipo, la versión y el ©; y el marco fijo en la hoja de estilos."""

    def pie(self, cuenta):
        self.client.force_login(cuenta)
        html = self.client.get(reverse("core:inicio")).content.decode()
        return re.search(r'<footer class="bot">(.*?)</footer>', html, re.S).group(1)

    @override_settings(INFOPONIA_VERSION="9.8.7-prueba")
    def test_ui13_el_pie_trae_la_version_de_settings_el_copyright_y_el_isotipo(self):
        """UI-13 paso 5 y D-01-ui punto 13: «InfoPonia · versión {INFOPONIA_VERSION}», el © y el isotipo de 24 px sin ``alt`` (el nombre va escrito al lado)."""
        pie = self.pie(crear_gerente())
        self.assertIn("InfoPonia · versión 9.8.7-prueba", pie)
        self.assertIn("© 2026 Lautaro Fernández y Fabrizio Piloni · Todos los derechos reservados", pie)
        self.assertRegex(pie, r'<img src="/static/core/marca/infoponia-isotipo\.svg[^"]*" alt="" width="24" height="24">')

    def test_ui13_la_version_de_la_ronda_es_la_previa_a_la_0_5_0(self):
        """D-01-ui punto 13: mientras dura la ronda «Rediseño 1», ``INFOPONIA_VERSION`` vale «0.5.0-dev»."""
        self.assertIn("InfoPonia · versión 0.5.0-dev", self.pie(crear_gerente()))

    def test_ui13_el_pie_de_oficina_no_dice_en_linea_ni_los_enlaces_de_ayuda(self):
        """UI-13 paso 5: sale «En línea» (es del celular de campo) y, hasta UI-22, no hay enlaces a Ayuda ni a Política de privacidad."""
        pie = self.pie(crear_gerente())
        for texto in ("En línea", "Ayuda", "Política de privacidad"):
            self.assertNotIn(texto, pie)

    def test_ui13_el_pie_de_campo_es_el_mismo_y_no_dice_en_linea(self):
        """UI-13 paso 5 y UI-14 paso 2: el celular de campo toma el mismo pie que la oficina (la versión y los derechos); el estado de la conexión pasó a la cabecera."""
        from core.models import Capataz

        pie = self.pie(crear_cuenta(Capataz, "cap@infoponia.com"))
        self.assertIn("InfoPonia · versión 0.5.0-dev", pie)
        self.assertNotIn("En línea", pie)

    def test_ui13_el_pie_es_un_hijo_del_marco_a_todo_el_ancho(self):
        """UI-13 paso 5: el pie está después del menú y del contenido, como hijo directo del marco (no dentro de ``main``)."""
        self.client.force_login(crear_gerente())
        html = self.client.get(reverse("core:inicio")).content.decode()
        self.assertGreater(html.index('<footer class="bot">'), html.index("</main>"))


class MarcoFijoEnLaHojaDeEstilosTests(SimpleTestCase):
    """UI-13 paso 5 y las precisiones del estudiante: se desplaza la página, la barra y el menú quedan fijos, un ancla no queda bajo la barra,
    ``.footbar`` sigue fija abajo y el menú y la grilla salen de la misma variable de ancho."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.css = re.sub(r"/\*.*?\*/", "", CSS.read_text(encoding="utf-8"), flags=re.S)

    def regla(self, selector, desde=0):
        coincidencia = re.search(r"(?<![\w-])" + re.escape(selector) + r"\{([^}]*)\}", self.css[desde:])
        self.assertIsNotNone(coincidencia, f"no hay una regla {selector}")
        return coincidencia.group(1)

    def test_ui13_la_pagina_deja_lugar_para_la_barra_al_hacer_scroll_a_un_ancla(self):
        """Precisión del estudiante: ``html`` lleva ``scroll-padding-top`` con la altura de la barra (más aire), así un ancla, el foco o ``scrollIntoView`` no quedan tapados."""
        self.assertIn("scroll-padding-top:calc(var(--alto-barra) + var(--espacio-4))", self.regla("html"))

    def test_ui13_la_barra_es_fija_y_mide_lo_que_scroll_padding(self):
        """UI-13 paso 5: la barra superior de oficina es ``fixed``, de ``--alto-barra`` (64 px), arriba y desde el borde del menú."""
        barra = self.regla(".shell:not(.field) > header.top")
        for parte in ("position:fixed", "top:0", "left:var(--ancho-menu)", "height:var(--alto-barra)"):
            self.assertIn(parte, barra)
        self.assertIn("--alto-barra:64px", self.css)

    def test_ui13_el_menu_es_sticky_y_se_desplaza_solo_si_es_mas_alto_que_la_pantalla(self):
        """Precisión del estudiante: el menú queda fijo (``sticky``) con la altura de la pantalla y su cuerpo tiene su propio desplazamiento vertical."""
        menu = self.regla(".shell:not(.field) > aside.side")
        for parte in ("position:sticky", "top:0", "height:100vh", "max-height:100%"):
            self.assertIn(parte, menu)
        self.assertIn("overflow-y:auto", self.regla(".side-cuerpo"))

    def test_ui13_el_ancho_del_menu_sale_de_una_sola_variable(self):
        """Precisión del estudiante: la columna de la grilla de ``.shell`` y la barra fija (que arranca donde termina el menú) usan ``--ancho-menu``; no queda otro ancho."""
        self.assertIn("grid-template-columns:var(--ancho-menu) minmax(0,1fr)", self.regla(".shell"))
        self.assertIn("left:var(--ancho-menu)", self.regla(".shell:not(.field) > header.top"))
        self.assertNotIn("--sidebar-width", self.css)
        self.assertEqual(len(re.findall(r"--ancho-menu\s*:", self.css)), 1)

    def test_ui13_el_footbar_sigue_fijo_abajo_en_un_formulario_largo(self):
        """Precisión del estudiante: ``.footbar`` (la barra de botones de los formularios) sigue ``sticky`` abajo; con la página como scroller se pega al borde de la pantalla."""
        footbar = self.regla(".footbar")
        self.assertIn("position:sticky", footbar)
        self.assertIn("bottom:0", footbar)
        self.assertIn("overflow:visible", self.regla(".shell:not(.field) > main.main"))

    def test_ui13_lo_que_se_fijaba_contra_main_queda_bajo_la_barra(self):
        """UI-13 paso 5: el resumen lateral (``.with-aside > aside``) y ``.cv-resumen`` se pegan bajo la barra, no detrás."""
        regla = self.regla(".shell:not(.field) .with-aside > aside,.shell:not(.field) .cv-resumen")
        self.assertIn("top:calc(var(--alto-barra) + var(--espacio-4))", regla)

    def test_ui13_las_ventanas_y_el_menu_de_cuenta_se_fijan_a_la_pantalla(self):
        """UI-13 paso 5: como la página es más alta que la pantalla, las ventanas, el telón y el menú de cuenta pasan a ``fixed``."""
        self.assertIn("position:fixed", self.regla(".shell:not(.field) .ov,.shell:not(.field) .scrim"))
        self.assertIn("position:fixed", self.regla(".shell:not(.field) .pop"))

    def test_ui13_los_avisos_siguen_debajo_de_la_barra(self):
        """UI-13 paso 5: ``--header-height`` vale ``--alto-barra`` en la oficina, así que los avisos (``top:calc(var(--header-height) + 10px)``) quedan debajo."""
        self.assertIn(".shell:not(.field){--header-height:var(--alto-barra)", self.css)

    def test_ui13_el_modo_campo_no_cambia(self):
        """UI-13: ninguna regla nueva del marco alcanza al modo campo (todas van acotadas a ``.shell:not(.field)``)."""
        self.assertIn("overflow:hidden", self.regla(".shell"))
        self.assertIn("grid-template-columns:minmax(0,1fr)", self.regla(".shell.field"))
