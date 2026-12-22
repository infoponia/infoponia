# Pruebas de la identidad de la organización (D-48, UI-01): ``core/identidad.py`` y el punto de extensión
# ``registrar_identidad_de_la_organizacion`` de ``core/extensiones.py``. Sin registrante, todo se ve como antes (nombre de
# ``NOMBRE_ORGANIZACION``, paleta del sistema); con uno, el nombre y el color principal salen de su ``Identidad``. El color
# solo se escribe en el marco si cumple ``#RRGGBB``. Cada prueba arma sus propios datos.

from unittest import mock

from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse

from core import colores as colores_
from core import extensiones, identidad, servicios
from core.extensiones import Identidad
from core.tests.fabricas import CLAVE, crear_gerente


def _registrante(nombre="Vivero Los Álamos", color="#336699"):
    """Registrante falso de la identidad: devuelve siempre la misma ``Identidad``."""
    return lambda: Identidad(nombre, color)


class IdentidadTests(TestCase):
    """D-48: nombre y color de la organización, con el valor por defecto de D-25 y D-47."""

    @override_settings(NOMBRE_ORGANIZACION="Vivero por defecto")
    def test_d48_sin_registrante_usa_nombre_organizacion(self):
        """D-48: sin registrante, el nombre sale de ``settings.NOMBRE_ORGANIZACION`` y no hay color."""
        with mock.patch.object(extensiones, "_IDENTIDAD", []):
            self.assertEqual(identidad.nombre_de_la_organizacion(), "Vivero por defecto")
            self.assertIsNone(identidad.color_principal())

    def test_d48_con_registrante_usa_su_nombre_y_su_color(self):
        """D-48: con un registrante, la identidad registrada manda sobre la configuración."""
        with mock.patch.object(extensiones, "_IDENTIDAD", [_registrante()]):
            self.assertEqual(identidad.nombre_de_la_organizacion(), "Vivero Los Álamos")
            self.assertEqual(identidad.color_principal(), "#336699")

    @override_settings(NOMBRE_ORGANIZACION="Vivero por defecto")
    def test_d48_nombre_vacio_o_sin_identidad_cae_al_valor_por_defecto(self):
        """D-48: un nombre vacío, o un registrante que devuelve ``None``, cae en ``NOMBRE_ORGANIZACION``."""
        for registrante in (_registrante(nombre="   "), _registrante(nombre=""), lambda: None):
            with self.subTest(registrante=registrante), mock.patch.object(extensiones, "_IDENTIDAD", [registrante]):
                self.assertEqual(identidad.nombre_de_la_organizacion(), "Vivero por defecto")

    def test_d48_color_invalido_no_se_usa(self):
        """D-48: el color solo vale si cumple ``^#[0-9a-fA-F]{6}$``; cualquier otra cosa se ignora."""
        for color in ("rojo", "#12345", "#1234567", "336699", "#33669g", "red;}</style><script>", "", None):
            with self.subTest(color=color), mock.patch.object(extensiones, "_IDENTIDAD", [_registrante(color=color)]):
                self.assertIsNone(identidad.color_principal())

    def test_d48_registrar_es_idempotente(self):
        """D-43/D-48: registrar dos veces la misma función no la repite (``ready()`` puede correr más de una vez)."""
        funcion = _registrante()
        with mock.patch.object(extensiones, "_IDENTIDAD", []):
            extensiones.registrar_identidad_de_la_organizacion(funcion)
            extensiones.registrar_identidad_de_la_organizacion(funcion)
            self.assertEqual(extensiones._IDENTIDAD, [funcion])
            self.assertEqual(extensiones.identidad_registrada(), Identidad("Vivero Los Álamos", "#336699"))


class IdentidadEnElMarcoTests(TestCase):
    """D-48: el marco muestra el nombre y escribe el color, con y sin sesión."""

    def _paginas(self):
        """Devuelve el HTML de una pantalla sin sesión y de otra con sesión."""
        sin_sesion = self.client.get(reverse("core:iniciar_sesion")).content.decode()
        self.client.login(username="gerente@infoponia.com", password=CLAVE)
        con_sesion = self.client.get(reverse("core:inicio")).content.decode()
        return sin_sesion, con_sesion

    def setUp(self):
        crear_gerente()

    def test_d48_color_valido_se_escribe_con_y_sin_sesion(self):
        """D-48 (UI-12: con los nombres nuevos): con un color ``#RRGGBB`` el marco escribe ``--org-principal``, ``--primary-dark`` y ``--org-principal-suave``."""
        with mock.patch.object(extensiones, "_IDENTIDAD", [_registrante()]):
            for html in self._paginas():
                self.assertIn("--org-principal:#336699", html)
                self.assertIn("--primary-dark:", html)
                self.assertIn("--org-principal-suave:", html)
                self.assertIn("Vivero Los Álamos", html)

    def test_d48_color_invalido_no_se_escribe(self):
        """D-48: un color que no cumple ``#RRGGBB`` no se escribe: la pantalla queda con la paleta del sistema."""
        with mock.patch.object(extensiones, "_IDENTIDAD", [_registrante(color="javascript:alert(1)")]):
            for html in self._paginas():
                self.assertNotIn("--org-principal:", html.split("</head>")[0].split("infoponia.css")[1])
                self.assertNotIn("javascript:alert", html)

    def test_d48_sin_registrante_no_escribe_estilo_de_color(self):
        """D-48: sin registrante el HTML es el de siempre, sin ``<style>`` de color."""
        with mock.patch.object(extensiones, "_IDENTIDAD", []):
            for html in self._paginas():
                self.assertNotIn("--primary-dark:", html)

    def test_d48_una_sola_consulta_por_pedido(self):
        """D-48: el procesador de contexto consulta la identidad una vez por pedido (no usa caché de proceso)."""
        llamadas = []

        def registrante():
            llamadas.append(1)
            return Identidad("Vivero Los Álamos", "#336699")

        self.client.login(username="gerente@infoponia.com", password=CLAVE)
        with mock.patch.object(extensiones, "_IDENTIDAD", [registrante]):
            self.client.get(reverse("core:inicio"))
            self.assertEqual(len(llamadas), 1)
            self.client.get(reverse("core:inicio"))
            self.assertEqual(len(llamadas), 2)


class IdentidadEnElCorreoTests(TestCase):
    """D-48: los correos usan el nombre de la organización registrado."""

    def test_d48_el_correo_usa_el_nombre_registrado(self):
        """D-48: ``_enviar_correo`` escribe el nombre de la identidad registrada, no el de la configuración."""
        cuenta = crear_gerente()
        with mock.patch.object(extensiones, "_IDENTIDAD", [_registrante()]):
            servicios._enviar_correo(
                cuenta, "Asunto", "core/correos/recuperar_contrasena.txt", {"nombre": "Gabriela", "enlace": "https://x/y"}
            )
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn("Vivero Los Álamos", mail.outbox[0].body)


class LogoDeLaIdentidadTests(TestCase):
    """D-106 puntos 14 y 15: ``Identidad`` suma ``logo_url`` (con ``None`` por defecto) y el marco lo muestra en lugar del ícono."""

    def setUp(self):
        crear_gerente()

    def paginas(self):
        sin_sesion = self.client.get(reverse("core:iniciar_sesion")).content.decode()
        self.client.login(username="gerente@infoponia.com", password=CLAVE)
        con_sesion = self.client.get(reverse("core:inicio")).content.decode()
        return sin_sesion, con_sesion

    def test_d106_identidad_con_dos_valores_sigue_funcionando(self):
        """D-106 punto 15: ``Identidad("Nombre", "#336699")`` es válida y su ``logo_url`` es ``None``."""
        identidad_vieja = Identidad("Nombre", "#336699")
        self.assertEqual((identidad_vieja.nombre, identidad_vieja.color_principal), ("Nombre", "#336699"))
        self.assertIsNone(identidad_vieja.logo_url)
        self.assertEqual(Identidad("Nombre", "#336699", "https://x/logo.webp").logo_url, "https://x/logo.webp")

    def test_d106_logo_de_la_organizacion_sale_de_la_identidad_registrada(self):
        """D-106 punto 15: ``logo_de_la_organizacion()`` devuelve la URL; sin registrante, sin logo o con un valor raro, ``None``."""
        with mock.patch.object(extensiones, "_IDENTIDAD", [lambda: Identidad("N", "#336699", "https://x/logo.webp")]):
            self.assertEqual(identidad.logo_de_la_organizacion(), "https://x/logo.webp")
        for registrante in (lambda: Identidad("N", "#336699"), lambda: Identidad("N", "#336699", ""), lambda: Identidad("N", "#336699", 5), lambda: None):
            with self.subTest(registrante=registrante), mock.patch.object(extensiones, "_IDENTIDAD", [registrante]):
                self.assertIsNone(identidad.logo_de_la_organizacion())
        with mock.patch.object(extensiones, "_IDENTIDAD", []):
            self.assertIsNone(identidad.logo_de_la_organizacion())

    def test_d106_con_logo_el_encabezado_y_el_inicio_de_sesion_muestran_la_imagen(self):
        """D-106 punto 14: con logo, el encabezado y la pantalla de inicio de sesión muestran la imagen en lugar del ícono."""
        registrante = lambda: Identidad("Vivero", "#336699", "https://r2.example/logos/abc.webp?firma=1&vence=2")
        with mock.patch.object(extensiones, "_IDENTIDAD", [registrante]):
            for html in self.paginas():
                self.assertIn('<div class="logo logo-imagen"><img src="https://r2.example/logos/abc.webp?firma=1&amp;vence=2" alt="" decoding="async"></div>', html)
                self.assertNotIn('logo-iniciales', html)

    def test_d106_sin_logo_se_muestran_las_iniciales(self):
        """D-106 punto 14 + UI-13 (D-01-ui punto 6): sin logo, el cuadro con las iniciales de la organización, con y sin sesión."""
        with mock.patch.object(extensiones, "_IDENTIDAD", [lambda: Identidad("Vivero", "#336699")]):
            for html in self.paginas():
                self.assertIn('<div class="logo logo-iniciales" aria-hidden="true">', html)
                self.assertNotIn("logo-imagen", html)

    def test_d106_la_url_del_logo_se_escapa_en_el_html(self):
        """D-106 punto 14: la URL va dentro de un atributo; una URL con comillas o etiquetas no puede romperlo."""
        registrante = lambda: Identidad("Vivero", "#336699", 'x" onerror="alert(1)')
        with mock.patch.object(extensiones, "_IDENTIDAD", [registrante]):
            for html in self.paginas():
                self.assertNotIn('onerror="alert(1)"', html)


class IdentidadConColoresTests(TestCase):
    """UI-09 (D-110 puntos 5 y 6): ``Identidad`` suma ``colores`` (con ``None`` por defecto, al final) y ``core/identidad.py`` entrega los
    cuatro ya listos para el CSS: la propuesta de ``core/colores.py`` en lugar de cada color guardado que no cumple, y ``None`` en los
    que faltan."""

    def con(self, *colores_guardados, principal=None):
        """Un registrante falso con ``colores`` (y, si se indica, un ``color_principal`` distinto del primero)."""
        tupla = tuple(colores_guardados) + ("",) * (4 - len(colores_guardados))
        return mock.patch.object(extensiones, "_IDENTIDAD", [lambda: Identidad("Vivero", principal or tupla[0], None, tupla)])

    def test_d110_identidad_con_dos_o_tres_valores_tiene_colores_none(self):
        """D-110 punto 6: las llamadas de hoy, con dos o tres valores, siguen funcionando y ``colores`` vale ``None``."""
        self.assertIsNone(Identidad("Nombre", "#336699").colores)
        self.assertIsNone(Identidad("Nombre", "#336699", "https://x/logo.webp").colores)
        completa = Identidad("Nombre", "#336699", None, ("#336699", "", "", ""))
        self.assertEqual(completa.colores, ("#336699", "", "", ""))
        self.assertEqual(Identidad._fields, ("nombre", "color_principal", "logo_url", "colores"))

    def test_d110_6_sin_registrante_los_cuatro_colores_son_none(self):
        """D-110 punto 6: sin identidad, la paleta del sistema: ningún color propio."""
        with mock.patch.object(extensiones, "_IDENTIDAD", []):
            self.assertEqual(tuple(identidad.colores_de_la_organizacion()), (None, None, None, None))

    def test_d110_6_los_cuatro_colores_que_cumplen_salen_tal_cual(self):
        """D-110 punto 6: con los cuatro colores buenos, salen en su orden y en mayúsculas (principal, marca, acento, fondo)."""
        with self.con("#1A6B3C", "#445566", "#112233", "#e8f5ec"):
            colores = identidad.colores_de_la_organizacion()
        self.assertEqual(tuple(colores), ("#1A6B3C", "#445566", "#112233", "#E8F5EC"))
        self.assertEqual((colores.principal, colores.marca, colores.acento, colores.fondo), tuple(colores))

    def test_d110_6_los_colores_que_faltan_son_none(self):
        """D-110 punto 6: el marco completa lo que falta en el CSS; acá un color sin cargar es ``None`` (no ``""``)."""
        with self.con("#1A6B3C"):
            self.assertEqual(tuple(identidad.colores_de_la_organizacion()), ("#1A6B3C", None, None, None))
        with self.con("#1A6B3C", "#445566"):
            self.assertEqual(tuple(identidad.colores_de_la_organizacion()), ("#1A6B3C", "#445566", None, None))

    def test_d110_5_un_color_guardado_que_no_cumple_sale_con_la_propuesta(self):
        """D-110 punto 5: el marco usa la propuesta de ``core/colores.py`` en lugar de cada color guardado que no cumple, según su papel."""
        with self.con("#F1C40F", "#F1C40F", "#F1C40F", "#336699"):
            colores = identidad.colores_de_la_organizacion()
        self.assertEqual(colores.principal, colores_.propuesta("#F1C40F", "principal"))
        self.assertEqual(colores.marca, colores_.propuesta("#F1C40F", "marca"))
        self.assertEqual(colores.acento, colores_.propuesta("#F1C40F", "acento"))
        self.assertEqual(colores.fondo, colores_.propuesta("#336699", "fondo"))
        for papel, color in zip(("principal", "marca", "acento", "fondo"), colores):
            self.assertTrue(colores_.cumple(color, papel), papel)

    def test_d110_5_un_color_que_cumple_no_se_ajusta(self):
        """D-110 punto 5: lo que cumple no se toca (``#2D7A31`` es la propuesta de ``#2E7D32`` con la versión suave al 12 % de UI-13 y cumple;
        la de UI-09, ``#2E7C32``, ya no cumple y el marco la ajusta a esa misma propuesta)."""
        with self.con("#2D7A31"):
            self.assertEqual(identidad.colores_de_la_organizacion().principal, "#2D7A31")
        with self.con("#2E7C32"):
            self.assertEqual(identidad.colores_de_la_organizacion().principal, colores_.propuesta("#2E7C32", "principal"))

    def test_d110_5_color_principal_devuelve_el_ajustado_si_el_guardado_no_cumple(self):
        """D-110 punto 6: ``color_principal()`` sigue existiendo y significa lo mismo, pero devuelve el ajustado si el guardado no cumple."""
        with self.con("#F1C40F"):
            self.assertEqual(identidad.color_principal(), colores_.propuesta("#F1C40F", "principal"))
        with self.con("#1A6B3C"):
            self.assertEqual(identidad.color_principal(), "#1A6B3C")

    def test_d110_6_un_valor_que_no_es_rrggbb_no_pasa_a_ninguna_variable(self):
        """D-48 y D-110 punto 6: lo que no es ``#RRGGBB`` se descarta (``None``), no se ajusta ni se escribe."""
        malos = ("rojo", "#12345", "#1234567", "336699", "#33669g", "red;}</style><script>", None, 5)
        for malo in malos:
            with self.subTest(malo=malo), self.con("#1A6B3C", malo, malo, malo):
                self.assertEqual(tuple(identidad.colores_de_la_organizacion()), ("#1A6B3C", None, None, None))

    def test_d110_una_identidad_vieja_sin_colores_usa_su_color_principal(self):
        """Una ``Identidad`` armada con dos valores (``colores`` es ``None``) da ``(color_principal, None, None, None)``."""
        with mock.patch.object(extensiones, "_IDENTIDAD", [_registrante()]):
            self.assertEqual(tuple(identidad.colores_de_la_organizacion()), ("#336699", None, None, None))
            self.assertEqual(identidad.color_principal(), "#336699")

    def test_d110_6_reutiliza_la_identidad_ya_consultada(self):
        """Como los demás ayudantes: con ``registrada`` no vuelve a consultar el punto de extensión."""
        registrada = Identidad("Vivero", "#1A6B3C", None, ("#1A6B3C", "#445566", "", ""))
        with mock.patch.object(extensiones, "_IDENTIDAD", []):
            self.assertEqual(tuple(identidad.colores_de_la_organizacion(registrada)), ("#1A6B3C", "#445566", None, None))
            self.assertEqual(tuple(identidad.colores_de_la_organizacion(None)), (None, None, None, None))

    def test_d110_6_el_contexto_trae_los_cuatro_colores_con_la_misma_consulta_unica(self):
        """D-110 punto 6: el procesador de contexto pone ``colores_organizacion`` y ``color_principal`` (el ajustado), con una consulta por pedido."""
        llamadas = []

        def registrante():
            llamadas.append(1)
            return Identidad("Vivero", "#F1C40F", None, ("#F1C40F", "#445566", "", ""))

        crear_gerente()
        self.client.login(username="gerente@infoponia.com", password=CLAVE)
        with mock.patch.object(extensiones, "_IDENTIDAD", [registrante]):
            contexto = self.client.get(reverse("core:inicio")).context
        self.assertEqual(len(llamadas), 1)
        self.assertEqual(tuple(contexto["colores_organizacion"]), (colores_.propuesta("#F1C40F", "principal"), "#445566", None, None))
        self.assertEqual(contexto["color_principal"], colores_.propuesta("#F1C40F", "principal"))

    def test_d110_6_sin_sesion_el_contexto_tambien_trae_los_colores(self):
        """Las pantallas sin sesión también se tiñen: el contexto trae los colores sin iniciar sesión."""
        with self.con("#1A6B3C", "#445566"):
            contexto = self.client.get(reverse("core:iniciar_sesion")).context
        self.assertEqual(tuple(contexto["colores_organizacion"]), ("#1A6B3C", "#445566", None, None))
