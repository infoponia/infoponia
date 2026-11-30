# Filtros de plantilla de las pantallas de cuentas (USR-CNS-USR, USR-ALT-USR y cuentas vinculadas) y del avatar (``iniciales``, UI-04).

from django import template

from core.acceso import nombre_visible_del_rol, rol_de
from core.menu import SIGLAS

register = template.Library()


@register.filter
def sigla(cuenta):
    """Sigla del rol de ``cuenta`` para su avatar («AGR», «ADM»), como en el prototipo (SHORT)."""
    return SIGLAS.get(rol_de(cuenta), "")


@register.filter
def iniciales(cuenta):
    """Las iniciales de la persona para su avatar sin foto: la primera letra del nombre y la del apellido, en mayúscula («Juan Pérez» → «JP»; UI-04, UX-22; D-109 punto 12).
    Sin nombre ni apellido da ``""``: el avatar usa entonces la sigla del rol (``sigla``), que sigue en el contexto y como filtro."""
    partes = ((getattr(cuenta, "first_name", "") or "").strip(), (getattr(cuenta, "last_name", "") or "").strip())
    return "".join(parte[0].upper() for parte in partes if parte)


@register.filter
def rol_visible(cuenta):
    """Nombre del rol de ``cuenta`` para mostrar: «Capataz», «Gerente» o «Administrador».

    ``get_rol_display`` no sirve para el Administrador, que no tiene ``rol`` (D-10): daría un texto vacío.
    """
    return nombre_visible_del_rol(cuenta)
