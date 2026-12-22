# Pruebas de UI-15 (componentes comunes; D-01-ui puntos 7 a 10; fichas de docs/diseno/componentes/). Cada clase prueba una pieza que `core` deja para toda la
# aplicación: la plantilla base de la ventana, el aviso breve, el aviso, «Qué va a pasar», el estado vacío, la paginación, las pestañas, «Más filtros», la lista
# del celular, las opciones, el selector, el resumen lateral y los parciales de la ficha, el pendiente y el indicador. Dibujan cada pieza sola, con datos
# propios; lo que solo un navegador ve (el temporizador del aviso, el selector abierto, el resumen en vivo) va a la «Verificación a mano» de la tarea.

import json
import re
from decimal import ROUND_HALF_UP, Decimal
from html import unescape
from pathlib import Path

from django.conf import settings
from django.template import engines
from django.template.loader import render_to_string
from django.test import RequestFactory, SimpleTestCase, TestCase

from comercial.templatetags.comercial import pesos as pesos_comercial
from contabilidad.templatetags.formato_contable import pesos as pesos_contabilidad
from core.forms import FormularioVincularCuenta
from core.tests.fabricas import crear_gerente
from inventario.templatetags.formato_inventario import pesos as pesos_inventario


def dibujar(plantilla, **contexto):
    """Dibuja una plantilla del repo con el contexto dado."""
    return render_to_string(plantilla, contexto)


def desde_texto(texto, **contexto):
    """Dibuja una plantilla escrita acá (para las piezas que se usan extendiéndolas o con una etiqueta de bloque)."""
    return engines["django"].from_string(texto).render(contexto)


def _css():
    """Texto de la hoja de estilos del sistema."""
    return (Path(settings.BASE_DIR) / "core/static/core/css/infoponia.css").read_text(encoding="utf-8")


def _js(nombre):
    """Texto de un script propio."""
    return (Path(settings.BASE_DIR) / "core/static/core/js" / nombre).read_text(encoding="utf-8")


def _regla(css, selector):
    """Contenido de la regla ``selector{...}`` (la última que coincide: las de UI-15 van al final de la hoja)."""
    coincidencias = re.findall(r"(?<![\w-])" + re.escape(selector) + r"\{([^}]*)\}", css)
    assert coincidencias, f"no hay una regla {selector}"
    return coincidencias[-1]


def _regla_base(css, selector):
    """Contenido de la PRIMERA regla ``selector{...}`` (la de escritorio; la última puede ser la del celular)."""
    return re.search(r"(?<![\w-])" + re.escape(selector) + r"\{([^}]*)\}", css).group(1)


class VentanaTests(TestCase):
    """UI-15 paso 1 (ficha Ventana): la plantilla base `core/componentes/ventana.html` y las tres ventanas de `core` que la extienden."""

    PLANTILLA = (
        '{% extends "core/componentes/ventana.html" %}'
        "{% block titulo %}Anular el cobro COB-0001{% endblock %}"
        "{% block cuerpo %}<p>Cuerpo</p>{% endblock %}"
    )

    def test_ui15_se_dibuja_con_los_dos_tamanos(self):
        """Ficha Ventana: «simple» (480 px) y «consecuencias» (640 px); sin pedir tamaño, el de las consecuencias."""
        self.assertIn("ventana-consecuencias", desde_texto(self.PLANTILLA))
        self.assertIn("ventana-simple", desde_texto(self.PLANTILLA, tamano="simple"))
        self.assertNotIn("ventana-simple", desde_texto(self.PLANTILLA))
        css = _css()
        self.assertIn("max-width:480px", _regla(css, ".ventana-simple"))
        self.assertIn("max-width:var(--ancho-ventana)", _regla(css, ".ventana-consecuencias"))

    def test_ui15_es_un_dialogo_con_su_titulo(self):
        """Ficha Ventana: `role="dialog"`, `aria-modal` y `aria-labelledby` que apunta al título (el marcado que `abrirVentana` espera)."""
        html = desde_texto(self.PLANTILLA)
        self.assertIn('<div class="ov" data-ventana>', html)
        self.assertIn('role="dialog"', html)
        self.assertIn('aria-modal="true"', html)
        self.assertRegex(html, r'(?s)aria-labelledby="(ventana-titulo)".*?<h2 id="\1">Anular el cobro COB-0001</h2>')
        otro = desde_texto(self.PLANTILLA, id_titulo="titulo-propio")
        self.assertRegex(otro, r'(?s)aria-labelledby="(titulo-propio)".*?<h2 id="\1">')

    def test_ui15_volver_es_un_boton_secundario_que_cierra_y_va_a_la_izquierda(self):
        """Ficha Ventana: «Volver» secundario (`btn-ghost`) con `data-cerrar-ventana`, a la izquierda de la acción; sin JavaScript es un enlace."""
        html = desde_texto(self.PLANTILLA + "{% block volver_url %}/atras/{% endblock %}{% block acciones %}<button>Anular cobro</button>{% endblock %}")
        self.assertIn('<a class="btn btn-ghost" href="/atras/" data-cerrar-ventana>Volver</a>', html)
        self.assertLess(html.index("Volver"), html.index("Anular cobro"))
        self.assertLess(html.index('class="acts-izq"'), html.index('class="acts-der"'))

    def test_ui15_la_accion_destructiva_usa_btn_danger_solo_si_se_pide(self):
        """Ficha Ventana: el botón final es crítico (`btn-danger`) solo si la acción es destructiva; si no, principal. Apunta al formulario con `form`."""
        base = self.PLANTILLA + "{% block acciones %}{% with accion_texto='Anular cobro' formulario='f-anular' enviando='Anulando…' %}{{ block.super }}{% endwith %}{% endblock %}"
        principal = desde_texto(base)
        self.assertIn('<button class="btn btn-primary" type="submit" form="f-anular" data-enviando="Anulando…">Anular cobro</button>', principal)
        self.assertNotIn("btn-danger", principal)
        destructiva = desde_texto(base, destructiva=True)
        self.assertIn('<button class="btn btn-danger" type="submit" form="f-anular"', destructiva)

    def test_ui15_en_el_celular_es_pantalla_entera_con_los_botones_abajo(self):
        """Ficha Ventana: en menos de 760 px, a pantalla entera y el pie fijo abajo; solo la ventana nueva (`.ventana`) cambia."""
        css = _css()
        bloque = re.search(r"@media\(max-width:760px\)\{\s*\.ov:has\(> \.ventana\)\{([^}]*)\}\s*\.modal\.ventana\{([^}]*)\}\s*\.ventana \.acts\{([^}]*)\}", css)
        self.assertIsNotNone(bloque, "falta el bloque de la ventana a pantalla entera")
        self.assertIn("padding:0", bloque.group(1))
        self.assertIn("height:100%", bloque.group(2))
        self.assertIn("border-radius:0", bloque.group(2))
        self.assertIn("position:sticky", bloque.group(3))
        self.assertIn("bottom:0", bloque.group(3))

    def test_ui15_las_tres_ventanas_migradas_extienden_la_base_y_conservan_sus_textos(self):
        """Paso 1: vincular, desvincular y las de `_ventana_confirmar` (restablecer, reactivar y baja) siguen con sus textos, `name`, `action` y botones."""
        cuenta = crear_gerente(email="otra@infoponia.com", nombre="Marta", apellido="Villalba")
        usuario = crear_gerente(email="gerente.dos@infoponia.com", activo=False, nombre="Rosa", apellido="Paz")
        vincular = dibujar("core/_ventana_vincular.html", form=FormularioVincularCuenta())
        self.assertIn("ventana-simple", vincular)
        self.assertIn("<h2 id=\"ventana-titulo\">Vincular cuenta</h2>", vincular)
        self.assertIn('name="email"', vincular)
        self.assertRegex(vincular, r'<form id="formulario-vincular" method="post" action="/[^"]*" novalidate>')
        self.assertIn('form="formulario-vincular" data-enviando="Vinculando…">Vincular</button>', vincular)
        self.assertIn("data-cerrar-ventana>Cancelar</a>", vincular)

        desvincular = dibujar("core/_ventana_desvincular.html", cuenta=cuenta)
        self.assertIn("¿Desvincular esta cuenta?", desvincular)
        self.assertIn('<button class="btn btn-danger" type="submit" form="formulario-desvincular" data-enviando="Desvinculando…">Desvincular</button>', desvincular)
        self.assertIn("data-cerrar-ventana data-foco-inicial>Cancelar</a>", desvincular)
        self.assertIn("Salir del grupo", dibujar("core/_ventana_desvincular.html", cuenta=cuenta, propia=True))

        for accion, titulo, boton, clase in (
            ("baja", "¿Dar de baja esta cuenta?", "Dar de baja", "btn-danger"),
            ("restablecer", "¿Restablecer el acceso?", "Restablecer", "btn-primary"),
            ("quitar_foto", "¿Quitar la foto de perfil?", "Quitar foto", "btn-danger"),
        ):
            with self.subTest(accion=accion):
                html = dibujar("core/usuarios/_ventana_confirmar.html", cuenta=usuario, accion=accion, user=cuenta, formulario=None)
                self.assertIn(titulo, html)
                self.assertRegex(html, rf'<button class="btn {clase}" type="submit" form="formulario-confirmar" data-enviando="[^"]+">{boton}</button>')
                self.assertIn('<form id="formulario-confirmar" method="post"', html)
                self.assertIn("data-cerrar-ventana data-foco-inicial>Cancelar</a>", html)


class AvisoBreveTests(SimpleTestCase):
    """UI-15 paso 2 (D-29, enmendada por D-01-ui punto 9; ficha AvisoBreve). El temporizador y la pausa son JavaScript: acá se lee `infoponia.js` y la hoja como
    texto, como las pruebas de hoy; el comportamiento va a la «Verificación a mano»."""

    def mostrar_aviso(self):
        """El cuerpo de `mostrarAviso` en `infoponia.js`."""
        js = _js("infoponia.js")
        inicio = js.index("function mostrarAviso(")
        return js[inicio : js.index("window.mostrarAviso = mostrarAviso;")]

    def test_ui15_el_aviso_de_error_no_tiene_temporizador_ni_barra(self):
        """D-01-ui punto 9: el de error queda hasta que se cierra: en `infoponia.js` el temporizador y la barra solo se arman si NO es error, y en la hoja
        el de error no muestra la barra."""
        cuerpo = self.mostrar_aviso()
        bloque_de_exito = cuerpo[cuerpo.index("if (!esError) {") :]
        self.assertIn("setTimeout(quitar, restante)", bloque_de_exito)
        self.assertIn('className = "toast-barra"', bloque_de_exito)
        antes = cuerpo[: cuerpo.index("if (!esError) {")]
        self.assertNotIn("setTimeout(quitar", antes)
        self.assertNotIn("toast-barra", antes)
        self.assertIn("display:none", _regla(_css(), ".toast-error .toast-barra"))

    def test_ui15_el_de_error_es_role_alert_y_el_de_exito_role_status(self):
        """D-01-ui punto 9: el de error se anuncia con `role="alert"`; el de éxito, con `role="status"`."""
        self.assertIn('setAttribute("role", esError ? "alert" : "status")', self.mostrar_aviso())

    def test_ui15_el_boton_de_cerrar_mide_44_por_44_y_dice_que_cierra_el_aviso(self):
        """D-01-ui punto 9: la cruz pasa de 28 a 44 px (`--alto-toque-minimo`), sin agrandar la tarjeta (margen negativo)."""
        regla = _regla(_css(), ".toast-cerrar")
        self.assertIn("width:var(--alto-toque-minimo)", regla)
        self.assertIn("height:var(--alto-toque-minimo)", regla)
        self.assertIn("margin:-10px 0 -10px 0", regla)
        self.assertIn('"aria-label", "Cerrar el aviso"', self.mostrar_aviso())

    def test_ui15_el_de_exito_dura_10_segundos_y_se_detiene_con_el_puntero_y_el_foco(self):
        """Ficha AvisoBreve: 10 s con barra; se detiene al pasar el puntero o al tomar el foco, y sigue donde quedó."""
        js = _js("infoponia.js")
        self.assertIn("var DURACION_AVISO = 10000;", js)
        cuerpo = self.mostrar_aviso()
        for evento in ("mouseenter", "mouseleave", "focusin", "focusout"):
            self.assertIn(f'"{evento}"', cuerpo)
        self.assertIn("restante", cuerpo)
        self.assertIn("animation-play-state:paused", _regla(_css(), ".toast-pausado .toast-barra"))

    def test_ui15_es_uno_a_la_vez(self):
        """D-01-ui punto 9: un aviso nuevo reemplaza al anterior."""
        cuerpo = self.mostrar_aviso()
        self.assertIn("avisoActual(true)", cuerpo)
        self.assertIn("avisoActual = quitar", cuerpo)

    def test_ui15_los_mensajes_juntos_dan_un_solo_aviso_y_es_de_error_si_alguno_lo_es(self):
        """D-01-ui punto 9 (uno a la vez): los mensajes de Django que llegan juntos se unen en UN solo aviso. Si alguno trae `data-tipo="error"`, el combinado es de error (`role="alert"`, sin barra ni
        temporizador) aunque los demás sean de éxito; solo si ninguno lo es, es de éxito."""
        js = _js("infoponia.js")
        desde = js.index("var textosDeMensajes = [];")
        bloque = js[desde : js.index("\n})();", desde)]  # solo el bloque de los mensajes de Django, hasta el cierre de esa función
        self.assertEqual(bloque.count("mostrarAviso("), 1)  # una sola llamada para todos los mensajes
        self.assertIn('if (mensaje.getAttribute("data-tipo") === "error") hayError = true;', bloque)
        self.assertIn('mostrarAviso(textosDeMensajes.join(" "), hayError ? "error" : "ok")', bloque)
        # El tipo «error» es el que quita la barra y el temporizador y pone `role="alert"` (lo afirman las pruebas de arriba).
        cuerpo = self.mostrar_aviso()
        self.assertIn('var esError = tipo === "error";', cuerpo)
        self.assertIn('esError ? "alert" : "status"', cuerpo)
        self.assertIn("if (!esError) {", cuerpo)

    def test_ui15_el_aviso_toma_la_forma_de_la_ficha(self):
        """Ficha AvisoBreve y bundle.css: franja de 5 px, radio de los controles, 16 px y la cruz en `--estado-neutro`."""
        toast = re.search(r"(?<![\w-])\.toast\{([^}]*border-left[^}]*)\}", _css()).group(1)
        for propiedad in ("border-left:5px solid var(--color-aviso)", "border-radius:var(--radio-control)", "font-size:16px", "padding:12px 8px 14px 14px"):
            self.assertIn(propiedad, toast)


class AvisoTests(SimpleTestCase):
    """UI-15 paso 3 (ficha Aviso): `core/componentes/_aviso.html`."""

    def test_ui15_cada_tipo_tiene_su_clase_y_su_icono(self):
        """Los cuatro tipos: atención (ámbar), crítico (rojo), info y correcto, cada uno con su clase y un ícono (SVG)."""
        for tipo, clase in (("atencion", "alert-warn"), ("critico", "alert-danger"), ("info", "alert-info"), ("correcto", "alert-ok")):
            with self.subTest(tipo=tipo):
                html = dibujar("core/componentes/_aviso.html", tipo=tipo, titulo="No se puede deshacer.", texto="Corregilo con otra merma.")
                self.assertIn(f'class="alert {clase}"', html)
                self.assertIn("<svg", html)
                self.assertIn("<span><b>No se puede deshacer.</b> Corregilo con otra merma.</span>", html)

    def test_ui15_el_icono_de_correcto_es_un_tilde_y_el_de_atencion_la_alerta(self):
        """Ficha Aviso: siempre con ícono; el de correcto es el tilde, el de atención, el triángulo de alerta."""
        self.assertIn('<polyline points="20 6 9 17 4 12"/>', dibujar("core/componentes/_aviso.html", tipo="correcto", titulo="Listo."))
        self.assertIn("M10.3 3.9", dibujar("core/componentes/_aviso.html", tipo="atencion", titulo="Ojo."))

    def test_ui15_role_alert_solo_si_se_pide_anunciar(self):
        """Ficha Aviso: `role="note"`; `role="alert"` solo con `anunciar` (lo que aparece sin que la persona haga nada)."""
        sin = dibujar("core/componentes/_aviso.html", tipo="critico", titulo="Alerta crítica.")
        con = dibujar("core/componentes/_aviso.html", tipo="critico", titulo="Alerta crítica.", anunciar=True)
        self.assertIn('role="note"', sin)
        self.assertNotIn('role="alert"', sin)
        self.assertIn('role="alert"', con)

    def test_ui15_el_aviso_de_atencion_lleva_borde_izquierdo_de_5px_y_la_frase_en_su_color(self):
        """Paso 3: borde izquierdo de 5 px en `--estado-atencion`; la primera frase (en negrita) y el ícono, en el color del aviso."""
        css = _css()
        self.assertIn("border-left:5px solid var(--estado-atencion)", _regla(css, ".alert-warn"))
        self.assertIn("color:var(--estado-atencion)", _regla(css, ".alert-warn svg,.alert-warn b"))


class QueVaAPasarTests(SimpleTestCase):
    """UI-15 paso 3 (ficha QueVaAPasar): `core/componentes/_que_va_a_pasar.html`."""

    def test_ui15_es_una_lista_con_su_titulo_y_sin_iconos(self):
        """Título «Qué va a pasar» y viñetas simples: sin íconos (los íconos quedan para los avisos)."""
        html = dibujar("core/componentes/_que_va_a_pasar.html", items=["El lote L-1 pasa de 211 a 199 plantas.", "Se anota en la bitácora."])
        self.assertIn("<h2>Qué va a pasar</h2>", html)
        self.assertEqual(html.count("<li>"), 2)
        self.assertNotIn("<svg", html)
        self.assertIn("list-style:disc", _regla(_css(), ".que-pasa ul"))

    def test_ui15_el_nivel_del_titulo_se_puede_cambiar_para_no_saltar_niveles(self):
        """Dentro de un bloque con su h2, el título baja a h3 (D-109 punto 8: los títulos no saltan niveles)."""
        self.assertIn("<h3>Qué va a pasar</h3>", dibujar("core/componentes/_que_va_a_pasar.html", items=["Uno."], nivel=3))


class EstadoVacioTests(SimpleTestCase):
    """UI-15 paso 3 (ficha EstadoVacio): `core/componentes/_estado_vacio.html`."""

    def test_ui15_sin_accion_dice_que_falta_y_que_hacer(self):
        """Título y texto, con la gota; sin botón si no hay nada útil para hacer."""
        html = dibujar("core/componentes/_estado_vacio.html", titulo="No hay entregas por cobrar", texto="Cuando se concrete una entrega, aparece acá.")
        self.assertIn('class="empty estado-vacio"', html)
        self.assertIn("<h2>No hay entregas por cobrar</h2>", html)
        self.assertIn("<p>Cuando se concrete una entrega, aparece acá.</p>", html)
        self.assertIn('class="forma"', html)
        self.assertNotIn("<a ", html)

    def test_ui15_con_accion_ofrece_un_boton_secundario(self):
        """Un botón solo si hay algo útil para hacer, y como secundario."""
        html = dibujar("core/componentes/_estado_vacio.html", titulo="No hay lotes", texto="Planificá una siembra.", accion_texto="Planificar siembra", accion_url="/siembra/")
        self.assertIn('<a class="btn btn-ghost btn-sm" href="/siembra/">Planificar siembra</a>', html)

    def test_ui15_con_filtros_dice_que_no_hay_resultados_y_ofrece_quitarlos(self):
        """Con filtros activos: «No hay resultados para estos filtros.» y «Quitar filtros», sin decir que no hay datos."""
        html = dibujar("core/componentes/_estado_vacio.html", titulo="No hay clientes", texto="Registrá el primero.", con_filtros=True, quitar_filtros_url="/clientes/", accion_texto="Registrar cliente", accion_url="/c/")
        self.assertIn("<h2>No hay resultados para estos filtros.</h2>", html)
        self.assertIn('<a class="btn btn-ghost btn-sm" href="/clientes/">Quitar filtros</a>', html)
        self.assertNotIn("No hay clientes", html)
        self.assertNotIn("Registrar cliente", html)

    def test_ui15_la_gota_es_la_unica_decoracion(self):
        """Ficha EstadoVacio: la gota en `--org-principal-suave`; sin el borde punteado del `.empty` viejo."""
        css = _css()
        self.assertIn("background:var(--org-principal-suave)", _regla(css, ".estado-vacio .forma"))
        self.assertIn("border:0", _regla(css, ".empty.estado-vacio"))


class FocoDeLoQueSeLlevaALaVistaTests(SimpleTestCase):
    """UI-15 paso 3 (D-109 punto 9): lo que `infoponia.js` lleva a la vista recibe el foco sin dibujar un recuadro; los controles conservan su anillo."""

    def test_ui15_los_elementos_llevados_a_la_vista_no_muestran_anillo_pero_los_controles_si(self):
        """`[data-llevar-vista]` sin anillo salvo en enlaces, botones, campos y `summary`; el anillo general (`:focus-visible`) sigue en la hoja."""
        css = _css()
        selector = "[data-llevar-vista]:not(a,button,input,select,textarea,summary):focus-visible"
        self.assertIn(selector, css)
        self.assertIn("outline:none", _regla(css, selector))
        self.assertRegex(css, r"(?m)^:focus-visible\{outline:3px solid var\(--org-principal\);outline-offset:2px\}")


def _enlaces_de_pagina(html):
    """Los `href` de todos los enlaces de página, sin entidades."""
    return [unescape(h) for h in re.findall(r'href="([^"]*pagina=\d+)"', html)]


class PaginacionTests(SimpleTestCase):
    """UI-15 paso 4 (ficha BarraFiltros): `core/_paginacion.html`, reescrita por dentro con los mismos parámetros."""

    def pagina(self, numero, paginas, **extra):
        contexto = {"numero": numero, "paginas": paginas, "cantidad": 23, "sustantivo": "órdenes", "base": "estado=a_realizar", **extra}
        return dibujar("core/_paginacion.html", **contexto)

    def test_ui15_con_una_sola_pagina_no_se_dibuja_salvo_que_se_pida_el_total(self):
        """Con 1 página no hay paginación; con `siempre` queda el total («1 comando»)."""
        self.assertEqual(self.pagina(1, 1).strip(), "")
        self.assertIn("1 comando<", self.pagina(1, 1, cantidad=1, sustantivo="comandos", singular="comando", siempre=True))

    def test_ui15_con_2_paginas_marca_la_actual_y_lista_las_dos(self):
        """Dos páginas: «Anterior» atenuado en la primera, la actual con `aria-current="page"` y la otra como enlace que conserva los filtros."""
        html = self.pagina(1, 2)
        self.assertEqual(html.count('aria-current="page"'), 1)
        self.assertIn('<span class="pag" aria-current="page"><span class="sr">Página </span>1</span>', html)
        self.assertEqual(_enlaces_de_pagina(html), ["?estado=a_realizar&pagina=2", "?estado=a_realizar&pagina=2"])  # el número 2 y «Siguiente»
        self.assertNotIn("…", html)

    def test_ui15_con_30_paginas_acorta_los_numeros_con_puntos_alrededor_de_la_actual(self):
        """30 páginas, en la 15: 1 … 14 15 16 … 30 (los números se acortan alrededor de la actual)."""
        html = self.pagina(15, 30)
        numeros = re.search(r'<span class="pag-numeros">(.*?)</span>\s*<span class="pag-celular">', html, re.S).group(1)
        etiquetas = re.findall(r'(?:Página </span>)?(\d+)</(?:a|span)>|(…)', numeros)
        self.assertEqual([n or p for n, p in etiquetas], ["1", "…", "14", "15", "16", "…", "30"])
        self.assertEqual(html.count('aria-current="page"'), 1)

    def test_ui15_un_hueco_de_un_solo_numero_no_se_acorta(self):
        """En la página 3 de 30 se ve 1 2 3 4 … 30: entre el 1 y el 2 no hay hueco, y un hueco de un número muestra el número."""
        from core.templatetags.componentes import paginas_visibles

        self.assertEqual(paginas_visibles(3, 30), [1, 2, 3, 4, None, 30])
        self.assertEqual(paginas_visibles(15, 30), [1, None, 14, 15, 16, None, 30])
        self.assertEqual(paginas_visibles(4, 6), [1, 2, 3, 4, 5, 6])

    def test_ui15_con_por_pagina_dice_que_filas_muestra_y_sin_el_solo_el_total(self):
        """«Mostrando 1 a 8 de 23 órdenes» con `por_pagina`; sin él, «23 órdenes» (las 12 listas de hoy no lo pasan: lo suma cada subtarea de UI-17)."""
        self.assertIn("Mostrando 1 a 8 de 23 órdenes", self.pagina(1, 3, por_pagina=8))
        self.assertIn("Mostrando 9 a 16 de 23 órdenes", self.pagina(2, 3, por_pagina=8))
        self.assertIn("Mostrando 17 a 23 de 23 órdenes", self.pagina(3, 3, por_pagina=8))
        sin = self.pagina(1, 3)
        self.assertIn(">23 órdenes<", sin)
        self.assertNotIn("Mostrando", sin)

    def test_ui15_en_el_celular_dice_pagina_n_de_m_entre_anterior_y_siguiente(self):
        """Celular: «Anterior · Página 1 de 3 · Siguiente»; los números van solo en escritorio (CSS)."""
        html = self.pagina(2, 3)
        self.assertRegex(html, r"(?s)>Anterior</a>.*?<span class=\"pag-celular\">Página 2 de 3</span>\s*<a [^>]*>Siguiente</a>")
        css = _css()
        self.assertIn("display:none", re.search(r"\.paginacion \.pag-numeros\{([^}]*)\}", css[css.index("@media(max-width:760px){\n  .pager.paginacion"):]).group(1))

    def test_ui15_conserva_los_filtros_y_los_atributos_de_htmx(self):
        """`base` va en cada enlace (también en el `hx-get`), con `hx-target`, `hx-swap` y `hx-push-url` como antes."""
        html = self.pagina(2, 3, ruta="/auditoria/", hx_target="#tabla", hx_swap="innerHTML show:none", hx_push="true")
        self.assertIn('hx-get="/auditoria/?estado=a_realizar&amp;pagina=3"', html)
        self.assertIn('hx-target="#tabla"', html)
        self.assertIn('hx-swap="innerHTML show:none"', html)
        self.assertIn('hx-push-url="true"', html)
        self.assertEqual(html.count("hx-get="), 4)  # Anterior, el 1, el 3 y Siguiente
        self.assertNotIn("hx-get", self.pagina(2, 3))


class BarraDeFiltrosTests(SimpleTestCase):
    """UI-15 paso 4 (ficha BarraFiltros): «Más filtros» y la fila única."""

    def test_ui15_mas_filtros_muestra_la_cantidad_activa(self):
        """El `<details>` dice «Más filtros» (y «Filtros» en el celular) con la cantidad de filtros activos en un círculo."""
        html = desde_texto("{% load componentes %}{% mas_filtros cantidad_activa=2 %}<label>Zona</label>{% endmas_filtros %}")
        self.assertIn('<details class="mas-filtros">', html)
        self.assertIn("Más filtros", html)
        self.assertRegex(html, r'<span class="n"><span class="sr">Filtros activos: </span>2</span>')
        self.assertIn("<label>Zona</label>", html)
        sin = desde_texto("{% load componentes %}{% mas_filtros %}x{% endmas_filtros %}")
        self.assertNotIn('class="n"', sin)

    def test_ui15_la_fila_no_pasa_a_dos_renglones_en_escritorio_y_si_en_el_celular(self):
        """La barra es una fila sin salto de renglón (la búsqueda ocupa el resto); en el celular, «Buscar» arriba y «Filtros» debajo."""
        css = _css()
        self.assertIn("flex-wrap:nowrap", _regla_base(css, ".barra-filtros"))
        self.assertIn("flex:1 1 auto", _regla_base(css, ".barra-filtros > .buscar"))
        self.assertIn("min-width:0", _regla_base(css, ".barra-filtros > .buscar"))


class PestanasTests(SimpleTestCase):
    """UI-15 paso 4 (ficha Pestanas): `core/componentes/_pestanas.html`."""

    PESTANAS = [
        {"texto": "Monitoreo", "url": "/iot/", "activa": True, "grupo": "dia"},
        {"texto": "Comandos", "url": "/iot/comandos/", "activa": False, "grupo": "dia"},
        {"texto": "Configuración", "url": "/iot/config/", "activa": False, "grupo": "config"},
    ]

    def test_ui15_sin_separador_marca_la_activa_con_aria_selected(self):
        """`role="tablist"` con su nombre, cada pestaña con `role="tab"` y `aria-selected` solo en la activa; sin `separar`, no hay raya."""
        html = dibujar("core/componentes/_pestanas.html", etiqueta="IoT", pestanas=self.PESTANAS)
        self.assertIn('role="tablist" aria-label="IoT"', html)
        self.assertEqual(html.count('role="tab"'), 3)
        self.assertEqual(html.count('aria-selected="true"'), 1)
        self.assertRegex(html, r'aria-selected="true" href="/iot/">Monitoreo</a>')
        self.assertNotIn('class="sep"', html)

    def test_ui15_con_separador_pone_la_raya_entre_lo_del_dia_y_la_configuracion(self):
        """Con `separar`, una raya vertical (`aria-hidden`) justo antes de la primera pestaña de configuración."""
        html = dibujar("core/componentes/_pestanas.html", etiqueta="IoT", pestanas=self.PESTANAS, separar=True)
        self.assertEqual(html.count('class="sep"'), 1)
        self.assertLess(html.index("Comandos"), html.index('class="sep"'))
        self.assertLess(html.index('class="sep"'), html.index("Configuración"))


class ListaCelularTests(SimpleTestCase):
    """UI-15 paso 4 (ficha ListaCelular): `core/componentes/_lista_celular.html`."""

    def test_ui15_la_tarjeta_entera_es_el_enlace_y_el_nombre_largo_no_se_corta(self):
        """Una fila con un nombre de 100 caracteres: la tarjeta es un `<a>`, el nombre sale entero y la hoja lo deja pasar de renglón."""
        nombre = "Cooperativa de Provisión de Insumos Hidropónicos del Litoral " + "x" * 39
        self.assertEqual(len(nombre), 100)
        filas = [{"codigo": "OC-0006", "estado": "Por aprobar", "estado_clase": "status-neutral", "nombre": nombre, "lugar_fecha": "Sur · 10/12/2026", "monto": "$ 18.900,00", "url": "/compras/ordenes/6/"}]
        html = dibujar("core/componentes/_lista_celular.html", filas=filas)
        self.assertEqual(html.count('<a class="tarjeta-lista" href="/compras/ordenes/6/">'), 1)
        self.assertIn(f'<b class="nombre">{nombre}</b>', html)
        self.assertIn("status-badge status-neutral", html)
        css = _css()
        self.assertIn("overflow-wrap:anywhere", _regla(css, ".tarjeta-lista .nombre"))
        self.assertNotIn("text-overflow", _regla(css, ".tarjeta-lista .nombre"))
        self.assertIn("display:none", _regla_base(css, ".lista-celular"))


class OpcionesTests(SimpleTestCase):
    """UI-15 paso 5 (ficha Opciones): `core/componentes/_opciones.html`, con radios (corrección a la ficha, que dice `<button aria-pressed>`)."""

    OPCIONES = [("envio", "Envío"), ("retiro", "Retiro en invernadero")]

    def test_ui15_son_radios_dentro_de_un_fieldset_con_su_legend_y_la_elegida_va_checked(self):
        """Radios (sin JavaScript se envían con el formulario) en un `fieldset` con `legend`; solo la elegida queda `checked`."""
        html = dibujar("core/componentes/_opciones.html", nombre="modalidad", etiqueta="Modalidad", opciones=self.OPCIONES, elegida="retiro")
        self.assertRegex(html, r"<fieldset [^>]*>\s*<legend>Modalidad</legend>")
        self.assertEqual(html.count('type="radio" name="modalidad"'), 2)
        self.assertIn('value="retiro" checked>', html)
        self.assertNotIn('value="envio" checked', html)
        self.assertNotIn("aria-pressed", html)
        self.assertNotIn("<button", html)

    def test_ui15_sin_elegir_no_hay_ninguna_checked(self):
        """Sin una opción elegida, ningún radio viene marcado."""
        html = dibujar("core/componentes/_opciones.html", nombre="modalidad", etiqueta="Modalidad", opciones=self.OPCIONES, elegida=None)
        self.assertNotIn("checked", html)

    def test_ui15_con_error_lo_asocia_con_aria_describedby(self):
        """Con error, cada radio lleva `aria-invalid` y `aria-describedby` que apunta al texto del error."""
        html = dibujar("core/componentes/_opciones.html", nombre="modalidad", etiqueta="Modalidad", opciones=self.OPCIONES, elegida=None, errores=["Elegí una modalidad."])
        self.assertEqual(html.count('aria-invalid="true" aria-describedby="modalidad-error"'), 2)
        self.assertIn('<div class="err" id="modalidad-error">Elegí una modalidad.</div>', html)

    def test_ui15_la_elegida_no_depende_solo_del_color(self):
        """La elegida cambia el grosor del borde (2 px) y el peso del texto (negrita), además del fondo."""
        regla = _regla(_css(), ".opciones input:checked + span")
        self.assertIn("border:2px solid var(--org-principal)", regla)
        self.assertIn("font-weight:700", regla)


class SelectorTests(SimpleTestCase):
    """UI-15 paso 5 (ficha Selector): `desplegable.js` copia `data-detalle`; se lee el JS como texto, como las pruebas de hoy."""

    def test_ui15_desplegable_js_copia_el_detalle_a_la_segunda_linea_y_a_la_ayuda(self):
        """Cada opción con `data-detalle` va en dos renglones (texto en negrita y `.det`), y el detalle de la elegida va debajo del control como ayuda (`aria-describedby`)."""
        js = _js("desplegable.js")
        self.assertIn('opcion.getAttribute("data-detalle")', js)
        self.assertIn('className = "det"', js)
        self.assertIn('className = "hint dd-ayuda"', js)
        self.assertIn('boton.setAttribute("aria-describedby", ayuda.id)', js)
        self.assertIn("if (hayDetalles)", js)  # sin detalles no hay ayuda: los selectores de hoy no cambian

    def test_ui15_una_opcion_con_detalle_llega_con_su_atributo(self):
        """Una plantilla con una opción con detalle dibuja `data-detalle` dentro del `<select data-desplegable>` (el que lee el script)."""
        html = desde_texto('<select data-desplegable><option value="1" data-detalle="Maduración · 211 plantas">L-1 · Lechuga Criolla</option></select>')
        self.assertIn('data-detalle="Maduración · 211 plantas"', html)

    def test_ui15_el_texto_cerrado_crece_y_no_se_corta(self):
        """Un nombre largo pasa de renglón (`overflow-wrap:anywhere`) y el control crece; sin `text-overflow`."""
        regla = _regla(_css(), ".dd-texto")
        self.assertIn("overflow-wrap:anywhere", regla)
        self.assertNotIn("text-overflow", regla)
        self.assertIn("min-height:var(--alto-control)", _css()[_css().index(".field-input{width:100%"):_css().index(".field-input{width:100%") + 300])

    def test_ui15_el_teclado_y_el_select_nativo_no_cambian(self):
        """El teclado (flechas, Intro, Esc, letras) y el `<select>` oculto y sincronizado son los de D-24."""
        js = _js("desplegable.js")
        for tecla in ('"ArrowDown"', '"ArrowUp"', '"Enter"', '"Escape"', '"Home"', '"End"'):
            self.assertIn(tecla, js)
        self.assertIn('select.dispatchEvent(new Event("change", { bubbles: true }))', js)


def _numero_como_el_formulario(texto):
    """El mismo reglamento de `resumen.js` (`leerNumero`) en Python: coma decimal, punto solo como separador de miles en grupos de tres; `None` si no es válido."""
    t = texto.replace(" ", "")
    if t == "":
        return None
    signo = 1
    if t[0] in "-\u2212":
        signo, t = -1, t[1:]
    elif t[0] == "+":
        t = t[1:]
    partes = t.split(",")
    if len(partes) > 2:
        return None
    entero = partes[0]
    if "." in entero:
        if not re.fullmatch(r"\d{1,3}(\.\d{3})+", entero):
            return None
        entero = entero.replace(".", "")
    if not entero.isdigit() or (len(partes) == 2 and not partes[1].isdigit()):
        return None
    return signo * Decimal(entero + ("." + partes[1] if len(partes) == 2 else ""))


def subtotal_como_el_resumen(cantidad, precio):
    """Lo que `resumen.js` muestra como subtotal: cantidad × precio a 2 decimales con ROUND_HALF_UP; `None` si una entrada no es válida (el resumen dice «—»)."""
    c, p = _numero_como_el_formulario(cantidad), _numero_como_el_formulario(precio)
    if c is None or p is None:
        return None
    return (c * p).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


class ResumenTests(SimpleTestCase):
    """UI-15 paso 6 (ficha ResumenLateral; D-01-ui, punto 8): el resumen se completa en el navegador, sin pedidos, y calcula igual que el servidor."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        ruta = Path(settings.BASE_DIR) / "core/tests/datos/resumen_casos.json"
        cls.casos = json.loads(ruta.read_text(encoding="utf-8"))["casos"]

    def test_ui15_resumen_js_no_hace_pedidos_ni_usa_htmx(self):
        """D-01-ui punto 8 y `interfaz.md`: «No hace pedidos al servidor ni valida». El script no llama a `fetch`, `XMLHttpRequest` ni `htmx.` y no declara `hx-*`."""
        js = _js("resumen.js")
        # Se comparan sin los comentarios de cabecera, que explican justamente esto.
        codigo = re.sub(r"/\*.*?\*/", "", js, flags=re.S)
        for prohibido in ("fetch(", "XMLHttpRequest", "htmx.", "hx-", "sendBeacon"):
            self.assertNotIn(prohibido, codigo, prohibido)

    def test_ui15_resumen_js_solo_escucha_para_recalcular(self):
        """Escucha `input`, `change` y `htmx:afterSettle` (solo para volver a calcular) y calcula el dinero con enteros (`BigInt`), nunca con `parseFloat`/`Number` ni `toFixed`."""
        js = _js("resumen.js")
        for evento in ('"input"', '"change"', '"htmx:afterSettle"'):
            self.assertIn(evento, js)
        codigo = re.sub(r"/\*.*?\*/", "", js, flags=re.S)
        self.assertIn("BigInt", codigo)
        for prohibido in ("parseFloat", "toFixed", "Math.round", "Number("):
            self.assertNotIn(prohibido, codigo, prohibido)

    def test_ui15_resumen_js_usa_el_signo_menos_y_el_medio_hacia_arriba(self):
        """El negativo lleva «−» (U+2212) como los filtros `pesos`, y el medio sube (`>= `, con el valor absoluto para que en negativos se aleje del cero)."""
        js = _js("resumen.js")
        self.assertIn('MENOS = "\\u2212"', js)
        self.assertIn("* 2n >= divisor", js)

    def test_ui15_resumen_calculo_en_python_da_los_casos_del_archivo(self):
        """El cálculo de referencia (el mismo de `resumen.js`) da el subtotal de cada caso de `resumen_casos.json`, el medio justo incluido."""
        for caso in self.casos:
            with self.subTest(caso["nombre"]):
                subtotal = subtotal_como_el_resumen(caso["cantidad"], caso["precio"])
                if caso["subtotal"] is None:
                    self.assertIsNone(subtotal)
                else:
                    self.assertEqual(pesos_contabilidad(subtotal), caso["subtotal"])

    def test_ui15_resumen_casos_coinciden_con_los_filtros_pesos_de_contabilidad_e_inventario(self):
        """Regla 5 de D-92 («ROUND_HALF_UP»): el texto del archivo es el que dan los filtros `pesos` de `contabilidad` e `inventario` con el mismo valor."""
        for caso in self.casos:
            if caso["subtotal"] is None:
                continue
            subtotal = subtotal_como_el_resumen(caso["cantidad"], caso["precio"])
            with self.subTest(caso["nombre"]):
                self.assertEqual(pesos_contabilidad(subtotal), caso["subtotal"])
                self.assertEqual(pesos_inventario(subtotal), caso["subtotal"])

    def test_ui15_resumen_casos_coinciden_con_pesos_de_comercial_salvo_el_signo(self):
        """El filtro `pesos` de `comercial` da lo mismo para un valor ya redondeado, salvo que escribe el negativo con «-» (ASCII) en lugar de «−» (anotado en el Cierre)."""
        for caso in self.casos:
            if caso["subtotal"] is None:
                continue
            subtotal = subtotal_como_el_resumen(caso["cantidad"], caso["precio"])
            with self.subTest(caso["nombre"]):
                self.assertEqual(pesos_comercial(subtotal), caso["subtotal"].replace("\u2212", "-"))

    def test_ui15_resumen_el_medio_justo_sube_y_en_negativo_se_aleja_del_cero(self):
        """Borde del redondeo: 0,5 × 0,05 = 0,025 → 0,03; un paso antes (0,049) → 0,02; el espejo negativo → −0,03 (`Math.round` daría −0,02)."""
        self.assertEqual(subtotal_como_el_resumen("0,5", "0,05"), Decimal("0.03"))
        self.assertEqual(subtotal_como_el_resumen("0,5", "0,049"), Decimal("0.02"))
        self.assertEqual(subtotal_como_el_resumen("0,5", "0,051"), Decimal("0.03"))
        self.assertEqual(subtotal_como_el_resumen("-0,5", "0,05"), Decimal("-0.03"))

    def test_ui15_plantilla_de_prueba_con_dos_lineas_trae_los_atributos_que_lee_el_script(self):
        """Un formulario con dos líneas y su resumen, armado como lo documenta `resumen.js`: cada línea con `data-cantidad` y `data-precio`, y el resumen con los destinos."""
        html = desde_texto(
            """<div class="with-aside"><form id="f">
            {% for n in nombres %}<div data-resumen-linea><span data-resumen-nombre>{{ n }}</span>
            <input data-cantidad name="cantidad-{{ forloop.counter0 }}"><input data-precio name="precio-{{ forloop.counter0 }}"></div>{% endfor %}
            <select name="cliente"><option value="1" selected>Marta Villalba</option></select></form>
            <aside class="recap" aria-labelledby="resumen-titulo"><h2 id="resumen-titulo">Resumen</h2>
            <span data-resumen-valor="cliente">—</span><div data-resumen-lineas></div>
            <b data-resumen-total>—</b><span data-resumen-cuenta>0</span></aside></div>""",
            nombres=["Lechuga Criolla", "Albahaca Genovesa"],
        )
        self.assertEqual(html.count("data-resumen-linea>"), 2)
        self.assertEqual(html.count("data-cantidad"), 2)
        self.assertEqual(html.count("data-precio"), 2)
        for destino in ("data-resumen-valor", "data-resumen-lineas", "data-resumen-total", "data-resumen-cuenta"):
            self.assertIn(destino, html)

    def test_ui15_base_carga_resumen_js_con_defer_y_version(self):
        """`base.html` carga `resumen.js` con `static_v` y `defer`, como los demás scripts propios (D-29, D-99)."""
        base = (Path(settings.BASE_DIR) / "core/templates/core/base.html").read_text(encoding="utf-8")
        self.assertRegex(base, r"<script src=\"\{% static_v 'core/js/resumen\.js' %\}\" defer></script>")

    def test_ui15_resumen_css_no_toca_el_recap_de_hoy_ni_cv_resumen(self):
        """La columna de 300 px solo aplica cuando el resumen es `aside.recap` dentro de `.with-aside`; la regla de UI-13 (`top` bajo la barra fija) sigue en pie y `.cv-resumen` no tiene regla nueva."""
        css = _css()
        self.assertIn(".with-aside:has(> aside.recap){grid-template-columns:minmax(0,1fr) var(--ancho-resumen)}", css)
        self.assertEqual(len(re.findall(r"\.cv-resumen\{", css)), 1)  # solo la de UI-13, la de arriba
        self.assertIn(
            ".shell:not(.field) .with-aside > aside,.shell:not(.field) .cv-resumen{top:calc(var(--alto-barra) + var(--espacio-4))}", css
        )


class DatosDeFichaTests(SimpleTestCase):
    """UI-15 paso 7 (ficha DatosFicha y EtiquetaEstado): el estado va arriba de los datos y cada cifra derivada dice de dónde sale."""

    DATOS = [
        {"etiqueta": "Proveedor", "valor": "Ramón Ojeda"},
        {"etiqueta": "Monto", "valor": "$ 16.500,00", "origen": "Estimado en el pedido: $ 17.500,00"},
    ]

    def test_ui15_datos_de_ficha_pone_el_estado_arriba_de_los_datos(self):
        """Ficha DatosFicha: «el estado va arriba de los datos», con su etiqueta en color y la frase con lo que falta."""
        html = dibujar(
            "core/componentes/_datos_ficha.html",
            estado={"texto": "Parcialmente recibida", "clase": "status-neutral"},
            frase="Faltan 20 unidades por recibir.",
            datos=self.DATOS,
        )
        self.assertIn('<span class="status-badge status-neutral">Parcialmente recibida</span>', html)
        self.assertIn("Faltan 20 unidades por recibir.", html)
        self.assertLess(html.index("estado-ficha"), html.index('class="kv"'))

    def test_ui15_datos_de_ficha_dice_el_origen_de_la_cifra_derivada(self):
        """Ficha DatosFicha: toda cifra derivada dice de dónde sale, en una tercera línea (`.o`); un dato sin origen no dibuja la línea."""
        html = dibujar("core/componentes/_datos_ficha.html", datos=self.DATOS)
        self.assertEqual(html.count('class="o"'), 1)
        self.assertIn('<dd class="o">Estimado en el pedido: $ 17.500,00</dd>', html)
        self.assertNotIn("estado-ficha", html)  # sin estado no hay línea de estado

    def test_ui15_datos_de_ficha_conserva_un_valor_largo_entero(self):
        """Caso extremo (`interfaz.md`): un valor del largo máximo del modelo (150) se dibuja entero; el CSS lo deja pasar de renglón, sin cortarlo."""
        largo = "Cooperativa de productores hidropónicos de la región " * 3
        html = dibujar("core/componentes/_datos_ficha.html", datos=[{"etiqueta": "Proveedor", "valor": largo.strip()}])
        self.assertIn(largo.strip(), html)
        css = _css()
        self.assertIn("overflow-wrap:anywhere", _regla_base(css, ".kv .v"))
        self.assertNotIn("text-overflow", _regla(css, ".datos-ficha .kv .o"))

    def test_ui15_datos_de_ficha_va_en_tres_columnas_y_una_en_el_celular(self):
        """Ficha DatosFicha: tres columnas en escritorio y una en el celular, solo dentro de `.datos-ficha` (el `.kv` de hoy sigue en dos)."""
        css = _css()
        self.assertIn("repeat(3,minmax(0,1fr))", _regla_base(css, ".datos-ficha .kv"))
        self.assertIn("repeat(2,minmax(0,1fr))", _regla_base(css, ".kv"))
        celular = css[css.index("@media(max-width:760px){\n  .datos-ficha .kv"):]
        self.assertIn("grid-template-columns:minmax(0,1fr)", celular.split("}")[0])

    def test_ui15_la_etiqueta_de_estado_es_de_14px_y_28px(self):
        """Ficha EtiquetaEstado: `alto-etiqueta` (28 px) y 14 px en negrita, sin cortar el texto."""
        regla = _regla_base(_css(), ".status-badge")
        self.assertIn("min-height:var(--alto-etiqueta)", regla)
        self.assertIn("font-size:14px", regla)
        self.assertIn("font-weight:700", regla)
        self.assertIn("white-space:nowrap", regla)

    def test_ui15_el_numero_de_la_seccion_es_blanco_sobre_el_color_1(self):
        """Ficha Seccion y D-01-ui punto 4: el número va en un círculo de 32 px del color 1 con texto blanco."""
        regla = re.search(r"(?m)^\.sec-num\{([^}]*)\}", _css()).group(1)  # la regla propia, no `.sec.hl .sec-num`
        self.assertIn("background:var(--org-principal);", regla)
        self.assertIn("color:#fff", regla)
        self.assertIn("width:32px", regla)


class PendienteTests(SimpleTestCase):
    """UI-15 paso 7 (ficha Pendiente): una tarjeta por tipo, con la cantidad aparte, el texto en singular o plural y «Revisar» con su nombre accesible."""

    def _pendiente(self, **extra):
        contexto = {"cantidad": 1, "singular": "alerta crítica", "plural": "alertas críticas", "detalle": "Nivel de la solución bajo · Norte", "gravedad": "critico", "url": "/iot/alertas/", "nombre_accesible": "Nivel de la solución bajo"}
        contexto.update(extra)
        return dibujar("core/componentes/_pendiente.html", **contexto)

    def test_ui15_pendiente_en_singular_dice_alerta_critica(self):
        """Guía de redacción («Tarjetas de Pendientes»): con una sola, el texto va en singular, que sale de `singular`."""
        html = self._pendiente()
        self.assertIn("<b>alerta crítica</b>", html)
        self.assertNotIn("alertas críticas", html)

    def test_ui15_pendiente_en_plural_dice_alertas_criticas(self):
        """Guía de redacción: con dos, el texto va en plural, que sale de `plural` (sin reglas automáticas)."""
        html = self._pendiente(cantidad=2)
        self.assertIn("<b>alertas críticas</b>", html)
        self.assertIn('<span class="cant">2</span>', html)

    def test_ui15_pendiente_revisar_nombra_lo_que_se_revisa(self):
        """Guía de redacción (tabla de verbos): todas dicen «Revisar»; el lector de pantalla oye «Revisar: Nivel de la solución bajo»."""
        html = self._pendiente()
        self.assertIn('aria-label="Revisar: Nivel de la solución bajo"', html)
        self.assertIn(">Revisar</a>", html)
        self.assertIn('href="/iot/alertas/"', html)

    def test_ui15_pendiente_la_gravedad_pone_la_clase_y_el_detalle_nombra_solo_el_mas_urgente(self):
        """Ficha Pendiente: crítico con borde y cantidad en rojo, con plazo en ámbar, en espera neutro; el detalle es una sola línea."""
        self.assertIn('class="pendiente critico"', self._pendiente())
        self.assertIn('class="pendiente plazo"', self._pendiente(gravedad="plazo"))
        self.assertIn('class="pendiente espera"', self._pendiente(gravedad="espera"))
        css = _css()
        self.assertIn("--estado-critico-borde", _regla(css, ".pendiente.critico"))
        self.assertIn("--estado-critico", _regla(css, ".pendiente.critico .cant"))
        self.assertIn("--estado-atencion", _regla(css, ".pendiente.plazo .cant"))


class IndicadorTests(SimpleTestCase):
    """UI-15 paso 7 (ficha Indicador): qué se mide, la cifra y una línea de contexto con su tono; sin el punto de color del rótulo."""

    def test_ui15_indicador_dibuja_que_mide_cifra_y_contexto(self):
        """Ficha Indicador: arriba qué se mide, en el medio la cifra, abajo el contexto que dice de dónde sale («de 6 a realizar»)."""
        html = dibujar("core/componentes/_indicador.html", que_mide="Órdenes de trabajo vencidas", cifra="1", contexto="de 6 a realizar", tono="atencion")
        self.assertLess(html.index("Órdenes de trabajo vencidas"), html.index('class="v"'))
        self.assertLess(html.index('class="v">1<'), html.index("de 6 a realizar"))
        self.assertIn('class="c atencion"', html)

    def test_ui15_indicador_el_tono_elige_la_clase_y_sin_tono_es_neutro(self):
        """Ficha Indicador: atención en crítico, mejora en correcto, neutra en el color del texto."""
        mejora = dibujar("core/componentes/_indicador.html", que_mide="Ventas del mes", cifra="$ 1.284.500", contexto="↑ 12 % que noviembre", tono="mejora")
        neutro = dibujar("core/componentes/_indicador.html", que_mide="Cosechas", cifra="3", contexto="este mes")
        self.assertIn('class="c mejora"', mejora)
        self.assertIn('class="c neutro"', neutro)
        css = _css()
        self.assertIn("--estado-critico", _regla(css, ".kpi.indicador .c.atencion"))
        self.assertIn("--estado-correcto", _regla(css, ".kpi.indicador .c.mejora"))

    def test_ui15_indicador_con_url_es_un_enlace_y_sin_url_no(self):
        """El indicador con `url` es la tarjeta entera como enlace; sin ella es un bloque."""
        con = dibujar("core/componentes/_indicador.html", que_mide="Ventas", cifra="1", contexto="x", url="/comercial/")
        sin = dibujar("core/componentes/_indicador.html", que_mide="Ventas", cifra="1", contexto="x")
        self.assertIn('<a class="kpi indicador" href="/comercial/">', con)
        self.assertNotIn("<a ", sin)

    def test_ui15_indicador_no_dibuja_punto_de_color(self):
        """Ficha Indicador: «se quita el punto de color de `.k::before`». El parcial no marca `warn`/`danger`/`info` (las clases que activan el punto viejo) y no tiene regla propia de `::before`.
        Las reglas viejas de `.kpi` quedan para las pantallas de hoy (decisión del estudiante, 22/12/2026): las sacan UI-16 y UI-17."""
        html = dibujar("core/componentes/_indicador.html", que_mide="Ventas", cifra="1", contexto="x", tono="atencion")
        self.assertNotRegex(html, r'class="[^"]*\b(warn|danger|info)\b')
        css = _css()
        self.assertNotRegex(css, r"\.kpi\.indicador[^{]*::before")
