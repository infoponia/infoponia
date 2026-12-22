# Menú lateral según el rol. Muestra solo lo que existe: cada tarea o módulo agrega su entrada
# cuando tiene pantalla (decisión del 08/11/2026, tarea 02). Basado en NAV del prototipo.
# Las entradas de las apps de negocio no se nombran acá: ``core`` es de nivel 1 y no puede importar apps de nivel mayor
# (D-23, D-37 regla A1). Cada app registra su entrada en ``AppConfig.ready()`` con ``registrar_entrada`` (punto de
# extensión, regla A4 de D-37; MAE-01b) y el menú se arma con ``menu_de``.
# UI-13 (D-01-ui punto 6; docs/diseno/README.md, «Menú y navegación»): el lugar de cada entrada ya no lo dice quien la registra
# sino un orden fijo, el del negocio, y las entradas van en tres grupos con título.

from core.acceso import ADMINISTRADOR
from core.models import Usuario

Rol = Usuario.Rol

# Entrada: (texto, nombre de la URL, ícono de core/templatetags/iconos.py).
# D-01-ui punto 6: «Panel de control» pasa a «Inicio» y «Usuarios y seguridad» a «Usuarios».
_INICIO = ("Inicio", "core:inicio", "dash")

_USUARIOS = ("Usuarios", "core:usuarios", "users")
# D-16: la misma pantalla de cuentas, con el alcance del Administrador y el nombre del prototipo (NAV).
_CUENTAS = ("Cuentas", "core:usuarios", "users")

# AUD-CNS-REG (D-36): el Gerente y el Administrador consultan la auditoría, cada uno con su alcance.
_AUDITORIA = ("Auditoría", "core:auditoria", "eye")

# Entradas fijas de ``core`` por rol. «Producción» (MAE-01) la registra ``maestros`` (``MaestrosConfig.ready``).
MENU_POR_ROL = {
    Rol.GERENTE: [_INICIO, _USUARIOS, _AUDITORIA],
    Rol.AGRONOMO: [_INICIO],
    Rol.VENDEDOR: [_INICIO],
    # D-85 punto 6: el Contador es de escritorio; entra al Inicio y no tiene «Estadísticas» (H28). «Contabilidad»
    # la registra `contabilidad` en `ready()` (CON-03a, ``registrar_entrada``) y «Compras», `compras` (CMP-03).
    Rol.CONTADOR: [_INICIO],
    # Roles de campo (celular): sin menú lateral.
    Rol.CAPATAZ: [],
    Rol.TECNICO: [],
    Rol.TRANSPORTISTA: [],
    # Tarea 05a: sin Inicio; su inicio es «Cuentas» (prototipo, enter()).
    ADMINISTRADOR: [_CUENTAS, _AUDITORIA],
}

# FIELD del prototipo: usan el marco angosto de celular, sin menú lateral.
ROLES_DE_CAMPO = {Rol.CAPATAZ, Rol.TECNICO, Rol.TRANSPORTISTA}

# SHORT del prototipo: sigla que va en el avatar.
SIGLAS = {
    Rol.GERENTE: "GER",
    Rol.AGRONOMO: "AGR",
    Rol.CAPATAZ: "CAP",
    Rol.VENDEDOR: "VEN",
    Rol.TECNICO: "TEC",
    Rol.TRANSPORTISTA: "TRP",
    Rol.CONTADOR: "CON",  # D-85 punto 6
    ADMINISTRADOR: "ADM",
}

# UI-13 paso 1 (D-01-ui punto 6; docs/diseno/README.md, «Menú y navegación»): el orden del negocio (producir, comprar, vender y
# registrar; después el análisis y, separada, la administración), más «Cuentas» del Administrador y «Mi ruta» del Transportista.
ORDEN = (
    "Inicio",
    "Producción",
    "IoT",
    "Inventario",
    "Compras",
    "Comercial",
    "Contabilidad",
    "Estadísticas",
    "Usuarios",
    "Cuentas",
    "Auditoría",
    "Configuración",
    "Mi ruta",
)

# Los tres grupos del menú, en su orden. «Mi ruta» va en «Operación» (decisión del estudiante al planificar UI-13, 21/12/2026: el
# Transportista es de campo y no ve el menú, pero ``menu_de`` le da un grupo).
OPERACION = "Operación"
ANALISIS = "Análisis"
ADMINISTRACION = "Administración"
GRUPOS = (OPERACION, ANALISIS, ADMINISTRACION)
_GRUPO_DE = {
    "Estadísticas": ANALISIS,
    "Usuarios": ADMINISTRACION,
    "Cuentas": ADMINISTRACION,
    "Auditoría": ADMINISTRACION,
    "Configuración": ADMINISTRACION,
}  # el resto, «Operación»


# Punto de extensión (regla A4 de D-37): {rol: [entrada]}. Lo llenan las apps de nivel mayor en ``AppConfig.ready()``.
_ENTRADAS_DE_APPS = {}


def registrar_entrada(entrada, roles):
    """Agrega ``entrada`` (texto, nombre de la URL, ícono) al menú de cada rol de ``roles``. El lugar lo da ``ORDEN`` (UI-13); un texto
    que no está en el orden va al final de «Operación». Registrar dos veces la misma entrada para un rol no la repite. La llaman las
    apps desde ``AppConfig.ready()``."""
    for rol in roles:
        registradas = _ENTRADAS_DE_APPS.setdefault(rol, [])
        if entrada not in registradas:
            registradas.append(entrada)


def _lugar(entrada):
    """El lugar de la entrada en ``ORDEN``; las que no están van después de todas (y, entre ellas, en el orden en que se registraron)."""
    return ORDEN.index(entrada[0]) if entrada[0] in ORDEN else len(ORDEN)


def entradas_de(rol):
    """Las entradas del menú del ``rol`` en el orden de ``ORDEN``, sin agrupar: las de ``core`` más las que registraron las apps."""
    return sorted([*MENU_POR_ROL.get(rol, []), *_ENTRADAS_DE_APPS.get(rol, [])], key=_lugar)


def menu_de(rol):
    """El menú lateral del ``rol``: ``[(grupo, [entradas])]`` en el orden de ``GRUPOS`` y, dentro de cada uno, de ``ORDEN``. Un grupo
    sin entradas no se devuelve (UI-13 paso 1)."""
    agrupadas = {grupo: [] for grupo in GRUPOS}
    for entrada in entradas_de(rol):
        agrupadas[_GRUPO_DE.get(entrada[0], OPERACION)].append(entrada)
    return [(grupo, entradas) for grupo, entradas in agrupadas.items() if entradas]


def textos_fuera_del_orden():
    """Los textos registrados por las apps que no están en ``ORDEN`` (van al final de «Operación»). Una prueba avisa si hay alguno:
    una entrada nueva tiene que sumarse al orden y a su grupo (UI-13 paso 1)."""
    return sorted({texto for entradas in _ENTRADAS_DE_APPS.values() for texto, _, _ in entradas if texto not in ORDEN})
