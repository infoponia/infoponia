# Ayudante de orden alfabético de nombres que no depende del orden con que se creó la base (QA-02b, hallazgo H-01 del
# informe QA del 27/11/2026). Un único lugar para elegir la colación; hoy lo usan solo las dos listas de transportistas.

from django.db.models import Expression
from django.db.models.functions import Collate, Lower

# Colación ICU del español. Se usa ``es-x-icu`` y no ``und-x-icu`` porque esta última trata la ñ como una n con tilde
# («Ñandú» antes de «Núñez»); la del español la pone después de la n y antes de la o. Neon la ofrece (comprobación A del
# estudiante, 30/11/2026, PostgreSQL 17.12).
COLACION = "es-x-icu"


def por_texto(campo: str) -> Expression:
    """Expresión para ``order_by`` que ordena ``campo`` como lo haría una persona que lee español, sin importar el orden con
    que se creó la base.

    Motivo: Neon crea las bases con orden ``C.UTF-8``, donde las letras con acento van después de todas las ASCII («Ana
    Álvarez» quedaba después de «Marcos vera») y ``Lower`` solo no lo cambia. ``Collate`` pide la colación ICU ``es-x-icu``
    a la base, sin migración.

    Va envuelto en ``Lower`` para no cambiar el desempate de antes: «vera» y «Vera» empatan y decide el criterio siguiente
    del ``order_by`` (nombre y ``pk``). Sin ``Lower``, ICU pondría siempre la minúscula primero.

    Fuente: D-NN-qa, punto 4 (docs/decisiones/D-01-qa.md), con la colación corregida de ``und-x-icu`` a ``es-x-icu`` (por
    la ñ; queda anotado para docs/temas_abiertos.md).
    """
    return Lower(Collate(campo, COLACION))
