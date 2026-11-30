# Pruebas generales de autorización por ruta (QA-03; hallazgo H-05 del informe QA del 27/11/2026; D-NN-qa, punto 6; SEG-13). Recorren
# TODAS las rutas del proyecto (menos /admin/, /static/ y /media/) sin escribir nada por vista, así que cubren también las pantallas nuevas:
# (a) cada ruta declara sus roles con `rol_requerido`, o es pública (`login_not_required`) y figura en RUTAS_PUBLICAS, o figura en
#     RUTAS_SIN_ROLES con su motivo (`core/tests/datos/rutas_sin_roles.py`); las listas no tienen sobrantes;
# (b) cada cuenta de un rol no permitido (los siete de `Usuario.Rol` y el Administrador) recibe 403; una de un rol permitido no recibe 403
#     del decorador; sin sesión se redirige al login.
# No se prueba el alcance por invernadero ni los estados: eso lo hacen las pruebas de cada caso de uso.

import re
import uuid

from django.db import transaction
from django.test import SimpleTestCase, TestCase
from django.urls import URLResolver, get_resolver, reverse

from core.models import ADMINISTRADOR, Agronomo, Capataz, Contador, Gerente, Tecnico, Transportista, Usuario, Vendedor
from core.tests.datos.rutas_sin_roles import ROLES_DE_RUTAS_MANUALES, RUTAS_PUBLICAS, RUTAS_SIN_ROLES
from core.tests.fabricas import crear_administrador, crear_cuenta

EXCLUIDAS = ("admin/", "static/", "media/")
# Los siete roles de `Usuario.Rol` más el Administrador (D-10: un superusuario sin `rol`, que ninguna pantalla de negocio incluye).
ROLES = [r.value for r in Usuario.Rol] + [ADMINISTRADOR]
# Fragmento del mensaje con que `rol_requerido` rechaza («Tu cuenta de Capataz no tiene acceso a esta pantalla.», `core/acceso.py`). Se define acá,
# una sola vez: distingue el 403 del decorador del 403 que lanza un servicio (alcance, «Lo registra el Contador»…).
FRAGMENTO_DEL_DECORADOR = "no tiene acceso a esta pantalla"

# Valor ficticio para cada conversor de la ruta (QA-03, paso 3). El decorador rechaza antes de buscar el objeto: no debe dar 404 por el id.
VALORES_FICTICIOS = {"IntConverter": lambda: 1, "UUIDConverter": lambda: uuid.uuid4()}


def mensaje_del_rechazo(respuesta):
    """El texto del aviso de la página 403/404 (`core/templates/403.html`, `role="alert"`), para mostrarlo en el informe de fallas."""
    texto = respuesta.content.decode(errors="replace")
    coincidencia = re.search(r'role="alert">.*?<div>(.*?)</div>', texto, re.DOTALL)
    return " ".join(coincidencia.group(1).split()) if coincidencia else "(sin aviso en la página)"


class Ruta:
    """Una ruta del resolvedor: su clave (nombre con espacio de nombres, o el patrón si no tiene nombre), los roles que declara, si es pública
    y los conversores de sus parámetros."""

    def __init__(self, nombre, patron, devolucion, conversores):
        self.nombre = nombre
        self.patron = patron
        self.clave = nombre or patron
        self.roles = tuple(str(getattr(r, "value", r)) for r in getattr(devolucion, "roles_permitidos", None) or ()) or None
        self.declara_roles = getattr(devolucion, "roles_permitidos", None) is not None
        # `login_not_required` deja `login_required = False` en la vista (Django 5.1+).
        self.publica = getattr(devolucion, "login_required", True) is False
        self.conversores = conversores

    def url(self):
        """URL con valores ficticios en los parámetros (1 para enteros, un uuid para `uuid`, «x» para el resto)."""
        argumentos = {k: VALORES_FICTICIOS.get(tipo, lambda: "x")() for k, tipo in self.conversores.items()}
        return reverse(self.nombre, kwargs=argumentos)


def todas_las_rutas():
    """Recorre el resolvedor entero y devuelve las rutas con vista, sin /admin/, /static/ ni /media/."""
    rutas = []

    def recorrer(patrones, prefijo, espacios, conversores):
        for patron in patrones:
            texto = prefijo + str(patron.pattern)
            propios = {k: type(v).__name__ for k, v in getattr(patron.pattern, "converters", {}).items()}
            if isinstance(patron, URLResolver):
                recorrer(patron.url_patterns, texto, espacios + ([patron.namespace] if patron.namespace else []), {**conversores, **propios})
            elif not texto.startswith(EXCLUIDAS):
                nombre = ":".join(espacios + [patron.name]) if patron.name else None
                rutas.append(Ruta(nombre, "/" + texto, patron.callback, {**conversores, **propios}))

    recorrer(get_resolver().url_patterns, "", [], {})
    return rutas


class AutorizacionDeCadaRutaTests(SimpleTestCase):
    """Prueba (a) de QA-03: cada ruta declara sus roles o figura en una lista explícita, y las listas no tienen sobrantes."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.rutas = todas_las_rutas()
        cls.por_clave = {r.clave: r for r in cls.rutas}

    def test_qa03_hay_rutas_y_todas_tienen_nombre(self):
        """QA-03, paso 2: sin nombre una ruta no se puede poner en una lista ni reconstruir; hay que ponérselo."""
        self.assertGreater(len(self.rutas), 200)
        self.assertEqual([r.patron for r in self.rutas if r.nombre is None], [])

    def test_qa03_cada_ruta_declara_sus_roles_o_figura_en_una_lista(self):
        """QA-03, paso 2 (D-NN-qa, punto 6): una ruta nueva sin `@rol_requerido`, sin `login_not_required` registrada y sin motivo hace fallar."""
        sin_grupo = [
            f"{r.clave} ({r.patron})"
            for r in self.rutas
            if not r.declara_roles and not (r.publica and r.clave in RUTAS_PUBLICAS) and r.clave not in RUTAS_SIN_ROLES
        ]
        self.assertEqual(
            sin_grupo,
            [],
            "Rutas sin roles declarados y sin lista: agregales `@rol_requerido(...)` o sumalas, con su motivo, a RUTAS_PUBLICAS o RUTAS_SIN_ROLES.",
        )

    def test_qa03_las_publicas_son_login_not_required_y_solo_ellas(self):
        """QA-03, paso 2: lo que está en RUTAS_PUBLICAS es `login_not_required`, y toda ruta `login_not_required` figura en RUTAS_PUBLICAS."""
        no_exentas = [c for c in RUTAS_PUBLICAS if c in self.por_clave and not self.por_clave[c].publica]
        sin_registrar = [r.clave for r in self.rutas if r.publica and r.clave not in RUTAS_PUBLICAS]
        self.assertEqual(no_exentas, [], "Están en RUTAS_PUBLICAS pero exigen sesión.")
        self.assertEqual(sin_registrar, [], "Son `login_not_required` y no figuran en RUTAS_PUBLICAS.")

    def test_qa03_las_listas_no_tienen_sobrantes(self):
        """QA-03, paso 2: ninguna lista nombra una ruta que ya no existe, ni una que sí declara roles, ni la misma ruta en dos listas."""
        for lista, nombre in ((RUTAS_PUBLICAS, "RUTAS_PUBLICAS"), (RUTAS_SIN_ROLES, "RUTAS_SIN_ROLES")):
            with self.subTest(lista=nombre):
                self.assertEqual([c for c in lista if c not in self.por_clave], [], "Rutas que ya no existen.")
                self.assertEqual([c for c in lista if self.por_clave.get(c) and self.por_clave[c].declara_roles], [], "Rutas que sí declaran roles.")
        self.assertEqual(sorted(set(RUTAS_PUBLICAS) & set(RUTAS_SIN_ROLES)), [], "Rutas en las dos listas.")
        self.assertEqual([c for c in ROLES_DE_RUTAS_MANUALES if c not in RUTAS_SIN_ROLES], [], "ROLES_DE_RUTAS_MANUALES debe estar en RUTAS_SIN_ROLES.")
        self.assertEqual([c for c in (*RUTAS_PUBLICAS, *RUTAS_SIN_ROLES) if not RUTAS_PUBLICAS.get(c, RUTAS_SIN_ROLES.get(c))], [], "Falta el motivo.")

    def test_qa03_las_publicas_con_sesion_exigida_no_se_cuelan_en_sin_roles(self):
        """QA-03: una ruta pública no puede estar en RUTAS_SIN_ROLES (esa lista es de rutas con sesión)."""
        self.assertEqual([c for c in RUTAS_SIN_ROLES if c in self.por_clave and self.por_clave[c].publica], [])


class RolesPorRutaTests(TestCase):
    """Prueba (b) de QA-03: el rol no permitido recibe 403, el permitido no recibe el 403 del decorador y sin sesión se va al login."""

    maxDiff = None  # que el informe de fallas muestre todas las rutas, no solo las primeras

    @classmethod
    def setUpTestData(cls):
        cls.rutas = todas_las_rutas()
        # Una cuenta activa por rol, creada una vez (la del Gerente es única, D-09).
        clases = {"gerente": Gerente, "agronomo": Agronomo, "capataz": Capataz, "vendedor": Vendedor, "transportista": Transportista, "tecnico": Tecnico, "contador": Contador}
        cls.cuentas = {rol: crear_cuenta(clase, email=f"{rol}@qa03.test") for rol, clase in clases.items()}
        cls.cuentas[ADMINISTRADOR] = crear_administrador(email="administrador@qa03.test")
        # Rutas a recorrer: las que declaran roles y las que controlan adentro (con sus roles y su código de rechazo).
        cls.con_reglas = []
        for ruta in cls.rutas:
            if ruta.declara_roles:
                cls.con_reglas.append((ruta, set(ruta.roles), 403))
            elif ruta.clave in ROLES_DE_RUTAS_MANUALES:
                manual = ROLES_DE_RUTAS_MANUALES[ruta.clave]
                cls.con_reglas.append((ruta, set(manual["roles"]), manual["codigo"]))

    def setUp(self):
        # Una vista con un id ficticio puede fallar con un rol permitido: acá solo importa el código, no la excepción.
        self.client.raise_request_exception = False

    def _pedir(self, ruta, metodo_inicial="get"):
        """Pide la ruta; si no acepta GET (405) repite con POST."""
        url = ruta.url()
        # Un savepoint por pedido: si la vista falla con la base (un id ficticio con un rol permitido), se revierte solo ese pedido
        # y la transacción de la prueba sigue sana; también deshace lo que un POST de prueba haya escrito.
        with transaction.atomic():
            respuesta = getattr(self.client, metodo_inicial)(url)
            if respuesta.status_code == 405:
                respuesta = self.client.post(url)
            transaction.set_rollback(True)
        return respuesta

    def test_qa03_la_comprobacion_recorre_las_rutas_esperadas(self):
        """QA-03: la prueba no pasa en vacío; recorre las rutas con roles y la de fuera de servicio, y hay una cuenta por rol."""
        self.assertGreater(len(self.con_reglas), 200)
        self.assertIn("produccion:fuera_de_servicio", [r.clave for r, _, _ in self.con_reglas])
        self.assertEqual(set(self.cuentas), set(ROLES))

    def test_qa03_el_rol_no_permitido_recibe_el_codigo_de_rechazo(self):
        """QA-03, paso 3 (SEG-13, D-10): cada rol que una ruta no permite, incluido el Administrador, recibe 403 con el mensaje del decorador
        (404 en las que controlan adentro y lo declaran, como `produccion:fuera_de_servicio`, D-30). Afirmar el mensaje evita que la prueba
        pase en vacío si cambia el texto del decorador, o si el 403 viniera de otro lado."""
        fallas = []
        for rol, cuenta in self.cuentas.items():
            self.client.force_login(cuenta)
            for ruta, permitidos, codigo in self.con_reglas:
                if rol in permitidos:
                    continue
                respuesta = self._pedir(ruta)
                if respuesta.status_code != codigo:
                    fallas.append(f"{ruta.clave} ({ruta.patron}) con {rol}: {respuesta.status_code}, esperaba {codigo}")
                elif codigo == 403 and FRAGMENTO_DEL_DECORADOR not in mensaje_del_rechazo(respuesta):
                    fallas.append(f"{ruta.clave} ({ruta.patron}) con {rol}: 403 sin el mensaje del decorador: «{mensaje_del_rechazo(respuesta)}»")
        self.assertEqual(fallas, [], "Rutas que dejan pasar, o rechazan sin el mensaje del decorador, a un rol no permitido.")

    def test_qa03_el_rol_permitido_no_recibe_el_rechazo_del_decorador(self):
        """QA-03 (decisión del estudiante, opción 1): una cuenta de un rol permitido no recibe el 403 del decorador (mensaje «… no tiene acceso a
        esta pantalla»): ese sí sería una ruta mal protegida. Un 403 que lanza el servicio (alcance de un id ficticio, «Lo registra el Contador»)
        no hace fallar la prueba: se junta en `rechazos_de_servicio` y se informa en el «Cierre» de la tarea, sin lista de datos."""
        fallas, self.rechazos_de_servicio = [], []
        for rol, cuenta in self.cuentas.items():
            self.client.force_login(cuenta)
            for ruta, permitidos, codigo in self.con_reglas:
                if rol not in permitidos:
                    continue
                respuesta = self._pedir(ruta)
                if respuesta.status_code != codigo and respuesta.status_code != 403:
                    continue
                mensaje = mensaje_del_rechazo(respuesta)
                if respuesta.status_code == 403 and FRAGMENTO_DEL_DECORADOR not in mensaje:
                    self.rechazos_de_servicio.append(f"{ruta.clave} ({ruta.patron}) con {rol}: «{mensaje}»")
                else:  # el decorador, o el rechazo (404) de una ruta que controla adentro: el rol permitido no debería recibirlo
                    fallas.append(f"{ruta.clave} ({ruta.patron}) con {rol}: {respuesta.status_code}; mensaje: «{mensaje}»")
        self.assertEqual(fallas, [], "Rutas que rechazan, como el decorador, a un rol que declaran permitir.")

    def test_qa03_sin_sesion_redirige_al_login(self):
        """QA-03, paso 3 (SEG-13): sin sesión, las rutas con roles, las que controlan adentro y las que aceptan a cualquier cuenta redirigen al login."""
        con_sesion = {r.clave: r for r in self.rutas if r.declara_roles or r.clave in RUTAS_SIN_ROLES}
        login = reverse("core:iniciar_sesion")
        fallas = []
        for ruta in con_sesion.values():
            respuesta = self.client.get(ruta.url())
            if respuesta.status_code != 302 or not respuesta["Location"].startswith(login):
                fallas.append(f"{ruta.clave} ({ruta.patron}): {respuesta.status_code} {respuesta.get('Location', '')}")
        self.assertEqual(fallas, [], "Rutas que no mandan al login a quien no tiene sesión.")
        self.assertGreater(len(con_sesion), 200)
