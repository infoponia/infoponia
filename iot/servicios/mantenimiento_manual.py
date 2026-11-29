# Servicios del mantenimiento técnico manual del IoT (IOT-08a; docs/casos_de_uso/iot/mantenimiento_manual.md, «Servicios»; D-111): las lecturas de IOT-PNF-MNT (los datos del formulario y la propuesta de
# reemplazo) y de IOT-CNS-MNT (la lista y la ficha de la orden), y IOT-PNF-MNT completo (``resumir_planificacion`` y ``planificar_mantenimiento``). Las lecturas no escriben, no bloquean ni auditan (SEG-14) y no
# consultan por fila.
#
# Alcance (regla 1 de IOT-CNS-MNT): la lista es del Agrónomo (sus invernaderos) y del Gerente (todos); la ficha, además, del Técnico de la orden. Los datos para planificar y la propuesta son de quien OPERA el IoT
# del invernadero: quien solo consulta (el Gerente con un Agrónomo activo) recibe ``PermissionDenied`` y la vista lo atrapa (D-30: ningún botón lleva a un 403). Planificar y su resumen, en cambio, dan el error
# general ``fuera_de_alcance`` (como la cancelación de IOT-07): también cubre a quien dejó de operar entre el resumen y la confirmación (extensión 7a).
#
# Planificar sigue el patrón de ``planificar_siembra``: ``_verificar`` hace TODAS las validaciones leyendo sin bloquear (rechazo pronto y qué bloquear) y se repite DESPUÉS de bloquear (extensión 7a), con los errores
# juntos (UI-06). Bloqueos (docs/patrones/bloqueos.md, «IoT: mantenimiento manual»; siempre ``FOR NO KEY UPDATE``): las cuentas del actor y del Técnico → el invernadero → el sistema y los equipos → los repuestos
# (``TipoInsumo`` → ``Insumo`` → ``InsumoInvernadero``). Las filas nuevas no se bloquean. Todo o nada (D-22).

import re
from collections import namedtuple
from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal, InvalidOperation
from itertools import zip_longest

from django.core.exceptions import PermissionDenied, ValidationError
from django.db import transaction
from django.db.models import Case, F, Q, When
from django.http import Http404

from core.models import RegistroAuditoria, Usuario, referencia, rol_de
from inventario.categorias import REPUESTOS_DE_HARDWARE
from inventario.models import Insumo, InsumoInvernadero, TipoInsumo
from inventario.servicios import insumos_invernadero, stock
from inventario.unidades import validar_cantidad
from iot.alcance import invernaderos_que_consulta, puede_operar
from iot.models import Actuador, Comando, Hardware, MantenimientoTecnico, NodoCentral, Sensor
from iot.servicios.mantenimiento import A_REALIZAR, _avisar_al_tecnico, _bloquear_hasta_los_equipos, _crear_orden, _recortar, ordenes_a_realizar_de
from iot.servicios.sistemas import _error_de_alcance, _exigir_operador, _sistema_vigente
from maestros.servicios.invernaderos import _error_general
from produccion.models import OrdenTrabajo, ReservaInsumo
from produccion.servicios import reservas as reservas_de_produccion

POR_PAGINA = 25
ESTADOS_DEL_FILTRO = ("a_realizar", "concretada", "cancelada")
SIN_DATO = "—"
INFOPONIA = "InfoPonia"
# Los equipos salen agrupados: el nodo, los sensores y los actuadores (regla 4 de IOT-PNF-MNT); cada grupo, por identificador.
_RANGO_DE_CLASE = {"nodo": 0, "sensor": 1, "actuador": 2}

# Lo que dibuja el formulario de planificar (paso 2 de IOT-PNF-MNT). ``sistema`` es el vigente o ``None``; ``tecnico`` es el del invernadero o ``None`` (extensión 2a); ``equipos`` son ``FilaDeEquipo``;
# ``repuestos`` son ``FilaDeRepuesto`` con el libre a hoy; ``tipos`` y ``prioridades`` son listas ``(valor, texto)``; ``preelegido`` es el ``equipo_id`` pedido si se puede incluir, o ``None``.
DatosParaPlanificar = namedtuple("DatosParaPlanificar", "invernadero sistema tecnico tecnico_inactivo equipos repuestos tipos prioridades hoy preelegido")
FilaDeEquipo = namedtuple("FilaDeEquipo", "equipo clase identificador nombre estado sector")
FilaDeRepuesto = namedtuple("FilaDeRepuesto", "insumo_invernadero nombre unidad libre")
# ``repuestos`` = ``[(insumo_invernadero_id, Decimal)]`` y ``sin_repuesto`` = los equipos cuyo insumo no se puede reservar en este invernadero.
PropuestaDeReemplazo = namedtuple("PropuestaDeReemplazo", "repuestos sin_repuesto")
PaginaDeMantenimientos = namedtuple("PaginaDeMantenimientos", "filas pagina paginas total")
FilaDeMantenimiento = namedtuple("FilaDeMantenimiento", "orden equipos vencida automatica")
FichaDeMantenimiento = namedtuple("FichaDeMantenimiento", "orden equipos reservas alerta planifico automatica vencida puede_cancelar puede_concretar")


def _es_automatica(orden):
    """Regla 2 de IOT-CNS-MNT: la automática es la que nació de un comando fallido, sin Agrónomo y con su alerta (R048)."""
    return orden.agronomo_id is None and orden.alerta_id is not None


def _esta_vencida(orden, hoy):
    """Regla 9 de IOT-PNF-MNT: «Vencida» solo si está «a realizar» y su fecha programada es anterior a hoy."""
    return orden.estado_orden == A_REALIZAR and orden.fecha_programada_orden < hoy


def _invernadero_consultable(actor, invernadero_id):
    """El invernadero si ``actor`` lo consulta; si no existe o está fuera de su alcance de consulta, ``Http404`` (D-28)."""
    invernadero = invernaderos_que_consulta(actor).select_related("agronomo", "tecnico").filter(pk=invernadero_id).first()
    if invernadero is None:
        raise Http404("No existe ese invernadero.")
    return invernadero


def _invernadero_operable(actor, invernadero_id):
    """Para las lecturas de planificar: Agrónomo o Gerente activos (otros, ``PermissionDenied``), con el invernadero en su alcance de consulta (si no, ``Http404``) y que lo OPERE
    (quien solo consulta, ``PermissionDenied``: la vista avisa y vuelve a la lista)."""
    _exigir_operador(actor)
    invernadero = _invernadero_consultable(actor, invernadero_id)
    if not puede_operar(actor, invernadero):
        raise PermissionDenied("Este invernadero lo operás solo si no tiene un Agrónomo activo.")
    return invernadero


def _ocupados(sistema_id):
    """Los ids de los equipos del sistema que ya están en una orden de mantenimiento «a realizar», la manual o la automática (regla 4 de IOT-PNF-MNT). Una consulta."""
    enlaces = MantenimientoTecnico.hardware.through.objects.filter(mantenimientotecnico__estado_orden=A_REALIZAR, hardware__sistema_id=sistema_id)
    return set(enlaces.values_list("hardware_id", flat=True))


# ---- IOT-PNF-MNT: lo que muestra el formulario ----


def _equipos_para_incluir(sistema):
    """Regla 4 de IOT-PNF-MNT: el nodo, los sensores y los actuadores del sistema en estado «activo» o «fuera de servicio» que no están en otra orden «a realizar». Una consulta por clase (tres)."""
    ocupados = _ocupados(sistema.pk)
    admitidos = (Hardware.Estado.ACTIVO, Hardware.Estado.FUERA_DE_SERVICIO)
    filas = []
    for nodo in NodoCentral.objects.filter(sistema=sistema, estado_hardware__in=admitidos).exclude(pk__in=ocupados):
        filas.append(FilaDeEquipo(nodo, "nodo", nodo.nombre_nodo, "Nodo central", nodo.estado_hardware, None))  # el nodo se nombra como en la ficha del sistema IoT
    for sensor in Sensor.objects.filter(sistema=sistema, estado_hardware__in=admitidos).exclude(pk__in=ocupados).select_related("sector"):
        filas.append(FilaDeEquipo(sensor, "sensor", sensor.identificador_equipo, sensor.get_tipo_variable_sensor_display(), sensor.estado_hardware, sensor.sector))
    for actuador in Actuador.objects.filter(sistema=sistema, estado_hardware__in=admitidos).exclude(pk__in=ocupados).select_related("sector", "tipo_actuador"):
        filas.append(FilaDeEquipo(actuador, "actuador", actuador.identificador_equipo, actuador.tipo_actuador.nombre_actuador, actuador.estado_hardware, actuador.sector))
    return sorted(filas, key=lambda f: (_RANGO_DE_CLASE[f.clase], f.identificador.lower(), f.equipo.pk))


def _repuestos_habilitados(invernadero_id, hoy):
    """Regla 6 de IOT-PNF-MNT: los insumos de «Repuestos de hardware» habilitados y activos en el invernadero (por nombre), con su stock libre a ``hoy``."""
    existencias = [
        e for e in insumos_invernadero.habilitados(invernadero_id) if e.insumo.activo and e.insumo.tipo_insumo.codigo == REPUESTOS_DE_HARDWARE
    ]
    libres = stock.disponible_para_planificar([e.pk for e in existencias], hoy) if existencias else {}
    return [FilaDeRepuesto(e, e.insumo.nombre_insumo, e.insumo.unidad_medida_insumo, libres[e.pk]) for e in existencias]


def datos_para_planificar(actor, invernadero_id, equipo_id=None):
    """Pasos 1 y 2 de IOT-PNF-MNT: lo que necesita el formulario. Solo lectura. Quien no opera el IoT del invernadero, ``PermissionDenied``; fuera del alcance de consulta, ``Http404``.
    Extensión 2a: sin Técnico asignado, ``tecnico`` es ``None``. Extensión 2b: ``tecnico_inactivo``. Extensión 2c: sin equipos que incluir, ``equipos`` vacío. ``equipo_id`` (el que pide la ficha
    del equipo) queda ``preelegido`` solo si se puede incluir."""
    invernadero = _invernadero_operable(actor, invernadero_id)
    sistema = _sistema_vigente(invernadero.pk)
    equipos = _equipos_para_incluir(sistema) if sistema is not None else []
    hoy = stock.hoy()
    tecnico = invernadero.tecnico
    pedido = int(equipo_id) if str(equipo_id or "").isdigit() else None
    return DatosParaPlanificar(
        invernadero=invernadero,
        sistema=sistema,
        tecnico=tecnico,
        tecnico_inactivo=tecnico is not None and not tecnico.is_active,
        equipos=equipos,
        repuestos=_repuestos_habilitados(invernadero.pk, hoy),
        tipos=list(MantenimientoTecnico.TipoMantenimiento.choices),
        prioridades=list(OrdenTrabajo.Prioridad.choices),
        hoy=hoy,
        preelegido=pedido if pedido in {f.equipo.pk for f in equipos} else None,
    )


def propuesta_de_reemplazo(actor, invernadero_id, equipo_ids):
    """Regla 6 de IOT-PNF-MNT: en un reemplazo, una unidad del insumo de cada equipo (R072), sumadas si dos equipos tienen el mismo, y solo de los insumos habilitados y activos en el invernadero (de
    «Repuestos de hardware»). Los equipos cuyo insumo no se puede reservar van a ``sin_repuesto``, para avisarlo. Ignora los equipos que no son del invernadero. Dos consultas, sin consultas por fila."""
    invernadero = _invernadero_operable(actor, invernadero_id)
    equipos = list(Hardware.objects.filter(pk__in=list(equipo_ids), sistema__invernadero_id=invernadero.pk).order_by("pk"))
    habilitados = {
        e.insumo_id: e.pk
        for e in InsumoInvernadero.objects.filter(
            invernadero_id=invernadero.pk,
            insumo_id__in={equipo.insumo_id for equipo in equipos},
            estado_insumo_invernadero=InsumoInvernadero.Estado.ACTIVO,
            insumo__estado_insumo="activo",
            insumo__tipo_insumo__codigo=REPUESTOS_DE_HARDWARE,
        )
    }
    cantidades, sin_repuesto = {}, []
    for equipo in equipos:
        existencia_id = habilitados.get(equipo.insumo_id)
        if existencia_id is None:
            sin_repuesto.append(equipo)
        else:
            cantidades[existencia_id] = cantidades.get(existencia_id, Decimal("0")) + Decimal("1")
    return PropuestaDeReemplazo(sorted(cantidades.items()), sin_repuesto)


# ---- IOT-CNS-MNT: la lista ----


def _orden_de_la_lista():
    """Regla 2: primero las «a realizar» por fecha programada, prioridad de alta a baja y número; después las concretadas y canceladas, por fecha de resolución de la más nueva a la más vieja (desempata el número,
    también de mayor a menor)."""
    rango = Case(When(prioridad_orden="alta", then=0), When(prioridad_orden="baja", then=2), default=1)
    return (
        Case(When(estado_orden=A_REALIZAR, then=0), default=1).asc(),
        Case(When(estado_orden=A_REALIZAR, then=F("fecha_programada_orden"))).asc(nulls_last=True),
        Case(When(estado_orden=A_REALIZAR, then=rango)).asc(nulls_last=True),
        Case(When(~Q(estado_orden=A_REALIZAR), then=F("fecha_resolucion_orden"))).desc(nulls_last=True),
        Case(When(estado_orden=A_REALIZAR, then=F("pk")), default=-F("pk")).asc(),
    )


def lista_de_mantenimientos(actor, invernadero_id, estado=None, pagina=1):
    """Regla 2 de IOT-CNS-MNT: las órdenes de mantenimiento del invernadero (manuales y automáticas), de a 25, con el filtro opcional por estado. Agrónomo y Gerente activos (otros, incluido el Técnico,
    ``PermissionDenied``); un invernadero fuera de su alcance de consulta, ``Http404``. Un estado desconocido no filtra y una página fuera de rango se acota. Una consulta por tabla (con ``prefetch_related``)."""
    _exigir_operador(actor)
    invernadero = _invernadero_consultable(actor, invernadero_id)
    consulta = MantenimientoTecnico.objects.filter(invernadero_id=invernadero.pk)
    if estado in ESTADOS_DEL_FILTRO:
        consulta = consulta.filter(estado_orden=estado)
    total = consulta.count()
    paginas = max(1, -(-total // POR_PAGINA))
    pagina = min(max(int(pagina or 1), 1), paginas)
    desde = (pagina - 1) * POR_PAGINA
    ordenes = consulta.select_related("tecnico").prefetch_related("hardware").order_by(*_orden_de_la_lista())[desde : desde + POR_PAGINA]
    hoy = stock.hoy()
    filas = [FilaDeMantenimiento(o, list(o.hardware.all()), _esta_vencida(o, hoy), _es_automatica(o)) for o in ordenes]
    return PaginaDeMantenimientos(filas, pagina, paginas, total)


# ---- IOT-CNS-MNT: la ficha de la orden ----


def _quien_la_planifico(orden):
    """Regla 3 de IOT-CNS-MNT (D-111, punto 2): con Agrónomo, él; sin Agrónomo y con alerta, «InfoPonia» (la automática); sin alerta y sin Agrónomo la planificó el Gerente (``agronomo`` queda nulo),
    que se lee del registro de auditoría de la planificación; sin dato, «—»."""
    if orden.agronomo_id is not None:
        return orden.agronomo.get_full_name() or orden.agronomo.email
    if orden.alerta_id is not None:
        return INFOPONIA
    registro = (
        RegistroAuditoria.objects.filter(
            accion=RegistroAuditoria.Accion.PLANIFICACION_MANTENIMIENTO,
            afectados__contains=[{"modelo": MantenimientoTecnico._meta.label_lower, "id": orden.pk}],
        )
        .select_related("usuario")
        .order_by("-fecha_hora", "-pk")
        .first()
    )
    if registro is None or registro.usuario is None:
        return SIN_DATO
    return registro.usuario.get_full_name() or registro.usuario.email


def ficha_de_mantenimiento(actor, orden_id):
    """Reglas 3 y 4 de IOT-CNS-MNT: la orden con sus equipos, sus reservas, su alerta, quién la planificó y qué acciones tiene quien mira. Agrónomo y Gerente con su alcance de consulta; el Técnico, solo las
    órdenes que tiene asignadas (otra, ``Http404``) y sin acciones (concretar llega con IOT-08b). Otros roles y cuentas inactivas, ``PermissionDenied``; una orden que no existe o no es un mantenimiento, ``Http404``.
    ``puede_cancelar``: quien opera el IoT del invernadero y la orden está «a realizar»."""
    if actor is None or not actor.is_active or rol_de(actor) not in (Usuario.Rol.AGRONOMO, Usuario.Rol.GERENTE, Usuario.Rol.TECNICO):
        raise PermissionDenied("Solo el Agrónomo, el Gerente y el Técnico de la orden la ven.")
    orden = MantenimientoTecnico.objects.select_related("invernadero", "tecnico", "agronomo", "alerta").filter(pk=orden_id).first()
    if orden is None:
        raise Http404("No existe esa orden de mantenimiento.")
    es_tecnico = rol_de(actor) == Usuario.Rol.TECNICO
    if es_tecnico:
        if orden.tecnico_id != actor.pk:
            raise Http404("No existe esa orden de mantenimiento.")
    elif not invernaderos_que_consulta(actor).filter(pk=orden.invernadero_id).exists():
        raise Http404("No existe esa orden de mantenimiento.")
    reservas = list(ReservaInsumo.objects.filter(orden_id=orden.pk).select_related("insumo_invernadero__insumo").order_by("pk"))
    return FichaDeMantenimiento(
        orden=orden,
        equipos=list(orden.hardware.order_by("pk")),
        reservas=reservas,
        alerta=orden.alerta,
        planifico=_quien_la_planifico(orden),
        automatica=_es_automatica(orden),
        vencida=_esta_vencida(orden, stock.hoy()),
        puede_cancelar=not es_tecnico and orden.estado_orden == A_REALIZAR and puede_operar(actor, orden.invernadero),
        puede_concretar=False,  # IOT-08b
    )


# ---- IOT-PNF-MNT: planificar ----

LARGO_DE_LA_DESCRIPCION = OrdenTrabajo._meta.get_field("descripcion_orden").max_length
LARGO_DEL_AVISO = 500
_FECHA_ISO = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SIN_TECNICO = "El invernadero no tiene Técnico: asignale uno modificando el invernadero para poder planificar."
SIN_SISTEMA = "Este invernadero no tiene un sistema IoT activo o desconectado: registralo o activalo antes de planificar."
CAMBIO_EL_TECNICO = "Mientras confirmabas, cambió el Técnico del invernadero. Revisá el resumen y volvé a confirmar."
_VALORES_VERDADEROS = ("on", "1", "true", "True", "si", "sí")


@dataclass
class DatosDeMantenimiento:
    """Lo que el formulario manda (IOT-PNF-MNT, paso 3): se guarda tal cual llegó y lo valida el servicio. ``repuestos`` es ``[(insumo_invernadero_id, cantidad)]``; ``fecha_programada`` es una fecha o un texto
    ISO. ``tecnico_id`` es el Técnico que mostró el resumen: SOLO se compara con el del invernadero ya bloqueado (extensión 7a) y nunca se usa para asignar; ``None`` es «no vino» y no se compara."""

    invernadero_id: int
    equipo_ids: list = field(default_factory=list)
    tipo: str = ""
    prioridad: str = ""
    fecha_programada: object = None
    descripcion: str = ""
    repuestos: list = field(default_factory=list)
    sacar_de_servicio: bool = False
    tecnico_id: object = None

    @classmethod
    def desde_post(cls, post, invernadero_id):
        """Arma los datos de un formulario (``QueryDict``). Los repuestos son dos listas paralelas (``repuesto_insumo`` y ``repuesto_cantidad``): si no tienen el mismo largo, la que falta se completa con
        vacío, así la fila a medias llega al servicio, que la rechaza con su código (nunca un ``IndexError``). Una fila sin insumo ni cantidad se ignora."""
        filas = zip_longest(post.getlist("repuesto_insumo"), post.getlist("repuesto_cantidad"), fillvalue="")
        return cls(
            invernadero_id=invernadero_id,
            equipo_ids=post.getlist("equipos"),
            tipo=post.get("tipo", ""),
            prioridad=post.get("prioridad", ""),
            fecha_programada=post.get("fecha_programada", ""),
            descripcion=post.get("descripcion", ""),
            repuestos=[(i, c) for i, c in filas if str(i).strip() or str(c).strip()],
            sacar_de_servicio=post.get("sacar_de_servicio") in _VALORES_VERDADEROS,
            tecnico_id=post.get("tecnico_id"),
        )


LineaDeRepuesto = namedtuple("LineaDeRepuesto", "insumo_invernadero nombre unidad cantidad libre")
ResumenDePlanificacion = namedtuple(
    "ResumenDePlanificacion", "invernadero tecnico tecnico_inactivo equipos tipo_texto prioridad_texto fecha_programada descripcion repuestos fuera_de_servicio avisos"
)
# Lo verificado de un pedido, listo para escribir (``tipo`` y ``prioridad`` ya son valores válidos; ``equipos`` son ``Sensor``, ``Actuador`` o ``NodoCentral`` por ``pk``).
_Plan = namedtuple("_Plan", "invernadero sistema tecnico equipos tipo prioridad fecha descripcion lineas fuera_de_servicio")


class _Errores:
    """Los errores de campo de un pedido, todos juntos (UI-06): ``{campo: [ValidationError con código]}``."""

    def __init__(self):
        self.por_campo = {}

    def sumar(self, campo, mensaje, codigo):
        self.por_campo.setdefault(campo, []).append(ValidationError(mensaje, code=codigo))

    def lanzar(self):
        if self.por_campo:
            raise ValidationError(self.por_campo)


def _como_entero(valor):
    """``valor`` como entero no negativo, o ``None`` si está vacío o no lo es (viene de un formulario)."""
    texto = str(valor if valor is not None else "").strip()
    return int(texto) if texto.isdigit() else None


def _como_fecha(valor):
    """La fecha de un ``date`` o de un texto ISO ``aaaa-mm-dd`` (nada de otros formatos), o ``None``."""
    if isinstance(valor, date):
        return valor
    texto = str(valor if valor is not None else "").strip()
    if not _FECHA_ISO.match(texto):
        return None
    try:
        return date.fromisoformat(texto)
    except ValueError:
        return None


def _como_cantidad(valor):
    """La cantidad como ``Decimal`` finito, o ``None`` si está vacía o no es un número."""
    try:
        cantidad = Decimal(str(valor if valor is not None else "").strip())
    except InvalidOperation:
        return None
    return cantidad if cantidad.is_finite() else None


def numero_legible(cantidad):
    """Una cantidad sin ceros de más ni notación científica (``10``, ``2.5``), para los textos y la auditoría."""
    return format(Decimal(cantidad).normalize(), "f")


def _identificador(equipo):
    """Cómo se nombra un equipo en los textos: su identificador, o el nombre del nodo central (que no tiene identificador)."""
    return equipo.identificador_equipo or equipo.nombre_nodo


def _comparar_tecnico(tecnico_id, tecnico):
    """Extensión 7a: el Técnico que mostró el resumen es el del invernadero. Sin ``tecnico_id`` (``None``) no se compara; uno vacío, que no es un número o de otra cuenta es ``cambio_simultaneo``. Nunca se asigna."""
    if tecnico_id is not None and _como_entero(tecnico_id) != tecnico.pk:
        raise _error_general(CAMBIO_EL_TECNICO, "cambio_simultaneo")


def _verificar_datos(datos, hoy, errores):
    """Reglas 2 y 5 de IOT-PNF-MNT sin mirar la base: tipo, prioridad, fecha, descripción y la forma de equipos y repuestos. Devuelve
    ``(equipo_ids, hay_invalidos, tipo, prioridad, fecha, descripcion, filas)`` con ``filas = [(insumo_invernadero_id | None, cantidad | None, texto de la cantidad)]``; lo inválido ya quedó en ``errores``."""
    equipo_ids, hay_invalidos = [], False
    for crudo in datos.equipo_ids or []:
        equipo_id = _como_entero(crudo)
        if equipo_id is None:
            hay_invalidos = True
        elif equipo_id not in equipo_ids:
            equipo_ids.append(equipo_id)
    if not equipo_ids and not hay_invalidos:
        errores.sumar("equipos", "Elegí al menos un equipo.", "equipos_obligatorios")
    tipo = datos.tipo if datos.tipo in MantenimientoTecnico.TipoMantenimiento.values else None
    if tipo is None:
        errores.sumar("tipo", "Elegí el tipo de mantenimiento.", "tipo_invalido")
    prioridad = datos.prioridad if datos.prioridad in OrdenTrabajo.Prioridad.values else None
    if prioridad is None:
        errores.sumar("prioridad", "Elegí la prioridad.", "prioridad_invalida")
    fecha = _como_fecha(datos.fecha_programada)
    if fecha is None:
        errores.sumar("fecha_programada", "Indicá la fecha programada.", "fecha_invalida")
    elif fecha < hoy:
        errores.sumar("fecha_programada", "La fecha programada no puede ser anterior a hoy.", "fecha_invalida")
        fecha = None
    descripcion = (datos.descripcion or "").strip()
    if not descripcion:
        errores.sumar("descripcion", "Describí el problema.", "descripcion_obligatoria")
    elif len(descripcion) > LARGO_DE_LA_DESCRIPCION:
        errores.sumar("descripcion", f"La descripción no puede pasar de {LARGO_DE_LA_DESCRIPCION} caracteres.", "descripcion_larga")
    filas = [(_como_entero(insumo), _como_cantidad(cantidad), cantidad) for insumo, cantidad in datos.repuestos or []]
    return equipo_ids, hay_invalidos, tipo, prioridad, fecha, descripcion, filas


def _equipos_pedidos(sistema, equipo_ids):
    """Los equipos del sistema con esos ``id`` (``Sensor``, ``Actuador`` o ``NodoCentral``), por ``id``. Tres consultas, una por clase."""
    del_sistema = {"sistema": sistema, "pk__in": equipo_ids}
    equipos = [*NodoCentral.objects.filter(**del_sistema), *Sensor.objects.filter(**del_sistema), *Actuador.objects.filter(**del_sistema)]
    return sorted(equipos, key=lambda e: e.pk)


def _verificar_equipos(sistema, equipo_ids, hay_invalidos, tipo, sacar_de_servicio, errores):
    """Reglas 4, 5 y 7: los equipos existen en el sistema y están «activos» o «fuera de servicio» (``equipo_no_disponible``), no están en otra orden «a realizar» (5c, ``equipo_en_otra_orden``), la calibración
    es solo de sensores y, al sacar de servicio, un actuador activo no tiene un comando pendiente (5d). Devuelve ``(equipos, los que pasarían a fuera de servicio)``."""
    encontrados = _equipos_pedidos(sistema, equipo_ids) if equipo_ids else []
    validos = [e for e in encontrados if e.estado_hardware in (Hardware.Estado.ACTIVO, Hardware.Estado.FUERA_DE_SERVICIO)]
    if hay_invalidos or len(validos) != len(equipo_ids):
        errores.sumar("equipos", "Alguno de los equipos elegidos no se puede incluir: no existe en este sistema IoT o está dado de baja.", "equipo_no_disponible")
    ocupados = ordenes_a_realizar_de([e.pk for e in validos])
    for equipo in validos:
        if equipo.pk in ocupados:
            errores.sumar("equipos", f"{_identificador(equipo)} ya está en la orden {ocupados[equipo.pk].codigo}, a realizar.", "equipo_en_otra_orden")
    if tipo == MantenimientoTecnico.TipoMantenimiento.CALIBRACION and any(e.clase != Hardware.Clase.SENSOR for e in validos):
        errores.sumar("equipos", "Una calibración incluye solo sensores.", "calibracion_solo_sensores")
    fuera = []
    if sacar_de_servicio:
        fuera = [e for e in validos if e.clase != Hardware.Clase.NODO and e.estado_hardware == Hardware.Estado.ACTIVO]
        actuadores = [e.pk for e in fuera if e.clase == Hardware.Clase.ACTUADOR]
        con_pendiente = set(Comando.objects.filter(actuador_id__in=actuadores, estado_comando=Comando.Estado.PENDIENTE).values_list("actuador_id", flat=True)) if actuadores else set()
        for equipo in fuera:
            if equipo.pk in con_pendiente:
                errores.sumar("sacar_de_servicio", f"{_identificador(equipo)} tiene un comando pendiente: esperá su resultado o cancelalo antes de sacarlo de servicio.", "comando_pendiente")
    return validos, fuera


def _verificar_repuestos(invernadero, tipo, fecha, filas, errores):
    """Regla 6: cada repuesto es de «Repuestos de hardware», está habilitado y activo en el invernadero, se elige una vez, tiene una cantidad mayor que cero con los decimales de su unidad y no supera el stock libre a
    la fecha programada (5b). Un reemplazo reserva al menos uno. Devuelve ``[LineaDeRepuesto]`` de los repuestos válidos."""
    existencias = {
        e.pk: e
        for e in InsumoInvernadero.objects.select_related("insumo").filter(
            pk__in=[i for i, _, _ in filas if i is not None],
            invernadero=invernadero,
            estado_insumo_invernadero=InsumoInvernadero.Estado.ACTIVO,
            insumo__estado_insumo=Insumo.Estado.ACTIVO,
            insumo__tipo_insumo__codigo=REPUESTOS_DE_HARDWARE,
        )
    }
    pedidos, vistos = [], set()
    for insumo_id, cantidad, _crudo in filas:
        existencia = existencias.get(insumo_id)
        if existencia is None:
            errores.sumar("repuestos", "Elegí un repuesto de «Repuestos de hardware» habilitado en este invernadero.", "repuesto_invalido")
            continue
        if insumo_id in vistos:
            errores.sumar("repuestos", f"{existencia.insumo.nombre_insumo} está repetido: elegilo una sola vez.", "repuesto_repetido")
            continue
        vistos.add(insumo_id)
        valida = None
        if cantidad is not None and cantidad > 0:
            try:
                valida = validar_cantidad(cantidad, existencia.insumo.unidad_medida_insumo)
            except ValidationError:
                valida = None
        if valida is None:
            errores.sumar("repuestos", f"{existencia.insumo.nombre_insumo}: indicá una cantidad mayor que cero, con los decimales que admite su unidad.", "cantidad_invalida")
            continue
        pedidos.append((existencia, valida))
    if tipo == MantenimientoTecnico.TipoMantenimiento.REEMPLAZO and not filas:
        errores.sumar("repuestos", "Un reemplazo reserva al menos un repuesto.", "reemplazo_sin_repuestos")
    libres = stock.disponible_para_planificar([e.pk for e, _ in pedidos], fecha or stock.hoy()) if pedidos else {}
    lineas = []
    for existencia, cantidad in pedidos:
        libre = libres[existencia.pk]
        nombre = existencia.insumo.nombre_insumo
        if fecha is not None and cantidad > libre:
            errores.sumar("repuestos", f"{nombre}: hay {numero_legible(libre)} libres para el {fecha:%d/%m/%Y}, pediste {numero_legible(cantidad)}.", "stock_insuficiente")
        lineas.append(LineaDeRepuesto(existencia, nombre, existencia.insumo.unidad_medida_insumo, cantidad, libre))
    return lineas


def _verificar(actor, datos):
    """TODAS las verificaciones de IOT-PNF-MNT, en el orden del caso de uso. Lee sin bloquear: sirve antes de bloquear (rechazo pronto y saber qué bloquear: ``resumir_planificacion``) y se repite después
    (extensión 7a). No escribe. Lanza ``PermissionDenied`` (otros roles; cuenta inactiva), ``Http404`` (fuera del alcance de consulta), un error general (``fuera_de_alcance``, ``sin_sistema``, ``sin_tecnico``,
    ``cambio_simultaneo``) o los errores de campo, todos juntos."""
    _exigir_operador(actor)
    invernadero = _invernadero_consultable(actor, datos.invernadero_id)
    if not puede_operar(actor, invernadero):
        raise _error_de_alcance(actor, invernadero)
    sistema = _sistema_vigente(invernadero.pk)
    if sistema is None:
        raise _error_general(SIN_SISTEMA, "sin_sistema")
    tecnico = invernadero.tecnico
    if tecnico is None:
        raise _error_general(SIN_TECNICO, "sin_tecnico")
    _comparar_tecnico(datos.tecnico_id, tecnico)
    errores = _Errores()
    equipo_ids, hay_invalidos, tipo, prioridad, fecha, descripcion, filas = _verificar_datos(datos, stock.hoy(), errores)
    equipos, fuera = _verificar_equipos(sistema, equipo_ids, hay_invalidos, tipo, datos.sacar_de_servicio, errores)
    lineas = _verificar_repuestos(invernadero, tipo, fecha, filas, errores)
    errores.lanzar()
    return _Plan(invernadero, sistema, tecnico, equipos, tipo, prioridad, fecha, descripcion, lineas, fuera)


def resumir_planificacion(actor, datos):
    """Paso 5 de IOT-PNF-MNT: las mismas validaciones que ``planificar_mantenimiento``, sin bloquear ni escribir, con los errores juntos (UI-06). Devuelve ``ResumenDePlanificacion``: los equipos, el Técnico, la fecha,
    la prioridad, los repuestos con el libre a la fecha programada, los equipos que pasarían a «fuera de servicio» y los avisos (extensión 2b: la cuenta del Técnico inactiva)."""
    plan = _verificar(actor, datos)
    inactivo = not plan.tecnico.is_active
    nombre = plan.tecnico.get_full_name() or plan.tecnico.email
    avisos = [f"La cuenta de {nombre} está inactiva: verá la orden cuando se reactive, o pasará a quien el Gerente asigne."] if inactivo else []
    return ResumenDePlanificacion(
        invernadero=plan.invernadero,
        tecnico=plan.tecnico,
        tecnico_inactivo=inactivo,
        equipos=plan.equipos,
        tipo_texto=MantenimientoTecnico.TipoMantenimiento(plan.tipo).label,
        prioridad_texto=OrdenTrabajo.Prioridad(plan.prioridad).label,
        fecha_programada=plan.fecha,
        descripcion=plan.descripcion,
        repuestos=plan.lineas,
        fuera_de_servicio=plan.fuera_de_servicio,
        avisos=avisos,
    )


def _bloquear_repuestos(existencia_ids):
    """Nivel 4 del orden de bloqueo: ``TipoInsumo`` («Repuestos de hardware») → ``Insumo`` → ``InsumoInvernadero``, cada grupo por ``id`` (docs/patrones/stock.md, sección 5)."""
    if not existencia_ids:
        return
    insumo_ids = set(InsumoInvernadero.objects.filter(pk__in=existencia_ids).values_list("insumo_id", flat=True))
    list(TipoInsumo.objects.select_for_update(no_key=True).filter(codigo=REPUESTOS_DE_HARDWARE).order_by("pk"))
    list(Insumo.objects.select_for_update(no_key=True).filter(pk__in=insumo_ids).order_by("pk"))
    list(InsumoInvernadero.objects.select_for_update(no_key=True).filter(pk__in=existencia_ids).order_by("pk"))


def planificar_mantenimiento(actor, datos):
    """IOT-PNF-MNT completo: planifica una orden de mantenimiento técnico y la devuelve.

    - Antes de bloquear y de nuevo después (extensión 7a): ``_verificar`` (reglas 1, 2 y 4 a 7, extensiones 2a, 5a, 5b, 5c y 5d). Si el Técnico del invernadero cambió, ``cambio_simultaneo``.
    - Postcondición a: la orden «a realizar», para el Técnico del INVERNADERO (nunca el del formulario), con ``agronomo`` el actor si es Agrónomo (nulo si planifica el Gerente: R046 en 0..1). b: una reserva
      «activa» por repuesto, con la fecha de hoy. c: con «Sacar de servicio», cada sensor y actuador «activo» pasa a «fuera de servicio». d: aviso al Técnico, solo con la cuenta activa. e y D-36: UN registro
      ``planificacion_mantenimiento``. Todo o nada (D-22)."""
    pronto = _verificar(actor, datos)
    with transaction.atomic():
        _bloquear_hasta_los_equipos(actor, {actor.pk, pronto.tecnico.pk}, pronto.invernadero.pk, [pronto.sistema.pk], [e.pk for e in pronto.equipos])
        _bloquear_repuestos(sorted(linea.insumo_invernadero.pk for linea in pronto.lineas))
        plan = _verificar(actor, datos)  # extensión 7a: todo de nuevo, con lo bloqueado
        if plan.tecnico.pk != pronto.tecnico.pk:
            raise _error_general(CAMBIO_EL_TECNICO, "cambio_simultaneo")
        return _escribir(actor, plan)


def _escribir(actor, plan):
    """Pasos 7 y siguientes: crea la orden y las reservas, saca de servicio, avisa y escribe el único registro de auditoría."""
    hoy = stock.hoy()
    es_agronomo = rol_de(actor) == Usuario.Rol.AGRONOMO
    orden = _crear_orden(
        invernadero=plan.invernadero,
        tecnico=plan.tecnico,
        agronomo_id=actor.pk if es_agronomo else None,
        tipo=plan.tipo,
        prioridad=plan.prioridad,
        fecha_creacion=hoy,
        fecha_programada=plan.fecha,
        descripcion=plan.descripcion,
        equipos=plan.equipos,
    )
    reservas = [reservas_de_produccion.reservar(orden, linea.insumo_invernadero, linea.cantidad, hoy) for linea in plan.lineas]
    for equipo in plan.fuera_de_servicio:
        equipo.estado_hardware = Hardware.Estado.FUERA_DE_SERVICIO
        equipo.save(update_fields=["estado_hardware"])
    identificadores = ", ".join(_identificador(e) for e in plan.equipos)
    _avisar_al_tecnico(
        plan.tecnico,
        actor,
        lambda: (
            f"Nueva orden de mantenimiento {orden.codigo}",
            _recortar(f"{orden.get_tipo_mantenimiento_display()} de {identificadores} en {plan.invernadero.nombre_invernadero}, para el {plan.fecha:%d/%m/%Y}. Prioridad {plan.prioridad}.", LARGO_DEL_AVISO),
        ),
    )
    datos = {
        "invernadero": referencia(plan.invernadero),
        "tecnico": referencia(plan.tecnico),
        "equipos_de_la_orden": [referencia(e) for e in plan.equipos],
        "tipo_mantenimiento": plan.tipo,
        "prioridad_orden": plan.prioridad,
        "fecha_programada_orden": f"{plan.fecha:%d/%m/%Y}",
        "repuestos": [f"{linea.nombre}: {numero_legible(linea.cantidad)} {linea.unidad}" for linea in plan.lineas],
    }
    detalle = {"datos": datos}
    if plan.fuera_de_servicio:
        datos["fuera_de_servicio"] = [referencia(e) for e in plan.fuera_de_servicio]
        detalle["cambios"] = {
            "estado_hardware": {
                "antes": [f"{_identificador(e)}: {Hardware.Estado.ACTIVO.label}" for e in plan.fuera_de_servicio],
                "despues": [f"{_identificador(e)}: {Hardware.Estado.FUERA_DE_SERVICIO.label}" for e in plan.fuera_de_servicio],
            }
        }
    RegistroAuditoria.objects.registrar(usuario=actor, accion=RegistroAuditoria.Accion.PLANIFICACION_MANTENIMIENTO, afectados=[orden, *reservas, *plan.fuera_de_servicio], detalle=detalle)
    return orden
