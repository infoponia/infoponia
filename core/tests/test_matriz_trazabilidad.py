# Pruebas del comando ``matriz_trazabilidad`` (QA-06, hallazgo H-09 del informe QA del 27/11/2026): cruza los casos de uso de
# ``docs/casos_de_uso/`` con las pruebas de ``*/tests/`` y escribe ``docs/qa/matriz_trazabilidad.md``. Se escribieron ANTES que el
# comando (.claude/rules/pruebas.md, «Orden en servicios»). Cada prueba arma su propia carpeta de ejemplo en un directorio
# temporal (nunca lee los documentos reales) y es una ``SimpleTestCase``: si el comando tocara la base, fallaría.
#
# Contrato de la salida que fijan estas pruebas (todo lo demás del archivo queda libre):
#   - Encabezado con «Es una pista, no una prueba».
#   - ``## Totales``: tres líneas «- Por docstring: N de T (P %)», «- Solo por nombre: …» y «- Sin prueba que la cite: …»,
#     con el porcentaje de un decimal y coma.
#   - ``## Por caso de uso``: un ``### <CÓDIGO> · <título>`` por caso de uso y una fila ``| Elemento | Cobertura | Pruebas | Primeras tres |``
#     por regla, extensión y postcondición. Cobertura: «por docstring», «solo por nombre» o «ninguna».
#   - ``## Sin prueba que la cite``: un ``### <app>`` por app del DOCUMENTO (no de la prueba), con «- <CÓDIGO> · <elemento>».
#   - ``## Pruebas sin caso de uso asignable``, ``## Documentos no analizables`` y ``## Citas que no se pudieron cruzar``.
#   - ``## Revisión a mano de las diez primeras`` con los marcadores de ``MARCA_INICIO`` y ``MARCA_FIN``: lo que haya entre ellos
#     se conserva de una corrida a la siguiente.
#   - Salida en UTF-8, con ``\n``, rutas con ``/`` y orden por punto de código (sin locale), igual en Windows y en Linux.

import ast
import re
import tempfile
import textwrap
from io import StringIO
from pathlib import Path

from django.core.management import call_command
from django.test import SimpleTestCase

MARCA_INICIO = "<!-- revision-a-mano:inicio -->"
MARCA_FIN = "<!-- revision-a-mano:fin -->"
COMANDO = Path(__file__).resolve().parents[1] / "management" / "commands" / "matriz_trazabilidad.py"

# Caso de uso de ejemplo: 1 postcondición, 2 extensiones y 3 reglas con nombre (formato de los extendidos de compras).
EJEMPLO_MD = textwrap.dedent("""\
    # Casos de uso · demo · ejemplo

    ## **Caso de uso QAA-TRZ-EJM: Ejemplo de trazabilidad**

    **Garantías de éxito (Postcondiciones)**

    a. Se creó el registro.

    **Extensiones (o Flujos Alternativos)**

    **1a. Falta un dato:**

    1.  El Sistema avisa.

    **2a. Otra operación cambió el dato:**

    1.  El Sistema vuelve a verificar.

    **Reglas de negocio**

    - **Quién registra:** solo el Gerente.
    - **Monto máximo:** no puede superar el tope.
    - **Estado inicial:** nace «pendiente».
    """)

# Pruebas que citan por docstring (código del CU en el nombre del archivo). «Quién registra» la citan cuatro pruebas.
PRUEBAS_DOCSTRING = textwrap.dedent('''\
    # Pruebas de ejemplo (QAA-TRZ-EJM).
    from django.test import SimpleTestCase


    class EjemploTests(SimpleTestCase):
        def test_post_a_se_crea_el_registro(self):
            """QAA-TRZ-EJM, postcondición a: se creó el registro."""

        def test_falta_un_dato(self):
            """Extensión 1a: el Sistema avisa."""

        def test_quien_registra_uno(self):
            """Regla «Quién registra»: solo el Gerente."""

        def test_quien_registra_dos(self):
            """Regla «Quién registra»: el Agrónomo no."""

        def test_quien_registra_tres(self):
            """Regla «Quién registra»: el Capataz no."""

        def test_quien_registra_cuatro(self):
            """Regla «Quién registra»: el Vendedor no."""
    ''')

# Prueba que solo coincide por el nombre (`test_ext_2a_…`), sin docstring que cite.
PRUEBAS_NOMBRE = textwrap.dedent('''\
    # Pruebas de ejemplo (QAA-TRZ-EJM), solo por nombre.
    from django.test import SimpleTestCase


    class EjemploPorNombreTests(SimpleTestCase):
        def test_ext_2a_otra_operacion_cambio_el_dato(self):
            """Otra operación cambió el dato."""
    ''')

# Archivo sin código de CU en el nombre ni en la cabecera: no cuenta como cobertura aunque cite «Extensión 2a».
PRUEBAS_SIN_CU = textwrap.dedent('''\
    # Pruebas de vistas.
    from django.test import SimpleTestCase


    class VistasTests(SimpleTestCase):
        def test_vista_uno(self):
            """Extensión 2a: la pantalla avisa."""

        def test_vista_dos(self):
            """La pantalla responde 200."""
    ''')

# Documento con las otras formas de escribir cada elemento (alto nivel y extendidos de producción y comercial).
FORMATOS_MD = textwrap.dedent("""\
    # Casos de uso · alfa · formatos

    ## QAB-FRM-EJM · Formatos de ejemplo

    **Postcondición:**

    **En todo caso:** a. Primera.
    b. Segunda.

    **Reglas:**
    1. Primera regla.
    2. Segunda regla.

    **Extensiones**

    - 1a. Viñeta simple:
    - **2a. Viñeta con negrita:** 1. El Sistema avisa.
    **3a.** Id en negrita y texto afuera:
    4a. Línea plana:
    **5a. Línea toda en negrita:**
    """)


class MatrizTrazabilidadTests(SimpleTestCase):
    """QA-06 (H-09), paso 2: el comando arma la matriz sobre una carpeta de ejemplo y no toca la base."""

    def setUp(self):
        """Carpeta temporal con la raíz de un «repo» de ejemplo."""
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.raiz = Path(carpeta.name)
        self.salida = self.raiz / "docs" / "qa" / "matriz_trazabilidad.md"

    # --- ayudas -------------------------------------------------------------------------------------------------------

    def escribir(self, ruta, texto):
        """Escribe un archivo de ejemplo (UTF-8, ``\\n``) bajo la raíz temporal."""
        destino = self.raiz / ruta
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(textwrap.dedent(texto).encode("utf-8"))

    def armar_base(self):
        """El caso de uso de ejemplo con sus dos archivos de pruebas y el archivo sin CU."""
        self.escribir("docs/casos_de_uso/demo/ejemplo.md", EJEMPLO_MD)
        self.escribir("demo/tests/test_qaa_trz_ejm.py", PRUEBAS_DOCSTRING)
        self.escribir("demo/tests/test_qaa_trz_ejm_nombres.py", PRUEBAS_NOMBRE)
        self.escribir("demo/tests/test_vistas.py", PRUEBAS_SIN_CU)

    def correr(self, **opciones):
        """Corre el comando contra la raíz temporal y devuelve el texto del archivo escrito."""
        call_command("matriz_trazabilidad", raiz=str(self.raiz), stdout=StringIO(), **opciones)
        return self.salida.read_bytes().decode("utf-8")

    @staticmethod
    def seccion(texto, titulo, nivel=2):
        """El texto de la sección cuyo encabezado empieza con ``titulo``, hasta el siguiente encabezado de su nivel o mayor."""
        lineas = texto.split("\n")
        marca = "#" * nivel + " "
        inicio = next((i for i, l in enumerate(lineas) if l.startswith(marca + titulo)), None)
        if inicio is None:
            return ""
        fin = len(lineas)
        for i in range(inicio + 1, len(lineas)):
            m = re.match(r"^(#+) ", lineas[i])
            if m and len(m.group(1)) <= nivel:
                fin = i
                break
        return "\n".join(lineas[inicio:fin])

    def fila(self, texto, cu, etiqueta):
        """Las celdas de la fila del elemento ``etiqueta`` dentro del caso de uso ``cu`` (o ``None``)."""
        bloque = self.seccion(self.seccion(texto, "Por caso de uso"), cu, nivel=3)
        for linea in bloque.split("\n"):
            if linea.startswith("|"):
                celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
                if celdas[0] == etiqueta:
                    return celdas
        return None

    # --- qué tiene prueba y cómo ---------------------------------------------------------------------------------------

    def test_postcondicion_regla_y_extension_citadas_en_el_docstring_son_por_docstring(self):
        """Paso 2: un docstring que cita el elemento lo marca «por docstring» (postcondición a, extensión 1a, regla por nombre)."""
        self.armar_base()
        salida = self.correr()
        self.assertEqual(self.fila(salida, "QAA-TRZ-EJM", "Postcondición a")[1], "por docstring")
        self.assertEqual(self.fila(salida, "QAA-TRZ-EJM", "Extensión 1a")[1], "por docstring")
        self.assertEqual(self.fila(salida, "QAA-TRZ-EJM", "Regla «Quién registra»")[1], "por docstring")

    def test_extension_que_solo_coincide_con_el_nombre_es_solo_por_nombre(self):
        """Paso 2: `test_ext_2a_…` sin docstring que cite deja la extensión 2a como «solo por nombre» (con una prueba)."""
        self.armar_base()
        celdas = self.fila(self.correr(), "QAA-TRZ-EJM", "Extensión 2a")
        self.assertEqual(celdas[1], "solo por nombre")
        self.assertEqual(celdas[2], "1")
        self.assertEqual(celdas[3], "test_ext_2a_otra_operacion_cambio_el_dato")

    def test_regla_que_nadie_cita_queda_ninguna_con_cero_pruebas(self):
        """Paso 2: «Monto máximo» y «Estado inicial» no las cita nadie: cobertura «ninguna», cero pruebas, celda de pruebas vacía."""
        self.armar_base()
        salida = self.correr()
        for etiqueta in ("Regla «Monto máximo»", "Regla «Estado inicial»"):
            with self.subTest(etiqueta=etiqueta):
                celdas = self.fila(salida, "QAA-TRZ-EJM", etiqueta)
                self.assertEqual(celdas[1:3], ["ninguna", "0"])
                self.assertEqual(celdas[3], "")

    def test_muestra_la_cantidad_de_pruebas_y_solo_las_tres_primeras_en_orden(self):
        """Decisión del estudiante (Paso 0, punto 4): cuatro pruebas citan «Quién registra»; se ve el 4 y solo las tres primeras."""
        self.armar_base()
        celdas = self.fila(self.correr(), "QAA-TRZ-EJM", "Regla «Quién registra»")
        self.assertEqual(celdas[2], "4")
        self.assertEqual(celdas[3], "test_quien_registra_cuatro, test_quien_registra_dos, test_quien_registra_tres")

    def test_la_prueba_que_dice_la_fuente_en_el_docstring_se_asigna_al_caso_de_uso_aunque_este_en_otra_app(self):
        """Paso 0: el caso de uso se resuelve por el código (archivo, docstring, clase o cabecera), no por la carpeta de la app."""
        self.escribir("docs/casos_de_uso/demo/ejemplo.md", EJEMPLO_MD)
        self.escribir("otra_app/tests/test_cualquiera.py", textwrap.dedent('''\
            # Pruebas varias.
            from django.test import SimpleTestCase


            class VariasTests(SimpleTestCase):
                def test_uno(self):
                    """QAA-TRZ-EJM, extensión 1a: avisa."""
            '''))
        self.assertEqual(self.fila(self.correr(), "QAA-TRZ-EJM", "Extensión 1a")[1], "por docstring")

    def test_el_codigo_en_el_comentario_de_cabecera_o_en_la_clase_asigna_la_prueba(self):
        """Paso 0: la cabecera del archivo («Pruebas de CMP-REG-RCP …») y el docstring de la clase también dan el caso de uso."""
        self.escribir("docs/casos_de_uso/demo/ejemplo.md", EJEMPLO_MD)
        self.escribir("otra_app/tests/test_por_cabecera.py", textwrap.dedent('''\
            # Pruebas de QAA-TRZ-EJM (vistas).
            from django.test import SimpleTestCase


            class UnoTests(SimpleTestCase):
                def test_uno(self):
                    """Extensión 1a: avisa."""
            '''))
        self.escribir("otra_app/tests/test_por_clase.py", textwrap.dedent('''\
            from django.test import SimpleTestCase


            class DosTests(SimpleTestCase):
                """Pruebas de QAA-TRZ-EJM."""

                def test_dos(self):
                    """Regla «Estado inicial»: nace pendiente."""
            '''))
        salida = self.correr()
        self.assertEqual(self.fila(salida, "QAA-TRZ-EJM", "Extensión 1a")[2], "1")
        self.assertEqual(self.fila(salida, "QAA-TRZ-EJM", "Regla «Estado inicial»")[1], "por docstring")

    def test_una_lista_de_extensiones_y_un_rango_de_reglas_en_el_docstring_cubren_cada_elemento(self):
        """Paso 0: «Extensiones 1a y 2a» y «Reglas 1 a 2» citan cada elemento nombrado, no solo el primero."""
        self.escribir("docs/casos_de_uso/demo/ejemplo.md", EJEMPLO_MD)
        self.escribir("docs/casos_de_uso/alfa/formatos.md", FORMATOS_MD)
        self.escribir("demo/tests/test_qaa_trz_ejm.py", textwrap.dedent('''\
            from django.test import SimpleTestCase


            class ListaTests(SimpleTestCase):
                def test_lista(self):
                    """Extensiones 1a y 2a: avisa y vuelve a verificar."""
            '''))
        self.escribir("alfa/tests/test_qab_frm_ejm.py", textwrap.dedent('''\
            from django.test import SimpleTestCase


            class RangoTests(SimpleTestCase):
                def test_rango(self):
                    """Reglas 1 a 2: las dos reglas."""
            '''))
        salida = self.correr()
        for cu, etiqueta in (("QAA-TRZ-EJM", "Extensión 1a"), ("QAA-TRZ-EJM", "Extensión 2a"), ("QAB-FRM-EJM", "Regla 1"), ("QAB-FRM-EJM", "Regla 2")):
            with self.subTest(etiqueta=etiqueta):
                self.assertEqual(self.fila(salida, cu, etiqueta)[1], "por docstring")

    def test_una_regla_del_modelo_no_cuenta_como_regla_del_caso_de_uso(self):
        """Paso 0: «Regla 2 de 8.20» es del modelo de dominio, no la regla 2 del caso de uso: no la cubre."""
        self.escribir("docs/casos_de_uso/alfa/formatos.md", FORMATOS_MD)
        self.escribir("alfa/tests/test_qab_frm_ejm.py", textwrap.dedent('''\
            from django.test import SimpleTestCase


            class ModeloTests(SimpleTestCase):
                def test_modelo(self):
                    """Regla 2 de 8.20: del modelo de dominio."""

                def test_cu(self):
                    """Regla 1: primera regla del caso de uso."""
            '''))
        salida = self.correr()
        self.assertEqual(self.fila(salida, "QAB-FRM-EJM", "Regla 2")[1], "ninguna")
        self.assertEqual(self.fila(salida, "QAB-FRM-EJM", "Regla 1")[1], "por docstring")

    def test_una_prueba_con_dos_casos_de_uso_posibles_no_cuenta_y_se_informa(self):
        """Paso 0: si una prueba cita un elemento y su archivo nombra dos casos de uso, no se adivina: no cubre y queda informada."""
        self.escribir("docs/casos_de_uso/demo/ejemplo.md", EJEMPLO_MD)
        self.escribir("docs/casos_de_uso/alfa/formatos.md", FORMATOS_MD)
        self.escribir("demo/tests/test_mixto.py", textwrap.dedent('''\
            # Pruebas de QAA-TRZ-EJM y de QAB-FRM-EJM.
            from django.test import SimpleTestCase


            class MixtoTests(SimpleTestCase):
                def test_mixto(self):
                    """Extensión 1a: avisa."""
            '''))
        salida = self.correr()
        self.assertEqual(self.fila(salida, "QAA-TRZ-EJM", "Extensión 1a")[1], "ninguna")
        self.assertEqual(self.fila(salida, "QAB-FRM-EJM", "Extensión 1a")[1], "ninguna")
        sin_cruzar = self.seccion(salida, "Citas que no se pudieron cruzar")
        self.assertIn("test_mixto", sin_cruzar)
        self.assertIn("más de un caso de uso", sin_cruzar)

    def test_la_cita_de_un_elemento_que_no_existe_en_su_caso_de_uso_se_informa(self):
        """Paso 0: «postcondición z» en un caso de uso que solo tiene la a no cubre nada y aparece en «Citas que no se pudieron cruzar»."""
        self.escribir("docs/casos_de_uso/demo/ejemplo.md", EJEMPLO_MD)
        self.escribir("demo/tests/test_qaa_trz_ejm.py", textwrap.dedent('''\
            from django.test import SimpleTestCase


            class FaltaTests(SimpleTestCase):
                def test_fantasma(self):
                    """QAA-TRZ-EJM, postcondición z: no existe."""
            '''))
        salida = self.correr()
        self.assertEqual(self.fila(salida, "QAA-TRZ-EJM", "Postcondición a")[1], "ninguna")
        sin_cruzar = self.seccion(salida, "Citas que no se pudieron cruzar")
        self.assertIn("test_fantasma", sin_cruzar)
        self.assertIn("Postcondición z", sin_cruzar)
        self.assertIn("no existe", sin_cruzar)

    # --- formatos de los documentos -------------------------------------------------------------------------------------

    def test_las_cinco_formas_de_extension_y_las_dos_de_postcondicion_se_leen(self):
        """Paso 0: viñeta, viñeta con negrita, id en negrita, plana y línea en negrita; la letra en la misma línea del subtítulo."""
        self.escribir("docs/casos_de_uso/alfa/formatos.md", FORMATOS_MD)
        salida = self.correr()
        for etiqueta in ("Extensión 1a", "Extensión 2a", "Extensión 3a", "Extensión 4a", "Extensión 5a", "Postcondición a", "Postcondición b",
                         "Regla 1", "Regla 2"):
            with self.subTest(etiqueta=etiqueta):
                self.assertIsNotNone(self.fila(salida, "QAB-FRM-EJM", etiqueta), etiqueta)

    def test_un_codigo_repetido_en_dos_documentos_es_un_solo_caso_de_uso(self):
        """Paso 0 (PROD-REG-MRM está en `merma.md` y en `transicion.md`): se unen por código y sus elementos no se duplican."""
        self.escribir("docs/casos_de_uso/demo/ejemplo.md", EJEMPLO_MD)
        self.escribir("docs/casos_de_uso/demo/otra_copia.md", EJEMPLO_MD)
        salida = self.correr()
        self.assertEqual(salida.count("### QAA-TRZ-EJM"), 1)
        self.assertIn("- Sin prueba que la cite: 6 de 6", salida)

    def test_un_documento_sin_encabezado_de_caso_de_uso_es_no_analizable_y_la_plantilla_se_ignora(self):
        """Decisión del estudiante (Paso 0, punto 1): se lista como «documento no analizable»; no se inventa un código."""
        self.escribir("docs/casos_de_uso/demo/sin_encabezado.md", "# Algo\n\n**Reglas:**\n\n1. Una regla.\n")
        self.escribir("docs/casos_de_uso/_plantilla.md", "# Plantilla\n")
        no_analizables = self.seccion(self.correr(), "Documentos no analizables")
        self.assertIn("- docs/casos_de_uso/demo/sin_encabezado.md", no_analizables)
        self.assertNotIn("_plantilla.md", no_analizables)

    # --- pruebas sin caso de uso, totales y orden -----------------------------------------------------------------------

    def test_las_pruebas_sin_caso_de_uso_se_cuentan_por_app_y_no_son_cobertura(self):
        """Decisión del estudiante (Paso 0, punto 2): dos pruebas de `demo` sin CU; una cita «Extensión 2a» y no la cubre."""
        self.armar_base()
        salida = self.correr()
        sin_cu = self.seccion(salida, "Pruebas sin caso de uso asignable")
        self.assertIn("- demo: 2 pruebas (1 cita un elemento)", sin_cu)
        self.assertEqual(self.fila(salida, "QAA-TRZ-EJM", "Extensión 2a")[1], "solo por nombre")

    def test_los_totales_separan_por_docstring_de_solo_por_nombre(self):
        """Paso 3 (c): seis elementos; tres por docstring, uno solo por nombre y dos sin prueba, con su porcentaje."""
        self.armar_base()
        totales = self.seccion(self.correr(), "Totales")
        self.assertIn("- Por docstring: 3 de 6 (50,0 %)", totales)
        self.assertIn("- Solo por nombre: 1 de 6 (16,7 %)", totales)
        self.assertIn("- Sin prueba que la cite: 2 de 6 (33,3 %)", totales)

    def test_la_lista_sin_prueba_se_ordena_por_app_del_documento_con_orden_de_punto_de_codigo(self):
        """Paso 3 (b) y ajuste 2: orden por punto de código y no por locale: «Zeta» (mayúscula) va antes que «alfa» y «demo»."""
        self.armar_base()
        self.escribir("docs/casos_de_uso/alfa/formatos.md", FORMATOS_MD)
        self.escribir("docs/casos_de_uso/Zeta/otro.md", EJEMPLO_MD.replace("QAA-TRZ-EJM", "QAC-ZTA-EJM"))
        sin_prueba = self.seccion(self.correr(), "Sin prueba que la cite")
        apps = re.findall(r"^### (.+)$", sin_prueba, flags=re.M)
        self.assertEqual(apps, ["Zeta", "alfa", "demo"])
        self.assertIn("- QAA-TRZ-EJM · Regla «Estado inicial»", sin_prueba)
        self.assertNotIn("Regla «Quién registra»", sin_prueba.split("### demo")[1])

    # --- encabezado, idempotencia, plataforma y revisión a mano ----------------------------------------------------------

    def test_el_encabezado_dice_que_es_una_pista_y_no_una_prueba(self):
        """Paso 3: el archivo aclara en el encabezado que la matriz es una pista, no una prueba."""
        self.armar_base()
        self.assertIn("Es una pista, no una prueba", self.correr()[:1500])

    def test_el_archivo_va_a_docs_qa_por_defecto_y_se_crea_la_carpeta(self):
        """Paso 3: sin `--salida`, escribe `docs/qa/matriz_trazabilidad.md` bajo la raíz y crea la carpeta nueva."""
        self.armar_base()
        self.assertFalse(self.salida.parent.exists())
        self.correr()
        self.assertTrue(self.salida.is_file())

    def test_dos_corridas_dan_el_mismo_archivo_byte_a_byte(self):
        """Hecho cuando: el comando es idempotente (sin fecha ni hora en la salida)."""
        self.armar_base()
        self.correr()
        primero = self.salida.read_bytes()
        self.correr()
        self.assertEqual(primero, self.salida.read_bytes())

    def test_la_salida_es_utf8_con_saltos_lf_y_sin_rutas_con_barra_invertida_ni_absolutas(self):
        """Ajuste 2: igual en Windows y en Linux: UTF-8, solo `\\n`, rutas con `/` y sin la carpeta temporal en el texto."""
        self.armar_base()
        self.escribir("docs/casos_de_uso/demo/sin_encabezado.md", "# Algo\n")
        self.correr()
        crudo = self.salida.read_bytes()
        self.assertNotIn(b"\r", crudo)
        texto = crudo.decode("utf-8")
        self.assertIn("«Quién registra»", texto)
        self.assertNotIn("\\", texto)
        self.assertNotIn(str(self.raiz), texto)
        self.assertNotIn(self.raiz.as_posix(), texto)

    def test_la_primera_corrida_crea_la_seccion_de_revision_con_los_dos_marcadores(self):
        """Ajuste 1: la sección «Revisión a mano de las diez primeras» nace vacía y entre marcadores."""
        self.armar_base()
        texto = self.correr()
        revision = self.seccion(texto, "Revisión a mano de las diez primeras")
        self.assertIn(MARCA_INICIO, revision)
        self.assertIn(MARCA_FIN, revision)
        self.assertEqual(texto.count(MARCA_INICIO), 1)

    def test_la_revision_a_mano_sobrevive_a_una_nueva_corrida_y_el_resto_se_regenera(self):
        """Ajuste 1: el texto escrito entre los marcadores se conserva; todo lo demás se vuelve a calcular."""
        self.armar_base()
        primero = self.correr()
        nota = "\n1. QAA-TRZ-EJM · Regla «Monto máximo»: cubierta por `test_tope` (propuesta de docstring: «Regla «Monto máximo»»).\n"
        editado = primero.replace(MARCA_INICIO + "\n", MARCA_INICIO + "\n" + nota, 1)
        self.assertNotEqual(editado, primero)
        self.salida.write_bytes(editado.encode("utf-8"))
        # Cambian las pruebas: la matriz tiene que recalcularse, pero la nota se conserva tal cual.
        self.escribir("demo/tests/test_qaa_trz_ejm_nombres.py", PRUEBAS_NOMBRE.replace("test_ext_2a_", "test_ext_1a_"))
        tercero = self.correr()
        self.assertIn(nota, tercero)
        self.assertEqual(tercero.count(MARCA_INICIO), 1)
        self.assertEqual(self.fila(tercero, "QAA-TRZ-EJM", "Extensión 2a")[1], "ninguna")
        # Y una corrida más sobre lo ya escrito no cambia nada.
        self.correr()
        self.assertEqual(tercero.encode("utf-8"), self.salida.read_bytes())

    # --- límites de la tarea ----------------------------------------------------------------------------------------------

    def test_el_comando_usa_solo_la_biblioteca_estandar_y_no_importa_nada_de_la_base(self):
        """Límites: solo `ast`, `re`, `pathlib` y compañía; ni modelos ni `django.db` (solo lectura, sin tocar la base)."""
        self.assertTrue(COMANDO.is_file(), "falta core/management/commands/matriz_trazabilidad.py")
        arbol = ast.parse(COMANDO.read_text(encoding="utf-8"))
        importados = set()
        for nodo in ast.walk(arbol):
            if isinstance(nodo, ast.Import):
                importados.update(a.name for a in nodo.names)
            elif isinstance(nodo, ast.ImportFrom):
                importados.add(nodo.module or "")
        permitidos_django = {"django.core.management.base", "django.conf"}
        for modulo in importados:
            if modulo.startswith("django"):
                self.assertIn(modulo, permitidos_django, modulo)
            else:
                self.assertTrue(modulo.split(".")[0] in {"ast", "re", "pathlib", "collections", "dataclasses", "sys", "os", "typing",
                                                         "__future__", "itertools", "functools"}, modulo)
