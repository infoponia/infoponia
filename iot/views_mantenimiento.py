# Vistas del mantenimiento técnico manual (IOT-08a): la pestaña «Mantenimiento» (IOT-CNS-MNT, lista), «Planificar mantenimiento» (IOT-PNF-MNT, con su resumen), la ficha de la orden (IOT-CNS-MNT) y «Cancelar orden» desde
# esa ficha (PROD-CNL-ORD para un mantenimiento; D-111, punto 16). Las vistas solo orquestan (docs/patrones/abm.md, sección 1): validan la entrada, llaman al servicio (iot/servicios/mantenimiento_manual.py y
# mantenimiento.py) y renderizan. Consultan el Gerente y el Agrónomo (y el Técnico, solo la ficha de sus órdenes); opera quien lo dice ``iot/alcance.py`` y quien solo consulta no ve botones de escritura (D-30).
#
# «Planificar» es una página con HTMX y respaldo sin JavaScript (INV-02: nada se valida ni se recalcula mientras se escribe): el cambio de tipo y los botones de los repuestos («Agregar repuesto», «Quitar»,
# «Proponer un repuesto por equipo») mandan el formulario a la misma URL con ``accion`` y solo vuelven a dibujar la parte de repuestos, SIN validar (con HTMX solo se reemplaza ``#repuestos``). «Ver resumen» valida
# y muestra el resumen con los datos en campos ocultos; «Planificar» confirma.

from django.contrib import messages
from django.core.exceptions import PermissionDenied, ValidationError
from django.http import Http404, HttpResponseNotAllowed
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.cache import never_cache
from django.views.decorators.vary import vary_on_headers

from core.acceso import rol_requerido
from core.models import Usuario
from iot.contexto import codigos_del_servicio, contexto_del_modulo, errores_del_servicio, es_htmx
from iot.servicios import mantenimiento as api_mantenimiento
from iot.servicios import mantenimiento_manual as api

GERENTE, AGRONOMO, TECNICO = Usuario.Rol.GERENTE, Usuario.Rol.AGRONOMO, Usuario.Rol.TECNICO
PESTANA = "mantenimiento"
PLANTILLAS = "iot/mantenimiento/"
VENTANA_CANCELAR_ORDEN = "iot/hardware/_ventana_cancelar_orden.html"
# Los errores generales que sacan del formulario y mandan de vuelta a la lista: ya no se puede planificar (precondiciones b y c, regla 1).
ERRORES_QUE_SACAN_DEL_FORMULARIO = {"fuera_de_alcance", "sin_sistema", "invernadero_inactivo"}
# Las acciones del formulario que solo vuelven a dibujar los repuestos, sin validar (INV-02).
ACCIONES_DE_REPUESTOS = ("refrescar", "agregar", "proponer")
PREFIJO_DE_QUITAR = "quitar_"


def _a_la_lista(invernadero_id):
    return redirect(f"{reverse('iot:mantenimientos')}?invernadero={invernadero_id}")


def _a_la_ficha(orden_id):
    return redirect("iot:mantenimiento_ficha", orden_id=orden_id)


def _numero(valor, por_defecto=1):
    """``valor`` como entero positivo (la página que pide la URL), o ``por_defecto``."""
    texto = str(valor or "").strip()
    return int(texto) if texto.isdigit() and int(texto) > 0 else por_defecto


# ---- la lista (IOT-CNS-MNT, regla 2) ----


@rol_requerido(GERENTE, AGRONOMO)
@never_cache
@vary_on_headers("HX-Request")
def mantenimientos(request):
    """La pestaña «Mantenimiento»: las órdenes del invernadero elegido, manuales y automáticas, con el filtro por estado y la paginación. «Planificar mantenimiento» solo lo ve quien opera el IoT del
    invernadero (D-30). Con HTMX, el filtro y las páginas reemplazan solo la tabla. Solo lectura: no audita (SEG-14)."""
    if request.method not in ("GET", "HEAD"):
        return HttpResponseNotAllowed(["GET", "HEAD"])
    contexto = contexto_del_modulo(request, PESTANA)
    elegido = contexto["elegido"]
    estado = request.GET.get("estado", "").strip()
    contexto |= {"estado": estado if estado in api.ESTADOS_DEL_FILTRO else "", "lista": None, "sistema": None}
    if elegido is not None:
        contexto["lista"] = api.lista_de_mantenimientos(request.user, elegido.pk, contexto["estado"], _numero(request.GET.get("pagina")))
        contexto["consulta_base"] = f"invernadero={elegido.pk}" + (f"&estado={contexto['estado']}" if contexto["estado"] else "")
    if es_htmx(request):
        return render(request, PLANTILLAS + "_tabla.html", contexto)
    return render(request, PLANTILLAS + "lista.html", contexto)


# ---- la ficha de la orden (IOT-CNS-MNT, reglas 3 y 4) ----


def _contexto_de_la_ficha(request, ficha, **extra):
    """Lo que dibuja la ficha de la orden. El Técnico (marco de celular, sin menú del IoT) no lleva el marco del invernadero; el Agrónomo y el Gerente, sí."""
    contexto = {"ficha": ficha, "es_tecnico": request.user.rol == TECNICO}
    if not contexto["es_tecnico"]:
        contexto |= contexto_del_modulo(request, PESTANA, ficha.orden.invernadero_id)
    return contexto | extra


@rol_requerido(GERENTE, AGRONOMO, TECNICO)
@never_cache
def mantenimiento_ficha(request, orden_id):
    """La ficha de una orden de mantenimiento. Fuera del alcance de consulta, de otro Técnico o inexistente, 404 (D-28). Solo lectura. «Cancelar orden» solo lo ve quien opera el IoT del invernadero y si
    está «a realizar» (D-30); el Técnico no tiene acciones (concretar es de la tarea siguiente)."""
    if request.method not in ("GET", "HEAD"):
        return HttpResponseNotAllowed(["GET", "HEAD"])
    ficha = api.ficha_de_mantenimiento(request.user, orden_id)
    return render(request, PLANTILLAS + "ficha.html", _contexto_de_la_ficha(request, ficha))


# ---- cancelar la orden desde su ficha (PROD-CNL-ORD para un mantenimiento; D-111, punto 16) ----


@rol_requerido(GERENTE, AGRONOMO)
@never_cache
@vary_on_headers("HX-Request")
def mantenimiento_cancelar(request, orden_id):
    """Cancelar una orden de mantenimiento desde su ficha, con el mismo servicio y la misma ventana que la ficha del equipo (``cancelar_mantenimiento``). Abrirla (GET) no cambia nada; cancelar es un POST.
    Quien solo consulta no tiene el botón (D-30) y, por la dirección escrita a mano, recibe un 403. Un error del motivo vuelve a abrir la ventana con lo escrito; los demás (la orden ya no está a realizar, ya
    no operás el invernadero, cambió el Técnico) mandan a la ficha con el aviso."""
    if request.method not in ("GET", "HEAD", "POST"):
        return HttpResponseNotAllowed(["GET", "HEAD", "POST"])
    ficha = api.ficha_de_mantenimiento(request.user, orden_id)  # 404 fuera del alcance
    try:
        resumen = api_mantenimiento.resumen_de_cancelacion_de_mantenimiento(request.user, orden_id)
    except ValidationError as rechazo:  # ya no está «a realizar»
        messages.error(request, rechazo.messages[0])
        return _a_la_ficha(orden_id)
    motivo, errores = "", {}
    if request.method == "POST":
        motivo = request.POST.get("motivo", "")
        try:
            api_mantenimiento.cancelar_mantenimiento(request.user, orden_id, motivo)
        except ValidationError as rechazo:
            errores, generales = errores_del_servicio(rechazo)
            if not errores:
                messages.error(request, generales[0])
                return _a_la_ficha(orden_id)
        else:
            messages.success(request, mensaje_de_cancelacion(resumen.orden))
            return _a_la_ficha(orden_id)
    if es_htmx(request):
        return render(request, VENTANA_CANCELAR_ORDEN, {"resumen": resumen, "motivo": motivo, "errores": errores})
    return render(request, PLANTILLAS + "ficha.html", _contexto_de_la_ficha(request, ficha, plantilla_de_ventana=VENTANA_CANCELAR_ORDEN, resumen=resumen, motivo=motivo, errores=errores))


def mensaje_de_cancelacion(orden):
    """El aviso de que la orden se canceló. Una automática (con su alerta «comando fallido» activa) avisa que la alerta sigue; una planificada, que los equipos conservan su estado (postcondición j)."""
    alerta = orden.alerta
    if alerta is not None and alerta.estado_alerta == "activa":
        return f"{orden.codigo} cancelada. El equipo sigue fuera de servicio y la alerta «comando fallido» sigue activa hasta que vuelva a estar activo."
    return f"{orden.codigo} cancelada. Los equipos conservan su estado: si alguno quedó fuera de servicio, volvé a activarlo desde su ficha."


# ---- planificar (IOT-PNF-MNT) ----


def _filas_de_repuestos(datos):
    """Las filas del formulario como diccionarios ``{insumo, cantidad}`` (lo escrito, tal cual), con una fila vacía si no hay ninguna."""
    return [{"insumo": str(i), "cantidad": str(c)} for i, c in datos.repuestos]


def _propuesta_en_filas(actor, invernadero_id, equipo_ids):
    """Las filas que propone el sistema para un reemplazo: una unidad del insumo de cada equipo (regla 6), y los equipos sin repuesto para avisarlo."""
    propuesta = api.propuesta_de_reemplazo(actor, invernadero_id, [e for e in equipo_ids if str(e).isdigit()])
    return [{"insumo": str(i), "cantidad": api.numero_legible(c)} for i, c in propuesta.repuestos], propuesta.sin_repuesto


def _datos_del_formulario(request, invernadero):
    """Los datos que ya escribió la persona (POST) o los de entrada (GET): hoy como fecha, el equipo pedido tildado y nada más."""
    if request.method == "POST":
        return api.DatosDeMantenimiento.desde_post(request.POST, invernadero.pk)
    pedido = request.GET.get("equipo", "").strip()
    return api.DatosDeMantenimiento(invernadero_id=invernadero.pk, equipo_ids=[pedido] if pedido.isdigit() else [], fecha_programada=timezone.localdate().isoformat())


def _contexto_de_planificar(request, contexto_modulo, datos_para, datos, filas, **extra):
    """Lo que dibuja el formulario: los datos de las lecturas, lo escrito y las filas de repuestos."""
    return (
        contexto_modulo
        | {
            "datos_para": datos_para,
            "valores": datos,
            "equipos_elegidos": {str(e) for e in datos.equipo_ids},
            "filas": filas,
            "errores": {},
            "general": [],
            "resumen": None,
            "sin_repuesto": [],
        }
        | extra
    )


@rol_requerido(GERENTE, AGRONOMO)
@never_cache
@vary_on_headers("HX-Request")
def mantenimiento_planificar(request):
    """«Planificar mantenimiento» (IOT-PNF-MNT): el formulario, el resumen y la confirmación. Quien solo consulta (el Gerente con un Agrónomo activo) recibe el aviso y vuelve a la lista (nunca un 403 pelado).
    Sin Técnico asignado (extensión 2a) o sin equipos que incluir (2c) la página lo informa con el camino y no ofrece el formulario. Los botones de los repuestos y el cambio de tipo solo vuelven a dibujar
    esa parte, sin validar; «Ver resumen» valida; «Planificar» confirma y, si algo cambió (7a), vuelve al formulario con lo cargado."""
    if request.method not in ("GET", "HEAD", "POST"):
        return HttpResponseNotAllowed(["GET", "HEAD", "POST"])
    contexto_modulo = contexto_del_modulo(request, PESTANA)
    elegido = contexto_modulo["elegido"]
    if elegido is None:
        raise Http404("No hay un invernadero elegido.")
    try:
        datos_para = api.datos_para_planificar(request.user, elegido.pk, request.GET.get("equipo"))
    except PermissionDenied:
        messages.error(request, "Solo consultás el IoT de este invernadero: lo opera su Agrónomo.")
        return _a_la_lista(elegido.pk)
    datos = _datos_del_formulario(request, elegido)
    filas = _filas_de_repuestos(datos)
    if request.method == "GET":
        return render(request, PLANTILLAS + "planificar.html", _contexto_de_planificar(request, contexto_modulo, datos_para, datos, filas))
    accion = request.POST.get("accion", "")
    quitar = next((clave for clave in request.POST if clave.startswith(PREFIJO_DE_QUITAR)), None)
    if accion in ACCIONES_DE_REPUESTOS or quitar:
        return _redibujar_repuestos(request, contexto_modulo, datos_para, datos, filas, accion, quitar)
    if accion == "confirmar":
        return _confirmar(request, contexto_modulo, datos_para, datos, filas)
    if accion == "editar":  # «Cambiar datos» desde el resumen
        return render(request, PLANTILLAS + "planificar.html", _contexto_de_planificar(request, contexto_modulo, datos_para, datos, filas))
    return _resumir(request, contexto_modulo, datos_para, datos, filas)  # «Ver resumen» (y cualquier otro envío)


def _redibujar_repuestos(request, contexto_modulo, datos_para, datos, filas, accion, quitar):
    """Cambio de tipo, «Agregar repuesto», «Quitar» y «Proponer un repuesto por equipo»: vuelven a dibujar los repuestos SIN validar (INV-02). Al pasar a «Reemplazo» con las filas vacías, el servidor
    carga la propuesta (una unidad del insumo de cada equipo)."""
    sin_repuesto = []
    if quitar:
        posicion = quitar[len(PREFIJO_DE_QUITAR) :]
        if posicion.isdigit() and int(posicion) < len(filas):
            del filas[int(posicion)]
    elif accion == "agregar":
        filas.append({"insumo": "", "cantidad": ""})
    elif accion == "proponer" or (accion == "refrescar" and datos.tipo == "reemplazo" and not any(f["insumo"] or f["cantidad"] for f in filas)):
        filas, sin_repuesto = _propuesta_en_filas(request.user, datos.invernadero_id, datos.equipo_ids)
    contexto = _contexto_de_planificar(request, contexto_modulo, datos_para, datos, filas, sin_repuesto=sin_repuesto)
    if es_htmx(request):
        return render(request, PLANTILLAS + "_repuestos.html", contexto)
    return render(request, PLANTILLAS + "planificar.html", contexto)


def _resumir(request, contexto_modulo, datos_para, datos, filas):
    """Pasos 4 y 5: valida (reglas 2 a 8) y muestra el resumen, o vuelve al formulario con cada error junto a su campo y lo cargado (extensión 5a)."""
    try:
        resumen = api.resumir_planificacion(request.user, datos)
    except ValidationError as error:
        return _con_errores(request, contexto_modulo, datos_para, datos, filas, error)
    return render(request, PLANTILLAS + "planificar.html", _contexto_de_planificar(request, contexto_modulo, datos_para, datos, filas, resumen=resumen))


def _confirmar(request, contexto_modulo, datos_para, datos, filas):
    """Pasos 6 y 7: planifica. Si salió bien, la ficha de la orden con «Se planificó la orden OT-0231 para {Técnico}»; si ya no se puede planificar, la lista con el aviso; si cambió algo (7a), el formulario
    con lo cargado."""
    try:
        orden = api.planificar_mantenimiento(request.user, datos)
    except ValidationError as error:
        return _con_errores(request, contexto_modulo, datos_para, datos, filas, error)
    messages.success(request, f"Se planificó la orden {orden.codigo} para {orden.tecnico.get_full_name() or orden.tecnico.email}.")
    return _a_la_ficha(orden.pk)


def _con_errores(request, contexto_modulo, datos_para, datos, filas, error):
    """Vuelve al formulario con los errores del servicio junto a sus campos y lo cargado; los que ya no dejan planificar mandan a la lista con el aviso."""
    if ERRORES_QUE_SACAN_DEL_FORMULARIO & set(codigos_del_servicio(error)):
        messages.error(request, error.messages[0])
        return _a_la_lista(datos.invernadero_id)
    errores, general = errores_del_servicio(error)
    if general:
        errores["general"] = general  # el aviso general se ve primero: ``primer_error`` lo trata como cualquier campo
    return render(request, PLANTILLAS + "planificar.html", _contexto_de_planificar(request, contexto_modulo, datos_para, datos, filas, errores=errores))
