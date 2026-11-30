# Recorrido de UI-07 (UX-13; D-96, docs/patrones/verificacion_a_mano.md) con el cliente de Django: el Monitoreo de un invernadero cuyo nodo todavía no mandó nada, hasta que llega la primera lectura y el refresco
# automático de 30 s la trae. No reemplaza la «Verificación a mano»: el ancho de la grilla (1366 px y 360 px) y el refresco real son de un navegador.
#
# 1. Sin lecturas, la página trae las variables con su rótulo, una tarjeta por sensor con su situación y UN solo «Todavía no llegaron lecturas del nodo». 2. El Gerente ve lo mismo. 3. Llega la primera lectura de un
# sensor entre varios: el siguiente refresco ya no trae el aviso, trae el valor, y los sensores sin dato conservan su estado. 4. Con los siete días, igual. 5. Un rol sin acceso recibe 403.

import re
from datetime import timedelta

from django.utils import timezone

from core.tests.fabricas import crear_capataz
from iot.models import Hardware
from iot.tests import fabricas
from iot.tests.test_monitoreo_vistas import MonitoreoVistasBase, atributos_del_panel
from iot.tests.test_ui07_monitoreo import AVISO, SIN_DATOS_DEL_NIVEL, SIN_LECTURAS_DEL_PERIODO, tarjetas


class RecorridoDeMonitoreoPorVariableTests(MonitoreoVistasBase):
    def test_recorrido_del_nodo_sin_lecturas_a_la_primera_lectura(self):
        temperatura = fabricas.sensor(self.sistema, "norte/temperatura")
        fabricas.sensor(self.sistema, "norte/humedad", "humedad")
        fabricas.sensor(self.sistema, "norte/nivel", "nivel_solucion")
        # ---- 1. El Agrónomo abre Monitoreo: rótulos, una tarjeta por sensor con su situación y un solo aviso ----
        self.entrar(self.laura)
        inicial = self.pagina().content.decode()
        self.assertEqual(inicial.count(AVISO), 1)
        self.assertEqual(sorted(tarjetas(inicial)), ["Sensor de humedad", "Sensor de nivel de la solución", "Sensor de temperatura"])
        self.assertEqual(re.findall(r'<h3 id="sgrupo-[a-z_]+">([^<]*)</h3>', inicial), ["Temperatura", "Humedad", "Nivel de la solución"])
        self.assertEqual(inicial.count("Sin confirmar"), 3)
        for ausente in (SIN_LECTURAS_DEL_PERIODO, SIN_DATOS_DEL_NIVEL):
            self.assertNotIn(ausente, inicial)
        # ---- 2. El Gerente (que solo consulta Norte) ve lo mismo ----
        self.assertEqual(self.pagina(self.gerente, invernadero=self.norte.pk).content.decode().count(AVISO), 1)
        # ---- 3. Llega la primera lectura de un sensor: el refresco (HTMX) trae el valor y ya no el aviso ----
        self.entrar(self.laura)
        Hardware.objects.filter(pk=temperatura.pk).update(ultimo_mensaje_en=timezone.now() - timedelta(minutes=1))
        fabricas.telemetria(temperatura, "22", medida_en=timezone.now() - timedelta(minutes=1))
        refresco = self.pagina(htmx=True).content.decode()
        self.assertNotIn(AVISO, refresco)
        self.assertIn("22 °C", refresco)
        self.assertIn("every 30s", atributos_del_panel(refresco)["hx-trigger"])
        self.assertEqual(refresco.count(SIN_LECTURAS_DEL_PERIODO), 1)  # la humedad, sin dato, conserva su estado
        self.assertEqual(refresco.count(SIN_DATOS_DEL_NIVEL), 1)
        self.assertEqual(len(tarjetas(refresco)), 3)
        self.assertNotIn(AVISO, self.pagina().content.decode())  # la página entera, igual
        # ---- 4. Con el período de 7 días, igual ----
        self.assertNotIn(AVISO, self.pagina(htmx=True, periodo="168").content.decode())
        # ---- 5. Sin acceso: 403 ----
        self.assertEqual(self.pagina(crear_capataz()).status_code, 403)
