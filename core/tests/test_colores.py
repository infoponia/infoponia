# Pruebas de ``core/colores.py`` (UI-09, D-110 punto 7): las cuentas de color en un solo lugar. Contraste y luminancia de WCAG 2.x,
# la mezcla en sRGB igual a ``color-mix(in srgb, …)`` del CSS, los requisitos de cada papel (D-110 punto 1), la propuesta del mismo
# tono (punto 3), los avisos (punto 4) y las muestras (punto 8). Funciones puras: no tocan la base. Los valores de control salen de
# docs/tareas/core/UI-09-colores-de-la-organizacion.md (paso 1). Los bordes (QA-05) usan grises, que fijan el contraste con exactitud.

import colorsys
import math
import re

from django.test import SimpleTestCase

from core import colores

PAPELES = ("principal", "marca", "acento", "fondo")
RRGGBB = re.compile(r"^#[0-9A-F]{6}\Z")

# Umbrales de las muestras (D-110 punto 8), decididos con el estudiante. No se baja un umbral para que pase una muestra: si una no
# llega, se cambia la muestra.
# - Distancia mínima en RGB entre dos muestras del mismo papel. No se usa el contraste de 1,3:1 de ``casi_iguales``: los colores
#   que cumplen un papel ocupan un rango corto de luminancia (principal y acento de 0 a 0,153, marca de 0 a 0,181, fondo de 0,823 a 1),
#   así que caben a lo sumo 6 colores con 1,3:1 entre todos y ni siquiera 2 fondos. ``casi_iguales`` sigue sirviendo, sin cambios,
#   para el aviso de los colores 1 y 3.
DISTANCIA_MINIMA_DE_MUESTRAS = {"principal": 40, "marca": 40, "acento": 40, "fondo": 8}
# - Los fondos son pasteles dentro de una franja muy clara y estrecha (de ahí el 8), pero su variedad la garantizan los tonos:
FAMILIAS_MINIMAS = 5
SEPARACION_DE_FAMILIAS = 20  # grados de tono entre una familia y la siguiente
SATURACION_MINIMA_CON_TONO = 0.10


def familias_de_tono(muestras):
    """Cuántas familias de tono forman los colores: grupos de tonos separados por ``SEPARACION_DE_FAMILIAS`` grados o más (el tono
    da la vuelta en 360°). Los colores casi grises no tienen tono y no cuentan."""
    tonos = sorted(hsl(c)[0] for c in muestras if hsl(c)[1] >= SATURACION_MINIMA_CON_TONO)
    if not tonos:
        return 0
    huecos = sum(1 for a, b in zip(tonos, tonos[1:] + [tonos[0] + 360]) if b - a >= SEPARACION_DE_FAMILIAS)
    return max(huecos, 1)


def gris(nivel):
    """El gris ``#NNNNNN`` de ese nivel (0 a 255)."""
    return "#%02X%02X%02X" % (nivel, nivel, nivel)


def canales(color):
    """``(r, g, b)`` de un ``#RRGGBB``."""
    return tuple(int(color[i : i + 2], 16) for i in (1, 3, 5))


def hsl(color):
    """``(tono en grados, saturación 0 a 1, luminosidad 0 a 1)`` de un ``#RRGGBB``."""
    r, g, b = (c / 255 for c in canales(color))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return h * 360, s, l


def dentro_de_uno(a, b):
    """True si los dos colores difieren en un canal como máximo (la tolerancia de los valores de control)."""
    return all(abs(x - y) <= 1 for x, y in zip(canales(a), canales(b)))


class LuminanciaYContrasteTests(SimpleTestCase):
    """D-110 punto 7: luminancia relativa y contraste de WCAG 2.x (corte 0,03928 y exponente 2,4)."""

    def test_regla_d110_7_luminancia_del_blanco_es_1_y_la_del_negro_es_0(self):
        """D-110 punto 7: la luminancia relativa va de 0 (negro) a 1 (blanco)."""
        self.assertAlmostEqual(colores.luminancia("#FFFFFF"), 1.0, places=6)
        self.assertAlmostEqual(colores.luminancia("#000000"), 0.0, places=6)

    def test_regla_d110_7_luminancia_usa_los_pesos_de_wcag_por_canal(self):
        """D-110 punto 7: rojo 0,2126, verde 0,7152 y azul 0,0722 (canales puros)."""
        self.assertAlmostEqual(colores.luminancia("#FF0000"), 0.2126, places=4)
        self.assertAlmostEqual(colores.luminancia("#00FF00"), 0.7152, places=4)
        self.assertAlmostEqual(colores.luminancia("#0000FF"), 0.0722, places=4)

    def test_regla_d110_7_luminancia_cambia_de_tramo_en_el_corte_de_0_03928(self):
        """D-110 punto 7: bajo el corte (canal 10/255 = 0,0392) el canal se divide por 12,92; sobre él, la curva de 2,4.
        Un paso antes (10) y uno después (11) del corte dan el valor de su tramo."""
        self.assertAlmostEqual(colores.luminancia(gris(10)), (10 / 255) / 12.92, places=6)
        self.assertAlmostEqual(colores.luminancia(gris(11)), (((11 / 255) + 0.055) / 1.055) ** 2.4, places=6)

    def test_regla_d110_7_contraste_blanco_contra_negro_es_21(self):
        """Valor de control de la tarea: ``#FFFFFF`` contra ``#000000`` da 21."""
        self.assertEqual(round(colores.contraste("#FFFFFF", "#000000"), 2), 21.0)

    def test_regla_d110_7_contraste_del_verde_del_sistema_contra_blanco_es_6_54(self):
        """Valor de control de la tarea: ``#1A6B3C`` contra ``#FFFFFF`` da 6,54."""
        self.assertEqual(round(colores.contraste("#1A6B3C", "#FFFFFF"), 2), 6.54)

    def test_regla_d110_7_contraste_del_amarillo_contra_blanco_es_1_66(self):
        """Valor de control de la tarea: ``#F1C40F`` contra ``#FFFFFF`` da 1,66."""
        self.assertEqual(round(colores.contraste("#F1C40F", "#FFFFFF"), 2), 1.66)

    def test_regla_d110_7_contraste_no_depende_del_orden_ni_de_las_mayusculas(self):
        """El contraste es simétrico y acepta minúsculas."""
        self.assertEqual(colores.contraste("#1a6b3c", "#ffffff"), colores.contraste("#FFFFFF", "#1A6B3C"))

    def test_regla_d110_7_contraste_de_un_color_consigo_mismo_es_1(self):
        """El mínimo posible es 1."""
        self.assertEqual(colores.contraste("#2F6FDB", "#2F6FDB"), 1.0)

    def test_regla_d110_1_azul_ejemplo_4_75_sobre_blanco_y_4_18_sobre_su_version_suave(self):
        """D-110 («Antes»): ``#2F6FDB`` da 4,75:1 sobre blanco, pero 4,18:1 sobre su propio ``--primary-soft``."""
        suave = colores.mezclar("#2F6FDB", "#FFFFFF", 0.10)
        self.assertEqual(round(colores.contraste("#2F6FDB", "#FFFFFF"), 2), 4.75)
        self.assertEqual(round(colores.contraste("#2F6FDB", suave), 2), 4.18)

    def test_regla_d110_1_verde_2e7d32_da_4_49_contra_su_version_suave(self):
        """Verificado por el estudiante: ``#2E7D32`` da 4,49 contra su versión suave (por eso ya no se puede guardar como principal)."""
        suave = colores.mezclar("#2E7D32", "#FFFFFF", 0.10)
        self.assertEqual(round(colores.contraste("#2E7D32", suave), 2), 4.49)


class MezclarTests(SimpleTestCase):
    """D-110 punto 7: ``mezclar`` igual que ``color-mix(in srgb, a p%, b)``, canal por canal y redondeado."""

    def test_regla_d110_7_mezclar_al_10_por_ciento_con_blanco_es_el_primary_soft(self):
        """``--primary-soft`` es ``mezclar(principal, "#FFFFFF", 0.10)``: ``#2F6FDB`` → ``#EAF1FB``."""
        self.assertEqual(colores.mezclar("#2F6FDB", "#FFFFFF", 0.10), "#EAF1FB")

    def test_regla_d110_7_mezclar_al_80_por_ciento_con_negro_es_el_primary_dark(self):
        """``--primary-dark`` es ``mezclar(principal, "#000000", 0.80)``, como el ``color-mix`` del marco: ``#1A6B3C`` da ``#155630``
        (26, 107 y 60 por 0,8 = 20,8, 85,6 y 48). El ``#145431`` de ``:root`` es el valor escrito a mano del sistema, no el calculado."""
        self.assertEqual(colores.mezclar("#1A6B3C", "#000000", 0.80), "#155630")

    def test_regla_d110_7_mezclar_en_los_extremos_devuelve_cada_color(self):
        """Con proporción 1 sale ``a``; con 0 sale ``b``."""
        self.assertEqual(colores.mezclar("#2F6FDB", "#FFFFFF", 1.0), "#2F6FDB")
        self.assertEqual(colores.mezclar("#2F6FDB", "#FFFFFF", 0.0), "#FFFFFF")

    def test_regla_d110_7_mezclar_redondea_cada_canal_al_entero_mas_cercano(self):
        """50 % de negro y blanco da 127,5 por canal, que redondea a 128 (``#808080``)."""
        self.assertEqual(colores.mezclar("#000000", "#FFFFFF", 0.5), "#808080")

    def test_regla_d110_7_mezclar_devuelve_rrggbb_en_mayusculas(self):
        """El resultado va listo para el CSS y para comparar: ``#RRGGBB`` en mayúsculas, aunque entren minúsculas."""
        self.assertRegex(colores.mezclar("#2f6fdb", "#ffffff", 0.10), RRGGBB)


class CumpleTests(SimpleTestCase):
    """D-110 punto 1: los requisitos de cada papel, con un paso antes, justo en el borde y un paso después."""

    def test_regla_d110_1_el_verde_del_sistema_cumple_los_cuatro_papeles(self):
        """``#1A6B3C`` (6,54:1) es principal, marca y acento válidos."""
        for papel in ("principal", "marca", "acento"):
            with self.subTest(papel=papel):
                self.assertTrue(colores.cumple("#1A6B3C", papel))

    def test_regla_d110_1_el_amarillo_no_cumple_principal_marca_ni_acento(self):
        """``#F1C40F`` (1,66:1) no se lee con texto blanco ni sobre blanco."""
        for papel in ("principal", "marca", "acento"):
            with self.subTest(papel=papel):
                self.assertFalse(colores.cumple("#F1C40F", papel))

    def test_regla_ui13_principal_un_paso_antes_del_borde_cumple_y_un_paso_despues_no(self):
        """UI-13 (D-01-ui punto 4; antes UI-09, D-110 punto 1): Principal pide 4,5:1 contra ``#FFFFFF``, ``#F4F2EA``, ``#FFFDF8`` y su versión suave al 12 %.
        Con el 12 % el borde se corre de 109/110 a 107/108: el ``#6B6B6B`` (4,55) cumple; el ``#6C6C6C`` (4,49) no."""
        self.assertTrue(colores.cumple(gris(107), "principal"))
        self.assertFalse(colores.cumple(gris(108), "principal"))

    def test_regla_ui13_principal_en_el_borde_exacto_de_la_version_suave(self):
        """QA-05: el último gris que cumple (107) y el primero que no (108) se separan por la versión suave al 12 %, no por el blanco:
        los dos pasan 4,5:1 contra blanco (el gris 108 da 5,25:1) y el 108 falla solo contra su suave."""
        self.assertGreaterEqual(colores.contraste(gris(108), "#FFFFFF"), 4.5)
        self.assertLess(colores.contraste(gris(108), colores.mezclar(gris(108), "#FFFFFF", 0.12)), 4.5)
        self.assertGreaterEqual(colores.contraste(gris(107), colores.mezclar(gris(107), "#FFFFFF", 0.12)), 4.5)

    def test_regla_d110_1_principal_2e7d32_no_cumple_por_su_version_suave(self):
        """Principal: ``#2E7D32`` da 5,13 contra blanco pero 4,36 contra su versión suave al 12 % (UI-13; al 10 % daba 4,49): no cumple.
        Su propuesta ``#2D7A31`` sí (con el 10 % era ``#2E7C32``)."""
        self.assertFalse(colores.cumple("#2E7D32", "principal"))
        self.assertTrue(colores.cumple("#2D7A31", "principal"))
        self.assertTrue(dentro_de_uno(colores.propuesta("#2E7D32", "principal"), "#2D7A31"))

    def test_regla_d110_1_marca_un_paso_antes_del_borde_cumple_y_un_paso_despues_no(self):
        """Marca: 4,5:1 con texto blanco. El ``#767676`` (4,54) cumple; el ``#777777`` (4,48) no."""
        self.assertTrue(colores.cumple(gris(118), "marca"))
        self.assertFalse(colores.cumple(gris(119), "marca"))

    def test_regla_d110_1_marca_no_mira_la_version_suave(self):
        """Marca: solo se mide contra el texto blanco. Un color que cumple como marca puede no cumplir como principal (``#6D6D6D``
        vs ``#6E6E6E`` ya separa los dos papeles): ``#767676`` cumple marca y no principal."""
        self.assertTrue(colores.cumple(gris(118), "marca"))
        self.assertFalse(colores.cumple(gris(118), "principal"))

    def test_regla_ui13_acento_un_paso_antes_del_borde_cumple_y_un_paso_despues_no(self):
        """UI-13 (D-01-ui punto 4): Acento pide 4,5:1 con el texto blanco del bloque del título encima, y nada más. Borde: el ``#767676`` (4,54)
        cumple; el ``#777777`` (4,48) no. Antes (UI-09) también se medía contra su versión suave y el borde estaba en 109/110."""
        self.assertTrue(colores.cumple(gris(118), "acento"))
        self.assertFalse(colores.cumple(gris(119), "acento"))

    def test_regla_ui13_acento_un_paso_antes_del_borde_de_antes_ya_cumple(self):
        """QA-05: el ``#6E6E6E`` (110), que el acento rechazaba con la regla de UI-09, ahora cumple (da 5,1:1 contra blanco): un paso del
        borde viejo y un paso del nuevo."""
        self.assertTrue(colores.cumple(gris(110), "acento"))
        self.assertTrue(colores.cumple(gris(117), "acento"))

    def test_regla_ui13_acento_ya_no_se_mide_contra_su_version_suave(self):
        """UI-13: el acento se lee solo con texto blanco encima (bloque del título). ``#2E7D32`` da 5,13 contra blanco y 4,36 contra su suave:
        antes no cumplía como acento, ahora sí; sigue sin cumplir como principal (que sí mira la suave)."""
        self.assertTrue(colores.cumple("#2E7D32", "acento"))
        self.assertTrue(colores.cumple("#2E7D32", "marca"))
        self.assertFalse(colores.cumple("#2E7D32", "principal"))

    def test_regla_ui13_fondo_un_paso_antes_del_borde_cumple_y_un_paso_despues_no(self):
        """UI-13 (D-01-ui punto 4): Fondo, con ``--foreground`` ``#1E2620`` y ``--muted-foreground`` ``#55604F`` encima y 4,5:1. El muted nuevo es
        más oscuro que el de UI-09 y deja pasar fondos más oscuros: el ``#D5D5D5`` (4,51) cumple; el ``#D4D4D4`` (4,47) no. Borde anterior: 234/233."""
        self.assertTrue(colores.cumple(gris(213), "fondo"))
        self.assertFalse(colores.cumple(gris(212), "fondo"))

    def test_regla_d110_1_un_fondo_oscuro_no_cumple(self):
        """Fondo: un color oscuro no deja leer el texto gris encima."""
        self.assertFalse(colores.cumple("#1A6B3C", "fondo"))

    def test_regla_d110_1_acepta_minusculas(self):
        """El color puede venir en minúsculas."""
        self.assertTrue(colores.cumple("#1a6b3c", "principal"))

    def test_regla_d110_1_un_papel_desconocido_es_un_error_de_programacion(self):
        """Un papel que no existe levanta ``KeyError``/``ValueError``: no se da por bueno en silencio."""
        with self.assertRaises((KeyError, ValueError)):
            colores.cumple("#1A6B3C", "terciario")


class PropuestaTests(SimpleTestCase):
    """D-110 punto 3: el mismo tono y la misma saturación, con la luminosidad más cercana a la original que cumple."""

    def test_regla_d110_3_valores_de_control_del_principal_azul(self):
        """Valor de control (recalculado en UI-13 con la versión suave al 12 % y los fondos nuevos, ±1 por canal): principal ``#2F6FDB`` → ``#2566D5``
        (con UI-09 era ``#2668D9``)."""
        self.assertTrue(dentro_de_uno(colores.propuesta("#2F6FDB", "principal"), "#2566D5"), colores.propuesta("#2F6FDB", "principal"))

    def test_regla_d110_3_valores_de_control_del_amarillo(self):
        """Valor de control (UI-13, ±1 por canal): principal ``#F1C40F`` → ``#826908`` (con UI-09 era ``#846B08``)."""
        self.assertTrue(dentro_de_uno(colores.propuesta("#F1C40F", "principal"), "#826908"), colores.propuesta("#F1C40F", "principal"))

    def test_regla_d110_3_valores_de_control_del_turquesa(self):
        """Valor de control (UI-13, ±1 por canal): principal ``#16A085`` → ``#117965`` (con UI-09 era ``#117B67``)."""
        self.assertTrue(dentro_de_uno(colores.propuesta("#16A085", "principal"), "#117965"), colores.propuesta("#16A085", "principal"))

    def test_regla_d110_3_la_propuesta_siempre_cumple_su_papel(self):
        """La propuesta cumple el papel para el que se pidió, en una tanda de colores que no cumplen."""
        candidatos = ("#F1C40F", "#2F6FDB", "#16A085", "#AABBCC", "#E67E22", "#2ECC71", "#9B59B6", "#FF69B4", "#00FFFF", "#778899")
        for papel in PAPELES:
            for color in candidatos:
                with self.subTest(papel=papel, color=color):
                    self.assertTrue(colores.cumple(colores.propuesta(color, papel), papel))

    def test_regla_d110_3_un_color_que_ya_cumple_vuelve_igual(self):
        """Si el color ya cumple, la propuesta es el mismo color (en mayúsculas)."""
        self.assertEqual(colores.propuesta("#1A6B3C", "principal"), "#1A6B3C")
        self.assertEqual(colores.propuesta("#1a6b3c", "principal"), "#1A6B3C")
        self.assertEqual(colores.propuesta("#EAEAEA", "fondo"), "#EAEAEA")

    def test_regla_d110_3_principal_marca_y_acento_oscurecen_y_el_fondo_aclara(self):
        """Más oscura para los colores 1 a 3 y más clara para el 4: se compara la luminosidad HSL con la del original."""
        for papel in ("principal", "marca", "acento"):
            with self.subTest(papel=papel):
                self.assertLess(hsl(colores.propuesta("#F1C40F", papel))[2], hsl("#F1C40F")[2])
        self.assertGreater(hsl(colores.propuesta("#778899", "fondo"))[2], hsl("#778899")[2])

    def test_regla_d110_3_conserva_el_tono_y_la_saturacion(self):
        """El mismo tono y la misma saturación (con la tolerancia del redondeo a enteros de cada canal)."""
        for color in ("#F1C40F", "#2F6FDB", "#16A085"):
            with self.subTest(color=color):
                tono, saturacion, _ = hsl(color)
                tono_p, saturacion_p, _ = hsl(colores.propuesta(color, "principal"))
                self.assertLess(abs(tono - tono_p), 3)
                self.assertLess(abs(saturacion - saturacion_p), 0.03)

    def test_regla_d110_3_es_la_mas_cercana_que_cumple(self):
        """La luminosidad es la más cercana a la original que cumple: un paso de luminosidad hacia el original ya no cumple."""
        propuesta = colores.propuesta("#2F6FDB", "principal")
        tono, saturacion, luminosidad = hsl(propuesta)
        r, g, b = colorsys.hls_to_rgb(tono / 360, min(1.0, luminosidad + 0.01), saturacion)
        mas_clara = "#%02X%02X%02X" % (round(r * 255), round(g * 255), round(b * 255))
        self.assertFalse(colores.cumple(mas_clara, "principal"))

    def test_regla_d110_3_la_propuesta_es_rrggbb_en_mayusculas(self):
        """Sale lista para el campo y para el CSS."""
        for papel in PAPELES:
            self.assertRegex(colores.propuesta("#F1C40F", papel), RRGGBB)

    def test_regla_d110_3_la_propuesta_de_un_gris_claro_como_fondo_oscuro_no_se_pasa_de_blanco(self):
        """El tope de la bisección: nunca sale un color fuera de ``#000000`` a ``#FFFFFF``."""
        self.assertRegex(colores.propuesta("#FFFFFF", "marca"), RRGGBB)
        self.assertRegex(colores.propuesta("#000000", "fondo"), RRGGBB)


class AvisosTests(SimpleTestCase):
    """D-110 punto 4: ``parecido_al_error`` (tono entre 345° y 15° y saturación de 40 % o más) y ``casi_iguales`` (contraste menor que 1,3)."""

    def test_regla_d110_4_el_rojo_de_error_del_sistema_se_parece_al_error(self):
        """``#B42828`` (el ``--status-danger``) y ``#C0392B`` (el rojo de la verificación a mano) avisan."""
        self.assertTrue(colores.parecido_al_error("#B42828"))
        self.assertTrue(colores.parecido_al_error("#C0392B"))

    def test_regla_d110_4_el_verde_el_azul_y_el_amarillo_no_se_parecen_al_error(self):
        """Otros tonos no avisan."""
        for color in ("#1A6B3C", "#2F6FDB", "#F1C40F"):
            with self.subTest(color=color):
                self.assertFalse(colores.parecido_al_error(color))

    def test_regla_d110_4_tono_borde_345_y_15_entran_y_344_y_16_no(self):
        """Bordes del tono: 345° y 15° entran; 344° y 16° quedan afuera (con saturación 100 %, así el redondeo del canal no mueve el tono)."""
        casos = {"#F0003C": (345, True), "#F00040": (344, False), "#F03C00": (15, True), "#F04000": (16, False)}
        for color, (tono, esperado) in casos.items():
            with self.subTest(color=color, tono=tono):
                self.assertEqual(colores.parecido_al_error(color), esperado)

    def test_regla_d110_4_tono_un_paso_adentro_del_borde_entra(self):
        """346° y 14° (un paso adentro de cada borde) avisan."""
        self.assertTrue(colores.parecido_al_error("#F00038"))  # 346°
        self.assertTrue(colores.parecido_al_error("#F03800"))  # 14°

    def test_regla_d110_4_saturacion_borde_de_40_por_ciento(self):
        """Saturación (luminosidad menor que 50 %, S = (máx - mín) / (máx + mín)): ``#8C3C3C`` (140 y 60: S = 40 % justo) avisa;
        ``#8A3E3E`` (S = 38 %) no; ``#8E3A3A`` (S = 42 %) avisa."""
        self.assertTrue(colores.parecido_al_error("#8C3C3C"))
        self.assertFalse(colores.parecido_al_error("#8A3E3E"))
        self.assertTrue(colores.parecido_al_error("#8E3A3A"))

    def test_regla_d110_4_un_gris_no_se_parece_al_error(self):
        """Sin saturación el tono no cuenta."""
        self.assertFalse(colores.parecido_al_error("#808080"))

    def test_regla_d110_4_casi_iguales_a_cada_lado_de_1_3(self):
        """Contraste entre los dos: ``#C8C8C8`` contra ``#AFAFAF`` da 1,311 (no son casi iguales); contra ``#B0B0B0`` da 1,296 (sí)."""
        self.assertFalse(colores.casi_iguales("#C8C8C8", "#AFAFAF"))
        self.assertTrue(colores.casi_iguales("#C8C8C8", "#B0B0B0"))

    def test_regla_d110_4_casi_iguales_es_simetrica_y_un_color_es_casi_igual_a_si_mismo(self):
        """El orden no importa y dos colores idénticos son casi iguales."""
        self.assertEqual(colores.casi_iguales("#C8C8C8", "#B0B0B0"), colores.casi_iguales("#B0B0B0", "#C8C8C8"))
        self.assertTrue(colores.casi_iguales("#2F6FDB", "#2F6FDB"))

    def test_regla_d110_4_el_blanco_y_el_negro_no_son_casi_iguales(self):
        """Contraste 21."""
        self.assertFalse(colores.casi_iguales("#FFFFFF", "#000000"))


class ConstantesDelRedisenioTests(SimpleTestCase):
    """UI-13 (D-01-ui punto 4): los valores del sistema contra los que se miden los colores pasan a los del rediseño."""

    def test_regla_ui13_los_fondos_y_textos_del_sistema_son_los_del_rediseño(self):
        """``--fondo-pagina`` ``#F4F2EA`` y ``--superficie`` ``#FFFDF8``; ``--foreground`` ``#1E2620`` y ``--muted-foreground`` ``#55604F``."""
        self.assertEqual(colores._FONDOS_DE_PAGINA, ("#F4F2EA", "#FFFDF8"))
        self.assertEqual(colores._FOREGROUND, "#1E2620")
        self.assertEqual(colores._MUTED_FOREGROUND, "#55604F")

    def test_regla_ui13_la_version_suave_es_el_12_por_ciento(self):
        """``--org-principal-suave`` es ``color-mix(in srgb, color 12%, #fff)``: ``#2F6FDB`` → ``#E6EEFB`` (y no el ``#EAF1FB`` del 10 %)."""
        self.assertEqual(colores.PROPORCION_SUAVE, 0.12)
        self.assertEqual(colores.mezclar("#2F6FDB", "#FFFFFF", colores.PROPORCION_SUAVE), "#E6EEFB")

    def test_regla_ui13_el_requisito_de_principal_usa_la_suave_al_12(self):
        """Principal: ``#2F6FDB`` da 4,75 contra blanco y 4,07 contra su suave al 12 % (4,18 al 10 %, que ya no es la que se usa)."""
        suave = colores.mezclar("#2F6FDB", "#FFFFFF", colores.PROPORCION_SUAVE)
        self.assertEqual(round(colores.contraste("#2F6FDB", suave), 2), 4.07)
        self.assertFalse(colores.cumple("#2F6FDB", "principal"))

    def test_regla_ui13_marca_y_acento_piden_lo_mismo_blanco_a_4_5(self):
        """«Marca» y «acento» piden 4,5:1 con texto blanco encima: dan lo mismo en toda una tanda de colores."""
        for color in ("#1A6B3C", "#2E7D32", "#2F6FDB", "#F1C40F", "#767676", "#777777", "#117B67", "#C0392B"):
            with self.subTest(color=color):
                self.assertEqual(colores.cumple(color, "marca"), colores.cumple(color, "acento"))
                self.assertEqual(colores.cumple(color, "acento"), colores.contraste(color, "#FFFFFF") >= 4.5)


class MuestrasTests(SimpleTestCase):
    """D-110 punto 8: diez muestras por papel, en tonos variados y verificadas."""

    def test_regla_d110_8_hay_diez_muestras_por_cada_papel(self):
        """Un diccionario papel → muestras con exactamente los cuatro papeles y diez muestras cada uno."""
        self.assertEqual(set(colores.MUESTRAS), set(PAPELES))
        for papel in PAPELES:
            with self.subTest(papel=papel):
                self.assertEqual(len(colores.MUESTRAS[papel]), 10)

    def test_regla_d110_8_cada_muestra_tiene_nombre_y_un_rrggbb_en_mayusculas(self):
        """Cada muestra es ``(nombre, "#RRGGBB")``; el nombre es el del botón accesible («Verde bosque, #1A6B3C»)."""
        for papel in PAPELES:
            for nombre, color in colores.MUESTRAS[papel]:
                with self.subTest(papel=papel, nombre=nombre):
                    self.assertTrue(nombre.strip())
                    self.assertRegex(color, RRGGBB)

    def test_regla_d110_8_todas_las_muestras_cumplen_su_papel(self):
        """La prueba que pide D-110 punto 8: ninguna muestra se ofrece si después el servicio la rechazaría."""
        for papel in PAPELES:
            for nombre, color in colores.MUESTRAS[papel]:
                with self.subTest(papel=papel, nombre=nombre, color=color):
                    self.assertTrue(colores.cumple(color, papel))

    def test_regla_d110_8_no_hay_dos_muestras_casi_iguales_en_un_mismo_papel(self):
        """Las diez de un papel se distinguen entre sí y no se repite ningún color ni ningún nombre. Se mide con la distancia entre
        colores en RGB (no con el contraste de 1,3:1 de ``casi_iguales``: los colores que cumplen un papel ocupan un rango corto de
        luminancia, y ni siquiera dos fondos distintos llegan a 1,3:1; decidido con el estudiante). Los mínimos son
        ``DISTANCIA_MINIMA_DE_MUESTRAS``, con su motivo."""
        minimos = DISTANCIA_MINIMA_DE_MUESTRAS
        for papel in PAPELES:
            muestras = colores.MUESTRAS[papel]
            self.assertEqual(len({color for _, color in muestras}), 10, papel)
            self.assertEqual(len({nombre for nombre, _ in muestras}), 10, papel)
            for i, (nombre_a, a) in enumerate(muestras):
                for nombre_b, b in muestras[i + 1 :]:
                    with self.subTest(papel=papel, a=nombre_a, b=nombre_b):
                        self.assertGreaterEqual(math.dist(canales(a), canales(b)), minimos[papel])

    def test_regla_d110_8_cada_papel_tiene_tonos_variados(self):
        """D-110 punto 8 («en tonos variados»): en los cuatro papeles, incluido el fondo, las muestras forman al menos 5 familias de
        tono. Una familia es un grupo de tonos separado de los demás por 20° o más: los fondos no pueden ser diez pasteles casi
        iguales. Los casi grises (saturación menor que 10 %) no tienen tono y no cuentan."""
        for papel in PAPELES:
            with self.subTest(papel=papel):
                self.assertGreaterEqual(familias_de_tono([c for _, c in colores.MUESTRAS[papel]]), FAMILIAS_MINIMAS)

    def test_regla_d110_8_familias_de_tono_cuenta_los_grupos_separados_por_20_grados(self):
        """El ayudante de la prueba anterior: tonos a 0°, 10° y 19° son una familia; a 0° y 20° son dos; el tono da la vuelta en 360°."""
        def con_tono(grados):
            return "#%02X%02X%02X" % tuple(round(c * 255) for c in colorsys.hls_to_rgb(grados / 360, 0.5, 1.0))

        self.assertEqual(familias_de_tono([con_tono(0), con_tono(10), con_tono(19)]), 1)
        self.assertEqual(familias_de_tono([con_tono(0), con_tono(60)]), 2)
        self.assertEqual(familias_de_tono([con_tono(350), con_tono(5)]), 1)
        self.assertEqual(familias_de_tono(["#808080", "#FFFFFF"]), 0)

    def test_regla_d110_8_el_fondo_son_pasteles_claros(self):
        """Los fondos son colores claros (luminosidad HSL de al menos 85 %)."""
        for nombre, color in colores.MUESTRAS["fondo"]:
            with self.subTest(nombre=nombre):
                self.assertGreaterEqual(hsl(color)[2], 0.85)

    def test_regla_d110_8_ninguna_muestra_principal_se_parece_al_error(self):
        """Una muestra principal que avisara del rojo contradice la paleta «ya verificada»."""
        for nombre, color in colores.MUESTRAS["principal"]:
            with self.subTest(nombre=nombre):
                self.assertFalse(colores.parecido_al_error(color))
