# Servicio de PerfilOrganizacion (MAE-04, ADM-MOD-ORG). Mismo esquema que ``configuracion.py``: una función por caso de uso
# en ``transaction.atomic()``, fila única bloqueada con ``FOR NO KEY UPDATE`` y releída, todo o nada con los errores por campo
# juntos, sin cambios no audita (D-28) y auditoría con el antes y el después (D-36). Fuente:
# docs/casos_de_uso/maestros/configuracion.md. El logo (regla 4, D-106 puntos 10 a 15; reemplaza a D-45) lo procesa
# ``core/imagenes.py``. Los cuatro colores (UI-09, regla 5 bis de ADM-MOD-ORG, D-110): cada uno cumple el papel que le toca
# (``core/colores.py``) y el servicio devuelve ``Resultado(perfil, advertencias)``, igual que ``configuracion.py``.

import re
from collections import namedtuple

from django.conf import settings
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.validators import validate_email
from django.db import transaction

from core import colores, imagenes
from core.extensiones import Identidad
from core.models import RegistroAuditoria, Usuario, rol_de
from core.validadores import validar_telefono
from maestros.models import PerfilOrganizacion
from maestros.servicios.invernaderos import _actor_sigue_activo
from maestros.validadores import validar_cuit

CAMPOS_DE_TEXTO = (
    "nombre_organizacion",
    "cuit_organizacion",
    "telefono_organizacion",
    "email_organizacion",
    "direccion_organizacion",
)
CAMPOS_DE_COLOR = ("color_primario", "color_secundario", "color_terciario", "color_cuaternario")
# Regla 5 bis y D-110 punto 1: el papel de cada color, en el orden de ``CAMPOS_DE_COLOR`` (principal, marca, acento y fondo de marca).
PAPELES_DE_COLOR = ("principal", "marca", "acento", "fondo")
CAMPOS = CAMPOS_DE_TEXTO + CAMPOS_DE_COLOR  # los datos que modifica ``modificar_perfil``
_LARGOS = {
    campo: PerfilOrganizacion._meta.get_field(campo).max_length
    for campo in ("nombre_organizacion", "direccion_organizacion", "email_organizacion")
}
_COLOR = re.compile(r"^#[0-9a-fA-F]{6}\Z")
LADO_DEL_LOGO = 512  # D-106 punto 11: lado mayor, sin recortar y sin agrandar
CARPETA_DEL_LOGO = "logos"
MENSAJE_LOGO_Y_QUITAR = "Elegí un logo nuevo o marcá «Quitar el logo», pero no las dos cosas."
# D-110 punto 3: el mensaje del error ``color_sin_contraste``. La propuesta va entera, con el «#», entre un espacio y una coma, para
# copiarla tal cual al campo cuando no hay JavaScript. Va en ``params`` también, para el botón «Usar este color».
MENSAJE_SIN_CONTRASTE = "Este color no se lee bien en el sistema. Te proponemos %(propuesta)s, el mismo tono %(sentido)s."
# D-110 punto 4: los avisos que no impiden guardar.
AVISO_DEL_ROJO = (
    "El color principal se parece al rojo que el sistema usa para los errores. Los botones pueden parecer advertencias."
)
AVISO_1_Y_3 = "Los colores 1 y 3 casi no se distinguen."
# UI-13 (D-01-ui punto 4): el menú (color 2) y el bloque del título (color 3) se verían iguales.
AVISO_2_Y_3 = "Los colores 2 y 3 casi no se distinguen: el menú y el bloque del título se van a ver iguales."

# El perfil guardado y las advertencias que no bloquean (D-110 punto 4; como ``Resultado`` de ``configuracion.py``).
Resultado = namedtuple("Resultado", "perfil advertencias")


def obtener():
    """La fila única; si faltara la crea con el nombre de ``NOMBRE_ORGANIZACION`` (red de seguridad, ``get_or_create`` sobre
    ``singleton=1``: seguro ante pedidos simultáneos)."""
    return PerfilOrganizacion.objects.get_or_create(
        singleton=1, defaults={"nombre_organizacion": settings.NOMBRE_ORGANIZACION}
    )[0]


def identidad():
    """La ``Identidad`` (nombre, color principal, ``logo_url`` y los cuatro colores) del perfil guardado (D-48, D-106 punto 15,
    D-110 punto 6), o ``None`` si no hay fila o el nombre está vacío: ``core`` usa entonces ``NOMBRE_ORGANIZACION``. Es solo lectura
    y no crea la fila. Un color sin cargar es ``""``. Los colores van tal como están guardados: **aunque no cumplan** su papel
    (D-110 punto 5: no se rechazan ni se migran); el marco de ``core`` los ajusta al mostrarlos. ``logo_url`` es la URL firmada que
    da el almacenamiento (vence a la hora) o ``None`` sin logo."""
    fila = PerfilOrganizacion.objects.filter(singleton=1).first()
    if fila is None or not fila.nombre_organizacion.strip():
        return None
    return Identidad(
        fila.nombre_organizacion,
        fila.color_primario,
        fila.logo.url if fila.logo else None,
        tuple(getattr(fila, campo) for campo in CAMPOS_DE_COLOR),
    )


def advertencias_de_los_colores(principal, acento, marca=""):
    """Los avisos de D-110 punto 4 y de D-01-ui punto 4 para los colores 1 (``principal``), 2 (``marca``) y 3 (``acento``), como lista de
    textos (vacía si no hay), en este orden: el principal se parece al rojo de error; los colores 1 y 3 casi no se distinguen; y (UI-13)
    los colores 2 y 3 casi no se distinguen. No bloquean. Es una función pura (la pantalla la usa también con lo que el Gerente escribió).
    Un color vacío o que no es ``#RRGGBB`` no se mide: de eso ya se ocupa la validación. ``marca`` es opcional: sin él no hay aviso de 2 y 3."""
    principal_valido = principal if _COLOR.match(principal or "") else ""
    acento_valido = acento if _COLOR.match(acento or "") else ""
    marca_valida = marca if _COLOR.match(marca or "") else ""
    avisos = []
    if principal_valido and colores.parecido_al_error(principal_valido):
        avisos.append(AVISO_DEL_ROJO)
    if principal_valido and acento_valido and colores.casi_iguales(principal_valido, acento_valido):
        avisos.append(AVISO_1_Y_3)
    if marca_valida and acento_valido and colores.casi_iguales(marca_valida, acento_valido):
        avisos.append(AVISO_2_Y_3)  # UI-13, D-01-ui punto 4: mismo mecanismo que el de 1 y 3
    return avisos


def _exigir_gerente(actor):
    """Precondición a: ``actor`` es un Gerente con la cuenta activa (SEG-13, regla 1)."""
    if actor is None or not actor.is_active or rol_de(actor) != Usuario.Rol.GERENTE:
        raise PermissionDenied("Solo un Gerente activo puede modificar el perfil de la organización.")


def _texto(valor):
    """``valor`` como texto recortado (``None`` es vacío)."""
    return "" if valor is None else str(valor).strip()


def _validar(datos):
    """``(normalizados, errores)`` de los datos ya fusionados con los vigentes. Regla 2 (nombre obligatorio; largos),
    regla 3 (email y CUIT), D-21 (teléfono), regla 5 (colores ``#RRGGBB`` en mayúsculas y cargados en orden) y regla 5 bis (cada color
    cumple su papel, D-110 puntos 1 y 3; un color cargado antes que no cumple se rechaza igual: hay que corregirlo, punto 5)."""
    errores, limpios = {}, {}

    def error(campo, mensaje, codigo, params=None):
        errores[campo] = [ValidationError(mensaje, code=codigo, params=params)]

    for campo in CAMPOS_DE_TEXTO + CAMPOS_DE_COLOR:
        limpios[campo] = _texto(datos[campo])
    if not limpios["nombre_organizacion"]:
        error("nombre_organizacion", "Ingresá el nombre de la organización.", "obligatorio")
    for campo, largo in _LARGOS.items():
        if len(limpios[campo]) > largo and campo not in errores:
            error(campo, f"Usá como máximo {largo} caracteres.", "demasiado_largo")

    cuit = re.sub(r"[\s-]", "", limpios["cuit_organizacion"])
    if cuit:  # vacío está permitido (ADM-MOD-ORG): solo se valida si viene informado
        try:
            validar_cuit(cuit)  # D-58 punto 4: el mismo cálculo, ahora público
        except ValidationError as problema:
            error("cuit_organizacion", problema.messages[0], problema.code)
    limpios["cuit_organizacion"] = cuit

    try:
        validar_telefono(limpios["telefono_organizacion"])
    except ValidationError as e:
        errores["telefono_organizacion"] = [ValidationError(e.message, code=e.code)]

    email = limpios["email_organizacion"]
    if email and "email_organizacion" not in errores:
        try:
            validate_email(email)
        except ValidationError:
            error("email_organizacion", "Ingresá un email válido. Ej. nombre@empresa.com", "email_invalido")

    for posicion, campo in enumerate(CAMPOS_DE_COLOR):
        color = limpios[campo]
        if not color:
            continue
        if not _COLOR.match(color):
            error(campo, "Ingresá el color con el formato #RRGGBB.", "color_formato")
            continue
        limpios[campo] = color.upper()
        # Regla 5: en orden. El anterior tiene que estar cargado (un formato inválido ya se marcó en su propio campo).
        if posicion and not limpios[CAMPOS_DE_COLOR[posicion - 1]]:
            error(campo, f"Cargá primero el color {posicion}.", "color_fuera_de_orden")
            continue  # el error de orden manda: el formato y el orden de hoy no cambian (D-110 punto 3)
        # Regla 5 bis (D-110 puntos 1 y 3): un solo error por campo; la propuesta va en ``params`` para «Usar este color».
        papel = PAPELES_DE_COLOR[posicion]
        if not colores.cumple(limpios[campo], papel):
            sugerido = colores.propuesta(limpios[campo], papel)
            error(
                campo,
                MENSAJE_SIN_CONTRASTE,
                "color_sin_contraste",
                {"propuesta": sugerido, "sentido": "más claro" if papel == "fondo" else "más oscuro"},
            )
    return limpios, errores


def modificar_perfil(actor, logo=None, quitar_logo=False, **datos):
    """ADM-MOD-ORG: modifica los datos indicados (``campo=valor``; lo que no se indica queda como está) y devuelve un
    ``Resultado(perfil, advertencias)`` (D-110 punto 4: los avisos de los colores, que no impiden guardar).

    - Precondición a y regla 1: Gerente activo (``PermissionDenied``); la fila no se crea ni se elimina.
    - Reglas 2, 3, 5 y 5 bis: ver ``_validar`` (el contraste de cada color se valida siempre contra lo vigente más lo pedido: un color
      viejo que no cumple da ``color_sin_contraste`` al modificar cualquier otro dato, D-110 punto 5). Regla 7: todo o nada, con todos los errores juntos, un error por campo.
    - Regla 4 y D-106 puntos 10 a 13: ``logo`` es el archivo subido (``None`` = no se envió y el logo queda como está) y
      ``quitar_logo`` la casilla «Quitar el logo». ``core.imagenes`` lo valida y lo procesa (512 px, sin recorte, con
      transparencia, WebP); su error va en el campo ``logo`` junto con los demás. Un logo nuevo con ``quitar_logo`` a la vez es
      un error en ``logo`` (código ``logo_y_quitar``, precisión de D-106). El archivo se guarda solo si todo es válido.
    - D-28: sin cambios no se escribe ni se audita (quitar un logo que no hay tampoco). Postcondición b (D-36):
      ``modificacion_perfil`` con el antes y el después de cada dato que cambió; un opcional vacío va como nulo. Del logo se
      registra que cambió, no la imagen: «sin logo» → «con logo», «con logo» → «logo nuevo» y «con logo» → «sin logo».
    - D-106 punto 7: el archivo anterior se borra al confirmar la transacción; si no se confirma, se borra el nuevo.
    - Un campo desconocido es un error de programación (``TypeError``).
    """
    desconocidos = set(datos) - set(CAMPOS_DE_TEXTO + CAMPOS_DE_COLOR)
    if desconocidos:
        raise TypeError(f"Datos desconocidos: {', '.join(sorted(desconocidos))}.")
    _exigir_gerente(actor)

    # El logo se valida y se procesa antes de bloquear la fila: es trabajo de CPU que no necesita el bloqueo.
    contenido, errores_del_logo = None, {}
    if logo is not None and quitar_logo:
        errores_del_logo["logo"] = [ValidationError(MENSAJE_LOGO_Y_QUITAR, code="logo_y_quitar")]
    elif logo is not None:
        try:
            contenido = imagenes.procesar(logo, LADO_DEL_LOGO)
        except ValidationError as problema:
            errores_del_logo["logo"] = [ValidationError(problema.message, code=problema.code)]

    with transaction.atomic():
        obtener()
        fila = PerfilOrganizacion.objects.select_for_update(no_key=True).get(singleton=1)  # releída ya bloqueada
        _actor_sigue_activo(actor)

        vigentes = {campo: getattr(fila, campo) for campo in CAMPOS_DE_TEXTO + CAMPOS_DE_COLOR}
        limpios, errores = _validar(vigentes | datos)
        errores |= errores_del_logo
        if errores:
            raise ValidationError(errores)

        cambios = {
            campo: {"antes": getattr(fila, campo) or None, "despues": limpios[campo] or None}
            for campo in datos
            if getattr(fila, campo) != limpios[campo]
        }
        for campo in cambios:
            setattr(fila, campo, limpios[campo])

        anterior = fila.logo.name
        nuevo = None
        if contenido is not None:
            nuevo = imagenes.guardar(contenido, CARPETA_DEL_LOGO)
            cambios["logo"] = {"antes": "con logo" if anterior else "sin logo", "despues": "logo nuevo" if anterior else "con logo"}
            fila.logo = nuevo
        elif quitar_logo and anterior:
            cambios["logo"] = {"antes": "con logo", "despues": "sin logo"}
            fila.logo = ""

        if cambios:
            try:
                fila.save(update_fields=list(cambios))
                RegistroAuditoria.objects.registrar(
                    usuario=actor,
                    accion=RegistroAuditoria.Accion.MODIFICACION_PERFIL,
                    afectados=[fila],
                    detalle={"cambios": cambios},
                )
            except BaseException:
                imagenes.borrar(nuevo)  # el archivo nuevo ya se guardó y la transacción se deshace: no queda huérfano
                raise
            if "logo" in cambios:
                imagenes.borrar_al_confirmar(anterior)
        return Resultado(fila, advertencias_de_los_colores(limpios["color_primario"], limpios["color_terciario"], limpios["color_secundario"]))
