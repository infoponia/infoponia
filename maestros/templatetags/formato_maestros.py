# Filtros de plantilla de `maestros` (UI-04, UX-06; D-109 punto 7): muestran un valor guardado con su nombre legible. Solo dan formato.

from django import template

from maestros.models import PERFILES_FAMILIARES

register = template.Library()


@register.filter
def perfil_legible(clave):
    """El perfil familiar con su etiqueta: ``hoja_verde`` → «Hoja verde». Solo traduce claves (las de ``PERFILES_FAMILIARES``): lo que no es una clave se devuelve igual."""
    return dict(PERFILES_FAMILIARES).get(clave, clave)
