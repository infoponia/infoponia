# Asiento automático de la concreción de un mantenimiento técnico (IOT-CNC-MNT postcondición g; D-111 punto 13; D-92 puntos 2 a 6; D-86; `docs/api/asientos.md`). Un asiento por consumo de repuesto, originado
# en el consumo: Debe «Gastos de Mantenimiento de Hardware» (5.1.08) / Haber «Insumos en Stock» (1.1.04) por `monto_consumo`, con la fecha del hecho (H10: el servicio de asientos decide el ejercicio y,
# si la fecha no entra, asienta con la de hoy y lo aclara, D-102). Corre DENTRO de la transacción de `concretar_mantenimiento`, con todos sus bloqueos de negocio ya tomados y después de crear el consumo:
# `registrar_asiento_automatico` bloquea el ejercicio AL FINAL (`docs/patrones/asientos.md`, sección 2). NO atrapa `contabilidad_no_iniciada` (patrón de asientos, 2b): la operación entera se deshace.
from decimal import Decimal

from contabilidad import cuentas
from contabilidad.constantes import DEBE, HABER
from contabilidad.servicios import asientos
from produccion.servicios import costos

LARGO_DE_LA_DESCRIPCION = 300  # `AsientoContable.descripcion_asiento`


def asentar_consumo_de_mantenimiento(actor, consumo, fecha, hoy=None):
    """Un asiento por consumo (R012), originado en el consumo y por su `monto_consumo` a dos decimales (`ROUND_HALF_UP`, D-92 punto 5). La descripción es la legible del consumo. Devuelve el
    `AsientoContable`, o `None` si el monto es $0,00 (H11): en ese caso NO llama al servicio de asientos, así un repuesto de monto cero no exige el ejercicio (precondición c de IOT-CNC-MNT)."""
    importe = costos.redondear_monto(Decimal(consumo.monto_consumo))
    if importe <= 0:
        return None
    return asientos.registrar_asiento_automatico(
        actor,
        consumo,
        fecha,
        [(cuentas.GASTOS_DE_MANTENIMIENTO_DE_HARDWARE, DEBE, importe), (cuentas.INSUMOS_EN_STOCK, HABER, importe)],
        descripcion=consumo.descripcion_evento[:LARGO_DE_LA_DESCRIPCION],
        hoy=hoy,
    )
