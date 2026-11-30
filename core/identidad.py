# Identidad de la organización para el marco, las pantallas sin sesión y los correos (D-48). Combina la identidad que
# registró ``maestros`` (punto de extensión de ``core/extensiones.py``) con los valores por defecto: sin registrante, o con
# un nombre vacío, el nombre sale de ``settings.NOMBRE_ORGANIZACION`` (D-25) y no hay color propio (se usa la paleta del
# sistema, D-47). Desde USR-07 también el logo (D-106): sin él, el marco muestra el ícono. Desde UI-09 los cuatro colores (D-110):
# ``colores_de_la_organizacion`` los entrega ya listos para el CSS.

import re
from collections import namedtuple

from django.conf import settings

from core import colores, extensiones

# Los cuatro colores listos para el CSS (D-110 punto 6), en el orden de los papeles: ``None`` es un color que falta.
ColoresDeLaOrganizacion = namedtuple("ColoresDeLaOrganizacion", "principal marca acento fondo")
_PAPELES = ColoresDeLaOrganizacion._fields

# Un color de la organización solo se escribe en el HTML si cumple esto: va dentro de un <style> y no puede traer nada más.
# Marca de «todavía no se consultó la identidad» (``None`` ya significa «no hay identidad»).
_CONSULTAR = object()

_COLOR_VALIDO = re.compile(r"^#[0-9a-fA-F]{6}\Z")


def nombre_de_la_organizacion(registrada=_CONSULTAR):
    """Nombre de la organización: el de la identidad registrada si no está vacío; si no, ``NOMBRE_ORGANIZACION``.
    ``registrada`` permite reutilizar la identidad ya consultada en el mismo pedido (``None`` = no hay)."""
    registrada = extensiones.identidad_registrada() if registrada is _CONSULTAR else registrada
    nombre = (registrada.nombre or "").strip() if registrada else ""
    return nombre or settings.NOMBRE_ORGANIZACION


def colores_de_la_organizacion(registrada=_CONSULTAR):
    """Los cuatro colores de la organización ya listos para el CSS (D-110 puntos 5 y 6), como ``ColoresDeLaOrganizacion``:
    ``(principal, marca, acento, fondo)``, cada uno en ``#RRGGBB`` mayúsculas, o ``None`` si falta o no es válido (se valida otra
    vez al escribirlo, D-48). Un color guardado que no cumple su papel sale con la propuesta de ``core/colores.py`` en su lugar
    (D-110 punto 5): el sistema siempre se lee. Una ``Identidad`` sin ``colores`` (la armada con dos o tres valores) aporta solo su
    color principal. Reutiliza la identidad ya consultada en el pedido (``registrada``)."""
    registrada = extensiones.identidad_registrada() if registrada is _CONSULTAR else registrada
    if registrada is None:
        return ColoresDeLaOrganizacion(None, None, None, None)
    guardados = registrada.colores if registrada.colores is not None else (registrada.color_principal,)
    guardados = tuple(guardados) + (None,) * (len(_PAPELES) - len(guardados))
    listos = []
    for papel, color in zip(_PAPELES, guardados):
        if isinstance(color, str) and _COLOR_VALIDO.match(color):
            color = color.upper()
            listos.append(color if colores.cumple(color, papel) else colores.propuesta(color, papel))
        else:
            listos.append(None)
    return ColoresDeLaOrganizacion(*listos)


def color_principal(registrada=_CONSULTAR):
    """Color principal de la organización (``#RRGGBB``), o ``None`` si no hay o no es válido (se valida otra vez al
    escribirlo, D-48). Si el guardado no cumple el papel de principal, el ajustado (D-110 punto 6)."""
    return colores_de_la_organizacion(registrada).principal


def logo_de_la_organizacion(registrada=_CONSULTAR):
    """URL del logo de la organización (D-106 puntos 14 y 15), o ``None`` si no hay: el marco muestra entonces el ícono de
    siempre. Reutiliza la identidad ya consultada en el pedido (``registrada``). La URL es la que da el almacenamiento: firmada
    y vencida a la hora si el bucket es privado; no se valida ni se guarda acá."""
    registrada = extensiones.identidad_registrada() if registrada is _CONSULTAR else registrada
    url = getattr(registrada, "logo_url", None) if registrada else None
    return url if isinstance(url, str) and url else None
