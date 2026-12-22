# Datos del marco con sesión (cabecera, menú lateral, menú de cuenta con las cuentas vinculadas) disponibles en
# toda plantilla, y el estado de la campana (punto y notificaciones sin leer).
# UI-14 suma ``lugar_de_trabajo`` (el invernadero de la cuenta de campo, solo en el modo campo).
# UI-13 (D-01-ui punto 6): la entrada activa del menú se marca por módulo (una tabla de prefijos de ruta) y no por la dirección de la
# entrada; la barra superior trae la fecha y, en el Inicio, el saludo; y ``version`` pasa la versión del sistema al pie.

from django.conf import settings
from django.urls import reverse
from django.utils import timezone

from core import extensiones, identidad
from core.acceso import ADMINISTRADOR, nombre_visible_del_rol, rol_de
from core.menu import ROLES_DE_CAMPO, SIGLAS, menu_de
from core.models import Usuario
from core.notificaciones import estado_de_la_campana
from core.servicios import cuentas_vinculadas


# UI-13 paso 2: prefijo de ruta -> texto de la entrada del menú, con el texto que cambia para un rol (``{rol: texto}``). Gana el prefijo
# más largo y solo cuenta si la entrada está en el menú del rol. «/» solo cuenta exacto (sería prefijo de todo). Sin entrada activa:
# `/alertas/`, `/mi-perfil/` y `/campana/` (no figuran).
_PREFIJOS_DE_MODULO = (
    ("/produccion/", "Producción", {}),
    ("/iot/", "IoT", {}),
    ("/inventario/", "Inventario", {}),
    ("/compras/", "Compras", {}),
    ("/comercial/estadisticas/", "Estadísticas", {}),
    # Cosecha y envasado son de Comercial, pero el Agrónomo llega a ellos desde Producción (D-112) y no tiene «Comercial».
    ("/comercial/cosechas/", "Comercial", {"agronomo": "Producción"}),
    ("/comercial/envasado/", "Comercial", {"agronomo": "Producción"}),
    ("/comercial/", "Comercial", {}),
    ("/contabilidad/", "Contabilidad", {}),
    ("/estadisticas/", "Estadísticas", {}),
    ("/usuarios/", "Usuarios", {ADMINISTRADOR: "Cuentas"}),
    ("/auditoria/", "Auditoría", {}),
    ("/configuracion/", "Configuración", {}),
)

_DIAS = ("lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo")
_MESES = (
    "enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
)  # fmt: skip


def entrada_activa(ruta, rol, textos):
    """El texto de la entrada del menú que corresponde a ``ruta`` para ``rol`` (UI-13 paso 2), o ``None``. ``textos`` son los de su menú:
    una entrada que el rol no tiene no se marca. Gana el prefijo más largo; el Inicio es «/» exacto."""
    if ruta == "/":
        return "Inicio" if "Inicio" in textos else None
    candidatos = [(prefijo, alternativas.get(rol, texto)) for prefijo, texto, alternativas in _PREFIJOS_DE_MODULO if ruta.startswith(prefijo)]
    if not candidatos:
        return None
    texto = max(candidatos, key=lambda candidato: len(candidato[0]))[1]
    return texto if texto in textos else None


def fecha_larga(momento):
    """«sábado 12 de diciembre» de ``momento`` (ya en la hora local), con los nombres en castellano sin depender del idioma del servidor."""
    return f"{_DIAS[momento.weekday()]} {momento.day} de {_MESES[momento.month - 1]}"


def saludo_de(momento):
    """«Buenos días» hasta las 12:59, «Buenas tardes» hasta las 19:59 y «Buenas noches» desde las 20:00 (hora local; UI-13 paso 4)."""
    if momento.hour < 13:
        return "Buenos días"
    return "Buenas tardes" if momento.hour < 20 else "Buenas noches"


def iniciales_de_la_organizacion(nombre):
    """Las iniciales que van en el recuadro del logo cuando la organización no cargó uno (D-01-ui punto 4): la primera letra de las dos
    primeras palabras, o las dos primeras letras si es una sola («Vivero Los Álamos» → «VL», «Hidroponia» → «HI»)."""
    palabras = [palabra for palabra in (nombre or "").split() if palabra[0].isalnum()]
    if len(palabras) >= 2:
        return (palabras[0][0] + palabras[1][0]).upper()
    return palabras[0][:2].upper() if palabras else ""


def lugar_de_trabajo_de(nombres):
    """El texto de la segunda línea de la cabecera de campo (UI-14): un invernadero, su nombre («Norte»); dos, «Norte y Sur»; más,
    «3 invernaderos»; ninguno, vacío (la cabecera no escribe el invernadero)."""
    if len(nombres) > 2:
        return f"{len(nombres)} invernaderos"
    return " y ".join(nombres)


def version(request):
    """La versión del sistema (``INFOPONIA_VERSION``, D-01-ui punto 13) para el pie del marco."""
    return {"INFOPONIA_VERSION": settings.INFOPONIA_VERSION}


def marco(request):
    """Agrega al contexto el rol visible, la sigla, el menú y el modo campo de la cuenta."""
    # El nombre y el color de la organización se muestran también en las pantallas sin sesión (D-48). La identidad se consulta
    # una sola vez por pedido y se guarda en la solicitud: sin caché de proceso, un cambio rige desde el pedido siguiente.
    if not hasattr(request, "_identidad_de_la_organizacion"):
        request._identidad_de_la_organizacion = extensiones.identidad_registrada()
    registrada = request._identidad_de_la_organizacion
    colores_organizacion = identidad.colores_de_la_organizacion(registrada)  # UI-09, D-110 punto 6: los cuatro, ya ajustados
    contexto = {
        "nombre_organizacion": identidad.nombre_de_la_organizacion(registrada),
        "color_principal": colores_organizacion.principal,
        "colores_organizacion": colores_organizacion,
        "logo_url": identidad.logo_de_la_organizacion(registrada),
        # D-01-ui punto 4: sin logo, el recuadro blanco muestra las iniciales de la organización en el color 2.
        "iniciales_organizacion": iniciales_de_la_organizacion(identidad.nombre_de_la_organizacion(registrada)),
    }
    usuario = getattr(request, "user", None)
    if usuario is None or not usuario.is_authenticated:
        return contexto

    rol = rol_de(usuario)
    modo_campo = rol in ROLES_DE_CAMPO
    grupos = menu_de(rol)
    activo = entrada_activa(request.path, rol, {texto for _, entradas in grupos for texto, _, _ in entradas})
    # ``menu`` sigue siendo la lista plana de entradas (cada una con su grupo) y ``menu_agrupado`` la trae por grupo para la plantilla:
    # una sola entrada activa, la de su módulo (UI-13 paso 2).
    menu_agrupado = [
        {
            "titulo": grupo,
            "entradas": [
                {"texto": texto, "url": reverse(nombre_url), "icono": icono, "grupo": grupo, "activo": texto == activo}
                for texto, nombre_url, icono in entradas
            ],
        }
        for grupo, entradas in grupos
    ]
    for grupo in menu_agrupado:
        grupo["tiene_activa"] = any(entrada["activo"] for entrada in grupo["entradas"])
    menu = [entrada for grupo in menu_agrupado for entrada in grupo["entradas"]]
    ahora = timezone.localtime()
    contexto_de_campo = {}
    if modo_campo:
        # UI-14: el invernadero de la cuenta de campo (punto de extensión de solo lectura; `core` no importa `maestros`, regla A1 de D-37). Una sola
        # consulta por pedido, guardada en la solicitud como la identidad: un rol de oficina no consulta nada.
        if not hasattr(request, "_lugar_de_trabajo"):
            request._lugar_de_trabajo = lugar_de_trabajo_de(extensiones.invernaderos_de_cuenta(usuario))
        contexto_de_campo = {"lugar_de_trabajo": request._lugar_de_trabajo}
    en_el_inicio = getattr(getattr(request, "resolver_match", None), "view_name", None) == "core:inicio"
    return contexto | contexto_de_campo | {
        "rol_visible": nombre_visible_del_rol(usuario),
        "es_administrador": rol == ADMINISTRADOR,
        "sigla": SIGLAS.get(rol, ""),
        "menu": menu,
        "menu_agrupado": menu_agrupado,
        "modulo_activo": activo,
        # Barra superior (UI-13 paso 4): la fecha de hoy y, solo en el Inicio, el saludo con el nombre de pila.
        "fecha_larga": fecha_larga(ahora),
        "saludo": f"{saludo_de(ahora)}, {(usuario.first_name or '').split(' ')[0]}".rstrip(", ") if en_el_inicio else None,
        "modo_campo": modo_campo,
        "mostrar_menu_lateral": bool(menu) and not modo_campo,
        # SEG-09: las otras cuentas del grupo, para «Cambiar de cuenta» del menú de cuenta. Sin grupo (y para
        # el Administrador, que no tiene vínculos) es [] y no consulta la base.
        "cuentas_vinculadas": cuentas_vinculadas(usuario),
        # NOT-01 (D-42): la campana es de todos los roles menos el Administrador. ``None``: la plantilla no la muestra.
        "campana": estado_de_la_campana(usuario) if rol in tuple(Usuario.Rol) else None,
    }
