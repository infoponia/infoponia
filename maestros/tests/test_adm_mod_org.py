# Pruebas de ADM-MOD-ORG (Modificar Perfil de la Organización, MAE-04): precondición, reglas 1 a 7, postcondiciones a y b,
# D-28, el logo (D-106 puntos 10 a 15; reemplaza a D-45), la identidad de D-48 y la concurrencia. Fuente: docs/casos_de_uso/maestros/configuracion.md.
# Servicio: ``maestros/servicios/perfil.py``. CUIT válido de prueba: 30-71234567-1 (el del prototipo).

from io import BytesIO
from unittest import mock

from django.conf import settings
from django.core.exceptions import PermissionDenied
from django.core.files.storage import default_storage
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, TransactionTestCase, tag
from PIL import Image

from core import colores
from core.extensiones import Identidad
from core.models import RegistroAuditoria
from core.tests.concurrencia import correr_a_la_vez, separar
from core.tests.fabricas import (
    VaciaImagenesMixin,
    archivo_de_imagen,
    archivos_guardados,
    crear_administrador,
    crear_capataz,
    crear_gerente,
    imagen_en_bytes,
)
from maestros.models import PerfilOrganizacion
from maestros.servicios import perfil
from maestros.tests.fabricas import (
    ConDatosDeMaestros,
    asegurar_datos_de_maestros,
    codigos_de,
    crear_agronomo,
    error_de,
)

CUIT_VALIDO = "30712345671"
CAMPOS_COLOR = ["color_primario", "color_secundario", "color_terciario", "color_cuaternario"]


def guardado():
    """El perfil guardado."""
    return PerfilOrganizacion.objects.get()


def auditorias():
    """Los registros de ``modificacion_perfil``, del más viejo al más nuevo."""
    return list(RegistroAuditoria.objects.filter(accion="modificacion_perfil").order_by("id"))


class AdmModOrgServicioTests(ConDatosDeMaestros, TestCase):
    """ADM-MOD-ORG: las reglas del servicio."""

    def setUp(self):
        self.gerente = crear_gerente()

    def modificar(self, **datos):
        """Modifica el perfil como el Gerente."""
        return perfil.modificar_perfil(self.gerente, **datos)

    def errores(self, **datos):
        """La ``ValidationError`` que lanza modificar con ``datos``."""
        return error_de(lambda: self.modificar(**datos))

    # ---- precondición a y regla 1 ----

    def test_pre_a_solo_un_gerente_activo_modifica(self):
        """ADM-MOD-ORG precondición a y regla 1: cualquier otra cuenta, o ninguna, recibe ``PermissionDenied``."""
        gerente_inactivo = crear_gerente(email="baja@infoponia.com", activo=False)
        for actor in (crear_agronomo(), crear_capataz(), crear_administrador(), gerente_inactivo, None):
            with self.subTest(actor=actor):
                with self.assertRaises(PermissionDenied):
                    perfil.modificar_perfil(actor, nombre_organizacion="Otro")
        self.assertEqual(guardado().nombre_organizacion, settings.NOMBRE_ORGANIZACION)
        self.assertEqual(auditorias(), [])

    def test_regla_1_obtener_crea_la_fila_si_faltara(self):
        """Regla 1 y patrón de singletons: sin fila, ``obtener`` la crea con el nombre de NOMBRE_ORGANIZACION."""
        PerfilOrganizacion.objects.all().delete()
        fila = perfil.obtener()
        self.assertEqual(PerfilOrganizacion.objects.count(), 1)
        self.assertEqual(fila.nombre_organizacion, settings.NOMBRE_ORGANIZACION)

    def test_regla_2_el_perfil_tiene_un_logo_opcional(self):
        """Regla 2 y D-106 punto 10 (reemplaza a D-45): el perfil tiene el campo ``logo``, opcional, en ``logos/``."""
        campo = PerfilOrganizacion._meta.get_field("logo")
        self.assertTrue(campo.blank)
        self.assertEqual(campo.upload_to, "logos/")
        self.assertEqual(guardado().logo.name, "")

    # ---- regla 2: nombre y opcionales ----

    def test_regla_2_el_nombre_es_obligatorio(self):
        """Regla 2: el nombre vacío (o de espacios) da error en su campo."""
        for nombre in ("", "   ", None):
            with self.subTest(nombre=nombre):
                error = self.errores(nombre_organizacion=nombre)
                self.assertEqual(codigos_de(error, "nombre_organizacion"), ["obligatorio"])

    def test_regla_2_el_nombre_se_recorta_y_tiene_un_maximo(self):
        """Regla 2 y ficha del modelo: el nombre se recorta y admite hasta 120 caracteres."""
        self.modificar(nombre_organizacion="  Vivero Los Álamos  ")
        self.assertEqual(guardado().nombre_organizacion, "Vivero Los Álamos")
        self.modificar(nombre_organizacion="x" * 120)
        error = self.errores(nombre_organizacion="x" * 121)
        self.assertEqual(codigos_de(error, "nombre_organizacion"), ["demasiado_largo"])

    def test_regla_2_los_demas_datos_son_opcionales(self):
        """Regla 2: solo el nombre es obligatorio; con todo lo demás vacío se guarda."""
        self.modificar(nombre_organizacion="Vivero", cuit_organizacion="", telefono_organizacion="",
                       email_organizacion="", direccion_organizacion="")
        self.assertEqual(guardado().cuit_organizacion, "")

    def test_regla_2_la_direccion_tiene_un_maximo_de_200(self):
        """Ficha del modelo: dirección de hasta 200 caracteres."""
        self.modificar(direccion_organizacion="d" * 200)
        error = self.errores(direccion_organizacion="d" * 201)
        self.assertEqual(codigos_de(error, "direccion_organizacion"), ["demasiado_largo"])

    def test_regla_2_telefono_con_el_formato_de_d21(self):
        """Ficha del modelo y D-21: 8 a 15 dígitos, espacios y ``+ - ( )``; lo demás da error en el campo del teléfono."""
        self.modificar(telefono_organizacion="+54 376 400-1000")
        self.assertEqual(guardado().telefono_organizacion, "+54 376 400-1000")
        for telefono in ("abc", "123", "1" * 16):
            with self.subTest(telefono=telefono):
                error = self.errores(telefono_organizacion=telefono)
                self.assertEqual(len(codigos_de(error, "telefono_organizacion")), 1)

    # ---- regla 3: email y CUIT ----

    def test_regla_3_email_por_formato(self):
        """Regla 3: el email se valida por formato."""
        self.modificar(email_organizacion="contacto@vivero.com.ar")
        for email in ("sin-arroba", "a@b", "a b@c.com", "@x.com"):
            with self.subTest(email=email):
                error = self.errores(email_organizacion=email)
                self.assertEqual(codigos_de(error, "email_organizacion"), ["email_invalido"])

    def test_regla_3_cuit_con_o_sin_guiones_se_guarda_sin_guiones(self):
        """Regla 3 y ficha: el CUIT se acepta con o sin guiones y se guarda con los 11 dígitos."""
        for escrito in ("30-71234567-1", "30712345671", " 30 71234567 1 "):
            with self.subTest(escrito=escrito):
                self.modificar(cuit_organizacion=escrito)
                self.assertEqual(guardado().cuit_organizacion, CUIT_VALIDO)

    def test_regla_3_cuit_con_digito_verificador_incorrecto_se_rechaza(self):
        """Regla 3: el dígito verificador se controla (módulo 11, pesos 5,4,3,2,7,6,5,4,3,2)."""
        for cuit in ("30-71234567-2", "30712345670", "11111111111"):
            with self.subTest(cuit=cuit):
                error = self.errores(cuit_organizacion=cuit)
                self.assertEqual(codigos_de(error, "cuit_organizacion"), ["cuit_invalido"])

    def test_regla_3_cuit_con_formato_incorrecto_se_rechaza(self):
        """Regla 3: el CUIT son 11 dígitos; menos, más o letras dan error."""
        for cuit in ("3071234567", "307123456712", "30-7123456A-1"):
            with self.subTest(cuit=cuit):
                error = self.errores(cuit_organizacion=cuit)
                self.assertEqual(codigos_de(error, "cuit_organizacion"), ["cuit_invalido"])

    def test_regla_3_cuit_cuyo_digito_calculado_es_10_se_rechaza_y_11_vale_0(self):
        """Regla 3 (``cuitOk``): si el cálculo da 10 el CUIT no es válido; si da 11 se toma como 0."""
        pesos = (5, 4, 3, 2, 7, 6, 5, 4, 3, 2)
        base_diez = next(
            f"{n:010d}" for n in range(10**6) if (11 - sum(p * int(d) for p, d in zip(pesos, f"{n:010d}")) % 11) == 10
        )
        base_once = next(
            f"{n:010d}" for n in range(10**6) if (11 - sum(p * int(d) for p, d in zip(pesos, f"{n:010d}")) % 11) == 11
        )
        for verificador in range(10):
            error = self.errores(cuit_organizacion=base_diez + str(verificador))
            self.assertEqual(codigos_de(error, "cuit_organizacion"), ["cuit_invalido"])
        self.modificar(cuit_organizacion=base_once + "0")
        self.assertEqual(guardado().cuit_organizacion, base_once + "0")

    # ---- regla 5: colores ----

    def test_regla_5_colores_con_formato_rrggbb(self):
        """Regla 5 y D-48: cada color es ``#RRGGBB``; otra cosa da error en el campo del color."""
        for color in ("rojo", "#12345", "#1234567", "123456", "#GGGGGG", "javascript:alert(1)"):
            with self.subTest(color=color):
                error = self.errores(color_primario=color)
                self.assertEqual(codigos_de(error, "color_primario"), ["color_formato"])

    def test_regla_5_los_colores_se_cargan_en_orden(self):
        """Regla 5: no se carga el 2.º sin el 1.º, ni el 3.º sin el 2.º, ni el 4.º sin el 3.º; el error va en el color
        cargado fuera de orden."""
        error = self.errores(color_secundario="#112233")
        self.assertEqual(codigos_de(error, "color_secundario"), ["color_fuera_de_orden"])
        error = self.errores(color_primario="#112233", color_terciario="#445566")
        self.assertEqual(codigos_de(error, "color_terciario"), ["color_fuera_de_orden"])
        error = self.errores(color_primario="#112233", color_secundario="#445566", color_cuaternario="#778899")
        self.assertEqual(codigos_de(error, "color_cuaternario"), ["color_fuera_de_orden"])

    def test_regla_5_cuatro_colores_en_orden_se_guardan_en_mayusculas(self):
        """Regla 5 y decisión de la tarea: hasta cuatro colores, guardados en mayúsculas de modo uniforme."""
        # UI-09 (D-110, regla 5 bis): los colores de entrada cumplen su papel (``#2e7d32`` y ``#aabbcc`` ya no se guardan).
        self.modificar(color_primario="#1a6b3c", color_secundario="#445566", color_terciario="#112233",
                       color_cuaternario="#FFeeDD")
        fila = guardado()
        self.assertEqual([getattr(fila, c) for c in CAMPOS_COLOR], ["#1A6B3C", "#445566", "#112233", "#FFEEDD"])

    def test_regla_5_sin_ningun_color_se_usa_la_paleta_del_sistema(self):
        """Regla 5: sin colores el perfil guarda vacío y ``identidad`` no trae color principal."""
        self.modificar(color_primario="#1A6B3C")  # UI-09: ``#2E7D32`` ya no cumple el papel de principal (D-110)
        self.modificar(color_primario="")
        self.assertEqual(guardado().color_primario, "")
        self.assertEqual(perfil.identidad().color_principal, "")

    # ---- regla 7: todo o nada ----

    def test_regla_7_un_dato_invalido_no_guarda_ninguno_y_marca_todos_los_campos_con_error(self):
        """Regla 7: con tres campos inválidos y uno válido, se devuelven los tres errores juntos y no se guarda ni el válido."""
        antes = PerfilOrganizacion.objects.values().get()
        error = self.errores(nombre_organizacion="", cuit_organizacion="123", email_organizacion="x",
                             direccion_organizacion="Av. Uruguay 2450")
        self.assertEqual(set(error.error_dict), {"nombre_organizacion", "cuit_organizacion", "email_organizacion"})
        self.assertEqual(PerfilOrganizacion.objects.values().get(), antes)
        self.assertEqual(auditorias(), [])

    def test_regla_7_un_campo_desconocido_se_rechaza(self):
        """Un dato que no existe (por ejemplo, ``sitio_web``) es un error de programación: ``TypeError``."""
        with self.assertRaises(TypeError):
            self.modificar(sitio_web="x.com")

    # ---- postcondiciones ----

    def test_post_a_actualiza_solo_los_datos_indicados(self):
        """Postcondición a: se actualizan los datos indicados y lo demás queda igual."""
        self.modificar(email_organizacion="a@b.com")
        self.modificar(nombre_organizacion="Vivero Los Álamos")
        fila = guardado()
        self.assertEqual((fila.nombre_organizacion, fila.email_organizacion), ("Vivero Los Álamos", "a@b.com"))

    def test_post_b_audita_con_el_antes_y_el_despues_de_cada_dato(self):
        """Postcondición b y D-36: un registro con usuario, el perfil como afectado y, de cada dato modificado, su valor
        anterior y su valor nuevo; un opcional vacío va como nulo y no figuran los que no cambiaron."""
        self.modificar(nombre_organizacion="Vivero Los Álamos", cuit_organizacion="30-71234567-1",
                       color_primario="#1a6b3c")  # UI-09: ``#2e7d32`` ya no cumple el papel de principal (D-110)
        (registro,) = auditorias()
        self.assertEqual(registro.usuario_id, self.gerente.pk)
        self.assertEqual(registro.detalle, {"cambios": {
            "nombre_organizacion": {"antes": settings.NOMBRE_ORGANIZACION, "despues": "Vivero Los Álamos"},
            "cuit_organizacion": {"antes": None, "despues": CUIT_VALIDO},
            "color_primario": {"antes": None, "despues": "#1A6B3C"},
        }})
        self.assertEqual([(a["modelo"], a["id"]) for a in registro.afectados],
                         [("maestros.perfilorganizacion", guardado().pk)])

    def test_post_b_vaciar_un_dato_se_audita_con_despues_nulo(self):
        """Postcondición b: al vaciar un opcional, el «después» es nulo."""
        self.modificar(email_organizacion="a@b.com")
        self.modificar(email_organizacion="")
        self.assertEqual(
            auditorias()[-1].detalle["cambios"], {"email_organizacion": {"antes": "a@b.com", "despues": None}}
        )

    def test_d28_sin_cambios_no_escribe_ni_audita(self):
        """D-28: guardar los mismos datos (con el CUIT con guiones, que se normaliza igual) no audita."""
        self.modificar(cuit_organizacion="30-71234567-1")
        antes = len(auditorias())
        self.modificar(nombre_organizacion=guardado().nombre_organizacion, cuit_organizacion="30-71234567-1")
        self.assertEqual(len(auditorias()), antes)

    # ---- identidad (D-48) ----

    def test_d48_identidad_devuelve_el_nombre_y_el_color_principal(self):
        """D-48: ``identidad`` devuelve ``Identidad(nombre, color_principal, logo_url, colores)`` del perfil guardado; ``colores`` (UI-09,
        D-110 punto 6) son los cuatro tal como están guardados, ``""`` el que falta."""
        self.modificar(nombre_organizacion="Vivero Los Álamos", color_primario="#1A6B3C")  # UI-09: ``#2E7D32`` ya no cumple
        self.assertEqual(perfil.identidad(), Identidad("Vivero Los Álamos", "#1A6B3C", None, ("#1A6B3C", "", "", "")))

    def test_d48_identidad_sin_fila_o_con_nombre_vacio_es_none_y_no_crea_la_fila(self):
        """D-48: sin fila, o con el nombre vacío, devuelve ``None`` (core usa NOMBRE_ORGANIZACION); no crea la fila."""
        PerfilOrganizacion.objects.update(nombre_organizacion="")
        self.assertIsNone(perfil.identidad())
        PerfilOrganizacion.objects.all().delete()
        self.assertIsNone(perfil.identidad())
        self.assertEqual(PerfilOrganizacion.objects.count(), 0)


@tag("concurrencia")
class AdmModOrgConcurrenciaTests(ConDatosDeMaestros, TransactionTestCase):
    """Bloqueo de la fila única: gana el último y el segundo audita contra lo ya modificado."""

    def setUp(self):
        asegurar_datos_de_maestros()
        self.gerente = crear_gerente()

    def test_regla_7_dos_modificaciones_a_la_vez_gana_la_ultima_y_audita_contra_lo_releido(self):
        """El segundo pedido espera el bloqueo, relee y su «antes» es el «después» del primero; nunca un error 500."""
        resultados = correr_a_la_vez(
            lambda: perfil.modificar_perfil(self.gerente, nombre_organizacion="Vivero A"),
            lambda: perfil.modificar_perfil(self.gerente, nombre_organizacion="Vivero B"),
            primera="a",
        )
        exitos, rechazos, otros = separar(resultados)
        self.assertEqual((len(exitos), len(rechazos), otros), (2, 0, []))
        self.assertEqual(guardado().nombre_organizacion, "Vivero B")
        self.assertEqual(
            [r.detalle["cambios"]["nombre_organizacion"] for r in auditorias()],
            [{"antes": settings.NOMBRE_ORGANIZACION, "despues": "Vivero A"}, {"antes": "Vivero A", "despues": "Vivero B"}],
        )

    def test_d28_el_segundo_pedido_con_el_mismo_valor_ya_guardado_no_audita(self):
        """D-28 con bloqueo: si el primero ya dejó el valor que pide el segundo, no se audita dos veces."""
        resultados = correr_a_la_vez(
            lambda: perfil.modificar_perfil(self.gerente, nombre_organizacion="Vivero A"),
            lambda: perfil.modificar_perfil(self.gerente, nombre_organizacion="Vivero A"),
            primera="a",
        )
        exitos, rechazos, otros = separar(resultados)
        self.assertEqual((len(exitos), len(rechazos), otros), (2, 0, []))
        self.assertEqual(len(auditorias()), 1)


class AdmModOrgLogoServicioTests(VaciaImagenesMixin, ConDatosDeMaestros, TestCase):
    """ADM-MOD-ORG regla 4 y D-106 puntos 10 a 13: el logo (cargar, cambiar y quitar) con ``modificar_perfil(actor, logo=...,
    quitar_logo=...)``. Imágenes en memoria; el almacenamiento de las pruebas es InMemoryStorage."""

    def setUp(self):
        super().setUp()
        self.gerente = crear_gerente()

    def modificar(self, **datos):
        """Modifica el perfil como el Gerente y ejecuta los borrados programados para después de confirmar."""
        with self.captureOnCommitCallbacks(execute=True):
            return perfil.modificar_perfil(self.gerente, **datos)

    def errores(self, **datos):
        """La ``ValidationError`` que lanza modificar con ``datos``."""
        return error_de(lambda: self.modificar(**datos))

    def cargar(self, nombre="logo.png", **datos):
        """Carga un logo (por defecto un PNG de 100 × 100) y devuelve el nombre con el que quedó guardado."""
        self.modificar(logo=archivo_de_imagen(nombre, **datos))
        return guardado().logo.name

    def abrir(self, nombre):
        with default_storage.open(nombre) as archivo:
            imagen = Image.open(BytesIO(archivo.read()))
            imagen.load()
        return imagen

    # ---- regla 4: tipo, tamaño y proceso ----

    def test_regla_4_un_logo_apaisado_se_achica_a_512_de_lado_mayor_sin_recortar(self):
        """Regla 4 y D-106 punto 11: 1000 × 400 queda de 512 × 205, en WebP y sin recorte."""
        imagen = self.abrir(self.cargar(tamano=(1000, 400)))
        self.assertEqual((imagen.format, imagen.size), ("WEBP", (512, 205)))

    def test_regla_4_un_logo_chico_no_se_agranda(self):
        """Regla 4 y D-106 punto 11: 300 × 100 queda de 300 × 100."""
        self.assertEqual(self.abrir(self.cargar(tamano=(300, 100))).size, (300, 100))

    def test_regla_4_un_logo_alto_tambien_respeta_el_lado_mayor(self):
        """D-106 punto 11: el lado mayor mide 512 como máximo, sea el ancho o el alto."""
        self.assertEqual(self.abrir(self.cargar(tamano=(400, 1000))).size, (205, 512))

    def test_regla_4_la_transparencia_se_conserva(self):
        """Regla 4 y D-106 punto 11: un PNG con fondo transparente sigue transparente."""
        contenido = imagen_en_bytes("PNG", (80, 40), modo="RGBA", color=(0, 128, 0, 0))
        self.modificar(logo=SimpleUploadedFile("logo.png", contenido))
        imagen = self.abrir(guardado().logo.name).convert("RGBA")
        self.assertEqual(imagen.getpixel((40, 20))[3], 0)

    def test_regla_4_el_nombre_es_logos_uuid4_webp_y_no_el_del_archivo(self):
        """D-106 puntos 7 y 11: ``logos/<uuid4>.webp``; el nombre original no se conserva."""
        nombre = self.cargar(nombre="logo-de-mi-empresa.png")
        self.assertRegex(nombre, r"^logos/[0-9a-f-]{36}\.webp$")
        self.assertNotIn("empresa", nombre)

    def test_regla_4_jpg_png_y_webp_se_aceptan(self):
        """Regla 4: JPG, PNG o WebP."""
        for nombre in ("a.jpg", "b.png", "c.webp"):
            with self.subTest(nombre=nombre):
                self.assertTrue(self.cargar(nombre=nombre).startswith("logos/"))

    def test_regla_4_se_rechaza_lo_que_no_es_jpg_png_o_webp_de_hasta_5_mb(self):
        """Regla 4 y D-106 punto 5: más de 5 MB, un texto con extensión .png, un GIF y un SVG dan error en el campo del logo."""
        svg = b'<svg xmlns="http://www.w3.org/2000/svg"><script>alert(1)</script></svg>'
        casos = {
            "pesado": (SimpleUploadedFile("l.png", b"0" * (5 * 1024 * 1024 + 1)), "imagen_pesada"),
            "texto": (SimpleUploadedFile("l.png", b"no soy una imagen"), "imagen_no_valida"),
            "gif": (archivo_de_imagen("l.gif", modo="P", color=1), "imagen_formato"),
            "svg": (SimpleUploadedFile("l.svg", svg), "imagen_no_valida"),
        }
        for nombre, (archivo, codigo) in casos.items():
            with self.subTest(caso=nombre):
                error = self.errores(logo=archivo)
                self.assertEqual(set(error.error_dict), {"logo"})
                self.assertEqual(codigos_de(error, "logo"), [codigo])
        self.assertEqual(guardado().logo.name, "")
        self.assertEqual(archivos_guardados("logos"), set())

    # ---- regla 7: todo o nada ----

    def test_regla_7_un_logo_invalido_junto_con_un_nombre_valido_no_guarda_nada(self):
        """Regla 7 y D-106 punto 12: si el logo no es válido, no se guarda ningún dato (tampoco el nombre)."""
        antes = PerfilOrganizacion.objects.values().get()
        error = self.errores(nombre_organizacion="Vivero Nuevo", logo=SimpleUploadedFile("l.png", b"no soy una imagen"))
        self.assertEqual(set(error.error_dict), {"logo"})
        self.assertEqual(PerfilOrganizacion.objects.values().get(), antes)
        self.assertEqual(auditorias(), [])
        self.assertEqual(archivos_guardados("logos"), set())

    def test_regla_7_un_dato_invalido_junto_con_un_logo_valido_no_guarda_ni_el_archivo(self):
        """Regla 7: el archivo se guarda solo si todo es válido; con el nombre vacío no queda ningún archivo."""
        error = self.errores(nombre_organizacion="", logo=archivo_de_imagen("l.png"))
        self.assertEqual(set(error.error_dict), {"nombre_organizacion"})
        self.assertEqual(guardado().logo.name, "")
        self.assertEqual(archivos_guardados("logos"), set())

    def test_regla_7_los_errores_del_logo_y_de_otros_campos_vienen_juntos(self):
        """Regla 7: el error del logo se suma a los de los demás campos, cada uno en el suyo."""
        error = self.errores(nombre_organizacion="", cuit_organizacion="123", logo=SimpleUploadedFile("l.png", b"x"))
        self.assertEqual(set(error.error_dict), {"nombre_organizacion", "cuit_organizacion", "logo"})

    def test_regla_7_nombre_y_logo_validos_se_guardan_juntos(self):
        """Regla 7: los datos y el logo se guardan en una sola operación, con un solo registro de auditoría."""
        self.modificar(nombre_organizacion="Vivero Nuevo", logo=archivo_de_imagen("l.png"))
        self.assertEqual(guardado().nombre_organizacion, "Vivero Nuevo")
        self.assertTrue(guardado().logo.name.startswith("logos/"))
        self.assertEqual(len(auditorias()), 1)

    def test_regla_7_elegir_un_logo_y_quitar_el_logo_a_la_vez_es_un_error(self):
        """Precisión de D-106 (punto 12): no se sabe cuál de las dos cosas se quiso; error en el logo y no se guarda nada."""
        error = self.errores(logo=archivo_de_imagen("l.png"), quitar_logo=True)
        self.assertEqual(codigos_de(error, "logo"), ["logo_y_quitar"])
        self.assertEqual(archivos_guardados("logos"), set())

    # ---- postcondición b: auditoría ----

    def test_post_b_sin_logo_a_con_logo(self):
        """D-106 punto 13: «sin logo» → «con logo»."""
        self.cargar()
        self.assertEqual(auditorias()[-1].detalle["cambios"], {"logo": {"antes": "sin logo", "despues": "con logo"}})

    def test_post_b_con_logo_a_logo_nuevo(self):
        """D-106 punto 13: al reemplazarlo, «con logo» → «logo nuevo»."""
        self.cargar()
        self.cargar()
        self.assertEqual(auditorias()[-1].detalle["cambios"], {"logo": {"antes": "con logo", "despues": "logo nuevo"}})

    def test_post_b_con_logo_a_sin_logo(self):
        """D-106 punto 13: al quitarlo, «con logo» → «sin logo»."""
        self.cargar()
        self.modificar(quitar_logo=True)
        self.assertEqual(auditorias()[-1].detalle["cambios"], {"logo": {"antes": "con logo", "despues": "sin logo"}})
        self.assertEqual(guardado().logo.name, "")

    def test_post_b_no_se_registra_la_imagen_ni_su_nombre(self):
        """Postcondición b y D-106 punto 13: del logo se registra que cambió, no la imagen."""
        self.cargar()
        contenido = str(auditorias()[-1].detalle)
        self.assertNotIn("logos/", contenido)
        self.assertNotIn(".webp", contenido)

    def test_d28_sin_cambios_en_el_logo_no_figura_en_el_registro(self):
        """D-28 y D-106 punto 13: si se modifica otro dato y el logo no cambió, el logo no se menciona."""
        self.cargar()
        self.modificar(nombre_organizacion="Vivero Nuevo")
        self.assertEqual(set(auditorias()[-1].detalle["cambios"]), {"nombre_organizacion"})

    def test_d28_quitar_el_logo_cuando_no_hay_no_audita_ni_cambia(self):
        """D-28: sin logo, «Quitar el logo» no cambia nada y no deja registro."""
        self.modificar(quitar_logo=True)
        self.assertEqual(auditorias(), [])

    def test_d28_guardar_sin_logo_nuevo_conserva_el_que_hay(self):
        """Regla 1 y D-28: guardar los demás datos sin elegir un logo no lo toca."""
        nombre = self.cargar()
        self.modificar(email_organizacion="a@b.com")
        self.assertEqual(guardado().logo.name, nombre)
        self.assertTrue(default_storage.exists(nombre))

    # ---- D-106 punto 7: los archivos ----

    def test_d106_al_cambiar_o_quitar_se_borra_el_anterior_despues_de_confirmar(self):
        """D-106 punto 7: el archivo anterior se borra con la transacción confirmada (no antes); sin huérfanos."""
        anterior = self.cargar()
        with self.captureOnCommitCallbacks(execute=False) as pendientes:
            perfil.modificar_perfil(self.gerente, logo=archivo_de_imagen("otro.png"))
            self.assertTrue(default_storage.exists(anterior))
        for pendiente in pendientes:
            pendiente()
        nuevo = guardado().logo.name
        self.assertFalse(default_storage.exists(anterior))
        self.assertEqual(archivos_guardados("logos"), {nuevo})
        self.modificar(quitar_logo=True)
        self.assertEqual(archivos_guardados("logos"), set())

    def test_d106_si_la_transaccion_se_deshace_el_nuevo_se_borra_y_el_anterior_queda(self):
        """D-106 punto 7: si no se confirma, el archivo nuevo (ya guardado) se borra y el anterior no se toca."""
        anterior = self.cargar()
        with mock.patch.object(PerfilOrganizacion, "save", side_effect=RuntimeError("falla la base")):
            with self.captureOnCommitCallbacks(execute=True):
                with self.assertRaises(RuntimeError):
                    perfil.modificar_perfil(self.gerente, logo=archivo_de_imagen("otro.png"))
        self.assertEqual(guardado().logo.name, anterior)
        self.assertEqual(archivos_guardados("logos"), {anterior})

    def test_d106_si_la_auditoria_falla_tampoco_queda_el_archivo_nuevo(self):
        """D-22 y D-106 punto 7: auditoría y datos van en la misma transacción; si la auditoría falla, no queda ni el archivo."""
        with mock.patch.object(RegistroAuditoria.objects, "registrar", side_effect=RuntimeError("falla")):
            with self.captureOnCommitCallbacks(execute=True):
                with self.assertRaises(RuntimeError):
                    perfil.modificar_perfil(self.gerente, logo=archivo_de_imagen("otro.png"))
        self.assertEqual(archivos_guardados("logos"), set())

    def test_pre_a_solo_el_gerente_modifica_el_logo_y_no_se_guarda_nada(self):
        """Precondición a y regla 1: cualquier otra cuenta recibe ``PermissionDenied`` y no queda ningún archivo."""
        for actor in (crear_agronomo(), crear_capataz(), crear_administrador(), None):
            with self.subTest(actor=actor):
                with self.assertRaises(PermissionDenied):
                    perfil.modificar_perfil(actor, logo=archivo_de_imagen("l.png"))
        self.assertEqual(archivos_guardados("logos"), set())
        self.assertEqual(guardado().logo.name, "")

    # ---- D-106 punto 15: la identidad ----

    def test_d106_la_identidad_trae_la_url_del_logo_o_none(self):
        """D-106 punto 15: ``identidad()`` devuelve ``logo_url`` (la URL que da el almacenamiento) o ``None`` sin logo."""
        self.assertIsNone(perfil.identidad().logo_url)
        self.cargar()
        identidad = perfil.identidad()
        self.assertEqual(identidad.logo_url, guardado().logo.url)
        self.assertIn("logos/", identidad.logo_url)
        self.assertEqual((identidad.nombre, identidad.color_principal), (guardado().nombre_organizacion, ""))

    def test_d28_quitar_el_logo_sin_logo_no_falla_no_audita_y_no_toca_el_almacenamiento(self):
        """D-28 y D-106 puntos 12 y 13: «Quitar el logo» marcado cuando no hay logo no falla, no registra «sin logo» en la
        auditoría y no llama al almacenamiento (ni para guardar ni para borrar)."""
        with mock.patch("core.imagenes.default_storage") as almacenamiento:
            with self.captureOnCommitCallbacks(execute=True):
                fila = perfil.modificar_perfil(self.gerente, quitar_logo=True).perfil  # UI-09: devuelve ``Resultado(perfil, advertencias)``
        self.assertEqual(almacenamiento.mock_calls, [])
        self.assertEqual(fila.logo.name, "")
        self.assertEqual(auditorias(), [])
        self.assertEqual(archivos_guardados("logos"), set())

    def test_d28_quitar_el_logo_sin_logo_junto_con_otro_cambio_audita_solo_el_otro(self):
        """D-106 punto 13: con «Quitar el logo» marcado y sin logo, el registro menciona solo lo que sí cambió."""
        self.modificar(nombre_organizacion="Vivero Nuevo", quitar_logo=True)
        self.assertEqual(set(auditorias()[-1].detalle["cambios"]), {"nombre_organizacion"})

    def test_regla_1_sin_enviar_logo_y_cambiando_otro_campo_el_logo_y_su_archivo_quedan_intactos(self):
        """Regla 1 y D-106 puntos 7 y 12: con ``logo=None`` y otro campo modificado, el logo guardado y su archivo no se tocan:
        no se borra nada, no se guarda nada nuevo y el registro no menciona el logo."""
        nombre = self.cargar()
        with mock.patch("core.imagenes.default_storage", wraps=default_storage) as almacenamiento:
            with self.captureOnCommitCallbacks(execute=True):
                fila = perfil.modificar_perfil(self.gerente, logo=None, email_organizacion="a@b.com").perfil  # UI-09: ``Resultado``
        self.assertEqual(almacenamiento.method_calls, [])
        self.assertEqual(fila.logo.name, nombre)
        self.assertEqual(guardado().logo.name, nombre)
        self.assertTrue(default_storage.exists(nombre))
        self.assertEqual(archivos_guardados("logos"), {nombre})
        self.assertEqual(auditorias()[-1].detalle["cambios"], {"email_organizacion": {"antes": None, "despues": "a@b.com"}})

    def test_regla_4_el_lado_menor_se_redondea_al_entero_mas_cercano(self):
        """Regla de redondeo (D-106 punto 11): al achicar, el lado mayor pasa a 512 y el menor se proporciona y se redondea al
        entero más cercano. Caso fijo: 1000 × 400 → 512 × 204,8 → 512 × 205."""
        self.assertEqual(self.abrir(self.cargar(tamano=(1000, 400))).size, (512, 205))


MENSAJE_SIN_CONTRASTE = "Este color no se lee bien en el sistema. Te proponemos {propuesta}, el mismo tono {sentido}."
AVISO_DEL_ROJO = (
    "El color principal se parece al rojo que el sistema usa para los errores. Los botones pueden parecer advertencias."
)
AVISO_1_Y_3 = "Los colores 1 y 3 casi no se distinguen."
AVISO_2_Y_3 = "Los colores 2 y 3 casi no se distinguen: el menú y el bloque del título se van a ver iguales."  # UI-13, D-01-ui punto 4
# Un color de cada papel que no cumple (D-110 punto 1): el amarillo no se lee con texto blanco; ``#336699`` es oscuro para un fondo.
ILEGIBLES = {
    "color_primario": ("#F1C40F", "principal", "más oscuro"),
    "color_secundario": ("#F1C40F", "marca", "más oscuro"),
    "color_terciario": ("#F1C40F", "acento", "más oscuro"),
    "color_cuaternario": ("#336699", "fondo", "más claro"),
}
# Un perfil con los cuatro colores válidos y bien distintos entre sí (principal, marca, acento y fondo).
CUATRO_BUENOS = {"color_primario": "#1A6B3C", "color_secundario": "#445566", "color_terciario": "#112233", "color_cuaternario": "#E8F5EC"}


class AdmModOrgColoresServicioTests(ConDatosDeMaestros, TestCase):
    """UI-09 (D-110 puntos 3 a 5): ADM-MOD-ORG regla 5 bis. Cada color cargado cumple el requisito de su papel; si no, error
    ``color_sin_contraste`` en su campo con la propuesta del mismo tono; avisos que no impiden guardar; y colores viejos que no
    cumplen se leen sin error. Los cálculos son de ``core/colores.py``."""

    def setUp(self):
        self.gerente = crear_gerente()

    def modificar(self, **datos):
        return perfil.modificar_perfil(self.gerente, **datos)

    def errores(self, **datos):
        return error_de(lambda: self.modificar(**datos))

    def con_los_anteriores(self, campo, color):
        """Los datos de color que hacen falta para que ``campo`` no esté fuera de orden, con ``color`` en ``campo``."""
        orden = ["color_primario", "color_secundario", "color_terciario", "color_cuaternario"]
        previos = {c: CUATRO_BUENOS[c] for c in orden[: orden.index(campo)]}
        return previos | {campo: color}

    # ---- regla 5 bis: el contraste ----

    def test_regla_5_bis_un_color_sin_contraste_da_error_en_su_campo_con_la_propuesta(self):
        """Regla 5 bis y D-110 puntos 1 y 3: en cada papel, un color que no cumple da ``color_sin_contraste`` solo en su campo, y el
        ``params`` trae la propuesta del mismo tono (la de ``core/colores.py``)."""
        for campo, (color, papel, _) in ILEGIBLES.items():
            with self.subTest(campo=campo):
                error = self.errores(**self.con_los_anteriores(campo, color))
                self.assertEqual(set(error.error_dict), {campo})
                self.assertEqual(codigos_de(error, campo), ["color_sin_contraste"])
                self.assertEqual(error.error_dict[campo][0].params["propuesta"], colores.propuesta(color, papel))

    def test_regla_5_bis_el_mensaje_es_el_de_d110_con_la_propuesta_y_el_sentido(self):
        """D-110 punto 3: «Este color no se lee bien en el sistema. Te proponemos #XXXXXX, el mismo tono más oscuro.» (más claro
        para el fondo)."""
        for campo, (color, papel, sentido) in ILEGIBLES.items():
            with self.subTest(campo=campo):
                error = self.errores(**self.con_los_anteriores(campo, color))
                esperado = MENSAJE_SIN_CONTRASTE.format(propuesta=colores.propuesta(color, papel), sentido=sentido)
                self.assertEqual(error.error_dict[campo][0].messages, [esperado])

    def test_regla_5_bis_la_propuesta_va_con_numeral_y_sin_texto_pegado(self):
        """Sin JavaScript la persona copia la propuesta del mensaje al campo: ``#RRGGBB`` completo, con el «#», rodeado de un espacio y
        de una coma, y el ``params`` la trae sola."""
        error = self.errores(color_primario="#F1C40F")
        (e,) = error.error_dict["color_primario"]
        self.assertRegex(e.params["propuesta"], r"^#[0-9A-F]{6}$")
        self.assertIn(f"Te proponemos {e.params['propuesta']}, el mismo tono", e.messages[0])
        self.assertRegex(e.messages[0], r" #[0-9A-F]{6}, ")

    def test_regla_5_bis_la_propuesta_cumple_y_se_puede_guardar(self):
        """D-110 punto 3: la propuesta que da el error se guarda tal cual, en cada papel."""
        for campo, (color, _, _) in ILEGIBLES.items():
            with self.subTest(campo=campo):
                propuesta = self.errores(**self.con_los_anteriores(campo, color)).error_dict[campo][0].params["propuesta"]
                self.modificar(**self.con_los_anteriores(campo, propuesta))
                self.assertEqual(getattr(guardado(), campo), propuesta)

    def test_regla_5_bis_un_color_en_minusculas_sin_contraste_tambien_se_rechaza_y_la_propuesta_va_en_mayusculas(self):
        """El rechazo no depende de las mayúsculas del color escrito."""
        error = self.errores(color_primario="#f1c40f")
        self.assertEqual(codigos_de(error, "color_primario"), ["color_sin_contraste"])
        self.assertEqual(error.error_dict["color_primario"][0].params["propuesta"], colores.propuesta("#F1C40F", "principal"))

    def test_regla_5_bis_el_2e7d32_se_rechaza_justo_por_su_version_suave(self):
        """Borde (QA-05): ``#2E7D32`` da 4,36 contra su versión suave al 12 % (UI-13; al 10 % daba 4,49) y no se guarda como principal;
        su propuesta ``#2D7A31`` (con el 10 % era ``#2E7C32``) sí."""
        error = self.errores(color_primario="#2E7D32")
        self.assertEqual(codigos_de(error, "color_primario"), ["color_sin_contraste"])
        self.assertEqual(error.error_dict["color_primario"][0].params["propuesta"], "#2D7A31")
        self.modificar(color_primario="#2D7A31")
        self.assertEqual(guardado().color_primario, "#2D7A31")

    def test_regla_5_bis_cada_papel_mide_lo_suyo(self):
        """D-110 punto 1 y UI-13 (D-01-ui punto 4): ``#2F6FDB`` (4,07 contra su versión suave al 12 %) no sirve como principal, pero sí como marca
        y como acento (solo texto blanco encima: 4,75:1); ``#F1C40F`` (1,66:1) no sirve como acento; ``#E8F5EC`` no sirve como principal
        pero sí como fondo."""
        self.assertEqual(codigos_de(self.errores(color_primario="#2F6FDB"), "color_primario"), ["color_sin_contraste"])
        self.modificar(color_primario="#1A6B3C", color_secundario="#2F6FDB")
        self.assertEqual(guardado().color_secundario, "#2F6FDB")
        error = self.errores(color_terciario="#F1C40F")
        self.assertEqual(codigos_de(error, "color_terciario"), ["color_sin_contraste"])
        self.modificar(color_terciario="#2F6FDB")
        self.assertEqual(guardado().color_terciario, "#2F6FDB")
        self.modificar(color_terciario="#1A6B3C", color_cuaternario="#E8F5EC")
        self.assertEqual(guardado().color_cuaternario, "#E8F5EC")
        self.assertEqual(codigos_de(self.errores(color_primario="#E8F5EC"), "color_primario"), ["color_sin_contraste"])

    def test_regla_5_bis_las_muestras_de_cada_papel_se_guardan(self):
        """D-110 punto 8: lo que ofrece la pantalla se puede guardar (las muestras de cada papel)."""
        for papel, campo in zip(("principal", "marca", "acento", "fondo"), ILEGIBLES):
            for nombre, color in colores.MUESTRAS[papel]:
                with self.subTest(papel=papel, muestra=nombre):
                    self.modificar(**CUATRO_BUENOS | {campo: color})
                    self.assertEqual(getattr(guardado(), campo), color)

    def test_regla_7_un_color_sin_contraste_no_deja_guardar_los_demas_datos(self):
        """Regla 7 (todo o nada): con un color ilegible no se guarda ni el nombre válido ni los otros colores, y no se audita."""
        antes = PerfilOrganizacion.objects.values().get()
        error = self.errores(nombre_organizacion="Vivero Nuevo", color_primario="#1A6B3C", color_secundario="#F1C40F")
        self.assertEqual(set(error.error_dict), {"color_secundario"})
        self.assertEqual(PerfilOrganizacion.objects.values().get(), antes)
        self.assertEqual(auditorias(), [])

    def test_regla_7_el_error_de_contraste_viene_junto_con_los_demas_errores(self):
        """Regla 7: se informan todos los errores juntos, cada uno en su campo (el color, el CUIT y el nombre)."""
        error = self.errores(nombre_organizacion="", cuit_organizacion="123", color_primario="#F1C40F")
        self.assertEqual(set(error.error_dict), {"nombre_organizacion", "cuit_organizacion", "color_primario"})
        self.assertEqual(codigos_de(error, "color_primario"), ["color_sin_contraste"])

    def test_regla_5_bis_no_cambia_los_errores_de_formato_ni_de_orden(self):
        """D-110 punto 3: «Los errores y los mensajes de formato y de orden de hoy no cambian»: un formato mal escrito da solo
        ``color_formato`` y un color fuera de orden da solo ``color_fuera_de_orden``, aunque además no tendría contraste."""
        error = self.errores(color_primario="amarillo")
        self.assertEqual(error.error_dict["color_primario"][0].messages, ["Ingresá el color con el formato #RRGGBB."])
        self.assertEqual(codigos_de(error, "color_primario"), ["color_formato"])
        error = self.errores(color_secundario="#F1C40F")  # sin color 1 y sin contraste
        self.assertEqual(codigos_de(error, "color_secundario"), ["color_fuera_de_orden"])
        self.assertEqual(error.error_dict["color_secundario"][0].messages, ["Cargá primero el color 1."])

    # ---- el servicio devuelve Resultado(perfil, advertencias) ----

    def test_regla_5_bis_modificar_devuelve_el_perfil_y_las_advertencias_como_la_configuracion(self):
        """D-110 punto 4: ``modificar_perfil`` devuelve ``Resultado(perfil, advertencias)``, igual que ``modificar_configuracion``."""
        resultado = self.modificar(nombre_organizacion="Vivero Los Álamos")
        self.assertEqual((resultado.perfil.pk, resultado.advertencias), (guardado().pk, []))
        self.assertEqual(resultado.perfil.nombre_organizacion, "Vivero Los Álamos")
        self.assertEqual(tuple(perfil.Resultado._fields), ("perfil", "advertencias"))

    # ---- los avisos que no impiden guardar ----

    def test_regla_5_bis_un_principal_parecido_al_rojo_guarda_y_avisa(self):
        """D-110 punto 4: ``#C0392B`` cumple el papel y se parece al rojo de error: se guarda y devuelve el aviso."""
        resultado = self.modificar(color_primario="#C0392B")
        self.assertEqual(guardado().color_primario, "#C0392B")
        self.assertEqual(resultado.advertencias, [AVISO_DEL_ROJO])

    def test_regla_5_bis_los_colores_1_y_3_casi_iguales_guardan_y_avisan(self):
        """D-110 punto 4: ``#1A6B3C`` y ``#1B6C3D`` (contraste menor que 1,3) se guardan y avisan que casi no se distinguen."""
        # UI-13: el color 2 es ``#112233`` y no ``#445566`` (que es casi igual al 3 y sumaría el aviso de 2 y 3).
        resultado = self.modificar(color_primario="#1A6B3C", color_secundario="#112233", color_terciario="#1B6C3D")
        self.assertEqual(resultado.advertencias, [AVISO_1_Y_3])
        self.assertEqual(guardado().color_terciario, "#1B6C3D")

    def test_regla_5_bis_los_dos_avisos_pueden_ir_juntos_en_ese_orden(self):
        """Un principal rojizo casi igual al acento da los dos avisos: primero el del rojo."""
        resultado = self.modificar(color_primario="#C0392B", color_secundario="#445566", color_terciario="#C1392C")
        self.assertEqual(resultado.advertencias, [AVISO_DEL_ROJO, AVISO_1_Y_3])

    def test_regla_5_bis_colores_distintos_y_sin_rojo_no_advierten(self):
        """Los cuatro colores buenos de la prueba: la lista de advertencias está vacía (no basta con que no falle)."""
        self.assertEqual(self.modificar(**CUATRO_BUENOS).advertencias, [])

    def test_regla_5_bis_sin_colores_no_advierte(self):
        """Sin color 1 ni 3 no hay nada que avisar."""
        self.assertEqual(self.modificar(nombre_organizacion="Vivero").advertencias, [])

    def test_regla_5_bis_sin_color_3_no_hay_aviso_de_1_y_3(self):
        """El aviso de 1 y 3 necesita los dos cargados: con solo el 1 y el 2 iguales no avisa."""
        self.assertEqual(self.modificar(color_primario="#1A6B3C", color_secundario="#1A6B3C").advertencias, [])

    def test_regla_5_bis_el_aviso_sigue_al_guardar_sin_cambios_y_no_audita(self):
        """Como la regla 5 de los parámetros: el aviso depende de lo guardado, no de si algo cambió; y sin cambios no audita (D-28)."""
        self.modificar(color_primario="#C0392B")
        antes = len(auditorias())
        resultado = self.modificar(color_primario="#C0392B")
        self.assertEqual(resultado.advertencias, [AVISO_DEL_ROJO])
        self.assertEqual(len(auditorias()), antes)

    def test_regla_5_bis_la_funcion_pura_de_los_avisos_recibe_los_colores_1_y_3(self):
        """``advertencias_de_los_colores(principal, acento)`` es pura (la usa también la pantalla con lo escrito): vacío es «no hay»."""
        self.assertEqual(perfil.advertencias_de_los_colores("", ""), [])
        self.assertEqual(perfil.advertencias_de_los_colores("#C0392B", ""), [AVISO_DEL_ROJO])
        self.assertEqual(perfil.advertencias_de_los_colores("#1A6B3C", "#1B6C3D"), [AVISO_1_Y_3])
        self.assertEqual(perfil.advertencias_de_los_colores("#1A6B3C", "#112233"), [])

    # ---- UI-13: el aviso de los colores 2 y 3 (D-01-ui punto 4) ----

    def test_regla_5_bis_los_colores_2_y_3_casi_iguales_guardan_y_avisan(self):
        """UI-13 (D-01-ui punto 4): el menú (color 2) y el bloque del título (color 3) casi iguales, ``#1F5FBF`` y ``#1F60C0``, se guardan y
        devuelven el aviso de los colores 2 y 3; el 1 (``#112233``, mucho más oscuro) es distinto de los dos, así que no sale el de 1 y 3. El contraste mide luminancia: un verde y
        un azul de luminancia parecida, como ``#1A6B3C`` y ``#1F60C0``, también serían «casi iguales»."""
        resultado = self.modificar(color_primario="#112233", color_secundario="#1F5FBF", color_terciario="#1F60C0")
        self.assertEqual(resultado.advertencias, [AVISO_2_Y_3])
        fila = guardado()
        self.assertEqual((fila.color_secundario, fila.color_terciario), ("#1F5FBF", "#1F60C0"))

    def test_regla_5_bis_los_colores_2_y_3_distintos_no_avisan(self):
        """UI-13: ``#445566`` y ``#112233`` se distinguen bien: la lista de advertencias queda vacía (no basta con que no falle)."""
        resultado = self.modificar(color_primario="#1A6B3C", color_secundario="#445566", color_terciario="#112233")
        self.assertEqual(resultado.advertencias, [])
        self.assertEqual(guardado().color_secundario, "#445566")

    def test_regla_5_bis_los_colores_2_y_3_iguales_exactos_tambien_avisan(self):
        """UI-13: el mismo color en el 2 y en el 3 (contraste 1:1) avisa y guarda."""
        resultado = self.modificar(color_primario="#112233", color_secundario="#1F5FBF", color_terciario="#1F5FBF")
        self.assertEqual(resultado.advertencias, [AVISO_2_Y_3])

    def test_regla_5_bis_el_aviso_de_2_y_3_va_despues_del_de_1_y_3(self):
        """UI-13: si el 1, el 2 y el 3 casi son iguales salen los dos avisos, primero el de los colores 1 y 3 (el orden de los dos avisos
        de D-110 punto 4) y después el de 2 y 3."""
        resultado = self.modificar(color_primario="#1A6B3C", color_secundario="#1B6C3D", color_terciario="#1A6B3C")
        self.assertEqual(resultado.advertencias, [AVISO_1_Y_3, AVISO_2_Y_3])

    def test_regla_5_bis_sin_color_2_o_sin_color_3_no_hay_aviso_de_2_y_3(self):
        """UI-13: el aviso necesita los dos colores cargados. El servicio carga los colores en orden (regla 5): con solo el 1 y el 2 no
        hay color 3 y no avisa; y la función pura sin el 2 (``marca`` vacío) tampoco."""
        self.assertEqual(self.modificar(color_primario="#112233", color_secundario="#1F5FBF").advertencias, [])
        self.assertEqual(perfil.advertencias_de_los_colores("#112233", "#1F60C0"), [])
        self.assertEqual(perfil.advertencias_de_los_colores("#112233", "#1F60C0", ""), [])

    def test_regla_5_bis_la_funcion_pura_recibe_el_color_2_como_tercer_dato(self):
        """UI-13: ``advertencias_de_los_colores(principal, acento, marca="")``: el tercer dato es opcional (los llamados de antes siguen
        valiendo) y un color vacío o que no es ``#RRGGBB`` no se mide."""
        self.assertEqual(perfil.advertencias_de_los_colores("#112233", "#1F60C0", "#1F5FBF"), [AVISO_2_Y_3])
        self.assertEqual(perfil.advertencias_de_los_colores("#1A6B3C", "#112233", "#445566"), [])
        self.assertEqual(perfil.advertencias_de_los_colores("", "#1F60C0", ""), [])
        self.assertEqual(perfil.advertencias_de_los_colores("", "#1F60C0", "azul"), [])
        self.assertEqual(perfil.advertencias_de_los_colores("", "", "#1F5FBF"), [])

    def test_regla_5_bis_el_aviso_de_2_y_3_en_el_borde_de_1_3_a_1(self):
        """QA-05: el borde de ``casi_iguales`` (contraste menor que 1,3) para 2 y 3, con grises que fijan el contraste: ``#C8C8C8`` contra
        ``#B0B0B0`` da 1,296 (avisa); contra ``#AFAFAF`` da 1,311 (no avisa). La función no mide el papel, solo el parecido."""
        self.assertEqual(perfil.advertencias_de_los_colores("", "#C8C8C8", "#B0B0B0"), [AVISO_2_Y_3])
        self.assertEqual(perfil.advertencias_de_los_colores("", "#C8C8C8", "#AFAFAF"), [])
        self.assertEqual(perfil.advertencias_de_los_colores("", "#B0B0B0", "#C8C8C8"), [AVISO_2_Y_3])  # simétrica

    def test_regla_5_bis_el_aviso_de_2_y_3_sigue_al_guardar_sin_cambios_y_no_audita(self):
        """UI-13: como el de 1 y 3, depende de lo guardado y no de si algo cambió; sin cambios no audita (D-28)."""
        self.modificar(color_primario="#112233", color_secundario="#1F5FBF", color_terciario="#1F60C0")
        antes = len(auditorias())
        resultado = self.modificar(color_primario="#112233", color_secundario="#1F5FBF", color_terciario="#1F60C0")
        self.assertEqual(resultado.advertencias, [AVISO_2_Y_3])
        self.assertEqual(len(auditorias()), antes)

    # ---- auditoría y D-28 ----

    def test_post_b_la_auditoria_de_los_colores_no_cambia(self):
        """D-110 punto 9: el registro sigue siendo el antes y el después de cada color; la propuesta no se audita."""
        self.modificar(color_primario="#1A6B3C")
        self.modificar(color_primario="#145431", color_secundario="#445566")
        self.assertEqual(auditorias()[-1].detalle, {"cambios": {
            "color_primario": {"antes": "#1A6B3C", "despues": "#145431"},
            "color_secundario": {"antes": None, "despues": "#445566"},
        }})

    def test_d28_guardar_los_mismos_colores_no_audita(self):
        """D-28: con los cuatro colores ya guardados, guardarlos otra vez no escribe ni audita."""
        self.modificar(**CUATRO_BUENOS)
        antes = len(auditorias())
        self.modificar(**CUATRO_BUENOS)
        self.assertEqual(len(auditorias()), antes)

    def test_regla_5_bis_un_rechazo_por_contraste_no_audita(self):
        """Regla 7: un rechazo por contraste no deja registro de auditoría."""
        self.errores(color_primario="#F1C40F")
        self.assertEqual(auditorias(), [])

    # ---- D-110 punto 5: colores guardados antes que no cumplen ----

    def test_d110_5_un_color_viejo_que_no_cumple_se_lee_y_se_muestra_sin_error(self):
        """D-110 punto 5: un perfil con colores guardados antes que no cumplen (se arman sin pasar por el servicio) se lee con
        ``identidad()`` y ``obtener()`` sin lanzar nada y con los valores tal como están guardados; la validación recién actúa al guardar."""
        PerfilOrganizacion.objects.update(color_primario="#F1C40F", color_secundario="#F1C40F", color_terciario="#AABBCC", color_cuaternario="#336699")
        self.assertEqual(perfil.obtener().color_primario, "#F1C40F")
        self.assertEqual(perfil.identidad().colores, ("#F1C40F", "#F1C40F", "#AABBCC", "#336699"))
        self.assertEqual(perfil.identidad().color_principal, "#F1C40F")

    def test_d110_5_modificar_otro_dato_pide_corregir_el_color_viejo_en_ese_color(self):
        """D-110 punto 5 y paso 2 de la tarea: con un color guardado antes que no cumple, modificar otro dato sin tocar el color da
        ``color_sin_contraste`` en ese color (con su propuesta) y no guarda el otro dato."""
        PerfilOrganizacion.objects.update(color_primario="#F1C40F")
        error = self.errores(nombre_organizacion="Vivero Nuevo")
        self.assertEqual(set(error.error_dict), {"color_primario"})
        self.assertEqual(codigos_de(error, "color_primario"), ["color_sin_contraste"])
        self.assertEqual(error.error_dict["color_primario"][0].params["propuesta"], colores.propuesta("#F1C40F", "principal"))
        self.assertNotEqual(guardado().nombre_organizacion, "Vivero Nuevo")

    def test_d110_5_corregir_el_color_viejo_junto_con_el_otro_dato_guarda_todo(self):
        """Con el color corregido en la misma operación, se guarda todo."""
        PerfilOrganizacion.objects.update(color_primario="#F1C40F")
        # UI-13: ``#846B08`` (la propuesta de UI-09) ya no cumple con la versión suave al 12 %; la propuesta nueva es ``#826908``.
        self.modificar(nombre_organizacion="Vivero Nuevo", color_primario="#826908")
        self.assertEqual((guardado().nombre_organizacion, guardado().color_primario), ("Vivero Nuevo", "#826908"))

    def test_d110_5_vaciar_el_ultimo_color_cargado_que_no_cumple_corrige(self):
        """Vaciar un color viejo que no cumple corrige **solo si es el último cargado** (regla 5: los colores se cargan en orden y
        quitar el último no deja ninguno fuera de orden). Caso: el color 1 es el único cargado; otro caso: el 4.º, con los tres
        primeros buenos."""
        PerfilOrganizacion.objects.update(color_primario="#F1C40F")
        self.modificar(color_primario="")
        self.assertEqual(guardado().color_primario, "")
        PerfilOrganizacion.objects.update(**CUATRO_BUENOS | {"color_cuaternario": "#336699"})  # el 4.º no cumple como fondo
        self.modificar(color_cuaternario="")
        self.assertEqual([getattr(guardado(), c) for c in CAMPOS_COLOR], ["#1A6B3C", "#445566", "#112233", ""])

    def test_d110_5_vaciar_el_color_1_con_el_2_al_4_cargados_da_fuera_de_orden_en_el_2(self):
        """Si el color malo es el 1 y los colores 2 a 4 están cargados, vaciarlo **no** corrige: da ``color_fuera_de_orden`` en el
        color 2 (el primero que queda sin el anterior; el 3 y el 4 siguen en orden entre sí) y no se guarda nada. Las salidas
        son corregirlo con la propuesta o vaciar también los demás. Regla 5, que no cambia."""
        PerfilOrganizacion.objects.update(**CUATRO_BUENOS | {"color_primario": "#F1C40F"})
        error = self.errores(color_primario="")
        self.assertEqual(set(error.error_dict), {"color_secundario"})
        self.assertEqual(codigos_de(error, "color_secundario"), ["color_fuera_de_orden"])
        self.assertEqual(error.error_dict["color_secundario"][0].messages, ["Cargá primero el color 1."])
        self.assertEqual(guardado().color_primario, "#F1C40F")
        self.assertEqual(auditorias(), [])
        # Corregirlo con la propuesta guarda; vaciar los cuatro, también.
        self.modificar(color_primario=colores.propuesta("#F1C40F", "principal"))
        self.assertEqual(guardado().color_primario, colores.propuesta("#F1C40F", "principal"))
        PerfilOrganizacion.objects.update(color_primario="#F1C40F")
        self.modificar(color_primario="", color_secundario="", color_terciario="", color_cuaternario="")
        self.assertEqual([getattr(guardado(), c) for c in CAMPOS_COLOR], ["", "", "", ""])
