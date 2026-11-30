# Pruebas de QA-02b · El orden alfabético de los nombres no depende de la base (hallazgo H-01 del informe QA del 27/11/2026;
# D-NN-qa, puntos 3 y 4, docs/decisiones/D-01-qa.md). Neon crea las bases con orden ``C.UTF-8``: ahí las letras con acento van
# después de todas las ASCII. Estas pruebas fijan el orden de las dos listas de transportistas con nombres con tilde, con ñ y
# con mayúsculas mezcladas, y que se ordene con la colación ICU ``es-x-icu`` (ayudante ``core.orden.por_texto``).
#
# Qué se prueba:
#   core.orden.por_texto(campo) -> expresión para ``order_by``: ``Lower(Collate(campo, "es-x-icu"))``. Sin distinguir
#       mayúsculas (empatan y desempata el ``pk``, como antes), con tilde junto a su letra y la ñ después de la n.
#   maestros.servicios.invernaderos.transportistas_sin_invernadero(actor)  (regla 5 de PROD-CNS-INV, MAE-05)
#   maestros.servicios.transportistas.candidatos(actor, invernadero_id)    (regla 8 de PROD-MOD-INV, MAE-05)
#
# Las dos pruebas existentes (test_prod_cns_inv.py y test_prod_mod_inv_transportistas.py) no se tocan. Aviso: la base de
# pruebas local usa el orden de Windows (``Spanish_Argentina``), que ordena bien los acentos; por eso estas pruebas pueden
# pasar acá sin el cambio. La prueba real es el CI de QA-02 (``C.UTF-8``). Para que algo falle también acá, una prueba por
# lista comprueba en el SQL que se pide la colación ``es-x-icu``.

from django.db import connection
from django.test import TestCase
from django.test.utils import CaptureQueriesContext

from core.models import Transportista
from core.tests.fabricas import crear_gerente
from maestros.servicios import invernaderos
from maestros.tests.fabricas import (
    ConGeoref,
    asignar_transportista,
    crear_invernadero,
    crear_transportista,
)


def por_texto(campo):
    """El ayudante de ``core/orden.py``, importado acá para que cada prueba falle sola mientras no exista."""
    from core.orden import por_texto as ayudante

    return ayudante(campo)


def servicio():
    """El módulo de servicios de transportistas (se importa acá, como en las pruebas de MAE-05)."""
    from maestros.servicios import transportistas

    return transportistas


def apellidos(cuentas):
    """Los apellidos de ``cuentas`` en el mismo orden, para comparar listas."""
    return [c.last_name for c in cuentas]


class OrdenPorTextoTests(TestCase):
    """El ayudante ``core.orden.por_texto`` sobre ``Transportista.last_name`` (D-NN-qa, punto 4)."""

    def ordenados(self):
        return list(Transportista.objects.order_by(por_texto("last_name"), "pk"))

    def test_d_qa_la_letra_con_tilde_va_junto_a_su_letra(self):
        """D-NN-qa punto 4: «Álvarez» queda entre «Alonso» y «Benítez», no después de todas las ASCII."""
        for i, apellido in enumerate(["Benítez", "Álvarez", "Alonso", "Zárate", "Zorrilla"]):
            crear_transportista(f"t{i}@infoponia.com", nombre="Ana", apellido=apellido)

        self.assertEqual(apellidos(self.ordenados()), ["Alonso", "Álvarez", "Benítez", "Zárate", "Zorrilla"])

    def test_d_qa_la_enie_va_despues_de_la_ene_y_antes_de_la_o(self):
        """D-NN-qa punto 4: «Ñandú» queda después de «Núñez» y antes de «Ortiz» (orden del español, ``es-x-icu``)."""
        for i, apellido in enumerate(["Ortiz", "Ñandú", "Núñez", "Nieto"]):
            crear_transportista(f"t{i}@infoponia.com", nombre="Ana", apellido=apellido)

        self.assertEqual(apellidos(self.ordenados()), ["Nieto", "Núñez", "Ñandú", "Ortiz"])

    def test_d_qa_mayusculas_y_minusculas_empatan_y_desempata_el_pk(self):
        """D-NN-qa punto 4: «vera» y «Vera» no se distinguen; el desempate es el ``pk`` (como antes del cambio)."""
        primera = crear_transportista("t1@infoponia.com", nombre="Ana", apellido="vera")
        segunda = crear_transportista("t2@infoponia.com", nombre="Ana", apellido="Vera")
        tercera = crear_transportista("t3@infoponia.com", nombre="Ana", apellido="VERA")
        antes = crear_transportista("t4@infoponia.com", nombre="Ana", apellido="Sosa")

        self.assertEqual([c.pk for c in self.ordenados()], [antes.pk, primera.pk, segunda.pk, tercera.pk])

    def test_d_qa_una_mayuscula_no_pasa_a_una_minuscula_de_otra_letra(self):
        """D-NN-qa punto 4: «Vera» (mayúscula) va antes de «vidal» (minúscula): se compara la letra, no si es mayúscula."""
        crear_transportista("t1@infoponia.com", nombre="Ana", apellido="vidal")
        crear_transportista("t2@infoponia.com", nombre="Ana", apellido="Vera")
        crear_transportista("t3@infoponia.com", nombre="Ana", apellido="abad")

        self.assertEqual(apellidos(self.ordenados()), ["abad", "Vera", "vidal"])

    def test_d_qa_pide_la_colacion_es_x_icu_en_el_sql(self):
        """D-NN-qa punto 4: el orden lo hace la base con la colación ICU ``es-x-icu``, no con la de la base."""
        sql = str(Transportista.objects.order_by(por_texto("last_name")).query)

        self.assertIn("es-x-icu", sql)

    def test_d_qa_sirve_para_un_campo_de_otro_modelo_relacionado(self):
        """D-NN-qa punto 4: el campo puede ser de una relación (``candidatos`` ordena por el nombre del invernadero)."""
        sql = str(Transportista.objects.order_by(por_texto("invernadero_asignado__invernadero__nombre_invernadero")).query)

        self.assertIn("es-x-icu", sql)
        self.assertIn("nombre_invernadero", sql)


class TransportistasSinInvernaderoOrdenTests(TestCase):
    """Regla 5 de PROD-CNS-INV *(MAE-05)*: ``transportistas_sin_invernadero`` por apellido y nombre, con acentos."""

    def setUp(self):
        self.gerente = crear_gerente()

    def nombres(self):
        return [t.get_full_name() for t in invernaderos.transportistas_sin_invernadero(self.gerente)]

    def test_regla_5_los_transportistas_van_por_apellido_y_nombre(self):
        """PROD-CNS-INV regla 5 *(MAE-05)*: orden por apellido y nombre, sin distinguir mayúsculas (mismo caso que la
        prueba de ``test_prod_cns_inv.py``, ahora por el servicio)."""
        crear_transportista("marcos@infoponia.com", nombre="Marcos", apellido="vera")
        crear_transportista("carla@infoponia.com", nombre="Carla", apellido="Sosa")
        crear_transportista("ana@infoponia.com", nombre="Ana", apellido="Álvarez")

        self.assertEqual(self.nombres(), ["Ana Álvarez", "Carla Sosa", "Marcos vera"])

    def test_regla_5_alvarez_va_entre_alonso_y_benitez(self):
        """PROD-CNS-INV regla 5 *(MAE-05)* y D-NN-qa punto 4: una tilde no manda al apellido al final de la lista."""
        crear_transportista("t1@infoponia.com", nombre="Eva", apellido="Benítez")
        crear_transportista("t2@infoponia.com", nombre="Ana", apellido="Álvarez")
        crear_transportista("t3@infoponia.com", nombre="Iván", apellido="Alonso")

        self.assertEqual(self.nombres(), ["Iván Alonso", "Ana Álvarez", "Eva Benítez"])

    def test_regla_5_nandu_va_despues_de_nunez_y_antes_de_ortiz(self):
        """PROD-CNS-INV regla 5 *(MAE-05)* y D-NN-qa punto 4: la ñ va después de la n y antes de la o."""
        crear_transportista("t1@infoponia.com", nombre="Rosa", apellido="Ortiz")
        crear_transportista("t2@infoponia.com", nombre="Luis", apellido="Ñandú")
        crear_transportista("t3@infoponia.com", nombre="Pía", apellido="Núñez")

        self.assertEqual(self.nombres(), ["Pía Núñez", "Luis Ñandú", "Rosa Ortiz"])

    def test_regla_5_mayusculas_mezcladas_y_el_nombre_desempata_el_apellido(self):
        """PROD-CNS-INV regla 5 *(MAE-05)*: mismo apellido en distinta caja, desempata el nombre (también con tilde)."""
        crear_transportista("t1@infoponia.com", nombre="Zoe", apellido="vera")
        crear_transportista("t2@infoponia.com", nombre="Álex", apellido="Vera")
        crear_transportista("t3@infoponia.com", nombre="Berta", apellido="VERA")

        self.assertEqual(self.nombres(), ["Álex Vera", "Berta VERA", "Zoe vera"])

    def test_regla_5_con_el_mismo_nombre_completo_desempata_el_pk(self):
        """PROD-CNS-INV regla 5 *(MAE-05)*: dos cuentas con apellido y nombre iguales salen por orden de creación."""
        primera = crear_transportista("t1@infoponia.com", nombre="Ana", apellido="vera")
        segunda = crear_transportista("t2@infoponia.com", nombre="Ana", apellido="Vera")

        lista = invernaderos.transportistas_sin_invernadero(self.gerente)

        self.assertEqual([t.pk for t in lista], [primera.pk, segunda.pk])

    def test_regla_5_pide_la_colacion_es_x_icu_en_el_sql(self):
        """D-NN-qa punto 4: la lista se ordena en la base con ``es-x-icu``; no depende del orden con que se creó la base."""
        crear_transportista("t1@infoponia.com", nombre="Ana", apellido="Álvarez")

        with CaptureQueriesContext(connection) as consultas:
            invernaderos.transportistas_sin_invernadero(self.gerente)

        self.assertTrue(any("es-x-icu" in c["sql"] for c in consultas.captured_queries))


class CandidatosOrdenTests(ConGeoref, TestCase):
    """Regla 8 de PROD-MOD-INV *(MAE-05)*: ``candidatos`` sin invernadero primero, después por nombre del invernadero, apellido,
    nombre y ``pk``, con acentos."""

    def setUp(self):
        self.gerente = crear_gerente()
        self.destino = crear_invernadero("Destino")
        self.apice = crear_invernadero("Ápice")
        self.bosque = crear_invernadero("Bosque")
        self.zeta = crear_invernadero("Zeta")

    def en(self, invernadero, apellido, nombre="Ana", email=None):
        """Un Transportista activo asignado a ``invernadero``."""
        cuenta = crear_transportista(email or f"{apellido.lower()}{nombre.lower()}@infoponia.com", nombre=nombre, apellido=apellido)
        asignar_transportista(cuenta, invernadero)
        return cuenta

    def lista(self):
        return servicio().candidatos(self.gerente, self.destino.pk)

    def test_regla_8_ofrece_los_activos_sin_invernadero_y_los_de_otros_con_su_invernadero(self):
        """PROD-MOD-INV regla 8: sin invernadero primero, después por invernadero y por nombre (mismo caso que la prueba de
        ``test_prod_mod_inv_transportistas.py``, con apellidos con tilde)."""
        diego = crear_transportista("diego@infoponia.com", nombre="Diego", apellido="Ñandú")
        ana = self.en(self.bosque, "Álvarez")
        carla = self.en(self.bosque, "Sosa", nombre="Carla")

        self.assertEqual(
            [(c.transportista.pk, c.invernadero.pk if c.invernadero else None) for c in self.lista()],
            [(diego.pk, None), (ana.pk, self.bosque.pk), (carla.pk, self.bosque.pk)],
        )

    def test_regla_8_el_invernadero_con_tilde_va_antes_que_bosque(self):
        """PROD-MOD-INV regla 8 y D-NN-qa punto 4: «Ápice» va antes de «Bosque» y de «Zeta», no al final por la tilde."""
        en_zeta = self.en(self.zeta, "Alonso")
        en_bosque = self.en(self.bosque, "Alonso", nombre="Beto")
        en_apice = self.en(self.apice, "Zúñiga")

        self.assertEqual(
            [c.transportista.pk for c in self.lista()], [en_apice.pk, en_bosque.pk, en_zeta.pk]
        )

    def test_regla_8_dentro_de_un_invernadero_alvarez_va_entre_alonso_y_benitez(self):
        """PROD-MOD-INV regla 8 y D-NN-qa punto 4: dentro del mismo invernadero, por apellido con la tilde junto a su letra."""
        benitez = self.en(self.bosque, "Benítez")
        alvarez = self.en(self.bosque, "Álvarez")
        alonso = self.en(self.bosque, "Alonso")

        self.assertEqual([c.transportista.pk for c in self.lista()], [alonso.pk, alvarez.pk, benitez.pk])

    def test_regla_8_nandu_va_despues_de_nunez_y_antes_de_ortiz(self):
        """PROD-MOD-INV regla 8 y D-NN-qa punto 4: entre los sin invernadero, la ñ va después de la n y antes de la o."""
        ortiz = crear_transportista("t1@infoponia.com", nombre="Rosa", apellido="Ortiz")
        nandu = crear_transportista("t2@infoponia.com", nombre="Luis", apellido="Ñandú")
        nunez = crear_transportista("t3@infoponia.com", nombre="Pía", apellido="Núñez")

        self.assertEqual([c.transportista.pk for c in self.lista()], [nunez.pk, nandu.pk, ortiz.pk])

    def test_regla_8_mayusculas_mezcladas_y_desempate_por_nombre_y_pk(self):
        """PROD-MOD-INV regla 8: «vera» y «Vera» no se distinguen; desempata el nombre y, si es igual, el ``pk``."""
        zoe = crear_transportista("t1@infoponia.com", nombre="Zoe", apellido="vera")
        alex = crear_transportista("t2@infoponia.com", nombre="Álex", apellido="Vera")
        ana_1 = crear_transportista("t3@infoponia.com", nombre="Ana", apellido="vera")
        ana_2 = crear_transportista("t4@infoponia.com", nombre="Ana", apellido="Vera")

        self.assertEqual(
            [c.transportista.pk for c in self.lista()], [alex.pk, ana_1.pk, ana_2.pk, zoe.pk]
        )

    def test_regla_8_pide_la_colacion_es_x_icu_en_el_sql(self):
        """D-NN-qa punto 4: la lista se ordena en la base con ``es-x-icu``, también por el nombre del invernadero."""
        self.en(self.apice, "Álvarez")

        with CaptureQueriesContext(connection) as consultas:
            self.lista()

        self.assertTrue(any("es-x-icu" in c["sql"] for c in consultas.captured_queries))
