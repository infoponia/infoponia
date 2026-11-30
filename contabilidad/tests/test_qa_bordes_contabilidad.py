# Pruebas de bordes de contabilidad de la tarea QA-05 (ronda «QA 1», informe QA del 27/11/2026, hallazgos H-08 y H-11).
# Solo agregan pruebas: no cambian código de producción. Cada una fija un valor límite que antes no tenía prueba propia.
#
# - H-08: el día exacto de cierre del ejercicio en la simulación del libro (`ejercicios.destino_previsto`, usada por los resúmenes
#   previos de CON-REG-ASI y CON-CTR-ASI). La comprobación real (`_necesita_apertura`) ya la prueba `test_con_abr_eje.py`.
# - H-11: un segundo caso para el borde del importe negativo del asiento automático (`asientos._validar_movimientos`).
import datetime
from decimal import Decimal

from django.test import TestCase

from contabilidad import cuentas
from contabilidad.constantes import DEBE, HABER
from contabilidad.errores import ErrorContable
from contabilidad.models import EjercicioContable
from contabilidad.servicios import asientos
from contabilidad.tests.fabricas import PlanDeCuentasMixin, asiento_de_prueba, ejercicio, origen_de_prueba
from core.models import Contador
from core.tests.fabricas import crear_cuenta

Estado = EjercicioContable.Estado

INICIO = datetime.date(2027, 1, 1)
ULTIMO_DIA = datetime.date(2027, 12, 31)  # cierre del ejercicio abierto: 12 meses menos un día
ANTEPENULTIMO_DIA = datetime.date(2027, 12, 30)
DIA_SIGUIENTE = datetime.date(2028, 1, 1)
DESCRIPCION = "Asiento de apertura"


def _apertura(importe="1000.00"):
    """Caja contra Capital Inicial."""
    return [(cuentas.CAJA, DEBE, Decimal(importe)), (cuentas.CAPITAL_INICIAL, HABER, Decimal(importe))]


class ConRegAsiBordesTests(PlanDeCuentasMixin, TestCase):
    """H-08: el último día del ejercicio abierto, en el resumen previo del asiento manual (simulación `destino_previsto`)."""

    def setUp(self):
        self.contador = crear_cuenta(Contador, email="contador@infoponia.com")
        ejercicio(Estado.ABIERTO, INICIO)  # del 1/1/2027 al 31/12/2027

    def resumir(self, hoy):
        """El resumen de un asiento con fecha de hoy, con `hoy` fijo."""
        return asientos.resumir_asiento_manual(self.contador, hoy, DESCRIPCION, _apertura(), hoy=hoy)

    def test_regla_2_de_con_abr_eje_el_dia_exacto_de_cierre_el_ejercicio_sigue_abierto_en_el_resumen(self):
        """QA-05, H-08. Regla 2 de CON-ABR-EJE («vence cuando hoy es POSTERIOR a su cierre; el último día todavía vale») aplicada en el paso 5 de
        CON-REG-ASI (el resumen reproduce la apertura sin escribir): con hoy = el día de cierre no hay ejercicio nuevo y el abierto sigue «abierto»."""
        resumen = self.resumir(ULTIMO_DIA)

        self.assertEqual((resumen.ejercicio_numero, resumen.ejercicio_estado, resumen.ejercicio_por_abrir), (1, Estado.ABIERTO, False))
        self.assertEqual((resumen.ejercicio_inicio, resumen.ejercicio_cierre), (INICIO, ULTIMO_DIA))

    def test_regla_2_de_con_abr_eje_un_dia_antes_del_cierre_el_ejercicio_sigue_abierto_en_el_resumen(self):
        """QA-05, H-08. Mismo caso un paso antes del límite: sigue abierto y no hay ejercicio por abrir."""
        resumen = self.resumir(ANTEPENULTIMO_DIA)

        self.assertEqual((resumen.ejercicio_numero, resumen.ejercicio_estado, resumen.ejercicio_por_abrir), (1, Estado.ABIERTO, False))

    def test_regla_2_de_con_abr_eje_un_dia_despues_del_cierre_el_resumen_muestra_el_ejercicio_por_abrir(self):
        """QA-05, H-08. Un paso después del límite el abierto venció: el resumen muestra el ejercicio que se abriría (N.º 2, por abrir, desde el
        1/1/2028)."""
        resumen = self.resumir(DIA_SIGUIENTE)

        self.assertEqual((resumen.ejercicio_numero, resumen.ejercicio_estado, resumen.ejercicio_por_abrir), (2, Estado.ABIERTO, True))
        self.assertEqual(resumen.ejercicio_inicio, DIA_SIGUIENTE)

    def test_regla_2_de_con_abr_eje_el_dia_exacto_de_cierre_el_resumen_del_contraasiento_va_al_ejercicio_abierto(self):
        """QA-05, H-08 (segundo camino). Paso 4 de CON-CTR-ASI, que también usa `destino_previsto`: con hoy = el día de cierre, el contraasiento
        se previsualiza en el ejercicio abierto (N.º 1), no en uno por abrir."""
        original = asiento_de_prueba(ejercicio_del_original(), datetime.date(2027, 6, 1), _apertura("500.00"), descripcion="Gasto")

        resumen = asientos.resumir_contraasiento(self.contador, original.pk, ULTIMO_DIA, "Corrección", hoy=ULTIMO_DIA)

        self.assertEqual((resumen.ejercicio_numero, resumen.ejercicio_estado, resumen.ejercicio_por_abrir), (1, Estado.ABIERTO, False))


def ejercicio_del_original():
    """El ejercicio abierto que armó `setUp` (el único que hay)."""
    return EjercicioContable.objects.get(estado_ejercicio=Estado.ABIERTO)


class AsientoAutomaticoBordesTests(PlanDeCuentasMixin, TestCase):
    """H-11: un segundo caso para el borde de importe negativo del asiento automático (`asientos._validar_movimientos`)."""

    def setUp(self):
        ejercicio(Estado.ABIERTO, INICIO)

    def registrar(self, movimientos):
        return asientos.registrar_asiento_automatico(
            None, origen_de_prueba(), datetime.date(2027, 3, 10), movimientos, hoy=datetime.date(2027, 3, 10)
        )

    def test_regla_un_importe_negativo_de_un_centavo_se_rechaza_en_la_linea_del_haber(self):
        """QA-05, H-11. docs/api/asientos.md («importe positivo»; D-86 punto 3): un importe negativo se rechaza con `importe_invalido`; acá con −$0,01
        (otro valor que el −$1 de la prueba vecina) y en la segunda línea (el haber), no en la primera."""
        movimientos = [(cuentas.CAJA, DEBE, Decimal("100.00")), (cuentas.CAPITAL_INICIAL, HABER, Decimal("-0.01"))]

        with self.assertRaises(ErrorContable) as contexto:
            self.registrar(movimientos)

        self.assertEqual(contexto.exception.codigo, "importe_invalido")
        self.assertEqual(EjercicioContable.objects.get().ultimo_numero_asiento, 0)
