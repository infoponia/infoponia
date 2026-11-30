# Cuentas de color de la organización en un solo lugar (UI-09, D-110 punto 7). Funciones puras, sin base de datos ni
# dependencias nuevas (solo ``colorsys`` de la biblioteca estándar). Las usan el servicio del perfil (``maestros``, que valida al
# guardar) y la identidad del marco (``core``, que ajusta al mostrar). Fuente: docs/decisiones/D-110.md.
#
# Contraste y luminancia: WCAG 2.x (canales con corte en 0,03928 y exponente 2,4). La mezcla en sRGB es la de
# ``color-mix(in srgb, a p%, b)`` del CSS, así el marco calcula ``--primary-soft`` y ``--primary-dark`` igual que el navegador.

import colorsys

# Fondos y textos del sistema contra los que se mide cada color (``infoponia.css``, ``:root``).
_BLANCO = "#FFFFFF"
_NEGRO = "#000000"
_FONDOS_DE_PAGINA = ("#F5F6F8", "#F9FAFB")  # --background y --subtle
_FOREGROUND = "#141A21"
_MUTED_FOREGROUND = "#5F6B78"

MINIMO = 4.5  # WCAG 1.4.3: texto normal
PROPORCION_SUAVE = 0.10  # --primary-soft: color-mix(in srgb, color 10%, #fff)
PROPORCION_OSCURA = 0.80  # --primary-dark: color-mix(in srgb, color 80%, #000)
CASI_IGUALES = 1.3  # D-110 punto 4: contraste entre los colores 1 y 3 menor que esto
_TOLERANCIA = 1e-9  # los bordes de tono y saturación se comparan con decimales de punto flotante


def _canales(color):
    """``(r, g, b)`` de un ``#RRGGBB`` (acepta minúsculas)."""
    return tuple(int(color[i : i + 2], 16) for i in (1, 3, 5))


def _a_hex(r, g, b):
    """``#RRGGBB`` en mayúsculas de tres canales (los redondea y los limita a 0..255)."""
    return "#%02X%02X%02X" % tuple(max(0, min(255, round(c))) for c in (r, g, b))


def luminancia(color):
    """Luminancia relativa del color, de 0 (negro) a 1 (blanco) (WCAG 2.x)."""
    r, g, b = (c / 255 for c in _canales(color))
    lineales = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in (r, g, b)]
    return 0.2126 * lineales[0] + 0.7152 * lineales[1] + 0.0722 * lineales[2]


def contraste(a, b):
    """Contraste de WCAG 2.x entre dos colores, de 1 a 21 (sin redondear: quien lo muestra lo redondea)."""
    mayor, menor = sorted((luminancia(a), luminancia(b)), reverse=True)
    return (mayor + 0.05) / (menor + 0.05)


def mezclar(a, b, proporcion_de_a):
    """Igual que ``color-mix(in srgb, a p%, b)``: canal por canal, redondeado. ``proporcion_de_a`` va de 0 a 1."""
    mezcla = [x * proporcion_de_a + y * (1 - proporcion_de_a) for x, y in zip(_canales(a), _canales(b))]
    return _a_hex(*mezcla)


def _suave(color):
    """La versión suave del color (``--primary-soft``): lo que sirve de fondo a un texto de ese mismo color."""
    return mezclar(color, _BLANCO, PROPORCION_SUAVE)


def _contrastes_del_papel(color, papel):
    """Los contrastes que el papel exige (D-110 punto 1, tabla), cada uno contra el fondo donde el color aparece de verdad."""
    if papel == "principal":
        # Texto y enlaces sobre las tarjetas, la página y su versión suave; y con texto blanco encima (botón): el blanco ya está.
        return [contraste(color, f) for f in (_BLANCO, *_FONDOS_DE_PAGINA, _suave(color))]
    if papel == "marca":
        return [contraste(color, _BLANCO)]  # iniciales y ícono en blanco encima
    if papel == "acento":
        return [contraste(color, _BLANCO), contraste(color, _suave(color))]  # los números de paso son texto
    if papel == "fondo":
        return [contraste(_FOREGROUND, color), contraste(_MUTED_FOREGROUND, color)]  # el texto se lee encima
    raise KeyError(f"Papel desconocido: {papel!r}")


def cumple(color, papel):
    """True si el color cumple el requisito de su papel (``principal``, ``marca``, ``acento`` o ``fondo``, D-110 punto 1)."""
    return min(_contrastes_del_papel(color, papel)) >= MINIMO


def propuesta(color, papel):
    """El mismo tono y la misma saturación (HSL) con la luminosidad más cercana a la original que cumple el papel (D-110 punto 3):
    más oscura para principal, marca y acento y más clara para el fondo. Si ya cumple, el mismo color.

    Se busca por bisección sobre la luminosidad, pero cada candidato se redondea a ``#RRGGBB`` y es ese valor el que se prueba con
    ``cumple``: lo que se devuelve es lo que de verdad se va a guardar y a pintar, no un valor intermedio."""
    color = color.upper()
    if cumple(color, papel):
        return color
    r, g, b = (c / 255 for c in _canales(color))
    tono, luminosidad, saturacion = colorsys.rgb_to_hls(r, g, b)

    def candidato(l):
        return _a_hex(*(c * 255 for c in colorsys.hls_to_rgb(tono, l, saturacion)))

    oscurece = papel != "fondo"
    extremo = 0.0 if oscurece else 1.0  # negro (o blanco) cumple siempre su papel
    mejor = candidato(extremo)
    lejos, cerca = extremo, luminosidad  # ``lejos`` cumple (por construcción); ``cerca`` es el original, que no cumple
    for _ in range(40):
        medio = (lejos + cerca) / 2
        probado = candidato(medio)
        if cumple(probado, papel):
            lejos, mejor = medio, probado
        else:
            cerca = medio
    return mejor


def parecido_al_error(color):
    """True si el color se parece al rojo de error: tono entre 345° y 15° y saturación de 40 % o más (D-110 punto 4)."""
    r, g, b = (c / 255 for c in _canales(color))
    tono, _, saturacion = colorsys.rgb_to_hls(r, g, b)
    grados = tono * 360
    en_el_tono = grados >= 345 - _TOLERANCIA or grados <= 15 + _TOLERANCIA
    return en_el_tono and saturacion >= 0.40 - _TOLERANCIA


def casi_iguales(a, b):
    """True si los dos colores casi no se distinguen: contraste entre ellos menor que 1,3:1 (D-110 punto 4)."""
    return contraste(a, b) < CASI_IGUALES


# Diez muestras por papel (D-110 punto 8), ``(nombre, "#RRGGBB")``; una prueba comprueba que todas cumplen su papel. Principal,
# marca y acento comparten tonos: el requisito de marca y de acento está contenido en el del principal.
_OSCUROS = (
    ("Verde bosque", "#1A6B3C"),
    ("Azul real", "#1F5FBF"),
    ("Violeta", "#6A3FA0"),
    ("Ciruela", "#8A2F7A"),
    ("Marrón tierra", "#7A4A21"),
    ("Gris azulado", "#4A5D73"),
    ("Turquesa", "#117B67"),
    ("Índigo", "#3F4DA8"),
    ("Naranja quemado", "#A04A00"),
    ("Verde oliva", "#5F6B14"),
)
MUESTRAS = {
    "principal": _OSCUROS,
    "marca": _OSCUROS,
    "acento": _OSCUROS,
    "fondo": (
        ("Menta", "#E8F5EC"),
        ("Celeste", "#E6F0FA"),
        ("Lavanda", "#EEE9F7"),
        ("Rosa pálido", "#F8E9EE"),
        ("Durazno", "#FBEEE3"),
        ("Crema", "#FAF3DC"),
        ("Gris perla", "#ECEEF1"),
        ("Lima suave", "#F0F5DE"),
        ("Agua", "#E2F3F1"),
        ("Arena", "#F3EDE4"),
    ),
}
