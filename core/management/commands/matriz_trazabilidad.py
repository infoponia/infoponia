# Comando ``matriz_trazabilidad`` (QA-06, hallazgo H-09 del informe QA del 27/11/2026): cruza las reglas, extensiones y
# postcondiciones de los casos de uso (``docs/casos_de_uso/**/*.md``) con las pruebas (``*/tests/*.py``) y escribe
# ``docs/qa/matriz_trazabilidad.md``. Es de solo lectura (no importa modelos ni toca la base), usa solo la biblioteca estándar
# y su salida es idéntica en Windows y en Linux (UTF-8, ``\n``, rutas con ``/``, orden por punto de código, sin fecha ni hora).
#
# La matriz es una pista, no una prueba: una cita en un docstring no garantiza que la prueba verifique el elemento, y un
# elemento «sin prueba que la cite» puede estar cubierto con otras palabras. Los formatos que se leen salen del informe del
# Paso 0 de QA-06 (cinco formas de extensión, dos de postcondición, reglas numeradas o con nombre).

import ast
import re
from collections import defaultdict
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

MARCA_INICIO = "<!-- revision-a-mano:inicio -->"
MARCA_FIN = "<!-- revision-a-mano:fin -->"
SALIDA_POR_DEFECTO = "docs/qa/matriz_trazabilidad.md"

CODIGO = r"(?:[A-Z]{2,5}-[A-Z]{3}-[A-Z]{3}|CU-\d+)"
RE_CODIGO = re.compile(r"\b" + CODIGO + r"\b")
# Encabezado de un caso de uso: «## **Caso de uso CMP-REG-RCP: …**» o «## USR-INI-SES · …». Cualquier otro «## » lo cierra.
RE_ENCABEZADO_CU = re.compile(r"^##\s+(?:\*\*)?(?:Caso de uso\s+)?(" + CODIGO + r")\b[\s*:·.\-]*(.*)$")

# Secciones de un caso de uso que importan para cruzar (el resto solo cierra la sección anterior).
SECCIONES = (
    ("pre", r"precondici"), ("min", r"garant[ií]as m"), ("post", r"(garant[ií]as de [eé]xito|postcondici)"),
    ("flujo", r"(escenario principal|flujo b)"), ("ext", r"extensiones"), ("reglas", r"reglas"),
    ("req", r"requisitos"), ("tec", r"lista de tecnolog"), ("frec", r"frecuencia"), ("abiertos", r"temas abiertos"),
)

# Extensión: «**4a. …:**», «**\*a.** texto», «- 1a. texto», «- **\*a. …:** 1. …» o «3a. texto»; identificador 4a, *a, 4a1, 7d.3a.
RE_EXT = re.compile(r"^[\s\-*\\]*(\\?\*|\d+)([a-z])(\.?\d+[a-z]?)?\.(?:\*\*)?\s")
# Postcondición: «a. …», «** a. …» o la letra en la misma línea del subtítulo en negrita («**En todo caso:** a. …»).
RE_POST = re.compile(r"^(?:[\s*]*|\*\*[^*]+:\*\*\s+)([a-z])\.\s")
RE_REGLA_NUM = re.compile(r"^(\d+)\.\s")
RE_REGLA_NOMBRE = re.compile(r"^ {0,5}[-*]\s+\**([^:*\n]{2,70}):\*{0,2}")

# Citas en los docstrings de las pruebas.
ID_EXT = r"(?:\\?\*|\d+)[a-z](?:\.?\d+[a-z]?)?"
RE_CITA_EXT = re.compile(r"[Ee]xtensi[oó]n(?:es)?\s+(" + ID_EXT + r"(?:\s*(?:,|y|e|a)\s*" + ID_EXT + r")*)")
RE_CITA_POST = re.compile(r"[Pp]ostcondici[oó]n(?:es)?\s+([a-z])\b((?:\s*(?:,|y|e|a|/)\s*[a-z]\b)*)")
RE_CITA_REGLA_NUM = re.compile(r"[Rr]eglas?\s+(\d+)((?:\s*(?:,|y|e|a)\s*\d+)*)(?!\d)")
RE_CITA_REGLA_NOMBRE = re.compile(r"[Rr]eglas?\s+((?:[«“\"][^»”\"\n]+[»”\"](?:\s*(?:,|y|e)\s*)?)+)")
RE_CODIGO_ANTES = re.compile(r"(" + CODIGO + r")[\s,;:·()\-–—]{0,4}$")
RE_DE_DESPUES = re.compile(r"^\s+de\s+(\d+\.\d+|" + CODIGO + r")")
RE_ARCHIVO_CU = re.compile(r"test_([a-z]{2,5})_([a-z]{3})_([a-z]{3})")
# Nombres de prueba: test_ext_4a_…, test_ext_asterisco_a_…, test_post_c_…, test_regla_3_… (no test_regla_8_16_24_…, del modelo).
RE_NOMBRE_EXT = re.compile(r"test_ext_(asterisco_[a-z]|\d+[a-z]\d*[a-z]?)(?:_|$)")
RE_NOMBRE_POST = re.compile(r"test_post_([a-z])(?:_|$)")
RE_NOMBRE_REGLA_NUM = re.compile(r"test_regla_(\d+)(?:_(?!\d)|$)")

ACENTOS = str.maketrans("áéíóúüñÁÉÍÓÚÜÑ", "aeiouunaeiouun")


# --------------------------------------------------------------------------------------------------- casos de uso


def _limpio(linea):
    """La línea sin asteriscos ni barras invertidas, para reconocer los encabezados de sección."""
    return linea.replace("*", "").replace(chr(92), "").strip()


def _seccion_de(linea):
    """Código de la sección que abre la línea (``pre``, ``post``, ``ext``, ``reglas``…) o ``None`` si no es un encabezado.

    Un encabezado largo («**Postcondición**, según lo que haya hecho el actor:») solo vale si empieza con negrita; uno plano
    tiene que ser corto, para no confundir una frase que empieza con «Reglas…» con un encabezado.
    """
    if linea.startswith((" ", "\t")) and not linea.lstrip().startswith("**"):
        return None
    texto = _limpio(linea).lower().rstrip(":").strip()
    if len(texto) >= 60 and not linea.lstrip().startswith("**"):
        return None
    for codigo, patron in SECCIONES:
        if re.match(patron, texto):
            return codigo
    return None


def _titulo(resto):
    """Título legible del caso de uso: lo que sigue al código, sin asteriscos ni barras."""
    return _limpio(resto).strip(" :·.-")


def _leer_documento(texto):
    """Casos de uso de un documento: ``{código: {"titulo": …, "elementos": [(etiqueta, tipo), …]}}``.

    Una etiqueta es «Postcondición a», «Extensión 1a», «Regla 3» o «Regla «Nombre»». Se quedan en orden de aparición, sin repetir.
    """
    casos = {}
    actual, seccion = None, None
    for linea in texto.split("\n"):
        if linea.startswith("## "):
            m = RE_ENCABEZADO_CU.match(linea)
            if m:
                actual = casos.setdefault(m.group(1), {"titulo": _titulo(m.group(2)), "elementos": []})
            else:
                actual = None
            seccion = None
            continue
        if actual is None:
            continue
        nueva = _seccion_de(linea)
        if nueva:
            seccion = nueva
            continue
        etiqueta = None
        if seccion == "post":
            m = RE_POST.match(linea)
            if m:
                etiqueta = ("Postcondición " + m.group(1), "post")
        elif seccion == "ext":
            m = RE_EXT.match(linea)
            if m:
                identificador = (m.group(1) + m.group(2) + (m.group(3) or "")).replace(chr(92), "")
                etiqueta = ("Extensión " + identificador, "ext")
        elif seccion == "reglas":
            m = RE_REGLA_NUM.match(linea)
            if m:
                etiqueta = ("Regla " + m.group(1), "regla")
            else:
                m = RE_REGLA_NOMBRE.match(linea)
                if m:
                    etiqueta = ("Regla «" + m.group(1).strip() + "»", "regla")
        if etiqueta and etiqueta not in actual["elementos"]:
            actual["elementos"].append(etiqueta)
    return casos


def _leer_casos_de_uso(raiz):
    """Lee ``docs/casos_de_uso``: devuelve ``(casos, no_analizables)``.

    Un caso de uso repetido en dos documentos (PROD-REG-MRM) se une por código. Un documento sin ningún caso de uso con
    elementos reconocibles va a ``no_analizables``: no se inventa un código para él (decisión del Paso 0 de QA-06).
    """
    base = raiz / "docs" / "casos_de_uso"
    casos, no_analizables = {}, []
    for ruta in sorted(base.rglob("*.md"), key=lambda p: p.as_posix()):
        if ruta.name.startswith("_"):
            continue
        relativa = ruta.relative_to(raiz).as_posix()
        partes = ruta.relative_to(base).parts
        app = partes[0] if len(partes) > 1 else "(raíz)"
        leidos = _leer_documento(ruta.read_text(encoding="utf-8", errors="replace"))
        if not any(c["elementos"] for c in leidos.values()):
            no_analizables.append(relativa)
            continue
        for codigo, dato in leidos.items():
            destino = casos.setdefault(codigo, {"titulo": dato["titulo"], "documento": relativa, "app": app, "elementos": []})
            for etiqueta in dato["elementos"]:
                if etiqueta not in destino["elementos"]:
                    destino["elementos"].append(etiqueta)
    return casos, no_analizables


# ---------------------------------------------------------------------------------------------------- pruebas


def _leer_pruebas(raiz):
    """Todas las pruebas de ``*/tests/*.py``: archivo, clase, nombre, docstring, docstring de la clase y cabecera."""
    pruebas = []
    for ruta in sorted(raiz.glob("*/tests/*.py"), key=lambda p: p.as_posix()):
        relativa = ruta.relative_to(raiz).as_posix()
        if relativa.startswith("."):
            continue
        texto = ruta.read_text(encoding="utf-8", errors="replace")
        try:
            arbol = ast.parse(texto)
        except (SyntaxError, ValueError):
            continue
        cabecera = "\n".join(texto.split("\n")[:15]) + "\n" + (ast.get_docstring(arbol) or "")

        def agregar(funcion, clase, doc_clase):
            pruebas.append({"archivo": relativa, "clase": clase, "nombre": funcion.name, "linea": funcion.lineno,
                            "doc": ast.get_docstring(funcion) or "", "doc_clase": doc_clase, "cabecera": cabecera})

        for nodo in arbol.body:
            if isinstance(nodo, ast.FunctionDef) and nodo.name.startswith("test"):
                agregar(nodo, "", "")
        for nodo in ast.walk(arbol):
            if isinstance(nodo, ast.ClassDef):
                doc_clase = ast.get_docstring(nodo) or ""
                for hijo in nodo.body:
                    if isinstance(hijo, ast.FunctionDef) and hijo.name.startswith("test"):
                        agregar(hijo, nodo.name, doc_clase)
    return pruebas


def _casos_base(prueba, validos):
    """Casos de uso a los que se puede asignar la prueba: por el nombre del archivo, y si no por el docstring, la clase o la
    cabecera, en ese orden (el primero que nombre uno válido). El conjunto vacío es «sin caso de uso asignable»."""
    m = RE_ARCHIVO_CU.match(prueba["archivo"].rsplit("/", 1)[-1])
    if m:
        codigo = "-".join(g.upper() for g in m.groups())
        if codigo in validos:
            return {codigo}
    for texto in (prueba["doc"], prueba["doc_clase"], prueba["cabecera"]):
        hallados = set(RE_CODIGO.findall(texto)) & validos
        if hallados:
            return hallados
    return set()


def _expandir(primero, resto, letras=False):
    """Identificadores de una lista «1 a 9», «a y c», «2, 5 y 7»: la «a» entre dos ids es un rango."""
    ids = [primero]
    anterior = primero
    patron = r"\s*(,|y|e|a|/)\s*([a-z])\b" if letras else r"\s*(,|y|e|a)\s*(\d+)"
    for m in re.finditer(patron, resto):
        unidad = m.group(2) if letras else int(m.group(2))
        ant = ord(anterior) if letras else anterior
        nuevo = ord(unidad) if letras else unidad
        if m.group(1) == "a" and 0 < nuevo - ant <= 60:
            ids.extend(chr(n) if letras else n for n in range(ant + 1, nuevo + 1))
        else:
            ids.append(unidad)
        anterior = unidad
    return ids


def _codigo_explicito(texto, inicio, fin, validos):
    """Código de caso de uso escrito junto a la cita («QAA-TRZ-EJM, postcondición a» o «regla 4 de USR-BAJ-USR»), si es válido."""
    m = RE_CODIGO_ANTES.search(texto[:inicio])
    if m and m.group(1) in validos:
        return m.group(1)
    m = RE_DE_DESPUES.match(texto[fin:fin + 40])
    if m and m.group(1) in validos:
        return m.group(1)
    return None


def _normal(nombre):
    """Nombre de regla para comparar: sin paréntesis, comillas ni puntuación, en minúsculas y con un solo espacio."""
    nombre = re.sub(r"\([^)]*\)", " ", nombre)
    nombre = re.sub(r"[«»“”\"'.:;,]", " ", nombre)
    return " ".join(nombre.casefold().split())


def _slug(nombre):
    """Nombre de regla en snake_case sin tildes, como en ``test_regla_<nombre_regla>_…``."""
    return re.sub(r"[^a-z0-9]+", "_", nombre.translate(ACENTOS).lower()).strip("_")


def _citas_del_docstring(texto, validos):
    """Citas de un docstring: lista de ``(tipo, identificador, código explícito o None)``.

    Las reglas del modelo («regla 24 de 8.16») no son reglas del caso de uso y se descartan.
    """
    citas = []
    for m in RE_CITA_EXT.finditer(texto):
        explicito = _codigo_explicito(texto, m.start(), m.end(), validos)
        for ident in re.findall(ID_EXT, m.group(1)):
            citas.append(("ext", ident.replace(chr(92), ""), explicito))
    for m in RE_CITA_POST.finditer(texto):
        explicito = _codigo_explicito(texto, m.start(), m.end(), validos)
        for letra in _expandir(m.group(1), m.group(2), letras=True):
            citas.append(("post", letra, explicito))
    for m in RE_CITA_REGLA_NUM.finditer(texto):
        despues = RE_DE_DESPUES.match(texto[m.end():m.end() + 40])
        if despues and re.match(r"\d", despues.group(1)):
            continue  # regla del modelo de dominio
        explicito = _codigo_explicito(texto, m.start(), m.end(), validos)
        for numero in _expandir(int(m.group(1)), m.group(2)):
            citas.append(("regla_num", str(numero), explicito))
    for m in RE_CITA_REGLA_NOMBRE.finditer(texto):
        explicito = _codigo_explicito(texto, m.start(), m.end(), validos)
        for nombre in re.findall(r"[«“\"]([^»”\"\n]+)[»”\"]", m.group(1)):
            citas.append(("regla_nombre", nombre, explicito))
    return citas


def _etiqueta(tipo, ident):
    """Etiqueta de la fila de la matriz para una cita ya normalizada."""
    return {"ext": "Extensión ", "post": "Postcondición ", "regla_num": "Regla "}[tipo] + ident


# --------------------------------------------------------------------------------------------------- el cruce


def _cruzar(casos, pruebas):
    """Cruza pruebas y elementos. Devuelve ``(cobertura, sin_caso, sin_cruzar, nombres_sin_regla)``.

    ``cobertura[(código, etiqueta)] = {"doc": {…}, "nombre": {…}}`` con la clave ``(archivo, nombre, línea)`` de cada prueba.
    Una prueba sin caso de uso asignable (por app) no cuenta como cobertura; una cita ambigua o de un elemento que no existe
    tampoco y va a ``sin_cruzar``.
    """
    validos = set(casos)
    cobertura = {(c, e): {"doc": set(), "nombre": set()} for c, d in casos.items() for e, _ in d["elementos"]}
    indice_nombres = {c: {_normal(e[7:-1]): e for e, _ in d["elementos"] if e.startswith("Regla «")} for c, d in casos.items()}
    slugs = {c: sorted(((_slug(e[7:-1]), e) for e, _ in d["elementos"] if e.startswith("Regla «")), key=lambda t: -len(t[0]))
             for c, d in casos.items()}
    sin_caso = defaultdict(lambda: [0, 0])  # app -> [pruebas, las que citan un elemento]
    sin_cruzar, nombres_sin_regla = [], 0

    for prueba in sorted(pruebas, key=lambda p: (p["archivo"], p["nombre"], p["linea"])):
        clave = (prueba["archivo"], prueba["nombre"], prueba["linea"])
        base = _casos_base(prueba, validos)
        citas = [("doc",) + c for c in _citas_del_docstring(prueba["doc"], validos)]
        nombre = prueba["nombre"]
        m = RE_NOMBRE_EXT.match(nombre)
        if m:
            citas.append(("nombre", "ext", m.group(1).replace("asterisco_", "*"), None))
        m = RE_NOMBRE_POST.match(nombre)
        if m:
            citas.append(("nombre", "post", m.group(1), None))
        m = RE_NOMBRE_REGLA_NUM.match(nombre)
        if m:
            citas.append(("nombre", "regla_num", m.group(1), None))
        if nombre.startswith("test_regla_"):
            for codigo in base:
                for slug, etiqueta in slugs[codigo]:
                    if slug and (nombre == "test_regla_" + slug or nombre.startswith("test_regla_" + slug + "_")):
                        citas.append(("nombre", "regla_etiqueta", etiqueta, None))
                        break

        asignada = bool(base) or any(c[3] for c in citas)
        if not asignada:
            app = prueba["archivo"].split("/")[0]
            sin_caso[app][0] += 1
            sin_caso[app][1] += 1 if citas else 0
            continue
        for fuente, tipo, ident, explicito in citas:
            destinos = {explicito} if explicito else base
            if not destinos:
                continue  # cita sin caso de uso posible: la prueba tiene otras citas con código explícito
            if len(destinos) > 1:
                if tipo == "regla_etiqueta":
                    texto = ident
                elif tipo == "regla_nombre":
                    texto = "Regla «" + ident + "»"
                else:
                    texto = _etiqueta(tipo, ident)
                sin_cruzar.append((prueba["archivo"], prueba["nombre"], texto,
                                   "más de un caso de uso posible (" + ", ".join(sorted(destinos)) + ")"))
                continue
            (codigo,) = destinos
            if tipo == "regla_etiqueta":
                etiqueta = ident
            elif tipo == "regla_nombre":
                etiqueta = indice_nombres[codigo].get(_normal(ident))
                if etiqueta is None:
                    nombres_sin_regla += 1
                    continue
            else:
                etiqueta = _etiqueta(tipo, ident)
            if (codigo, etiqueta) not in cobertura:
                sin_cruzar.append((prueba["archivo"], prueba["nombre"], etiqueta, "no existe en " + codigo))
                continue
            cobertura[(codigo, etiqueta)][fuente].add(clave)
    return cobertura, sin_caso, sorted(set(sin_cruzar)), nombres_sin_regla


# ------------------------------------------------------------------------------------------------- la salida


def _porcentaje(n, total):
    """«50,0 %» con un decimal y coma, sin depender del locale."""
    return ("%.1f" % (100.0 * n / total if total else 0.0)).replace(".", ",") + " %"


def _celda(texto):
    """Texto seguro para una celda de tabla (sin barras verticales)."""
    return texto.replace("|", "¦")


def _estado(par):
    """Cobertura de un elemento: «por docstring», «solo por nombre» o «ninguna»."""
    if par["doc"]:
        return "por docstring"
    return "solo por nombre" if par["nombre"] else "ninguna"


def _revision_conservada(salida):
    """Lo escrito entre las dos marcas de la sección de revisión a mano en la corrida anterior (o cadena vacía)."""
    if not salida.is_file():
        return ""
    anterior = salida.read_bytes().decode("utf-8", errors="replace")
    if anterior.count(MARCA_INICIO) != 1 or anterior.count(MARCA_FIN) != 1:
        return ""
    m = re.search(re.escape(MARCA_INICIO) + r"\n(.*?)" + re.escape(MARCA_FIN), anterior, flags=re.S)
    return m.group(1) if m else ""


def _armar(casos, no_analizables, cobertura, sin_caso, sin_cruzar, nombres_sin_regla, conservado):
    """Texto completo de la matriz."""
    filas = sorted(cobertura.items(), key=lambda kv: kv[0])
    total = len(cobertura)
    por_doc = sum(1 for v in cobertura.values() if v["doc"])
    por_nombre = sum(1 for v in cobertura.values() if not v["doc"] and v["nombre"])
    ninguna = total - por_doc - por_nombre
    orden_casos = sorted(casos, key=lambda c: (casos[c]["app"], c))
    out = [
        "# Matriz de trazabilidad: casos de uso contra pruebas",
        "",
        "**Es una pista, no una prueba.** La genera `python manage.py matriz_trazabilidad` (QA-06, hallazgo H-09 del informe QA "
        "del 27/11/2026) leyendo los documentos de `docs/casos_de_uso/` y las pruebas de `*/tests/`. Una cita en un docstring "
        "no garantiza que la prueba verifique el elemento, y un elemento sin cita puede estar cubierto con otras palabras: "
        "hay que confirmarlo a mano.",
        "",
        "- **Por docstring:** alguna prueba del caso de uso cita el elemento en su docstring (aunque el nombre también lo cite).",
        "- **Solo por nombre:** el nombre de una prueba lo cita (`test_ext_1a_…`, `test_post_a_…`, `test_regla_3_…`) y ningún docstring lo hace.",
        "- **Ninguna:** ninguna prueba asignable al caso de uso lo cita.",
        "- Una prueba se asigna a un caso de uso por el código en el nombre del archivo, y si no por el de su docstring, su clase "
        "o su cabecera. Las pruebas sin caso de uso asignable no cuentan como cobertura.",
        "",
        "## Totales",
        "",
        "Elementos (reglas, extensiones y postcondiciones) de %d casos de uso: %d." % (len(casos), total),
        "",
        "- Por docstring: %d de %d (%s)" % (por_doc, total, _porcentaje(por_doc, total)),
        "- Solo por nombre: %d de %d (%s)" % (por_nombre, total, _porcentaje(por_nombre, total)),
        "- Sin prueba que la cite: %d de %d (%s)" % (ninguna, total, _porcentaje(ninguna, total)),
        "",
        "## Sin prueba que la cite",
        "",
        "Ordenada por app del documento y por caso de uso.",
    ]
    por_app = defaultdict(list)
    for codigo in orden_casos:
        for etiqueta, _ in casos[codigo]["elementos"]:
            if _estado(cobertura[(codigo, etiqueta)]) == "ninguna":
                por_app[casos[codigo]["app"]].append("- %s · %s" % (codigo, etiqueta))
    if not por_app:
        out += ["", "Ninguno."]
    for app in sorted(por_app):
        out += ["", "### " + app, ""] + por_app[app]
    out += [
        "",
        "## Revisión a mano de las diez primeras",
        "",
        "Lo escribe una persona después de revisar a mano las diez primeras de la lista anterior. El comando conserva "
        "sin cambios lo que haya entre las dos marcas de abajo y recalcula todo lo demás.",
        "",
        MARCA_INICIO,
        conservado + MARCA_FIN,
        "",
        "## Pruebas sin caso de uso asignable",
        "",
        "No cuentan como cobertura. Por app de la prueba; «cita un elemento» son las que nombran una regla, extensión o "
        "postcondición pero no un caso de uso.",
        "",
    ]
    if not sin_caso:
        out.append("Ninguna.")
    for app in sorted(sin_caso):
        n, citan = sin_caso[app]
        out.append("- %s: %d %s (%d %s un elemento)" % (app, n, "prueba" if n == 1 else "pruebas", citan, "cita" if citan == 1 else "citan"))
    out += ["", "## Citas que no se pudieron cruzar", ""]
    out.append("Citas de regla por nombre que no coinciden con ninguna regla de su caso de uso: %d (no se listan)." % nombres_sin_regla)
    out.append("")
    if not sin_cruzar:
        out.append("Ninguna otra.")
    for archivo, nombre, cita, motivo in sin_cruzar:
        out.append("- `%s::%s` · %s · %s" % (archivo, nombre, cita, motivo))
    out += ["", "## Documentos no analizables", "", "Sin ningún caso de uso con elementos reconocibles; no se les inventa un código.", ""]
    if not no_analizables:
        out.append("Ninguno.")
    for ruta in sorted(no_analizables):
        out.append("- " + ruta)
    out += ["", "## Por caso de uso", "", "Pruebas: la cantidad y las tres primeras, en orden de archivo y de nombre."]
    for codigo in orden_casos:
        dato = casos[codigo]
        out += ["", "### %s · %s" % (codigo, dato["titulo"]), "", "Documento: `%s`" % dato["documento"], ""]
        if not dato["elementos"]:
            out.append("Sin elementos reconocidos.")
            continue
        out += ["| Elemento | Cobertura | Pruebas | Primeras tres |", "|---|---|---|---|"]
        for etiqueta, _ in dato["elementos"]:
            par = cobertura[(codigo, etiqueta)]
            todas = sorted(par["doc"] | par["nombre"])
            primeras = ", ".join(t[1] for t in todas[:3])
            out.append("| %s | %s | %d | %s |" % (_celda(etiqueta), _estado(par), len(todas), _celda(primeras)))
    return "\n".join(out) + "\n"


class Command(BaseCommand):
    """Escribe la matriz de trazabilidad entre casos de uso y pruebas (QA-06, H-09).

    Uso (PowerShell, con el entorno virtual activo):

        python manage.py matriz_trazabilidad
        python manage.py matriz_trazabilidad --raiz C:\\otra\\carpeta --salida docs/qa/otra.md

    Solo lee archivos de texto: no consulta ni modifica la base. Dos corridas sobre los mismos archivos dan el mismo resultado.
    """

    help = "Escribe docs/qa/matriz_trazabilidad.md: casos de uso (reglas, extensiones, postcondiciones) contra pruebas. Es una pista, no una prueba."
    requires_system_checks = []

    def add_arguments(self, parser):
        parser.add_argument("--raiz", help="Carpeta que contiene docs/ y las apps (por defecto, la del proyecto).")
        parser.add_argument("--salida", help="Archivo de salida (por defecto docs/qa/matriz_trazabilidad.md bajo la raíz).")

    def handle(self, *args, **opciones):
        raiz = Path(opciones["raiz"] or settings.BASE_DIR)
        if not (raiz / "docs" / "casos_de_uso").is_dir():
            raise CommandError("No encuentro docs/casos_de_uso bajo %s." % raiz.as_posix())
        salida = Path(opciones["salida"]) if opciones["salida"] else Path(SALIDA_POR_DEFECTO)
        if not salida.is_absolute():
            salida = raiz / salida
        casos, no_analizables = _leer_casos_de_uso(raiz)
        pruebas = _leer_pruebas(raiz)
        cobertura, sin_caso, sin_cruzar, nombres_sin_regla = _cruzar(casos, pruebas)
        texto = _armar(casos, no_analizables, cobertura, sin_caso, sin_cruzar, nombres_sin_regla, _revision_conservada(salida))
        salida.parent.mkdir(parents=True, exist_ok=True)
        salida.write_bytes(texto.encode("utf-8"))
        total = len(cobertura)
        por_doc = sum(1 for v in cobertura.values() if v["doc"])
        por_nombre = sum(1 for v in cobertura.values() if not v["doc"] and v["nombre"])
        self.stdout.write(
            "Matriz escrita en %s: %d casos de uso, %d elementos (%d por docstring, %d solo por nombre, %d sin prueba que la cite)."
            % (salida.name, len(casos), total, por_doc, por_nombre, total - por_doc - por_nombre)
        )
