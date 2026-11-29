# Pruebas de migración de IOT-08b (paso 1; docs/casos_de_uso/iot/mantenimiento_manual.md, «Modelo y migraciones»): las cuatro migraciones migran y vuelven atrás: `core/0056` (solo `choices`),
# `produccion/0011` (el tipo y la restricción), `iot/0006` (la columna `registro_bitacora`) y `contabilidad/0011` (la cuenta 5.1.08, que no se borra si tiene movimientos). Desarman y vuelven a armar el
# esquema: llevan `@tag("migracion")` (en local se excluyen; se corren aparte, sin `--parallel`). Al terminar dejan la base en la última migración.

from django.apps import apps
from django.db import connection
from django.db.migrations.executor import MigrationExecutor
from django.test import TransactionTestCase, tag

CORE = ("core", "0056_accion_concrecion_mantenimiento")
PRODUCCION = ("produccion", "0011_bitacora_tipo_mantenimiento")
IOT = ("iot", "0006_mantenimiento_registro_bitacora")
CONTABILIDAD = ("contabilidad", "0011_cuenta_gastos_de_mantenimiento")
IOT_ANTERIOR = ("iot", "0005_mantenimiento_tecnico")


def columnas_de(tabla):
    """Los nombres de las columnas de la tabla, según la base."""
    with connection.cursor() as cursor:
        return {c.name for c in connection.introspection.get_table_description(cursor, tabla)}


def definicion_de_la_restriccion_de_tipos():
    """El texto de la restricción `bitacora_tipo_evento_valido`, según la base (`pg_get_constraintdef`)."""
    with connection.cursor() as cursor:
        cursor.execute("SELECT pg_get_constraintdef(oid) FROM pg_constraint WHERE conname = 'bitacora_tipo_evento_valido'")
        return cursor.fetchone()[0]


@tag("migracion")
class MigracionesDeLaConcrecionTests(TransactionTestCase):
    """Las cuatro migraciones de IOT-08b migran y vuelven atrás."""

    def tearDown(self):
        executor = MigrationExecutor(connection)
        executor.migrate(executor.loader.graph.leaf_nodes())
        super().tearDown()

    def migrar(self, *destinos):
        MigrationExecutor(connection).migrate(list(destinos))

    def test_iot_agrega_registro_bitacora_y_vuelve_atras(self):
        """`iot/0006` agrega la columna `registro_bitacora_id`; al volver atrás la quita."""
        self.assertIn("registro_bitacora_id", columnas_de("iot_mantenimientotecnico"))
        self.migrar(IOT_ANTERIOR)
        self.assertNotIn("registro_bitacora_id", columnas_de("iot_mantenimientotecnico"))
        self.migrar(IOT)
        self.assertIn("registro_bitacora_id", columnas_de("iot_mantenimientotecnico"))

    def test_produccion_reemplaza_la_restriccion_y_vuelve_atras(self):
        """`produccion/0011` acepta `mantenimiento` en `bitacora_tipo_evento_valido`; al volver atrás (primero la de `iot`, que depende de ella) deja de aceptarlo."""
        self.assertIn("'mantenimiento'", definicion_de_la_restriccion_de_tipos())
        self.migrar(IOT_ANTERIOR, ("produccion", "0010_carga_inicial_de_lotes"))
        self.assertNotIn("'mantenimiento'", definicion_de_la_restriccion_de_tipos())
        self.migrar(PRODUCCION, IOT)
        self.assertIn("'mantenimiento'", definicion_de_la_restriccion_de_tipos())

    def test_core_solo_cambia_choices_y_vuelve_atras(self):
        """`core/0056` no toca tablas: se aplica y se deshace sin error y las columnas de `core_registroauditoria` no cambian."""
        antes = columnas_de("core_registroauditoria")
        self.migrar(("core", "0055_accion_planificacion_mantenimiento"))
        self.assertEqual(columnas_de("core_registroauditoria"), antes)
        self.migrar(CORE)
        self.assertEqual(columnas_de("core_registroauditoria"), antes)

    def test_contabilidad_carga_la_cuenta_y_la_inversa_la_borra_sin_movimientos(self):
        """`contabilidad/0011` carga la 5.1.08; al volver atrás sin movimientos, la borra; al migrar de nuevo, la repone. No da por hecho que la cuenta ya esté: un `TransactionTestCase` que corrió antes
        (las pruebas de concurrencia) vacía las tablas con un `flush`, también las que cargó una migración (`docs/patrones/datos_de_migracion.md`), así que la prueba parte de la migración anterior."""
        cuenta = apps.get_model("contabilidad", "CuentaContable")
        self.migrar(("contabilidad", "0010_anulacion"))
        self.assertFalse(cuenta.objects.filter(codigo_cuenta="5.1.08").exists())
        self.migrar(CONTABILIDAD)
        self.assertTrue(cuenta.objects.filter(codigo_cuenta="5.1.08").exists())
        self.migrar(("contabilidad", "0010_anulacion"))
        self.assertFalse(cuenta.objects.filter(codigo_cuenta="5.1.08").exists())
        self.migrar(CONTABILIDAD)
        self.assertTrue(cuenta.objects.filter(codigo_cuenta="5.1.08").exists())
