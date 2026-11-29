# Datos: la cuenta 5.1.08 «Gastos de Mantenimiento de Hardware» (IOT-08b, D-111 punto 13; `docs/modelo/contabilidad.md`, «Plan de cuentas aprobado»). Es el Debe de los repuestos
# usados al concretar un mantenimiento técnico. Con ella el plan pasa de 19 a 20 cuentas. Idempotente (`update_or_create` por código). Los valores van escritos acá, no importados de
# `contabilidad/cuentas.py`: una migración no depende de código que cambia (`docs/patrones/datos_de_migracion.md`). Expone `cargar` y `descargar` para que las pruebas la recarguen.
#
# La inversa borra la cuenta SOLO si ningún movimiento la usa: si tiene movimientos, no hace nada (nunca se pierden asientos).
from django.db import DEFAULT_DB_ALIAS, migrations

# (código, nombre, tipo)
CUENTAS = [
    ("5.1.08", "Gastos de Mantenimiento de Hardware", "resultado_negativo"),
]


def cargar(apps, schema_editor):
    """Carga la cuenta 5.1.08; si ya existe (por código), le pone el nombre y el tipo del plan aprobado."""
    CuentaContable = apps.get_model("contabilidad", "CuentaContable")
    for codigo, nombre, tipo in CUENTAS:
        CuentaContable.objects.update_or_create(codigo_cuenta=codigo, defaults={"nombre_cuenta": nombre, "tipo_cuenta": tipo})


def descargar(apps, schema_editor):
    """Borra la cuenta 5.1.08 solo si no tiene movimientos; con movimientos no hace nada. Usa `_raw_delete` (API privada de Django) porque `.delete()` dispara el recolector de
    cascadas, que con modelos históricos puede mezclar versiones del modelo; es seguro porque antes se verificó que nada la usa (y la FK `PROTECT` haría fallar el `DELETE` si se escapara)."""
    CuentaContable = apps.get_model("contabilidad", "CuentaContable")
    MovimientoContable = apps.get_model("contabilidad", "MovimientoContable")
    alias = schema_editor.connection.alias if schema_editor is not None else DEFAULT_DB_ALIAS
    for codigo, _nombre, _tipo in CUENTAS:
        if MovimientoContable.objects.filter(cuenta__codigo_cuenta=codigo).exists():
            continue
        CuentaContable.objects.filter(codigo_cuenta=codigo)._raw_delete(alias)


class Migration(migrations.Migration):

    dependencies = [
        ("contabilidad", "0010_anulacion"),
    ]

    operations = [
        migrations.RunPython(cargar, descargar),
    ]
