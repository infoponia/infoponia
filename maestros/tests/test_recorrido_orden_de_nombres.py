# Recorrido de QA-02b · El orden alfabético de los nombres no depende de la base (docs/patrones/verificacion_a_mano.md, D-96).
# El Gerente mira, con el cliente de Django, las dos pantallas que usan las listas de transportistas: el Inicio («Personal por
# asignar», regla 5 de PROD-CNS-INV) y la ventana «Agregar transportista» (regla 8 de PROD-MOD-INV), con apellidos con tilde, con
# ñ y con mayúsculas mezcladas. Por rol: un Agrónomo no entra a la ventana (403). Fuente del orden: D-NN-qa, punto 4.

from django.test import TestCase
from django.urls import reverse

from core.tests.fabricas import crear_gerente
from maestros.tests.fabricas import (
    ConGeoref,
    asignar_transportista,
    crear_agronomo,
    crear_invernadero,
    crear_transportista,
)


def posiciones(contenido, textos):
    """La posición de cada texto en el HTML, para comprobar el orden en que aparecen (falla si alguno no está)."""
    resultado = []
    for texto in textos:
        indice = contenido.find(texto)
        assert indice >= 0, f"No aparece «{texto}» en la pantalla."
        resultado.append(indice)
    return resultado


class RecorridoDeOrdenDeNombresTests(ConGeoref, TestCase):
    """Recorrido de punta a punta del orden de los transportistas en el Inicio y en la ventana de agregar."""

    def test_recorrido_el_gerente_ve_los_transportistas_ordenados_con_acentos(self):
        """QA-02b, D-NN-qa punto 4: Inicio y ventana «Agregar transportista» del Gerente, por apellido con tilde y ñ."""
        gerente = crear_gerente()
        destino = crear_invernadero("Destino")
        apice = crear_invernadero("Ápice")
        bosque = crear_invernadero("Bosque")
        # Sin invernadero: salen en el Inicio y primero en la ventana.
        for i, (nombre, apellido) in enumerate([("Rosa", "Ortiz"), ("Luis", "Ñandú"), ("Pía", "Núñez"), ("Eva", "Benítez"),
                                                ("Ana", "Álvarez"), ("Iván", "Alonso"), ("Zoe", "vera"), ("Óscar", "Vera")]):
            crear_transportista(f"sin{i}@infoponia.com", nombre=nombre, apellido=apellido)
        # Con invernadero: salen solo en la ventana, «Ápice» antes de «Bosque».
        asignar_transportista(crear_transportista("b@infoponia.com", nombre="Beto", apellido="Zúñiga"), bosque)
        asignar_transportista(crear_transportista("a@infoponia.com", nombre="Alba", apellido="Zapata"), apice)
        self.client.force_login(gerente)

        inicio = self.client.get(reverse("core:inicio")).content.decode()
        ventana = self.client.get(reverse("maestros:transportista_agregar", args=[destino.pk])).content.decode()

        esperado = ["Iván Alonso", "Ana Álvarez", "Eva Benítez", "Pía Núñez", "Luis Ñandú", "Rosa Ortiz", "Óscar Vera", "Zoe vera"]
        self.assertEqual(posiciones(inicio, esperado), sorted(posiciones(inicio, esperado)))
        self.assertEqual(posiciones(ventana, esperado), sorted(posiciones(ventana, esperado)))
        # En la ventana, después de los sin invernadero van los de «Ápice» y los de «Bosque», en ese orden.
        con_invernadero = ["Alba Zapata", "Beto Zúñiga"]
        self.assertEqual(posiciones(ventana, con_invernadero), sorted(posiciones(ventana, con_invernadero)))
        self.assertLess(posiciones(ventana, ["Zoe vera"])[0], posiciones(ventana, ["Alba Zapata"])[0])

    def test_recorrido_el_agronomo_no_entra_a_la_ventana_de_agregar(self):
        """QA-02b, regla 8 de PROD-MOD-INV: solo el Gerente (el orden nuevo no cambia el alcance)."""
        destino = crear_invernadero("Destino")
        self.client.force_login(crear_agronomo())

        respuesta = self.client.get(reverse("maestros:transportista_agregar", args=[destino.pk]))

        self.assertEqual(respuesta.status_code, 403)
