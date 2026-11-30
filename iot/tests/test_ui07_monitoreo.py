# Pruebas de UI-07 (D-109; UX-13) en Monitoreo de IoT: las variables van en tarjetas con su rótulo (una grilla) y, si ningún sensor tiene lecturas, hay UN solo «Todavía no llegaron lecturas del
# nodo» en vez de un «Sin lecturas» por sensor. Solo presentación: los datos, los estados, los umbrales, los gráficos y el refresco de 30 s no cambian. Se usa la base de `test_monitoreo_vistas.py`.

import re
from datetime import timedelta

from django.utils import timezone

from iot.models import Hardware
from iot.tests import fabricas
from iot.tests.test_monitoreo_vistas import HTMX, MonitoreoVistasBase, atributos_del_panel

AVISO = "Todavía no llegaron lecturas del nodo."
SIN_LECTURAS_DEL_PERIODO = "Sin lecturas en este período"
SIN_DATOS_DEL_NIVEL = "Todavía no informó datos"


def tarjetas(html):
    """El nombre de cada tarjeta de sensor («Sensor de humedad»), en orden. El identificador ya no se ve: va en el `title` (UI-04, UX-06)."""
    return re.findall(r'<div class="sens[^"]*">\s*<div class="sh"><span class="id"[^>]*>([^<]*)</span>', html)


class MonitoreoPorVariableVistaTests(MonitoreoVistasBase):
    """UX-13: el rótulo por variable, una tarjeta por sensor y el estado vacío único."""

    def setUp(self):
        super().setUp()
        self.temperatura = fabricas.sensor(self.sistema, "norte/temperatura")
        self.humedad = fabricas.sensor(self.sistema, "norte/humedad", "humedad")
        self.nivel = fabricas.sensor(self.sistema, "norte/nivel", "nivel_solucion")
        self.entrar(self.laura)

    def lectura_de(self, sensor):
        Hardware.objects.filter(pk=sensor.pk).update(ultimo_mensaje_en=timezone.now() - timedelta(minutes=1))
        return fabricas.telemetria(sensor, "22", medida_en=timezone.now() - timedelta(minutes=1))

    def test_ui07_sin_lecturas_hay_un_solo_aviso_y_una_tarjeta_por_sensor_con_su_situacion(self):
        """Ningún sensor con lecturas: un solo «Todavía no llegaron lecturas del nodo»; cada tarjeta lleva su nombre por tipo, el sector y la situación («Sin confirmar»), sin «—», sin «hace…» y sin el recuadro de cada sensor."""
        for htmx in (False, True):
            with self.subTest(htmx=htmx):
                respuesta = self.pagina(htmx=htmx)
                html = respuesta.content.decode()
                self.assertFalse(respuesta.context["hay_lecturas"])
                self.assertEqual(html.count(AVISO), 1)
                self.assertEqual(sorted(tarjetas(html)), ["Sensor de humedad", "Sensor de nivel de la solución", "Sensor de temperatura"])
                self.assertEqual(html.count("Sin confirmar"), 3)
                for ausente in (SIN_LECTURAS_DEL_PERIODO, SIN_DATOS_DEL_NIVEL, 'class="big"', 'class="spark'):
                    self.assertNotIn(ausente, html)

    def test_ui07_cada_variable_tiene_su_rotulo_con_la_cantidad_de_sensores(self):
        """El rótulo de cada variable es un encabezado (`h3`, debajo del `h2` «Sensores») con su cantidad de sensores; sin saltar niveles."""
        html = self.pagina().content.decode()
        self.assertEqual(re.findall(r'<h3 id="sgrupo-([a-z_]+)">([^<]*)</h3>', html), [("temperatura", "Temperatura"), ("humedad", "Humedad"), ("nivel_solucion", "Nivel de la solución")])
        self.assertEqual(html.count('class="sgrupo"'), 3)
        self.assertEqual(html.count('class="xs muted">1 sensor</span>'), 3)
        self.assertLess(html.index("Sensores</h2>"), html.index('<h3 id="sgrupo-temperatura"'))

    def test_ui07_con_una_sola_lectura_entre_varios_sensores_desaparece_el_aviso(self):
        """Caso mixto: un sensor con lectura y los otros sin dato: no aparece el aviso general y los sensores sin dato conservan su estado de hoy («Sin lecturas en este período», «Todavía no informó datos»)."""
        self.lectura_de(self.temperatura)
        respuesta = self.pagina()
        html = respuesta.content.decode()
        self.assertTrue(respuesta.context["hay_lecturas"])
        self.assertNotIn(AVISO, html)
        self.assertIn("22 °C", html)
        self.assertEqual(html.count(SIN_LECTURAS_DEL_PERIODO), 1)  # la humedad, sin datos
        self.assertEqual(html.count(SIN_DATOS_DEL_NIVEL), 1)  # el nivel, sin datos
        self.assertEqual(len(tarjetas(html)), 3)

    def test_ui07_hay_lecturas_cambia_a_verdadero_con_una_sola_lectura_entre_muchos_sensores(self):
        """`hay_lecturas` es falso con diez sensores sin lecturas y pasa a verdadero con una sola (la del último)."""
        otros = [fabricas.sensor(self.sistema, f"norte/extra{i}") for i in range(10)]
        self.assertFalse(self.pagina().context["hay_lecturas"])
        self.lectura_de(otros[-1])
        self.assertTrue(self.pagina().context["hay_lecturas"])

    def test_ui07_el_refresco_trae_el_aviso_y_con_la_primera_lectura_ya_no(self):
        """El fragmento del refresco de 30 s sale del mismo contexto que la página: con el nodo sin lecturas trae el aviso; después de la primera lectura, el siguiente refresco ya no. Sigue siendo el `#panel` con sus `hx-*`."""
        antes = self.pagina(htmx=True).content.decode()
        self.assertEqual(antes.count(AVISO), 1)
        self.lectura_de(self.nivel)
        despues = self.pagina(htmx=True)
        html = despues.content.decode()
        self.assertNotIn(AVISO, html)
        self.assertTrue(despues.context["hay_lecturas"])
        atributos = atributos_del_panel(html)
        self.assertIn("every 30s", atributos["hx-trigger"])
        self.assertEqual(atributos["hx-swap"], "outerHTML")
        self.assertNotIn("<html", html)

    def test_ui07_el_aviso_no_se_anuncia_en_cada_refresco(self):
        """El aviso no lleva `role="status"` (el refresco cada 30 s lo reemplazaría y lo repetiría a los lectores de pantalla); es un texto más del bloque «Sensores»."""
        html = self.pagina().content.decode()
        etiqueta = re.search(r'<div class="alert alert-info sensores-vacio"[^>]*>', html).group(0)
        self.assertNotIn("role=", etiqueta)

    def test_ui07_sin_sensores_dice_que_no_hay_y_no_el_aviso_de_lecturas(self):
        """Un invernadero con sistema y sin sensores: «No hay sensores registrados en este invernadero.», sin «Todavía no llegaron lecturas»."""
        otro = fabricas.sistema(self.libre)
        respuesta = self.pagina(self.gerente, invernadero=self.libre.pk)
        html = respuesta.content.decode()
        self.assertIn("No hay sensores registrados en este invernadero.", html)
        self.assertNotIn(AVISO, html)
        self.assertEqual(otro.invernadero_id, self.libre.pk)

    def test_ui07_no_cambian_los_nombres_que_usan_el_refresco_y_el_resto_de_las_pantallas(self):
        """Las clases y los `id` del refresco y de las pruebas de IoT siguen: `#panel`, `.sensgrid`, `.sens`, `.sh`, `.id`, `.status-badge`, `#form-periodo` y `#ventana-confirmar`."""
        self.lectura_de(self.temperatura)
        html = self.pagina().content.decode()
        for nombre in ('id="panel"', 'class="sensgrid"', 'class="sens', 'class="sh"', 'class="id"', 'status-badge', 'id="form-periodo"', 'id="ventana-confirmar"', "<details"):
            self.assertIn(nombre, html)
