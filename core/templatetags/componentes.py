# Etiquetas de presentación de los componentes comunes (UI-15; D-01-ui): lo que los parciales de `core/componentes/` necesitan calcular y no pueden decir con las
# etiquetas de Django: los números de la paginación con «…», el rango «1 a 8» y la URL de cada página, y «Más filtros» con su contenido. Nada de reglas de negocio.

from django import template
from django.template.loader import render_to_string

register = template.Library()


@register.simple_tag
def paginas_visibles(numero, paginas, a_cada_lado=1, en_los_extremos=1):
    """Los números de página que se muestran: los extremos y los que rodean a la actual; los huecos se marcan con ``None`` («…»).

    Un hueco de un solo número no se acorta (muestra el número, no «…»). Ficha BarraFiltros: «los números se acortan con «…» alrededor de la actual».
    """
    numero, paginas = int(numero), int(paginas)
    quiero = set(range(1, en_los_extremos + 1)) | set(range(paginas - en_los_extremos + 1, paginas + 1)) | set(range(numero - a_cada_lado, numero + a_cada_lado + 1))
    visibles = sorted(n for n in quiero if 1 <= n <= paginas)
    resultado = []
    anterior = 0
    for n in visibles:
        if n - anterior == 2:
            resultado.append(anterior + 1)
        elif n - anterior > 2:
            resultado.append(None)
        resultado.append(n)
        anterior = n
    return resultado


@register.simple_tag
def rango_de_pagina(numero, por_pagina, cantidad):
    """«1 a 8»: de qué fila a qué fila va la página ``numero`` (el último tramo termina en ``cantidad``)."""
    numero, por_pagina, cantidad = int(numero), int(por_pagina), int(cantidad)
    inicio = (numero - 1) * por_pagina + 1
    return f"{inicio} a {min(numero * por_pagina, cantidad)}"


@register.simple_tag
def url_de_pagina(ruta, base, numero):
    """La URL de la página ``numero``: la ruta de la lista (vacía = la página actual), los filtros de ``base`` (sin ``pagina``) y ``pagina=N``.

    Es lo que la paginación de hoy armaba a mano en cada enlace; el parámetro sigue siendo ``pagina``.
    """
    filtros = f"{base}&" if base else ""
    return f"{ruta or ''}?{filtros}pagina={int(numero)}"


@register.simple_block_tag
def mas_filtros(content, cantidad_activa=0):
    """«Más filtros» (ficha BarraFiltros): un ``<details>`` con la cantidad de filtros activos y, adentro, los campos que cada lista arma."""
    return render_to_string("core/componentes/_mas_filtros.html", {"contenido": content, "cantidad_activa": int(cantidad_activa or 0)})
