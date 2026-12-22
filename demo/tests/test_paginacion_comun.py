# Pruebas de UI-04 (UX-36, D-109 punto 7; texto actualizado en UI-15): todas las listas paginadas usan el mismo parcial `core/_paginacion.html`, con el mismo texto («153 clientes» y, en el celular, «Página 2 de 4») y enlaces que
# conservan los filtros de la lista. Dos niveles: el parcial solo (con y sin HTMX) y cada lista dibujada con una página de ejemplo y un filtro activo. Viven en `demo` (nivel 9) porque
# miran listas de cinco apps. Las vistas, los filtros y el nombre del parámetro (`pagina`) no cambian.

import re
from html import unescape

from django.core.paginator import Paginator
from django.template.loader import render_to_string
from django.test import RequestFactory, SimpleTestCase, TestCase

from core.tests.fabricas import crear_gerente


class FilasSinContenido:
    """Una lista de `total` filas que al cortarla da una página vacía: alcanza para dibujar la paginación sin armar los datos de cada fila."""

    def __init__(self, total):
        self.total = total

    def __len__(self):
        return self.total

    def __getitem__(self, corte):
        return []


def pagina(numero, total=100, por_pagina=25):
    """La página `numero` de una lista de `total` filas (sin contenido)."""
    return Paginator(FilasSinContenido(total), por_pagina).get_page(numero)


def enlaces(html):
    """Los `href` de «Anterior» y «Siguiente», sin entidades (UI-15: los números de página llevan los suyos, que prueba `PaginacionTests`)."""
    return [unescape(h) for h in re.findall(r'<a class="pag" href="([^"]*pagina=\d+)"[^>]*>(?:Anterior|Siguiente)</a>', html)]


class ParcialDePaginacionTests(SimpleTestCase):
    """`core/_paginacion.html` solo."""

    def dibujar(self, **extra):
        contexto = {"numero": 2, "paginas": 4, "cantidad": 153, "sustantivo": "clientes", "base": "q=Ana&estado=activo", **extra}
        return render_to_string("core/_paginacion.html", contexto)

    def test_d109_un_solo_texto_con_la_pagina_el_total_y_el_sustantivo(self):
        """D-109 punto 7 (UX-36; UI-15, ficha BarraFiltros): el total con su sustantivo («153 clientes», sin `por_pagina`), «Página 2 de 4» para el celular, y «Anterior» y «Siguiente»."""
        html = self.dibujar()
        self.assertIn("153 clientes", html)
        self.assertIn("Página 2 de 4", html)
        self.assertIn(">Anterior<", html)
        self.assertIn(">Siguiente<", html)

    def test_d109_los_enlaces_conservan_los_filtros_y_el_parametro_sigue_siendo_pagina(self):
        """D-109 punto 2: el parcial no cambia cómo se arman las URL: la cadena de filtros de la lista y `pagina=`."""
        self.assertEqual(enlaces(self.dibujar()), ["?q=Ana&estado=activo&pagina=1", "?q=Ana&estado=activo&pagina=3"])
        self.assertEqual(enlaces(self.dibujar(base="")), ["?pagina=1", "?pagina=3"])

    def test_d109_en_los_extremos_falta_el_enlace_que_no_existe(self):
        """La primera página no tiene el enlace «Anterior» y la última no tiene el de «Siguiente» (UI-15: se ven atenuados, sin enlace y sin que los lea el lector de pantalla)."""
        primera, ultima = self.dibujar(numero=1), self.dibujar(numero=4)
        self.assertNotRegex(primera, r'<a [^>]*>Anterior</a>')
        self.assertIn('<span class="pag pag-inactiva" aria-hidden="true">Anterior</span>', primera)
        self.assertNotRegex(ultima, r'<a [^>]*>Siguiente</a>')
        self.assertIn('<span class="pag pag-inactiva" aria-hidden="true">Siguiente</span>', ultima)

    def test_d109_con_una_sola_pagina_no_se_muestra_salvo_que_la_lista_pida_su_total(self):
        """Con una página no hay paginación; con `siempre` (auditoría, comandos, mantenimientos) queda el total: «1 comando»."""
        self.assertEqual(self.dibujar(numero=1, paginas=1).strip(), "")
        html = self.dibujar(numero=1, paginas=1, cantidad=1, sustantivo="comandos", singular="comando", siempre=True)
        self.assertIn("1 comando<", html)
        self.assertNotIn("Página 1", html)
        self.assertIn("3 comandos", self.dibujar(numero=1, paginas=1, cantidad=3, sustantivo="comandos", singular="comando", siempre=True))

    def test_d109_las_listas_con_htmx_llevan_los_mismos_atributos_de_siempre(self):
        """Los enlaces de una lista que cambia solo su tabla llevan `hx-get` (la misma URL), `hx-target` y, si la lista lo pide, `hx-push-url`; sin JavaScript sirve el `href`."""
        html = self.dibujar(ruta="/auditoria/", hx_target="#tabla-auditoria", hx_push="true")
        self.assertIn('href="/auditoria/?q=Ana&amp;estado=activo&amp;pagina=3"', html)
        self.assertIn('hx-get="/auditoria/?q=Ana&amp;estado=activo&amp;pagina=3"', html)
        self.assertIn('hx-target="#tabla-auditoria"', html)
        self.assertIn('hx-push-url="true"', html)
        sin_push = self.dibujar(ruta="/produccion/bitacora/", hx_target="#bitacora-resultados", hx_swap="innerHTML show:none")
        self.assertIn('hx-swap="innerHTML show:none"', sin_push)
        self.assertNotIn("hx-push-url", sin_push)
        self.assertNotIn("hx-get", self.dibujar())

    def test_d109_todos_los_enlaces_de_pagina_tienen_el_mismo_estilo(self):
        """Un solo estilo para todas las listas (UI-15: `pag`, el de la ficha BarraFiltros, en lugar de `btn btn-ghost btn-sm`)."""
        self.assertEqual(self.dibujar().count('class="btn btn-ghost btn-sm"'), 0)
        self.assertEqual(len(re.findall(r'<a class="pag" href=', self.dibujar())), 5)  # Anterior, 1, 3, 4 y Siguiente


class ListasConElParcialTests(TestCase):
    """Cada lista dibujada con la página 2 y un filtro activo: el enlace conserva el filtro y el texto es el común."""

    def setUp(self):
        self.solicitud = RequestFactory().get("/")
        self.solicitud.user = crear_gerente()

    def dibujar(self, plantilla, **contexto):
        return render_to_string(plantilla, {"user": self.solicitud.user, **contexto}, request=self.solicitud)

    def comprobar(self, plantilla, esperado, sustantivo, **contexto):
        html = self.dibujar(plantilla, **contexto)
        self.assertIn(f"100 {sustantivo}", unescape(html))
        self.assertIn("Página 2 de 4", unescape(html))
        self.assertEqual(enlaces(html), esperado)

    def test_d109_clientes_conserva_la_busqueda_y_el_estado(self):
        self.comprobar("comercial/clientes/lista.html", ["?q=Ana&estado=activo&pagina=1", "?q=Ana&estado=activo&pagina=3"], "clientes", pagina=pagina(2), q="Ana", estado="activo")

    def test_d109_cobranza_conserva_la_vista_y_el_estado(self):
        self.comprobar("comercial/cobranza/lista.html", ["?vista=cobros&estado=anulado&pagina=1", "?vista=cobros&estado=anulado&pagina=3"], "cobros", datos={"pagina": pagina(2)}, filtros={"estado": "anulado"}, vista="cobros")

    def test_d109_compra_ventas_conserva_los_filtros(self):
        self.comprobar("comercial/contratos/lista.html", ["?estado=abierta&pagina=1", "?estado=abierta&pagina=3"], "compra-ventas", pagina=pagina(2), consulta="estado=abierta")

    def test_d109_suministros_conserva_los_filtros(self):
        self.comprobar("comercial/suministros/lista.html", ["?estado=vigente&pagina=1", "?estado=vigente&pagina=3"], "suministros", pagina=pagina(2), consulta="estado=vigente")

    def test_d109_el_calendario_de_un_suministro_pagina_sin_filtros(self):
        from types import SimpleNamespace

        self.comprobar("comercial/suministros/calendario.html", ["?pagina=1", "?pagina=3"], "períodos", pagina=pagina(2), s=SimpleNamespace(codigo="SUM-0001", pk=1))

    def test_d109_entregas_y_solicitudes_conservan_los_filtros(self):
        self.comprobar("comercial/entregas/_tabla.html", ["?estado=a_realizar&pagina=1", "?estado=a_realizar&pagina=3"], "entregas", datos={"pagina": pagina(2)}, consulta="estado=a_realizar")
        self.comprobar("comercial/solicitudes/_tabla.html", ["?estado=pendiente&pagina=1", "?estado=pendiente&pagina=3"], "solicitudes", datos={"pagina": pagina(2)}, consulta="estado=pendiente")
