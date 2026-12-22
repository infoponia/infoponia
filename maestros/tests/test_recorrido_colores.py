# Recorrido de UI-09 (los cuatro colores de la organización) de punta a punta con el cliente de prueba de Django, por rol y por estado: lo que
# haría un Gerente. No reemplaza la «Verificación a mano» (docs/patrones/verificacion_a_mano.md, D-96): el cliente de Django no ve el aspecto, el
# JavaScript de las muestras y de la vista previa, la impresión del comprobante ni el CSRF del navegador. Vive en ``maestros`` y no en ``core``
# porque toca las dos apps (regla A3 de D-37). Fuente: D-110 (puntos 1 a 8) y ADM-MOD-ORG (regla 5 bis).

import re

from django.test import TestCase
from django.urls import reverse

from core import colores
from core.models import RegistroAuditoria
from core.tests.fabricas import CLAVE, crear_gerente
from maestros.models import PerfilOrganizacion
from maestros.tests.fabricas import ConDatosDeMaestros, crear_agronomo

CONFIGURACION = reverse("configuracion:pantalla") + "?pestana=organizacion"
GUARDAR_ORGANIZACION = reverse("configuracion:guardar_organizacion")
HTMX = {"HTTP_HX_REQUEST": "true"}
CAMPOS = ("nombre_organizacion", "cuit_organizacion", "telefono_organizacion", "email_organizacion", "direccion_organizacion",
          "color_primario", "color_secundario", "color_terciario", "color_cuaternario")
AVISO_DEL_ROJO = "El color principal se parece al rojo que el sistema usa para los errores. Los botones pueden parecer advertencias."


def enviado(**cambios):
    """El perfil guardado como lo envía el formulario de la pestaña «Organización», con ``cambios`` encima."""
    fila = PerfilOrganizacion.objects.get()
    return {campo: getattr(fila, campo) for campo in CAMPOS} | cambios


def estilo_de_la_organizacion(html):
    """El texto del ``<style>`` de colores que el marco escribe después de la hoja ``infoponia.css``, o ``None`` si no hay."""
    cabeza = html.split("</head>")[0].split("infoponia.css")[1]
    coincidencia = re.search(r"<style>(.*?)</style>", cabeza, re.S)
    return coincidencia.group(1) if coincidencia else None


class RecorridoDeColoresTests(ConDatosDeMaestros, TestCase):
    """Los cuatro colores: elegir muestras, ver el sistema teñido, un color ilegible con su propuesta, el aviso del rojo, quitar todo y otro rol."""

    def setUp(self):
        self.gerente = crear_gerente()

    def entrar(self, cuenta):
        self.client.logout()
        self.assertTrue(self.client.login(username=cuenta.email, password=CLAVE))

    def ingreso(self):
        """La pantalla de ingreso: sin sesión, como la ve cualquiera que llega al sistema."""
        self.client.logout()
        return self.client.get(reverse("core:iniciar_sesion")).content.decode(), None

    def test_recorrido_los_cuatro_colores_de_punta_a_punta(self):
        """Gerente: sin colores (el sistema de siempre) → una muestra de cada papel → se ve en el inicio y en el ingreso → un amarillo (error y propuesta,
        sin guardar nada) → usa la propuesta → un rojo (guarda y avisa) → quita todos los colores y vuelve el sistema de siempre."""
        self.entrar(self.gerente)

        # 0. Estado inicial: sin colores, ningún <style> de color en el inicio ni en el ingreso (UI-09: «como hoy»).
        self.assertIsNone(estilo_de_la_organizacion(self.client.get(reverse("core:inicio")).content.decode()))
        pantalla = self.client.get(CONFIGURACION)
        self.assertContains(pantalla, 'data-color-papel="principal"')
        self.assertNotContains(pantalla, "alert-warn")  # sin avisos
        self.assertEqual(pantalla.content.decode().count("data-muestra="), 40)  # diez muestras por cada uno de los cuatro papeles

        # 1. Elige una muestra de cada papel (D-110 punto 8: lo que ofrece la pantalla siempre se puede guardar).
        elegidas = {
            "color_primario": dict(colores.MUESTRAS["principal"])["Verde bosque"],
            "color_secundario": dict(colores.MUESTRAS["marca"])["Gris azulado"],
            "color_terciario": dict(colores.MUESTRAS["acento"])["Ciruela"],
            "color_cuaternario": dict(colores.MUESTRAS["fondo"])["Menta"],
        }
        respuesta = self.client.post(GUARDAR_ORGANIZACION, enviado(**elegidas), **HTMX)
        self.assertEqual(respuesta.status_code, 204)  # HTMX: HX-Redirect a la misma pestaña
        recarga = self.client.get(respuesta["HX-Redirect"])
        self.assertContains(recarga, "Se guardó la configuración.")
        self.assertEqual({c: getattr(PerfilOrganizacion.objects.get(), c) for c in elegidas}, elegidas)
        auditoria = RegistroAuditoria.objects.filter(accion="modificacion_perfil").latest("id")
        self.assertEqual(set(auditoria.detalle["cambios"]), set(elegidas))  # la auditoría de los colores sigue siendo el antes y el después

        # 2. Se ve en el inicio (con sesión) y en el ingreso (sin sesión), en sus cuatro papeles.
        html_inicio = self.client.get(reverse("core:inicio")).content.decode()
        for html in (estilo_de_la_organizacion(html_inicio), estilo_de_la_organizacion(self.ingreso()[0])):
            self.assertIn(f"--org-principal:{elegidas['color_primario']}", html)
            self.assertIn(f"--org-marca:{elegidas['color_secundario']}", html)
            self.assertIn(f"--org-acento:{elegidas['color_terciario']}", html)
            self.assertIn(f"--org-fondo:{elegidas['color_cuaternario']}", html)
        self.entrar(self.gerente)

        # 3. Un amarillo como principal: no se guarda, el error sale en el campo del color 1 con la propuesta del mismo tono.
        propuesta = colores.propuesta("#F1C40F", "principal")
        respuesta = self.client.post(GUARDAR_ORGANIZACION, enviado(color_primario="#F1C40F"))
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(set(respuesta.context["form"].errors), {"color_primario"})
        self.assertContains(respuesta, f"Te proponemos {propuesta}, el mismo tono más oscuro.")
        self.assertEqual(PerfilOrganizacion.objects.get().color_primario, elegidas["color_primario"])  # todo o nada: sigue el anterior

        # 4. Usa la propuesta («Usar este color» pone ese código en el campo): se guarda y se ve.
        self.client.post(GUARDAR_ORGANIZACION, enviado(color_primario=propuesta))
        self.assertEqual(PerfilOrganizacion.objects.get().color_primario, propuesta)
        self.assertIn(f"--org-principal:{propuesta}", estilo_de_la_organizacion(self.client.get(reverse("core:inicio")).content.decode()))

        # 5. Un rojo como principal: se guarda y la pestaña avisa.
        respuesta = self.client.post(GUARDAR_ORGANIZACION, enviado(color_primario="#C0392B"), follow=True)
        self.assertEqual(PerfilOrganizacion.objects.get().color_primario, "#C0392B")
        self.assertContains(respuesta, AVISO_DEL_ROJO)

        # 6. Un color viejo que no cumple (guardado antes de UI-09): el sistema lo muestra ajustado, sin error, y al guardar otro dato se pide corregirlo.
        PerfilOrganizacion.objects.update(color_primario="#F1C40F")
        inicio = self.client.get(reverse("core:inicio"))
        self.assertEqual(inicio.status_code, 200)
        estilo = estilo_de_la_organizacion(inicio.content.decode())
        self.assertIn(f"--org-principal:{propuesta}", estilo)
        self.assertNotIn("#F1C40F", estilo)
        respuesta = self.client.post(GUARDAR_ORGANIZACION, enviado(nombre_organizacion="Vivero Nuevo"))
        self.assertEqual(set(respuesta.context["form"].errors), {"color_primario"})
        self.assertNotEqual(PerfilOrganizacion.objects.get().nombre_organizacion, "Vivero Nuevo")

        # 7. Quita todos los colores («Sin color»): vuelve el sistema de siempre, sin <style> de color.
        respuesta = self.client.post(GUARDAR_ORGANIZACION, enviado(color_primario="", color_secundario="", color_terciario="", color_cuaternario=""))
        self.assertEqual(respuesta.status_code, 302)
        self.assertIsNone(estilo_de_la_organizacion(self.client.get(reverse("core:inicio")).content.decode()))
        self.assertIsNone(estilo_de_la_organizacion(self.ingreso()[0]))

    def test_recorrido_los_estados_y_las_etapas_no_cambian_con_ninguna_combinacion(self):
        """D-110 punto 2: con cualquier combinación de los cuatro colores, el ``<style>`` no toca los colores de estado, de etapa ni de texto."""
        self.entrar(self.gerente)
        for papel_principal in colores.MUESTRAS["principal"]:
            self.client.post(GUARDAR_ORGANIZACION, enviado(color_primario=papel_principal[1], color_secundario=dict(colores.MUESTRAS["marca"])["Índigo"],
                                                           color_terciario=dict(colores.MUESTRAS["acento"])["Turquesa"], color_cuaternario=colores.MUESTRAS["fondo"][0][1]))
            estilo = estilo_de_la_organizacion(self.client.get(reverse("core:inicio")).content.decode())
            with self.subTest(principal=papel_principal[0]):
                self.assertIsNotNone(estilo)
                self.assertEqual(set(re.findall(r"(--[\w-]+):", estilo)), {"--org-principal", "--primary-dark", "--org-principal-suave", "--org-marca", "--org-acento", "--org-fondo"})  # UI-13: se retiraron --acento-soft y --acento-punto

    def test_recorrido_otro_rol_no_ve_ni_guarda_los_colores(self):
        """Por rol: el Agrónomo recibe 403 en la pestaña y al guardar; sin sesión va al ingreso; y el Agrónomo igual ve el sistema teñido."""
        PerfilOrganizacion.objects.update(color_primario="#1A6B3C")
        agronomo = crear_agronomo()
        self.entrar(agronomo)
        self.assertEqual(self.client.get(CONFIGURACION).status_code, 403)
        self.assertEqual(self.client.post(GUARDAR_ORGANIZACION, enviado(color_primario="#445566")).status_code, 403)
        self.assertEqual(PerfilOrganizacion.objects.get().color_primario, "#1A6B3C")
        self.assertIn("--org-principal:#1A6B3C", estilo_de_la_organizacion(self.client.get(reverse("core:inicio")).content.decode()))
        self.client.logout()
        sin_sesion = self.client.post(GUARDAR_ORGANIZACION, enviado(color_primario="#445566"))
        self.assertEqual(sin_sesion.status_code, 302)
        self.assertIn(reverse("core:iniciar_sesion"), sin_sesion["Location"])
