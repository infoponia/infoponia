# Recorrido de UI-14 (marco de campo, pantallas sin sesión y portales; D-01-ui puntos 4, 6 y 14; ``docs/patrones/verificacion_a_mano.md``). Carga la demo y entra, con el cliente
# de Django y por la pantalla de ingreso, con el Capataz, el Técnico y el Transportista: cada uno ve su cabecera de campo con su invernadero y el Transportista abre «Mi ruta»
# desde el menú de la cuenta. Después se cierra la sesión (el ingreso muestra la organización y la firma) y se recorren los dos portales públicos hasta el final del envío.
# La demo no trae ninguna compra-venta con faltante ni un pedido abierto a cotizar, así que los dos portales se arman con las fábricas de las pruebas de COM-04c y CMP-02a
# sobre la misma base. No reemplaza la «Verificación a mano» ni el «navegador real»: el cliente de Django no ve cómo se pinta nada, ni el JavaScript del estado de conexión,
# ni el CSRF real ni el encabezado ``Origin``.

import re
import secrets
from datetime import timedelta

from django.test import Client, TestCase
from django.urls import reverse
from django.utils import timezone

from comercial.models import DetalleVenta
from comercial.tests.fabricas import compra_venta, detalle, enlace as un_enlace, escenario_comercial, partida, reserva, verificar_invariantes_de_reservas
from compras.models import Cotizacion, Proveedor
from compras.tests.fabricas import detalle_de_pedido, enlace_de, invitar
from compras.tests.fabricas import pedido as armar_pedido
from contabilidad.tests.fabricas import PlanDeCuentasMixin
from demo import carga
from inventario.tests.fabricas import ConDatosDeInventario, existencia, insumo
from maestros.tests.fabricas import crear_agronomo_con_invernadero
from produccion.tests.fabricas import lote_maduro

BASE = "ejemplo"
HOY = timezone.localdate()


def _cabecera(html):
    """El HTML del ``<header class="top cabecera-campo">`` de la página (hasta su cierre)."""
    desde = html.index('<header class="top cabecera-campo"')
    return html[desde : html.index("</header>", desde)]


def _con_marca_nueva(prueba, html):
    """El portal o el ingreso muestran el logo o las iniciales en el recuadro, la firma de InfoPonia y nada del ícono viejo."""
    prueba.assertIn("logo-org", html)
    prueba.assertIn("firma-infoponia", html)
    prueba.assertIn('alt="InfoPonia"', html)
    prueba.assertNotIn("leafmark", html)
    prueba.assertNotIn("Sistema de gestión InfoPonia", html)


class RecorridoDeUi14CampoYPortalesTests(PlanDeCuentasMixin, ConDatosDeInventario, TestCase):
    """UI-14: el marco de campo de cada rol, el ingreso y los dos portales, de punta a punta."""

    @classmethod
    def setUpTestData(cls):
        cls.contrasena = secrets.token_urlsafe(12)
        carga.cargar(carga.Contexto(hoy=HOY, base=BASE, contrasena=cls.contrasena))

    def _entrar(self, clave):
        """Inicia sesión por la pantalla, con el correo de la demo y la contraseña de la variable."""
        self.client.logout()
        respuesta = self.client.post(
            reverse("core:iniciar_sesion"), {"username": f"{BASE}+{clave}@gmail.com", "password": self.contrasena}
        )
        self.assertEqual(respuesta.status_code, 302, clave)

    def _inicio(self):
        """El HTML de la pantalla de inicio (siguiendo redirecciones) de quien tiene la sesión abierta."""
        respuesta = self.client.get(reverse("core:inicio"), follow=True)
        self.assertEqual(respuesta.status_code, 200)
        return respuesta.content.decode()

    # --- campo ---------------------------------------------------------------------------------------------------------------------------------------------

    def test_flujo_principal_cada_rol_de_campo_ve_su_cabecera_con_su_invernadero(self):
        """UI-14: Capataz, Técnico y Transportista de la demo ven la cabecera de campo con «Norte», «En línea», sin menú lateral y con el pie de siempre."""
        for clave in ("capataz1", "tecnico1", "transportista1"):
            with self.subTest(clave):
                self._entrar(clave)
                html = self._inicio()
                cabecera = _cabecera(html)
                self.assertIn("Norte", cabecera)
                self.assertIn("En línea", cabecera)
                self.assertIn('role="status"', cabecera)
                self.assertIn("data-conexion", cabecera)
                self.assertIn('class="shell field"', html)
                self.assertNotIn('<nav class="side-menu"', html)
                self.assertIn("InfoPonia · versión", html)
                self.assertEqual(html.count("En línea"), 1, "el pie ya no dice «En línea»")

    def test_flujo_principal_el_capataz_del_otro_invernadero_ve_el_suyo(self):
        """UI-14: Capataz 2 de la demo trabaja en «Sur»: su cabecera nombra «Sur» y no «Norte»."""
        self._entrar("capataz2")
        cabecera = _cabecera(self._inicio())
        self.assertIn("Sur", cabecera)
        self.assertNotIn("Norte", cabecera)

    def test_flujo_principal_el_transportista_abre_mi_ruta_desde_el_menu_de_la_cuenta(self):
        """UI-14 paso 3: el menú de la cuenta del Transportista trae «Inicio» y «Mi ruta», y el enlace de «Mi ruta» abre."""
        self._entrar("transportista1")
        html = self._inicio()
        ruta = reverse("comercial:ruta")
        self.assertRegex(html, rf'<a class="pop-act"[^>]*href="{ruta}"[^>]*>.*?Mi ruta')
        self.assertEqual(self.client.get(ruta, follow=True).status_code, 200)

    def test_flujo_principal_el_capataz_y_el_tecnico_ven_solo_inicio_en_el_menu_de_la_cuenta(self):
        """UI-14 paso 3: sin entradas propias, el menú de la cuenta de campo trae «Inicio» y no «Mi ruta»."""
        for clave in ("capataz1", "tecnico1"):
            with self.subTest(clave):
                self._entrar(clave)
                html = self._inicio()
                self.assertIn(f'href="{reverse("core:inicio")}"', html)
                self.assertNotIn("Mi ruta", html)

    def test_flujo_principal_cerrar_la_sesion_lleva_al_ingreso_con_la_marca_nueva(self):
        """UI-14 paso 4: al salir, la pantalla de ingreso muestra la organización, el logo o las iniciales y la firma de InfoPonia."""
        self._entrar("capataz1")
        self.client.post(reverse("core:cerrar_sesion"))
        html = self.client.get(reverse("core:iniciar_sesion")).content.decode()
        _con_marca_nueva(self, html)
        self.assertIn('class="auth', html)

    # --- portal del cliente --------------------------------------------------------------------------------------------------------------------------------

    def test_flujo_principal_el_portal_del_cliente_muestra_el_marco_nuevo_y_funciona_hasta_el_final(self):
        """UI-14 paso 5 (COM-DCD-FLT, D-65): el portal del cliente, con un enlace válido, trae el marco nuevo en cada pantalla y se puede decidir hasta «Gracias»."""
        escenario = escenario_comercial()
        lote = lote_maduro(escenario, 300)
        self.addCleanup(verificar_invariantes_de_reservas)
        venta = compra_venta(escenario, estado="pendiente_decision")
        d = detalle(venta, escenario.variedad, 50, precio="10.00", estado="pendiente_decision")
        DetalleVenta.objects.filter(pk=d.pk).update(fecha_pendiente_decision=HOY)
        reserva(d, [(partida(lote, 30), 30)])
        _, token = un_enlace(venta)
        anonimo = Client()
        entrada = anonimo.get(f"/cliente/{token}/", follow=True)
        self.assertEqual(entrada.status_code, 200)
        _con_marca_nueva(self, entrada.content.decode())
        datos = {"accion": "revisar", f"decision_{d.pk}": "aceptar", f"disponible_{d.pk}": "30"}
        resumen = anonimo.post("/cliente/enlace/", datos)
        self.assertEqual(resumen.status_code, 200)
        _con_marca_nueva(self, resumen.content.decode())
        confirmada = anonimo.post("/cliente/enlace/", {**datos, "accion": "confirmar"})
        self.assertEqual((confirmada.status_code, confirmada["Location"]), (302, "/cliente/enlace/listo/"))
        gracias = anonimo.get("/cliente/enlace/listo/").content.decode()
        self.assertIn("Gracias. Recibimos su decisión.", gracias)
        _con_marca_nueva(self, gracias)

    # --- portal del proveedor ------------------------------------------------------------------------------------------------------------------------------

    def test_flujo_principal_el_portal_del_proveedor_muestra_el_marco_nuevo_y_funciona_hasta_el_final(self):
        """UI-14 paso 5 (CMP-ENV-COT, D-88): el portal del proveedor, con un enlace válido, trae el marco nuevo y se puede enviar la cotización hasta el final."""
        agronomo, inv = crear_agronomo_con_invernadero("Invernadero UI14")
        lechuga = existencia(insumo("Lechuga UI14", unidad="unidad", descripcion="Plantín"), inv, minimo=20, precio="12.50")
        pedido = armar_pedido(agronomo, dias_al_limite=3)
        d = detalle_de_pedido(pedido, lechuga, cantidad="20")
        invitado = Proveedor.objects.order_by("pk").first()
        _, token = enlace_de(invitar(pedido, invitado))
        entrada = self.client.get(f"/proveedor/{token}/", follow=True)
        self.assertEqual(entrada.status_code, 200)
        _con_marca_nueva(self, entrada.content.decode())
        datos = {
            "accion": "enviar", "modo": "total", f"cantidad_{d.pk}": "20", f"precio_{d.pk}": "250.00", f"plazo_{d.pk}": "3",
            "validez": (HOY + timedelta(days=10)).isoformat(), "observaciones": "",
        }
        revisar = self.client.post("/proveedor/enlace/", {**datos, "accion": "revisar"})
        self.assertEqual(revisar.status_code, 200)
        _con_marca_nueva(self, revisar.content.decode())
        with self.captureOnCommitCallbacks(execute=True):
            enviada = self.client.post("/proveedor/enlace/", datos, follow=True)
        self.assertEqual(enviada.status_code, 200)
        _con_marca_nueva(self, enviada.content.decode())
        self.assertEqual(Cotizacion.objects.filter(pedido=pedido, proveedor=invitado).count(), 1)
