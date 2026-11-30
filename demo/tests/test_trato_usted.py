# Pruebas de UI-04 (UX-25, D-109 punto 7): lo que leen el cliente y el proveedor (portales por enlace y correos) va en «usted»; todo lo que leen las cuentas del sistema sigue en voseo.
# Viven en `demo` (nivel 9) porque miran plantillas de `comercial` y de `compras`, que no se importan entre sí (A1). Solo miran texto: ni el token, ni el flujo, ni los campos cambian (D-65, D-88).

import re
from datetime import date
from pathlib import Path
from types import SimpleNamespace

from django.apps import apps
from django.template.loader import render_to_string
from django.test import SimpleTestCase

from comercial.servicios import comprobantes

# Formas de vos que no pueden quedar en lo que lee el cliente o el proveedor: pronombres y posesivos de segunda persona, presentes («tenés»), imperativos («escribile», «confirmá»)
# y pretéritos («recibiste»). La lista es de palabras enteras: no marca «además» ni «existe».
VOSEO = re.compile(
    r"\b(?:tu|tus|te|vos|tuyo|tuya|tuyos|tuyas"
    r"|tenés|podés|querés|hacés|sabés|recibís|decís|pedís|elegís|debés|necesitás|preferís|pagás|cobrás|estás|sos|vas|reconocés|usás|recibirás|ves|decidías"
    r"|escribile|avisale|decile|pedile|contanos|fijate|ponete"
    r"|confirmá|entrá|revisá|elegí|indicá|agregá|volvé|probá|cargá|decidí|ingresá|completá|marcá|consultá|mirá|tocá|esperá|contá|respondé|escribí|avisá"
    r"|(?:recib|present|confirm|pag|ped|carg|entreg|reclam|ingres|indic|cont|ten|pud|quis|elig|hic)(?:iste|aste))\b",
    re.IGNORECASE,
)
COMENTARIOS = re.compile(r"\{%\s*comment\s*%\}.*?\{%\s*endcomment\s*%\}|\{#.*?#\}", re.DOTALL)


def plantillas(app, carpeta, patron):
    """Las plantillas de `app/templates/app/<carpeta>` que cumplen `patron`, sin sus comentarios (que hablan de código, no de lo que ve la persona)."""
    base = Path(apps.get_app_config(app).path) / "templates" / app / carpeta
    return [(ruta.name, COMENTARIOS.sub("", ruta.read_text(encoding="utf-8"))) for ruta in sorted(base.glob(patron))]


class TratoDeUstedTests(SimpleTestCase):
    """Cada correo y cada pantalla pública de los dos portales, sin voseo."""

    def sin_vos(self, nombre, texto):
        encontradas = sorted({m.group(0) for m in VOSEO.finditer(texto)})
        self.assertEqual(encontradas, [], f"{nombre}: queda voseo en lo que lee el cliente o el proveedor")

    def test_d109_los_correos_al_cliente_van_en_usted(self):
        """D-109 punto 7: los 18 correos que `comercial` le manda al cliente (asunto y cuerpo) no usan vos. Todos son para el cliente: ninguno lo recibe una cuenta del sistema."""
        correos = plantillas("comercial", "correos", "*.txt")
        self.assertGreaterEqual(len(correos), 18)
        for nombre, texto in correos:
            with self.subTest(correo=nombre):
                self.sin_vos(nombre, texto)

    def test_d109_los_correos_al_proveedor_van_en_usted(self):
        """D-109 punto 7: los correos de `compras` al proveedor ya estaban en «usted» y siguen así."""
        for nombre, texto in plantillas("compras", "correo", "*.txt"):
            with self.subTest(correo=nombre):
                self.sin_vos(nombre, texto)

    def test_d109_las_pantallas_de_los_portales_van_en_usted(self):
        """D-109 punto 7: las pantallas públicas del cliente (`comercial/cliente/`) y del proveedor (`compras/proveedor/`) no usan vos."""
        for app, carpeta in (("comercial", "cliente"), ("compras", "proveedor")):
            for nombre, texto in plantillas(app, carpeta, "*.html"):
                with self.subTest(pantalla=f"{carpeta}/{nombre}"):
                    self.sin_vos(nombre, texto)

    def test_d109_los_asuntos_de_los_comprobantes_al_cliente_van_en_usted(self):
        """D-109 punto 7: el diccionario de asuntos de `comercial/servicios/comprobantes.py` dice «su compra», «su suministro»."""
        for asunto in [*comprobantes.ASUNTOS.values(), *comprobantes.ASUNTOS_POR_TIPO.values()]:
            with self.subTest(asunto=asunto):
                self.sin_vos(asunto, asunto)
        self.assertEqual(comprobantes.ASUNTOS_POR_TIPO["rescision"], "Rescisión de su suministro {codigo}")


class CorreosAlClienteRenderizadosTests(SimpleTestCase):
    """Dos correos dibujados con datos de ejemplo: el texto que lee el cliente."""

    def contexto(self, **extra):
        vendedor = SimpleNamespace(get_full_name=lambda: "Ana Gómez", email="ana@jardin.test", telefono="")
        return {
            "cliente": "Verdulería Los Pinos", "codigo": "OT-0004", "contrato": "SUM-0001", "fecha": date(2026, 11, 30), "vencimiento": date(2026, 12, 15), "vence": date(2026, 12, 3),
            "lineas": [{"variedad": "Lechuga Crespa", "cantidad": 10, "precio": "100.00", "monto": "1000.00"}], "total": "1000.00", "url": "https://sitio.test/cliente/abc/",
            "vendedor": vendedor, "nombre_organizacion": "Jardín Botánico", "observaciones": "Faltó una caja.", "tipo": "discrepancia", "entrega": "OT-0004", "es_queja": False, **extra,
        }

    def test_d109_el_enlace_de_confirmacion_pide_confirmar_en_usted(self):
        """D-109 punto 7: «Confirme que la recibió…» y «Si tiene dudas, escríbale a su vendedor» (D-68)."""
        cuerpo = render_to_string("comercial/correos/confirmacion_entrega.txt", self.contexto())
        self.assertIn("Confirme que la recibió", cuerpo)
        self.assertIn("Si tiene dudas, escríbale a su vendedor: Ana Gómez (ana@jardin.test).", cuerpo)
        self.assertNotIn("Confirmá", cuerpo)

    def test_d109_el_rechazo_de_una_solicitud_habla_de_usted(self):
        """D-109 punto 7: el aviso de rechazo de una solicitud (COM-RSV-QJA y COM-EVL-DSC) también."""
        cuerpo = render_to_string("comercial/correos/solicitud_rechazada.txt", self.contexto())
        self.assertIn("Revisamos su discrepancia", cuerpo)
        self.assertIn("Si tiene dudas, escríbale a su vendedor", cuerpo)
        self.assertIn("de su suministro SUM-0001", cuerpo)

    def test_d109_el_dinero_de_los_correos_se_ve_como_en_las_pantallas(self):
        """D-109 punto 7 (UX-34): «$ 49.500,00», no «$49500,00», en los comprobantes al cliente (filtro `pesos` de `comercial`) y en el pago al proveedor (el de `contabilidad`, nivel 2; A1)."""
        from decimal import Decimal

        monto = Decimal("49500.00")
        for plantilla in ("comprobante_de_entrega", "confirmacion_entrega"):
            cuerpo = render_to_string(f"comercial/correos/{plantilla}.txt", self.contexto(total=monto))
            with self.subTest(correo=plantilla):
                self.assertIn("Monto de la entrega: $ 49.500,00.", cuerpo)
        venta = render_to_string("comercial/correos/comprobante_de_venta.txt", self.contexto(total_cobrado=monto, medio_pago="efectivo"))
        self.assertIn("Total cobrado: $ 49.500,00 (efectivo).", venta)
        pago = render_to_string("compras/correo/pago.txt", {"proveedor": "Semillas", "orden": "OC-0001", "pago": "P-0001", "monto": "49500.00", "medio": "Transferencia", "fecha": date(2026, 11, 30), "nombre_organizacion": "Jardín Botánico"})
        self.assertIn("Monto: $ 49.500,00", pago)
