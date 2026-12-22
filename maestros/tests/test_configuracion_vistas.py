# Pruebas de las pantallas de «Configuración» (MAE-04: ADM-MOD-CFG y ADM-MOD-ORG): permisos, errores por campo con y sin HTMX,
# todo o nada, el mensaje de guardado tras la redirección, la advertencia de la regla 5, el logo (D-106; reemplaza a D-45) y la
# entrada del menú.

import re
from pathlib import Path
from html.parser import HTMLParser

from django.test import TestCase
from django.urls import reverse

from django.core.files.uploadedfile import SimpleUploadedFile

from core import colores
from core.models import RegistroAuditoria
from core.tests.fabricas import (
    CLAVE,
    VaciaImagenesMixin,
    archivo_de_imagen,
    archivos_guardados,
    crear_administrador,
    crear_capataz,
    crear_gerente,
)
from maestros.models import PARAMETROS_DE_CONFIGURACION, ConfiguracionOperativa, PerfilOrganizacion
from maestros.tests.fabricas import ConDatosDeMaestros, crear_agronomo

HTMX = {"HTTP_HX_REQUEST": "true"}
URL = reverse("configuracion:pantalla")
URL_ORGANIZACION_PANTALLA = URL + "?pestana=organizacion"
URL_PARAMETROS = reverse("configuracion:guardar_parametros")
URL_ORGANIZACION = reverse("configuracion:guardar_organizacion")
CAMPOS_DEL_PERFIL = (
    "nombre_organizacion", "cuit_organizacion", "telefono_organizacion", "email_organizacion", "direccion_organizacion",
    "color_primario", "color_secundario", "color_terciario", "color_cuaternario",
)


def parametros(**cambios):
    """Los 14 parámetros guardados como se envía el formulario (texto), con ``cambios`` encima."""
    fila = ConfiguracionOperativa.objects.get()
    return {c: str(getattr(fila, c)) for c, *_ in PARAMETROS_DE_CONFIGURACION} | {k: str(v) for k, v in cambios.items()}


def organizacion(**cambios):
    """El perfil guardado como se envía el formulario, con ``cambios`` encima."""
    fila = PerfilOrganizacion.objects.get()
    return {c: getattr(fila, c) for c in CAMPOS_DEL_PERFIL} | cambios


def auditorias():
    """Los registros de modificación de configuración y de perfil."""
    return RegistroAuditoria.objects.filter(accion__in=["modificacion_configuracion", "modificacion_perfil"])


class ConfiguracionVistasTests(ConDatosDeMaestros, TestCase):
    """Las vistas de «Configuración»."""

    def setUp(self):
        self.gerente = crear_gerente()
        self.client.login(username=self.gerente.email, password=CLAVE)

    # ---- permisos ----

    def test_pre_a_solo_el_gerente_entra_a_las_tres_vistas(self):
        """ADM-MOD-CFG y ADM-MOD-ORG precondición a: Agrónomo, Capataz y Administrador reciben 403 en la pantalla y en cada
        guardado; sin sesión, van al inicio de sesión. Un POST sin permiso no cambia nada."""
        cuentas = {"agronomo": crear_agronomo(), "capataz": crear_capataz(), "administrador": crear_administrador()}
        for nombre, cuenta in cuentas.items():
            self.client.logout()
            self.client.login(username=cuenta.email, password=CLAVE)
            for url, metodo in ((URL, "get"), (URL_PARAMETROS, "post"), (URL_ORGANIZACION, "post")):
                with self.subTest(rol=nombre, url=url):
                    self.assertEqual(getattr(self.client, metodo)(url).status_code, 403)
        self.client.logout()
        for url, metodo in ((URL, "get"), (URL_PARAMETROS, "post"), (URL_ORGANIZACION, "post")):
            with self.subTest(rol="sin sesión", url=url):
                respuesta = getattr(self.client, metodo)(url)
                self.assertEqual(respuesta.status_code, 302)
                self.assertIn(reverse("core:iniciar_sesion"), respuesta["Location"])
        self.assertEqual(auditorias().count(), 0)

    def test_los_guardados_solo_aceptan_post(self):
        """Un GET a un guardado da 405: ninguna pantalla modifica con un enlace."""
        self.assertEqual(self.client.get(URL_PARAMETROS).status_code, 405)
        self.assertEqual(self.client.get(URL_ORGANIZACION).status_code, 405)

    # ---- la entrada del menú ----

    def test_regla_1_la_entrada_del_menu_es_solo_del_gerente(self):
        """D-30 y D-25: «Configuración» está en el menú del Gerente (activa en su pantalla, al final) y no en el del Agrónomo
        ni en el del Administrador."""
        menu = self.client.get(URL).context["menu"]
        entrada = [e for e in menu if e["texto"] == "Configuración"]
        self.assertEqual([(e["url"], e["activo"]) for e in entrada], [(URL, True)])
        self.assertEqual(menu[-1]["texto"], "Configuración")
        self.assertFalse(any(e["texto"] == "Producción" and e["activo"] for e in menu))
        for cuenta, destino in ((crear_agronomo(), "core:inicio"), (crear_administrador(), "core:usuarios")):
            self.client.logout()
            self.client.login(username=cuenta.email, password=CLAVE)
            textos = [e["texto"] for e in self.client.get(reverse(destino)).context["menu"]]
            self.assertNotIn("Configuración", textos)

    # ---- lectura ----

    def test_flujo_principal_muestra_los_quince_parametros_y_ninguno_del_logo(self):
        """Regla 1 y 2 de ADM-MOD-CFG: la pantalla tiene los 15 parámetros (COM-04b suma el aviso de cámara y CMP-07, el margen del pedido automático) con sus
        valores actuales, el de faltante dentro de «Comercial», y la lectura no audita (SEG-14)."""
        respuesta = self.client.get(URL)
        self.assertEqual(respuesta.status_code, 200)
        form = respuesta.context["form"]
        self.assertEqual(len(form.fields), 15)
        self.assertEqual([t for t, _ in form.grupos], ["Producción", "Insumos", "Comercial", "Compras", "Entregas"])
        comercial = dict(form.grupos)["Comercial"]
        self.assertIn("dias_vigencia_enlace_faltante", [c.name for c, _ in comercial])
        self.assertContains(respuesta, "Vigencia del enlace de decisión ante un faltante")
        self.assertIn("dias_aviso_vencimiento_camara", [c.name for c, _ in comercial])  # COM-04b, MD-134
        self.assertContains(respuesta, "Aviso de vencimiento de cámara")
        self.assertContains(respuesta, "0 desactiva el aviso")
        self.assertContains(respuesta, 'name="porc_merma_maxima"')
        self.assertContains(respuesta, 'value="15"')
        self.assertNotRegex(respuesta.content.decode(), r'name="[^"]*logo')  # «logo» es también la clase del marco
        self.assertEqual(auditorias().count(), 0)

    def test_d104_el_margen_del_pedido_automatico_esta_en_compras_y_se_guarda_desde_la_pantalla(self):
        """CMP-07 (D-104 punto 3): «Compras» muestra el margen con su ayuda y su valor inicial (20); guardar otro valor lo cambia y lo audita con su antes y después."""
        respuesta = self.client.get(URL)
        compras = dict(respuesta.context["form"].grupos)["Compras"]
        self.assertIn("porc_margen_pedido_automatico", [c.name for c, _ in compras])
        self.assertContains(respuesta, "Margen del pedido automático")
        self.assertContains(respuesta, "Con 0 pide justo lo que falta")
        self.assertEqual(respuesta.context["form"]["porc_margen_pedido_automatico"].value(), 20)
        self.client.post(URL_PARAMETROS, parametros(porc_margen_pedido_automatico="35"))
        self.assertEqual(ConfiguracionOperativa.objects.get().porc_margen_pedido_automatico, 35)
        registro = RegistroAuditoria.objects.get(accion="modificacion_configuracion")
        self.assertEqual(registro.detalle["cambios"], {"porc_margen_pedido_automatico": {"antes": 20, "despues": 35}})

    def test_d104_un_margen_fuera_de_0_a_100_marca_su_campo_y_no_guarda(self):
        """CMP-07 (D-104 punto 3): 101 da el error en el campo del margen y no se guarda nada (todo o nada, regla 6)."""
        respuesta = self.client.post(URL_PARAMETROS, parametros(porc_margen_pedido_automatico="101", porc_merma_maxima="20"))
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("porc_margen_pedido_automatico", respuesta.context["form"].errors)
        fila = ConfiguracionOperativa.objects.get()
        self.assertEqual((fila.porc_margen_pedido_automatico, fila.porc_merma_maxima), (20, 15))
        self.assertEqual(auditorias().count(), 0)

    def test_flujo_principal_la_pestana_organizacion_muestra_los_datos_actuales_y_el_campo_del_logo(self):
        """ADM-MOD-ORG regla 1 y D-106 punto 10 (reemplaza a D-45): se muestran los datos actuales, cuatro colores y el campo del
        logo; sin logo cargado, no hay casilla «Quitar el logo»."""
        respuesta = self.client.get(URL_ORGANIZACION_PANTALLA)
        self.assertEqual(respuesta.status_code, 200)
        for nombre in CAMPOS_DEL_PERFIL:
            self.assertContains(respuesta, f'name="{nombre}"')
        self.assertContains(respuesta, 'type="file" name="logo"')
        self.assertContains(respuesta, 'enctype="multipart/form-data"')
        self.assertContains(respuesta, 'hx-encoding="multipart/form-data"')
        self.assertContains(respuesta, "JPG, PNG o WebP, de hasta 5 MB")
        self.assertNotContains(respuesta, "quitar_logo")
        self.assertNotContains(respuesta, "Quitar el logo")
        self.assertEqual(auditorias().count(), 0)

    # ---- guardar: parámetros ----

    def test_regla_6_errores_por_campo_y_todo_o_nada_sin_javascript(self):
        """ADM-MOD-CFG regla 3 y 6: con dos valores inválidos y uno válido, cada error sale en su campo (la página entera) y
        no se guarda ninguno, ni el válido."""
        respuesta = self.client.post(
            URL_PARAMETROS, parametros(porc_merma_maxima="0", dias_limite_cotizacion="", dias_aviso_vencimiento="20")
        )
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(set(respuesta.context["form"].errors), {"porc_merma_maxima", "dias_limite_cotizacion"})
        self.assertContains(respuesta, "El mínimo es 1.")
        self.assertContains(respuesta, "Ingresá un valor.")
        self.assertContains(respuesta, "<title>")  # la página completa
        fila = ConfiguracionOperativa.objects.get()
        self.assertEqual((fila.porc_merma_maxima, fila.dias_aviso_vencimiento), (15, 15))
        self.assertEqual(auditorias().count(), 0)

    def test_regla_6_con_htmx_vuelve_solo_el_formulario_con_los_errores(self):
        """Con HTMX el servidor responde el fragmento del formulario (sin la página entera), con los errores por campo."""
        respuesta = self.client.post(URL_PARAMETROS, parametros(porc_merma_maxima="101"), **HTMX)
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, 'id="form-parametros"')
        self.assertContains(respuesta, "El máximo es 100.")
        self.assertNotContains(respuesta, "<title>")
        self.assertEqual(ConfiguracionOperativa.objects.get().porc_merma_maxima, 15)

    def test_regla_4_la_anticipacion_mayor_que_la_pre_reserva_marca_su_campo(self):
        """ADM-MOD-CFG regla 4: el error sale en el campo de la anticipación de cosecha del suministro."""
        respuesta = self.client.post(
            URL_PARAMETROS, parametros(dias_pre_reserva_suministro="5", dias_anticipacion_cosecha_suministro="6")
        )
        self.assertEqual(set(respuesta.context["form"].errors), {"dias_anticipacion_cosecha_suministro"})
        self.assertContains(respuesta, "No puede superar la pre-reserva de suministros.")

    def test_regla_5_la_advertencia_del_horizonte_se_muestra_y_deja_guardar(self):
        """ADM-MOD-CFG regla 5: horizonte 10 con pre-reserva 14 guarda y la pantalla advierte junto al formulario."""
        respuesta = self.client.post(URL_PARAMETROS, parametros(dias_horizonte_cosecha="10"), follow=True)
        self.assertEqual(ConfiguracionOperativa.objects.get().dias_horizonte_cosecha, 10)
        self.assertContains(respuesta, "El horizonte de cosecha es menor que la pre-reserva de suministros")

    def test_regla_5_sin_horizonte_menor_no_hay_advertencia(self):
        """ADM-MOD-CFG regla 5: con los valores iniciales la pantalla no advierte."""
        self.assertNotContains(self.client.get(URL), "El horizonte de cosecha es menor")

    def test_flujo_principal_guardar_sin_javascript_redirige_y_muestra_el_mensaje(self):
        """Sin JavaScript: el POST guarda, redirige a la pantalla y ahí se ve «Se guardó la configuración.»; queda un registro
        de auditoría con el antes y el después (postcondición b)."""
        respuesta = self.client.post(URL_PARAMETROS, parametros(porc_merma_maxima="20"))
        self.assertRedirects(respuesta, URL, fetch_redirect_response=False)  # no consumir el mensaje
        pantalla = self.client.get(URL)
        self.assertContains(pantalla, "Se guardó la configuración.")
        self.assertEqual(pantalla.context["form"]["porc_merma_maxima"].value(), 20)
        registro = RegistroAuditoria.objects.get(accion="modificacion_configuracion")
        self.assertEqual(registro.detalle["cambios"], {"porc_merma_maxima": {"antes": 15, "despues": 20}})

    def test_flujo_principal_guardar_con_htmx_redirige_y_el_mensaje_llega_tras_la_recarga(self):
        """Con HTMX, guardar responde ``HX-Redirect`` a la pantalla; al recargar (el navegador hace el GET) llega el mensaje
        «Se guardó la configuración.» y el valor nuevo. El mensaje se muestra una sola vez."""
        respuesta = self.client.post(URL_PARAMETROS, parametros(porc_merma_maxima="20"), **HTMX)
        self.assertEqual(respuesta.status_code, 204)
        self.assertEqual(respuesta["HX-Redirect"], URL)
        recarga = self.client.get(respuesta["HX-Redirect"])
        self.assertContains(recarga, "Se guardó la configuración.")
        self.assertEqual(recarga.context["form"]["porc_merma_maxima"].value(), 20)
        self.assertNotContains(self.client.get(URL), "Se guardó la configuración.")

    def test_d28_guardar_sin_cambios_no_audita(self):
        """D-28: guardar sin cambiar nada no deja registro en la auditoría (y igual confirma el guardado)."""
        respuesta = self.client.post(URL_PARAMETROS, parametros(), follow=True)
        self.assertContains(respuesta, "Se guardó la configuración.")
        self.assertEqual(auditorias().count(), 0)

    def test_post_b_cambiar_dos_valores_deja_un_registro_con_el_antes_y_el_despues_de_cada_uno(self):
        """Postcondición b: dos valores cambiados, un solo registro con el antes y el después de cada uno."""
        self.client.post(URL_PARAMETROS, parametros(porc_merma_maxima="20", dias_limite_cotizacion="5"))
        (registro,) = auditorias()
        self.assertEqual(registro.detalle["cambios"], {
            "porc_merma_maxima": {"antes": 15, "despues": 20},
            "dias_limite_cotizacion": {"antes": 3, "despues": 5},
        })

    # ---- guardar: organización ----

    def test_regla_7_errores_por_campo_y_todo_o_nada_en_la_organizacion(self):
        """ADM-MOD-ORG regla 2, 3, 5 y 7: nombre vacío, CUIT inválido, email sin arroba y color mal escrito: cada error sale en
        su campo y no se guarda nada, ni la dirección válida."""
        antes = PerfilOrganizacion.objects.values().get()
        respuesta = self.client.post(URL_ORGANIZACION, organizacion(
            nombre_organizacion="", cuit_organizacion="30-71234567-2", email_organizacion="sin-arroba",
            color_primario="rojo", direccion_organizacion="Av. Uruguay 2450"))
        self.assertEqual(set(respuesta.context["form"].errors),
                         {"nombre_organizacion", "cuit_organizacion", "email_organizacion", "color_primario"})
        self.assertContains(respuesta, "Ingresá el nombre de la organización.")
        self.assertContains(respuesta, "Ingresá el color con el formato #RRGGBB.")
        self.assertEqual(PerfilOrganizacion.objects.values().get(), antes)
        self.assertEqual(auditorias().count(), 0)

    def test_regla_5_cargar_el_color_2_sin_el_1_da_error_en_el_color_2(self):
        """ADM-MOD-ORG regla 5: los colores se cargan en orden."""
        respuesta = self.client.post(URL_ORGANIZACION, organizacion(color_secundario="#112233"))
        self.assertEqual(set(respuesta.context["form"].errors), {"color_secundario"})
        self.assertContains(respuesta, "Cargá primero el color 1.")

    def test_regla_7_con_htmx_vuelve_solo_el_formulario_de_la_organizacion(self):
        """Con HTMX el servidor responde el fragmento de la pestaña con los errores, sin la página entera."""
        respuesta = self.client.post(URL_ORGANIZACION, organizacion(nombre_organizacion=""), **HTMX)
        self.assertContains(respuesta, 'id="form-organizacion"')
        self.assertNotContains(respuesta, "<title>")

    def test_flujo_principal_guardar_la_organizacion_con_htmx_muestra_el_mensaje_y_tine_el_sistema(self):
        """Guardar la organización con HTMX: ``HX-Redirect`` a la misma pestaña, el mensaje llega tras la recarga, el CUIT con
        guiones se acepta y se guarda sin ellos, y el color 1 tiñe el marco desde esa carga (D-48)."""
        respuesta = self.client.post(URL_ORGANIZACION, organizacion(
            nombre_organizacion="Vivero Los Álamos", cuit_organizacion="30-71234567-1", color_primario="#1a6b3c"), **HTMX)  # UI-09: ``#2e7d32`` ya no cumple el papel de principal (D-110)
        self.assertEqual(respuesta.status_code, 204)
        self.assertEqual(respuesta["HX-Redirect"], URL_ORGANIZACION_PANTALLA)
        recarga = self.client.get(respuesta["HX-Redirect"])
        self.assertContains(recarga, "Se guardó la configuración.")
        self.assertContains(recarga, "--org-principal:#1A6B3C")
        self.assertContains(recarga, "Vivero Los Álamos")
        self.assertEqual(PerfilOrganizacion.objects.get().cuit_organizacion, "30712345671")
        self.assertEqual(RegistroAuditoria.objects.filter(accion="modificacion_perfil").count(), 1)

    def test_flujo_principal_guardar_la_organizacion_sin_javascript(self):
        """Sin JavaScript el POST redirige a la pestaña «Organización» y ahí se ve el aviso."""
        respuesta = self.client.post(URL_ORGANIZACION, organizacion(email_organizacion="contacto@vivero.com.ar"))
        self.assertRedirects(respuesta, URL_ORGANIZACION_PANTALLA, fetch_redirect_response=False)
        self.assertContains(self.client.get(URL_ORGANIZACION_PANTALLA), "Se guardó la configuración.")

    def test_las_muestras_de_color_solo_usan_colores_validos(self):
        """Seguridad: lo escrito en un color nunca llega a un ``style`` si no es ``#RRGGBB`` (no hay inyección de CSS)."""
        respuesta = self.client.post(URL_ORGANIZACION, organizacion(color_primario="red;background:url(x)"))
        estilos = " ".join(re.findall(r'style="([^"]*)"', respuesta.content.decode()))
        self.assertNotIn("url(", estilos)
        self.assertNotIn("red", estilos)


class ConfiguracionLogoVistasTests(VaciaImagenesMixin, ConDatosDeMaestros, TestCase):
    """El logo en la pestaña «Organización» (ADM-MOD-ORG regla 4 y D-106 puntos 10 a 14) con el cliente de prueba."""

    def setUp(self):
        super().setUp()
        self.gerente = crear_gerente()
        self.client.login(username=self.gerente.email, password=CLAVE)

    def guardado(self):
        return PerfilOrganizacion.objects.get()

    def enviar(self, logo=None, quitar=False, htmx=False, **cambios):
        """POST de la pestaña con lo guardado más ``cambios``, el archivo ``logo`` y, si ``quitar``, la casilla marcada."""
        datos = organizacion(**cambios)
        if logo is not None:
            datos["logo"] = logo
        if quitar:
            datos["quitar_logo"] = "on"
        return self.client.post(URL_ORGANIZACION, datos, **(HTMX if htmx else {}))

    def con_logo(self):
        """Deja un logo cargado y devuelve su nombre."""
        with self.captureOnCommitCallbacks(execute=True):
            self.enviar(logo=archivo_de_imagen("l.png", tamano=(600, 200)))
        return self.guardado().logo.name

    def test_flujo_principal_carga_el_logo_y_se_ve_en_la_pestana(self):
        """ADM-MOD-ORG regla 4: se carga, se avisa «Se guardó la configuración.», y la pestaña muestra el logo con su casilla de quitar."""
        respuesta = self.enviar(logo=archivo_de_imagen("l.png", tamano=(600, 200)))
        self.assertRedirects(respuesta, URL_ORGANIZACION_PANTALLA, fetch_redirect_response=False)
        nombre = self.guardado().logo.name
        self.assertRegex(nombre, r"^logos/[0-9a-f-]{36}\.webp$")
        pantalla = self.client.get(URL_ORGANIZACION_PANTALLA)
        self.assertContains(pantalla, "Se guardó la configuración.")
        self.assertContains(pantalla, "Logo actual de la organización")
        self.assertContains(pantalla, 'name="quitar_logo"')
        self.assertContains(pantalla, "Quitar el logo")

    def test_flujo_principal_con_htmx_redirige_para_que_el_logo_se_vea_desde_esa_carga(self):
        """D-48 y D-106 punto 14: con HTMX se responde 204 con ``HX-Redirect`` (recarga la página con el logo ya en el encabezado)."""
        respuesta = self.enviar(logo=archivo_de_imagen("l.png"), htmx=True)
        self.assertEqual(respuesta.status_code, 204)
        self.assertEqual(respuesta["HX-Redirect"], URL_ORGANIZACION_PANTALLA)
        self.assertTrue(self.guardado().logo.name.startswith("logos/"))

    def test_post_b_cargar_el_logo_se_audita_sin_la_imagen(self):
        """ADM-MOD-ORG postcondición b: queda «sin logo» → «con logo», sin el archivo."""
        self.enviar(logo=archivo_de_imagen("l.png"))
        registro = auditorias().get()
        self.assertEqual(registro.detalle["cambios"], {"logo": {"antes": "sin logo", "despues": "con logo"}})

    def test_flujo_principal_quitar_el_logo_borra_el_archivo_y_la_casilla_desaparece(self):
        """D-106 punto 12: «Quitar el logo» deja la organización sin logo, borra el archivo y vuelve a ocultar la casilla."""
        self.con_logo()
        with self.captureOnCommitCallbacks(execute=True):
            respuesta = self.enviar(quitar=True)
        self.assertRedirects(respuesta, URL_ORGANIZACION_PANTALLA, fetch_redirect_response=False)
        self.assertEqual(self.guardado().logo.name, "")
        self.assertEqual(archivos_guardados("logos"), set())
        pantalla = self.client.get(URL_ORGANIZACION_PANTALLA)
        self.assertNotContains(pantalla, "Quitar el logo")
        self.assertEqual(auditorias().order_by("id").last().detalle["cambios"], {"logo": {"antes": "con logo", "despues": "sin logo"}})

    def test_regla_1_guardar_sin_elegir_un_archivo_no_toca_el_logo(self):
        """D-106 punto 12 y D-28: guardar otro dato sin elegir un archivo ni marcar la casilla deja el logo y su archivo."""
        nombre = self.con_logo()
        with self.captureOnCommitCallbacks(execute=True):
            self.enviar(email_organizacion="a@b.com")
        self.assertEqual(self.guardado().logo.name, nombre)
        self.assertEqual(archivos_guardados("logos"), {nombre})

    def test_regla_7_un_logo_invalido_marca_su_campo_y_conserva_lo_que_escribio_el_gerente(self):
        """Regla 7 y D-106 punto 12: si el logo no es válido el error sale en el campo del logo, los demás campos conservan lo que
        se escribió y no se guarda nada (ni el nombre). Con y sin HTMX."""
        invalido = SimpleUploadedFile("l.png", b"no soy una imagen")
        for htmx in (False, True):
            with self.subTest(htmx=htmx):
                invalido.seek(0)
                respuesta = self.enviar(logo=invalido, htmx=htmx, nombre_organizacion="Vivero Nuevo", email_organizacion="x@y.com")
                self.assertEqual(respuesta.status_code, 200)
                self.assertEqual(set(respuesta.context["form"].errors), {"logo"})
                self.assertContains(respuesta, "No se pudo abrir ese archivo como imagen")
                self.assertContains(respuesta, 'value="Vivero Nuevo"')
                self.assertContains(respuesta, 'value="x@y.com"')
                self.assertEqual("<title>" in respuesta.content.decode(), not htmx)
        self.assertEqual(self.guardado().nombre_organizacion, organizacion()["nombre_organizacion"])
        self.assertEqual(self.guardado().logo.name, "")
        self.assertEqual(auditorias().count(), 0)

    def test_regla_7_un_logo_nuevo_con_quitar_marcado_es_un_error_que_conserva_lo_escrito(self):
        """Precisión de D-106 (punto 12): logo nuevo y «Quitar el logo» a la vez dan ``logo_y_quitar`` en el campo del logo; los
        demás campos conservan lo que escribió el Gerente, la casilla sigue marcada y no se guarda nada."""
        nombre = self.con_logo()
        antes = auditorias().count()
        respuesta = self.enviar(
            logo=archivo_de_imagen("otro.png"), quitar=True, nombre_organizacion="Vivero Nuevo", direccion_organizacion="Calle 123"
        )
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(set(respuesta.context["form"].errors), {"logo"})
        self.assertEqual(respuesta.context["form"].errors["logo"].as_data()[0].code, "logo_y_quitar")
        self.assertContains(respuesta, "Elegí un logo nuevo o marcá")
        self.assertContains(respuesta, 'value="Vivero Nuevo"')
        self.assertContains(respuesta, 'value="Calle 123"')
        self.assertRegex(respuesta.content.decode(), r'name="quitar_logo"[^>]*checked')
        self.assertContains(respuesta, "Logo actual de la organización")
        self.assertEqual(self.guardado().logo.name, nombre)
        self.assertNotEqual(self.guardado().nombre_organizacion, "Vivero Nuevo")
        self.assertEqual(archivos_guardados("logos"), {nombre})
        self.assertEqual(auditorias().count(), antes)

    def test_regla_4_la_casilla_de_quitar_solo_se_muestra_si_hay_un_logo(self):
        """D-106 punto 12: sin logo no hay casilla, tampoco al volver de un error; con logo sí."""
        respuesta = self.enviar(logo=SimpleUploadedFile("l.png", b"no soy una imagen"))
        self.assertNotContains(respuesta, "quitar_logo")
        self.con_logo()
        self.assertContains(self.client.get(URL_ORGANIZACION_PANTALLA), 'name="quitar_logo"')

    def test_pre_a_solo_el_gerente_guarda_el_logo(self):
        """Precondición a y SEG-13: un Agrónomo o un Capataz que envía el formulario recibe 403 y no queda ningún archivo."""
        for cuenta in (crear_agronomo(), crear_capataz()):
            with self.subTest(cuenta=cuenta):
                self.client.logout()
                self.client.login(username=cuenta.email, password=CLAVE)
                self.assertEqual(self.enviar(logo=archivo_de_imagen("l.png")).status_code, 403)
        self.assertEqual(archivos_guardados("logos"), set())
        self.assertEqual(self.guardado().logo.name, "")


# ---- UI-09 (D-110 punto 8): elegir los cuatro colores en la pestaña «Organización» ----

AVISO_DEL_ROJO = "El color principal se parece al rojo que el sistema usa para los errores. Los botones pueden parecer advertencias."
AVISO_1_Y_3 = "Los colores 1 y 3 casi no se distinguen."
BASE_DEL_PROYECTO = Path(__file__).resolve().parents[2]
AVISO_2_Y_3 = "Los colores 2 y 3 casi no se distinguen: el menú y el bloque del título se van a ver iguales."  # UI-13
CAMPOS_DE_COLOR_DE_LA_PANTALLA = ("color_primario", "color_secundario", "color_terciario", "color_cuaternario")
VOID = {"input", "br", "img", "hr", "meta", "link"}


class _Arbol(HTMLParser):
    """Un recorrido mínimo del HTML que recuerda, de cada etiqueta de interés, si algún antecesor está oculto (``hidden``)."""

    def __init__(self):
        super().__init__()
        self.pila = []
        self.inputs = []  # (atributos, ¿oculto por un antecesor?)
        self.botones = []  # atributos de cada <button>

    def handle_starttag(self, etiqueta, atributos):
        atributos = dict(atributos)
        oculto = any("hidden" in a for a in self.pila)
        if etiqueta == "input":
            self.inputs.append((atributos, oculto or "hidden" in atributos))
        if etiqueta == "button":
            self.botones.append(atributos)
        if etiqueta not in VOID:
            self.pila.append(atributos)

    def handle_endtag(self, etiqueta):
        if etiqueta not in VOID and self.pila:
            self.pila.pop()


def analizar(html):
    arbol = _Arbol()
    arbol.feed(html)
    return arbol


class ConfiguracionColoresVistasTests(ConDatosDeMaestros, TestCase):
    """La pestaña «Organización» con los cuatro colores: muestras, «Personalizado», «Sin color», error con propuesta, avisos y respaldo sin JavaScript."""

    def setUp(self):
        self.gerente = crear_gerente()
        self.client.login(username=self.gerente.email, password=CLAVE)

    def pestana(self):
        return self.client.get(URL_ORGANIZACION_PANTALLA).content.decode()

    def guardado(self):
        return PerfilOrganizacion.objects.get()

    # ---- el formulario ----

    def test_d110_8_sin_javascript_quedan_los_cuatro_campos_del_codigo_a_la_vista(self):
        """D-110 punto 8: los cuatro campos ``color_*`` (con su ``name`` de siempre) existen y **ningún antecesor los oculta**; sin JavaScript queda
        el campo del código, como hoy."""
        arbol = analizar(self.pestana())
        por_nombre = {atributos.get("name"): oculto for atributos, oculto in arbol.inputs if atributos.get("name") in CAMPOS_DE_COLOR_DE_LA_PANTALLA}
        self.assertEqual(set(por_nombre), set(CAMPOS_DE_COLOR_DE_LA_PANTALLA))
        self.assertEqual(set(por_nombre.values()), {False})

    def test_d110_8_todo_lo_que_necesita_javascript_viene_oculto(self):
        """Las muestras, «Personalizado», «Sin color» y «Usar este color» llevan ``data-solo-js`` y ``hidden``: sin JavaScript no se ven ni se tocan."""
        html = self.pestana()
        self.assertEqual(html.count("data-solo-js"), html.count("data-solo-js hidden"))
        self.assertGreaterEqual(html.count("data-solo-js hidden"), 8)  # 4 grupos de muestras + 4 de «Personalizado»
        self.assertIn('<script src="/static/maestros/js/colores.js?v=', html.replace("&amp;", "&"))

    def test_d110_8_cada_color_ofrece_diez_muestras_con_su_nombre_accesible(self):
        """D-110 punto 8: diez muestras por papel como botones de opción con el nombre y el código en su nombre accesible («Verde bosque, #1A6B3C»)."""
        arbol = analizar(self.pestana())
        muestras = [b for b in arbol.botones if "data-muestra" in b]
        self.assertEqual(len(muestras), 40)
        esperadas = {f"{nombre}, {color}" for papel in colores.MUESTRAS for nombre, color in colores.MUESTRAS[papel]}
        etiquetas = {b["aria-label"] for b in muestras}
        self.assertEqual(etiquetas, esperadas)
        self.assertIn("Verde bosque, #1A6B3C", etiquetas)
        for b in muestras:
            self.assertEqual(b["role"], "radio")
            self.assertRegex(b["aria-label"], r", #[0-9A-F]{6}$")
            self.assertRegex(b["style"], r"^--muestra:#[0-9A-F]{6}$")

    def test_d110_8_sin_color_solo_en_los_colores_2_a_4_y_personalizado_no_se_envia(self):
        """«Sin color» existe en los colores 2 a 4 (no en el 1) y el selector «Personalizado» no tiene ``name``: no se envía; el que se envía es el campo del código."""
        arbol = analizar(self.pestana())
        self.assertEqual(len([b for b in arbol.botones if "data-sin-color" in b]), 3)
        selectores = [a for a, _ in arbol.inputs if a.get("type") == "color"]
        self.assertEqual(len(selectores), 4)
        self.assertTrue(all("name" not in a for a in selectores))

    def test_d110_8_la_vista_previa_muestra_los_colores_guardados_y_nunca_un_valor_invalido(self):
        """La vista previa se dibuja con los colores válidos guardados (``--pv-*``); lo que no es ``#RRGGBB`` no llega a ningún ``style``."""
        perfil = PerfilOrganizacion.objects.get()
        PerfilOrganizacion.objects.filter(pk=perfil.pk).update(color_primario="#1A6B3C", color_secundario="#445566")
        html = self.pestana()
        self.assertIn('data-previa style="--pv-principal:#1A6B3C;--pv-marca:#445566"', html)
        respuesta = self.client.post(URL_ORGANIZACION, organizacion(color_primario="red;background:url(x)"))
        self.assertNotIn("url(", " ".join(re.findall(r'style="([^"]*)"', respuesta.content.decode())))

    # ---- guardar ----

    def test_d110_8_guardar_una_muestra_de_cada_papel(self):
        """Elegir una muestra de cada papel y guardar: se guardan los cuatro y la pantalla recarga sin avisos de contraste."""
        elegidas = {campo: colores.MUESTRAS[papel][1][1] for campo, papel in zip(CAMPOS_DE_COLOR_DE_LA_PANTALLA, colores.MUESTRAS)}
        respuesta = self.client.post(URL_ORGANIZACION, organizacion(**elegidas))
        self.assertRedirects(respuesta, URL_ORGANIZACION_PANTALLA, fetch_redirect_response=False)
        self.assertEqual({c: getattr(self.guardado(), c) for c in CAMPOS_DE_COLOR_DE_LA_PANTALLA}, elegidas)

    def test_d110_8_guardar_un_personalizado_que_cumple(self):
        """Un código escrito o elegido con el selector que cumple su papel se guarda en mayúsculas."""
        self.client.post(URL_ORGANIZACION, organizacion(color_primario="#2d7a31"), **HTMX)  # UI-13: con la suave al 12 %, ``#2E7C32`` ya no cumple
        self.assertEqual(self.guardado().color_primario, "#2D7A31")

    def test_d110_8_guardar_uno_que_no_cumple_muestra_el_error_en_su_campo_con_la_propuesta(self):
        """D-110 puntos 3 y 8: ``#F1C40F`` como principal no se guarda; el error sale en el campo del color con el mensaje y la propuesta (con
        y sin HTMX), y el botón «Usar este color» lleva la propuesta."""
        propuesta = colores.propuesta("#F1C40F", "principal")
        for extra in ({}, HTMX):
            with self.subTest(htmx=bool(extra)):
                respuesta = self.client.post(URL_ORGANIZACION, organizacion(color_primario="#F1C40F"), **extra)
                self.assertEqual(respuesta.status_code, 200)
                self.assertEqual(set(respuesta.context["form"].errors), {"color_primario"})
                self.assertEqual(respuesta.context["form"].non_field_errors(), [])
                self.assertContains(respuesta, f"Te proponemos {propuesta}, el mismo tono más oscuro.")
                self.assertContains(respuesta, f'data-usar-propuesta="{propuesta}"')
                self.assertEqual(self.guardado().color_primario, "")

    def test_d110_8_la_propuesta_va_dentro_del_error_del_campo_y_con_el_numeral(self):
        """El error está dentro del bloque del color 1 (no es un error general) y trae la propuesta con ``#``, lista para copiar sin JavaScript."""
        html = self.client.post(URL_ORGANIZACION, organizacion(color_primario="#F1C40F")).content.decode()
        bloque = html.split('data-color-papel="principal"')[1].split('data-color-papel="marca"')[0]
        propuesta = colores.propuesta("#F1C40F", "principal")
        self.assertIn(f'<div class="err">Este color no se lee bien en el sistema. Te proponemos {propuesta}, el mismo tono más oscuro.</div>', bloque)
        otros = html.split('data-color-papel="marca"')[1]
        self.assertNotIn("Te proponemos", otros)

    def test_d110_5_un_color_guardado_antes_que_no_cumple_da_el_error_en_ese_color_al_modificar_otro_dato(self):
        """Precisión del estudiante: si hay un color guardado antes que no cumple y el Gerente modifica otro dato, el error ``color_sin_contraste``
        se ve en el campo de ese color, con la propuesta, y no como error general del formulario. El otro dato no se guarda."""
        PerfilOrganizacion.objects.update(color_primario="#F1C40F")
        propuesta = colores.propuesta("#F1C40F", "principal")
        for extra in ({}, HTMX):
            with self.subTest(htmx=bool(extra)):
                respuesta = self.client.post(URL_ORGANIZACION, organizacion(nombre_organizacion="Vivero Nuevo"), **extra)
                self.assertEqual(respuesta.status_code, 200)
                self.assertEqual(set(respuesta.context["form"].errors), {"color_primario"})
                self.assertEqual(respuesta.context["form"].non_field_errors(), [])
                bloque = respuesta.content.decode().split('data-color-papel="principal"')[1].split('data-color-papel="marca"')[0]
                self.assertIn(f"Te proponemos {propuesta}, el mismo tono más oscuro.", bloque)
                self.assertIn(f'data-usar-propuesta="{propuesta}"', bloque)
                self.assertNotEqual(self.guardado().nombre_organizacion, "Vivero Nuevo")

    # ---- los avisos ----

    def test_d110_4_el_rojo_guarda_y_avisa_junto_al_formulario(self):
        """Un principal ``#C0392B`` se guarda y la pestaña recargada avisa que se parece al rojo de error (como la advertencia de los parámetros)."""
        respuesta = self.client.post(URL_ORGANIZACION, organizacion(color_primario="#C0392B"), follow=True)
        self.assertEqual(self.guardado().color_primario, "#C0392B")
        self.assertContains(respuesta, "Se guardó la configuración.")
        self.assertContains(respuesta, f'<div class="alert alert-warn" role="status" style="margin-top:14px">')
        self.assertContains(respuesta, AVISO_DEL_ROJO)

    def test_d110_4_el_aviso_sigue_visible_en_cada_visita_mientras_el_color_sea_asi(self):
        """El aviso depende de lo guardado: vuelve a salir al abrir la pestaña."""
        PerfilOrganizacion.objects.update(color_primario="#C0392B")
        self.assertIn(AVISO_DEL_ROJO, self.pestana())

    def test_d110_4_los_colores_1_y_3_casi_iguales_avisan(self):
        """``#1A6B3C`` y ``#1B6C3D`` como colores 1 y 3 se guardan y avisan."""
        self.client.post(URL_ORGANIZACION, organizacion(color_primario="#1A6B3C", color_secundario="#445566", color_terciario="#1B6C3D"))
        self.assertIn(AVISO_1_Y_3, self.pestana())
        self.assertNotIn(AVISO_DEL_ROJO, self.pestana())

    def test_d110_4_sin_motivo_no_hay_avisos(self):
        """Con colores buenos y distintos, la pestaña no muestra ningún aviso de color."""
        PerfilOrganizacion.objects.update(color_primario="#1A6B3C", color_secundario="#445566", color_terciario="#112233")
        html = self.pestana()
        self.assertNotIn(AVISO_DEL_ROJO, html)
        self.assertNotIn(AVISO_1_Y_3, html)
        self.assertNotIn("alert-warn", html)

    def test_regla_ui13_los_colores_2_y_3_casi_iguales_avisan_con_lo_guardado_y_con_lo_escrito(self):
        """UI-13 (D-01-ui punto 4): ``#1F5FBF`` y ``#1F60C0`` como colores 2 y 3 se guardan y la pestaña recargada avisa; si el envío falla por otro
        dato, el aviso sale igual con lo escrito (la vista le pasa el color 2 a ``advertencias_de_los_colores``)."""
        escritos = {"color_primario": "#112233", "color_secundario": "#1F5FBF", "color_terciario": "#1F60C0"}
        respuesta = self.client.post(URL_ORGANIZACION, organizacion(**escritos), follow=True)
        self.assertEqual((self.guardado().color_secundario, self.guardado().color_terciario), ("#1F5FBF", "#1F60C0"))
        self.assertContains(respuesta, AVISO_2_Y_3)
        self.assertNotContains(respuesta, AVISO_1_Y_3)
        PerfilOrganizacion.objects.update(color_secundario="#445566", color_terciario="#778899")
        respuesta = self.client.post(URL_ORGANIZACION, organizacion(nombre_organizacion="", **escritos), **HTMX)
        self.assertContains(respuesta, "Ingresá el nombre de la organización.")
        self.assertContains(respuesta, AVISO_2_Y_3)

    def test_regla_ui13_colores_2_y_3_distintos_no_muestran_el_aviso_de_2_y_3(self):
        """UI-13: con ``#445566`` y ``#112233`` la pestaña no trae el aviso de 2 y 3 ni ninguna alerta de color."""
        PerfilOrganizacion.objects.update(color_primario="#1A6B3C", color_secundario="#445566", color_terciario="#112233")
        html = self.pestana()
        self.assertNotIn(AVISO_2_Y_3, html)
        self.assertNotIn("alert-warn", html)

    def test_regla_ui13_la_vista_previa_muestra_cada_color_donde_se_usa(self):
        """UI-13 (D-01-ui punto 4): la vista previa trae las cuatro etiquetas —«Menú», «Bloque del título», «Botones y enlaces» e «Ingreso y
        portales»— y la variable de cada papel; ya no habla del «encabezado» ni de la pantalla de ingreso como único fondo."""
        PerfilOrganizacion.objects.update(color_primario="#1A6B3C", color_secundario="#445566", color_terciario="#112233", color_cuaternario="#E8F5EC")
        html = self.pestana()
        bloque = html[html.index('data-previa'):]
        bloque = bloque[: bloque.index('<div class="alert') if '<div class="alert' in bloque else len(bloque)]
        for etiqueta in ("Menú", "Bloque del título", "Botones y enlaces", "Ingreso y portales"):
            with self.subTest(etiqueta=etiqueta):
                self.assertIn(f">{etiqueta}<", bloque)
        for variable in ("--pv-principal:#1A6B3C", "--pv-marca:#445566", "--pv-acento:#112233", "--pv-fondo:#E8F5EC"):
            self.assertIn(variable, bloque)
        css = (BASE_DEL_PROYECTO / "maestros/static/maestros/css/colores.css").read_text(encoding="utf-8")
        for derivado in ("--pv-marca:color-mix(in srgb,var(--pv-principal) 60%,#000)", "--pv-acento:color-mix(in srgb,var(--pv-principal) 80%,#000)", "--pv-fondo:color-mix(in srgb,var(--pv-principal) 12%,#fff)"):
            with self.subTest(derivado=derivado):
                self.assertIn(derivado, css)  # los colores que faltan se derivan del 1 como en el marco

    def test_regla_ui13_los_textos_de_los_papeles_dicen_solo_lo_que_el_codigo_hace(self):
        """UI-13 (D-01-ui punto 4 y D-109 punto 7): marca = menú lateral, avatar, cabecera del celular de campo (UI-14) y franja de los comprobantes; acento = bloque del título; principal suma pestaña activa y números de paso y conserva «gráficos» (siguen en el color 1); y el
        texto de «Datos» habla del menú, no del encabezado."""
        html = self.pestana()
        for texto in ("Menú lateral, avatar sin foto, cabecera del celular de campo y franja de los comprobantes impresos.", "Bloque del título de cada pantalla.",
                      "Botones, enlaces, foco del teclado, pestaña activa, números de los pasos y gráficos.",
                      "Fondo de la pantalla de ingreso y de los portales del cliente y del proveedor.",
                      "Estos datos aparecen en el menú y en los comprobantes."):
            with self.subTest(texto=texto):
                self.assertIn(texto, html)
        self.assertIn("cabecera del celular de campo", html)  # UI-14: la cabecera de campo existe y el texto de «Marca» la nombra
        self.assertNotIn("aparecen en el encabezado", html)

    def test_d110_4_con_un_error_los_avisos_son_los_de_lo_escrito(self):
        """Si el envío falla por otro dato, el aviso del rojo sale igual con lo que se escribió (no se pierde)."""
        respuesta = self.client.post(URL_ORGANIZACION, organizacion(nombre_organizacion="", color_primario="#C0392B"), **HTMX)
        self.assertContains(respuesta, "Ingresá el nombre de la organización.")
        self.assertContains(respuesta, AVISO_DEL_ROJO)

    def test_d110_4_las_advertencias_de_los_parametros_no_cambian(self):
        """La pestaña «Parámetros operativos» sigue con su advertencia de la regla 5 y sin avisos de color."""
        respuesta = self.client.get(URL)
        self.assertNotContains(respuesta, AVISO_DEL_ROJO)
        self.assertNotContains(respuesta, 'data-color-papel')

    # ---- permisos ----

    def test_d110_solo_el_gerente_ve_y_guarda_los_colores(self):
        """Sin cambios en los permisos: otro rol recibe 403 al guardar colores y no cambia nada."""
        self.client.logout()
        self.client.login(username=crear_agronomo().email, password=CLAVE)
        self.assertEqual(self.client.post(URL_ORGANIZACION, organizacion(color_primario="#1A6B3C")).status_code, 403)
        self.assertEqual(self.guardado().color_primario, "")
