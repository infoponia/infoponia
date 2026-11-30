# Rutas de salud para Render (QA-04; hallazgo H-04 del informe QA; D-NN-qa punto 5). ``/salud/`` dice «ok» si el proceso arrancó y
# no toca la base: es la que se carga en Render como «Health Check Path». ``/salud/base/`` hace ``SELECT 1`` y se usa a mano: no se
# carga en Render, porque una consulta cada pocos segundos tendría despierto a Neon todo el mes (D-NN-qa punto 5).
# Ninguna respuesta lleva datos de la organización, de versión ni de configuración.

from django.contrib.auth.decorators import login_not_required
from django.db import Error as ErrorDeBase
from django.db import connection
from django.http import HttpResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_safe

TEXTO_PLANO = "text/plain; charset=utf-8"


@login_not_required
@never_cache
@require_safe
def salud(request):
    """``/salud/``: responde 200 «ok» sin sesión y sin consultar la base (QA-04, D-NN-qa punto 5)."""
    return HttpResponse("ok", content_type=TEXTO_PLANO)


@login_not_required
@never_cache
@require_safe
def salud_base(request):
    """``/salud/base/``: hace ``SELECT 1``; 200 «ok» si responde y 503 «base no disponible» si falla (QA-04, D-NN-qa punto 5).

    El texto del 503 es fijo: el error de la base puede nombrar el servidor o el usuario, y no se muestra ni se devuelve.
    """
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
    except ErrorDeBase:
        return HttpResponse("base no disponible", content_type=TEXTO_PLANO, status=503)
    return HttpResponse("ok", content_type=TEXTO_PLANO)
