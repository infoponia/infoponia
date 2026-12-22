# Recorrido de UI-04 (D-109, tanda 2b; D-96, docs/patrones/verificacion_a_mano.md) con el cliente de Django y los datos de la demo: lo que cambió, visto por rol. No reemplaza la «Verificación a mano»: el aspecto
# (el menú «Más», los botones, el avatar, 360 px y 1366 px), el JavaScript de la advertencia de multa y los portales con CSRF son de un navegador real.
#
# 1. El Gerente: el Panel de control sin «con la cuenta …», el avatar con sus iniciales, «Pagos a proveedores» con su ícono propio y la ficha del invernadero sin claves guardadas. 2. Monitoreo nombra los equipos por tipo
# y el identificador queda en el `title`. 3. Órdenes: el código sin corte y la acción principal a la vista. 4. Las búsquedas con el texto corto y sin perder lo que buscan. 5. El Capataz (campo): iniciales y sin menú lateral.
# 6. El Contador: el avatar y el menú. 7. Un rol sin acceso no ve lo que no es suyo.

import secrets

from django.test import Client, TestCase
from django.urls import reverse
from django.utils import timezone

from contabilidad.tests.fabricas import PlanDeCuentasMixin
from demo import carga
from inventario.tests.fabricas import ConDatosDeInventario
from maestros.models import Invernadero

BASE = "ejemplo"


class RecorridoDeTextosYDetallesTests(PlanDeCuentasMixin, ConDatosDeInventario, TestCase):
    """UI-04: los textos y los detalles visuales, por rol, sobre la demo cargada."""

    @classmethod
    def setUpTestData(cls):
        cls.contrasena = secrets.token_urlsafe(12)
        carga.cargar(carga.Contexto(hoy=timezone.localdate(), base=BASE, contrasena=cls.contrasena))

    def entrar(self, clave):
        cliente = Client()
        cliente.post(reverse("core:iniciar_sesion"), {"username": f"{BASE}+{clave}@gmail.com", "password": self.contrasena})
        return cliente

    def html(self, cliente, ruta, **datos):
        respuesta = cliente.get(ruta, datos)
        self.assertEqual(respuesta.status_code, 200, ruta)
        return respuesta.content.decode()

    def test_recorrido_del_gerente(self):
        gerente = self.entrar("gerente1")
        # UX-16, UX-17 y UX-22: un solo ancho, sin «con la cuenta …» y el avatar con las iniciales de «Laura Benítez».
        inicio = self.html(gerente, reverse("core:inicio"))
        self.assertNotIn("con la cuenta", inicio)
        self.assertNotIn('class="page narrow"', inicio)
        self.assertIn('<div class="avatar">LB</div>', inicio)
        self.assertNotIn('<div class="avatar">GER</div>', inicio)
        # UX-20 + UI-13 (D-01-ui punto 6): «Pagos a proveedores» ya no es una entrada del menú (pasó a ser una pestaña de «Compras»),
        # así que la tarjeta de su ícono ya no está en el marco y «Comercial» sigue sin llevarla.
        self.assertNotIn('<rect x="2" y="5" width="20" height="14" rx="2"/>', inicio)
        self.assertNotIn("Pagos a proveedores", inicio)
        # UX-06: ninguna clave guardada en la ficha del invernadero; los equipos, por tipo y sector.
        for invernadero in Invernadero.objects.all():
            ficha = self.html(gerente, reverse("maestros:invernadero", args=[invernadero.pk]))
            for clave in ("hoja_verde", "frutos_pequenos", "frutos_grandes"):
                self.assertNotIn(clave, ficha)
            self.assertNotRegex(ficha, r"(Sensor de [a-zé]+|Actuador [^<]*?) \S+/\S+")  # nada de «norte/sectorA/humedad»
        # UX-06: Monitoreo nombra al sensor por su tipo y deja el identificador en el `title`.
        con_iot = [i for i in Invernadero.objects.all() if "Sensor de" in self.html(gerente, reverse("iot:monitoreo"), invernadero=i.pk)]
        self.assertTrue(con_iot, "la demo tiene un invernadero con sensores")
        monitoreo = self.html(gerente, reverse("iot:monitoreo"), invernadero=con_iot[0].pk)
        self.assertRegex(monitoreo, r'<span class="id" title="Identificador: [^"]+">Sensor de [^<]+</span>')
        # UX-29: Órdenes con el código sin corte de línea y «Ver» a la vista.
        ordenes = self.html(gerente, reverse("produccion:ordenes"))
        if '<table class="data-table">' in ordenes:
            self.assertRegex(ordenes, r'<td class="mono nowrap"><b>[A-Z]+-\d+</b></td>')
            self.assertIn(">Ver</a>", ordenes)
        # UX-19: los buscadores con el texto corto (y el nombre accesible completo).
        usuarios = self.html(gerente, reverse("core:usuarios"))
        self.assertIn('placeholder="Nombre o email"', usuarios)
        self.assertIn('aria-label="Buscar por nombre, apellido o email"', usuarios)
        libro = self.html(gerente, reverse("contabilidad:libro"))
        self.assertIn('placeholder="Descripción o número"', libro)

    def test_recorrido_del_capataz_y_del_contador(self):
        capataz = self.html(self.entrar("capataz1"), reverse("core:inicio"))
        self.assertIn('<div class="avatar">DR</div>', capataz)  # «Diego Ramírez», no «CAP»
        self.assertNotIn("con la cuenta", capataz)
        contador = self.html(self.entrar("contador1"), reverse("core:inicio"))
        self.assertIn('<div class="avatar">VO</div>', contador)  # «Valeria Ortiz», no «CON»
        # UI-13: para el Contador, «Compras» abre «Pagos» (ya no hay una entrada «Pagos a proveedores»).
        self.assertIn(f'href="{reverse("compras:pagos")}"', contador)
        self.assertNotRegex(contador, r"<span>Pagos a proveedores</span>")  # la entrada del menú ya no existe

    def test_recorrido_de_un_rol_sin_acceso(self):
        """Los textos no abren nada: un Capataz sigue sin ver la auditoría ni el libro."""
        capataz = self.entrar("capataz1")
        for ruta in (reverse("core:usuarios"), reverse("contabilidad:libro"), reverse("core:auditoria")):
            self.assertEqual(capataz.get(ruta).status_code, 403, ruta)
