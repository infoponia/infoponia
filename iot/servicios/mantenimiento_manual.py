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
from django.utils import timezone

from core import notificaciones
from core.models import Gerente, RegistroAuditoria, Usuario, referencia, rol_de
from inventario.categorias import REPUESTOS_DE_HARDWARE
from inventario.models import Insumo, InsumoInvernadero, LoteInsumo, TipoInsumo
from inventario.servicios import alertas_de_stock, insumos_invernadero, stock
from inventario.unidades import validar_cantidad
from iot.alcance import invernaderos_que_consulta, puede_operar
from iot.models import Actuador, Comando, Hardware, MantenimientoTecnico, NodoCentral, Sensor, SistemaIoT
from iot.servicios import hardware as servicio_de_hardware
from iot.servicios.asientos_de_mantenimiento import asentar_consumo_de_mantenimiento
from iot.servicios.mantenimiento import A_REALIZAR, _avisar_al_tecnico, _bloquear_hasta_los_equipos, _crear_orden, _recortar, identificador_de, ordenes_a_realizar_de
from iot.servicios.sistemas import _error_de_alcance, _exigir_operador, _sistema_vigente
from maestros.models import Invernadero
from maestros.servicios import alertas as api_alertas
from maestros.servicios.invernaderos import _actor_sigue_activo, _error_general
from produccion.models import Bitacora, Consumo, OrdenTrabajo, ReservaInsumo
from produccion.servicios import consumos as consumos_de_produccion
from produccion.servicios import reservas as reservas_de_produccion

POR_PAGINA = 25
ESTADOS_DEL_FILTRO = ("a_realizar", "concretada", "cancelada")
SIN_DATO = "—"
INFOPONIA = "InfoPonia"
FUNCIONANDO, SIN_REPARAR = "funcionando", "sin_reparar"
TEXTO_DEL_RESULTADO = {FUNCIONANDO: "Quedó funcionando", SIN_REPARAR: "No se pudo reparar"}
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
# IOT-08b suma al final lo de una orden concretada: ``bitacora`` (R056), ``consumos``, ``trabajo`` y ``resultados`` (``{equipo_id: texto}``), que salen de la auditoría ``concrecion_mantenimiento``.
FichaDeMantenimiento = namedtuple(
    "FichaDeMantenimiento", "orden equipos reservas alerta planifico automatica vencida puede_cancelar puede_concretar bitacora consumos trabajo resultados"
)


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


def _fila_de_equipo(equipo):
    """La ``FilaDeEquipo`` de un ``NodoCentral``, ``Sensor`` o ``Actuador`` (con su sector y su tipo ya cargados): la MISMA regla de nombre en el formulario de planificar, el de concretar y las fichas. El nodo se
    nombra con su nombre (``nombre_nodo``), como la ficha del sistema IoT."""
    if equipo.clase == "nodo":
        return FilaDeEquipo(equipo, "nodo", equipo.nombre_nodo, "Nodo central", equipo.estado_hardware, None)
    if equipo.clase == "sensor":
        return FilaDeEquipo(equipo, "sensor", equipo.identificador_equipo, equipo.get_tipo_variable_sensor_display(), equipo.estado_hardware, equipo.sector)
    return FilaDeEquipo(equipo, "actuador", equipo.identificador_equipo, equipo.tipo_actuador.nombre_actuador, equipo.estado_hardware, equipo.sector)


def _ordenar_filas(filas):
    """El nodo, los sensores y los actuadores; cada grupo por identificador."""
    return sorted(filas, key=lambda f: (_RANGO_DE_CLASE[f.clase], f.identificador.lower(), f.equipo.pk))


def _equipos_para_incluir(sistema):
    """Regla 4 de IOT-PNF-MNT: el nodo, los sensores y los actuadores del sistema en estado «activo» o «fuera de servicio» que no están en otra orden «a realizar». Una consulta por clase (tres)."""
    ocupados = _ocupados(sistema.pk)
    admitidos = (Hardware.Estado.ACTIVO, Hardware.Estado.FUERA_DE_SERVICIO)
    filas = [_fila_de_equipo(n) for n in NodoCentral.objects.filter(sistema=sistema, estado_hardware__in=admitidos).exclude(pk__in=ocupados)]
    filas += [_fila_de_equipo(s) for s in Sensor.objects.filter(sistema=sistema, estado_hardware__in=admitidos).exclude(pk__in=ocupados).select_related("sector")]
    filas += [_fila_de_equipo(a) for a in Actuador.objects.filter(sistema=sistema, estado_hardware__in=admitidos).exclude(pk__in=ocupados).select_related("sector", "tipo_actuador")]
    return _ordenar_filas(filas)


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
    pedido = int(equipo_id) if str(equipo_id or "").isascii() and str(equipo_id or "").isdigit() else None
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
    orden = MantenimientoTecnico.objects.select_related("invernadero", "tecnico", "agronomo", "alerta", "registro_bitacora").filter(pk=orden_id).first()
    if orden is None:
        raise Http404("No existe esa orden de mantenimiento.")
    es_tecnico = rol_de(actor) == Usuario.Rol.TECNICO
    if es_tecnico:
        if orden.tecnico_id != actor.pk:
            raise Http404("No existe esa orden de mantenimiento.")
    elif not invernaderos_que_consulta(actor).filter(pk=orden.invernadero_id).exists():
        raise Http404("No existe esa orden de mantenimiento.")
    reservas = list(ReservaInsumo.objects.filter(orden_id=orden.pk).select_related("insumo_invernadero__insumo").order_by("pk"))
    equipos = list(orden.hardware.order_by("pk"))
    concretada = orden.estado_orden == OrdenTrabajo.Estado.CONCRETADA
    bitacora, consumos, trabajo, resultados = None, [], None, {}
    if concretada:
        bitacora = orden.registro_bitacora
        consumos = list(Consumo.objects.filter(orden_id=orden.pk).select_related("insumo_invernadero__insumo").order_by("pk"))
        trabajo, resultados = _lo_que_se_hizo(orden, bitacora, equipos)
    return FichaDeMantenimiento(
        orden=orden,
        equipos=equipos,
        reservas=reservas,
        alerta=orden.alerta,
        planifico=_quien_la_planifico(orden),
        automatica=_es_automatica(orden),
        vencida=_esta_vencida(orden, stock.hoy()),
        puede_cancelar=not es_tecnico and orden.estado_orden == A_REALIZAR and puede_operar(actor, orden.invernadero),
        puede_concretar=es_tecnico and orden.estado_orden == A_REALIZAR,  # IOT-08b (regla 4): el Técnico de la orden (arriba) con la cuenta activa (arriba)
        bitacora=bitacora,
        consumos=consumos,
        trabajo=trabajo,
        resultados=resultados,
    )


def _lo_que_se_hizo(orden, bitacora, equipos):
    """Regla 3 de IOT-CNS-MNT: el trabajo realizado y el resultado de cada equipo de una orden concretada. El modelo no tiene dónde guardarlos: salen del registro de auditoría ``concrecion_mantenimiento``
    de la orden (los equipos van guardados como referencias, así la ficha no depende de su estado actual ni de que se den de baja después). Si falta el registro, el trabajo es la descripción de la bitácora
    (R056) y, si falta también, «—»; el resultado de cada equipo, «—» (no se muestra el estado actual como si fuera el resultado)."""
    registro = (
        RegistroAuditoria.objects.filter(
            accion=RegistroAuditoria.Accion.CONCRECION_MANTENIMIENTO,
            afectados__contains=[{"modelo": MantenimientoTecnico._meta.label_lower, "id": orden.pk}],
        )
        .order_by("-fecha_hora", "-pk")
        .first()
    )
    resultados = {equipo.pk: SIN_DATO for equipo in equipos}
    if registro is None:
        return (bitacora.descripcion_evento if bitacora is not None and bitacora.descripcion_evento else SIN_DATO), resultados
    datos = registro.detalle.get("datos", {})
    for clave, resultado in (("equipos_funcionando", "funcionando"), ("equipos_sin_reparar", "sin_reparar")):
        for equipo in datos.get(clave, []):
            if equipo["id"] in resultados:
                resultados[equipo["id"]] = TEXTO_DEL_RESULTADO[resultado]
    return datos.get("trabajo_realizado") or SIN_DATO, resultados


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
    return int(texto) if texto.isascii() and texto.isdigit() else None  # «²» es un dígito para ``isdigit`` pero ``int`` no lo entiende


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
    return identificador_de(equipo)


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


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# IOT-CNC-MNT · Concretar Mantenimiento Técnico (IOT-08b; docs/casos_de_uso/iot/mantenimiento_manual.md, «IOT-CNC-MNT»; D-111 puntos 9 a 14 y 17)
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Igual que planificar: ``_verificar_concrecion`` hace TODAS las validaciones leyendo sin bloquear (rechazo pronto y qué bloquear: el resumen y la lectura) y se repite DESPUÉS de bloquear (extensión 7b), con
# los errores de campo juntos (UI-06). Quien concreta es el Técnico, que NO opera el IoT: por eso no usa ``_bloquear_hasta_los_equipos`` (exige ``puede_operar``) sino su propio orden de bloqueo
# (docs/patrones/bloqueos.md, «IoT: mantenimiento manual»; siempre ``FOR NO KEY UPDATE``): las cuentas (el Técnico y los responsables, una consulta por ``id``) → el invernadero → el sistema y los equipos →
# los repuestos (``TipoInsumo`` → ``Insumo`` → ``InsumoInvernadero`` → ``LoteInsumo``) → la orden y sus reservas. El ejercicio contable va ÚLTIMO: lo bloquea ``registrar_asiento_automatico`` (por eso
# la reevaluación de las alertas de stock, que vuelve a bloquear el invernadero, va ANTES de los asientos: corrección del extracto, que las ponía al revés). Todo o nada (D-22).

CANTIDAD_MAXIMA = Decimal("99999999999")  # ``Consumo.cant_consumo`` tiene 14 dígitos con 3 decimales
LARGO_DEL_TRABAJO = 300
LARGO_DEL_TITULO = 120
LineaDeUso = namedtuple("LineaDeUso", "insumo_invernadero nombre unidad reservado usado devuelto faltante")
PropuestaDeConcrecion = namedtuple("PropuestaDeConcrecion", "fecha usados")
DatosParaConcretar = namedtuple("DatosParaConcretar", "orden equipos reservas agregables hoy fecha_minima propuesta")
ResumenDeConcrecion = namedtuple("ResumenDeConcrecion", "orden fecha trabajo activados siguen_activos sin_reparar nodo repuestos avisos responsables")
ResultadoConcrecion = namedtuple("ResultadoConcrecion", "orden bitacora consumos asientos activados sin_reparar")
_PlanDeConcrecion = namedtuple("_PlanDeConcrecion", "orden invernadero equipos resultados reservas usados agregados fecha trabajo responsables")


@dataclass
class DatosDeConcrecion:
    """Lo que el formulario de concretar manda (IOT-CNC-MNT, paso 3): se guarda tal cual llegó y lo valida el servicio. ``resultados = {equipo_id: "funcionando" | "sin_reparar"}``, ``usados = {reserva_id:
    cantidad}`` y ``agregados = [(insumo_invernadero_id, cantidad)]``. ``estados_vistos = {equipo_id: estado}`` es el estado de cada equipo que mostró el resumen: SOLO se compara con el de ahora (extensión 7b);
    ``None`` es «no vino» y no se compara."""

    fecha: object = None
    trabajo: object = ""
    resultados: dict = field(default_factory=dict)
    usados: dict = field(default_factory=dict)
    agregados: list = field(default_factory=list)
    estados_vistos: object = None

    @classmethod
    def desde_post(cls, post):
        """Arma los datos de un formulario (``QueryDict``). ``resultado_<id>`` y ``estado_<id>`` por equipo; ``reserva`` y ``usado``, y ``agregado_insumo`` y ``agregado_cantidad``, son listas paralelas: si no tienen el
        mismo largo, la que falta se completa con vacío (``zip_longest``), así la fila a medias llega al servicio, que la rechaza con su código (nunca un ``IndexError``). Una fila de agregado sin repuesto ni
        cantidad se ignora. Una clave ``resultado_xyz`` que no es un número se ignora (el equipo real queda sin resultado)."""
        resultados, vistos = {}, {}
        for clave in post:
            for prefijo, destino in (("resultado_", resultados), ("estado_", vistos)):
                if clave.startswith(prefijo):
                    equipo_id = _como_entero(clave[len(prefijo) :])
                    if equipo_id is not None:
                        destino[equipo_id] = post.get(clave, "")
        usados = dict(zip_longest(post.getlist("reserva"), post.getlist("usado"), fillvalue=""))
        agregados = [(i, c) for i, c in zip_longest(post.getlist("agregado_insumo"), post.getlist("agregado_cantidad"), fillvalue="") if str(i).strip() or str(c).strip()]
        return cls(
            fecha=post.get("fecha", ""),
            trabajo=post.get("trabajo", ""),
            resultados=resultados,
            usados=usados,
            agregados=agregados,
            estados_vistos=vistos or None,
        )


def _cantidad_valida(valor, unidad, minimo_exclusivo=False):
    """``valor`` como ``Decimal`` finito, 0 o más (mayor que 0 si ``minimo_exclusivo``), con los decimales de la unidad y sin pasar de ``CANTIDAD_MAXIMA``; o ``None``. Nunca lanza."""
    cantidad = _como_cantidad(valor)
    if cantidad is None or cantidad < 0 or (minimo_exclusivo and cantidad == 0) or cantidad > CANTIDAD_MAXIMA:
        return None
    try:
        return validar_cantidad(cantidad, unidad)
    except (ValidationError, InvalidOperation, ValueError):
        return None


def _equipos_de_la_orden(orden):
    """Los equipos de la orden como ``NodoCentral``, ``Sensor`` o ``Actuador`` (con su sector y su tipo), por ``id``. Tres consultas, una por clase."""
    ids = list(MantenimientoTecnico.hardware.through.objects.filter(mantenimientotecnico_id=orden.pk).values_list("hardware_id", flat=True))
    equipos = [*NodoCentral.objects.filter(pk__in=ids), *Sensor.objects.filter(pk__in=ids).select_related("sector"), *Actuador.objects.filter(pk__in=ids).select_related("sector", "tipo_actuador")]
    return sorted(equipos, key=lambda e: e.pk)


def _responsables_del_iot(invernadero):
    """D-111 punto 14: el responsable del IoT del invernadero, que es el Agrónomo si su cuenta está activa y, si no, cada Gerente activo (los mismos destinatarios que la alerta «comando fallido»)."""
    agronomo = invernadero.agronomo
    if agronomo is not None and agronomo.is_active:
        return [agronomo]
    return list(Gerente.objects.filter(is_active=True).order_by("pk"))


def _motivo_de_no_concretar(orden):
    """Extensión 1a: por qué la orden ya no está a cargo del Técnico (sin datos de la orden: solo el estado)."""
    if orden.estado_orden == OrdenTrabajo.Estado.CONCRETADA:
        return "ya se concretó"
    return f"se canceló («{orden.motivo_cancelacion}»)"


def _orden_a_concretar(actor, orden_id, *, de_otro_es_404):
    """La orden de ``actor`` para concretar. Otro rol o cuenta inactiva, ``PermissionDenied``; orden inexistente, ``Http404``. Una orden de OTRO Técnico: ``Http404`` al abrir (``de_otro_es_404``: nunca fue suya) y
    ``orden_de_otro`` (extensión 1a: «se le asignó a otro Técnico», sin datos de la orden) al resumir y confirmar (se la reasignaron con el formulario abierto). Una que no está «a realizar»: ``orden_no_pendiente``."""
    if actor is None or not actor.is_active or rol_de(actor) != Usuario.Rol.TECNICO:
        raise PermissionDenied("Solo el Técnico asignado concreta una orden de mantenimiento.")
    orden = MantenimientoTecnico.objects.select_related("invernadero__agronomo", "tecnico").filter(pk=orden_id).first()
    if orden is None:
        raise Http404("No existe esa orden de mantenimiento.")
    if orden.tecnico_id != actor.pk:
        if de_otro_es_404:
            raise Http404("No existe esa orden de mantenimiento.")
        raise _error_general("Esta orden ya no está a tu cargo para concretar: se le asignó a otro Técnico.", "orden_de_otro")
    if orden.estado_orden != A_REALIZAR:
        raise _error_general(f"Esta orden ya no está a tu cargo para concretar: {_motivo_de_no_concretar(orden)}.", "orden_no_pendiente")
    return orden


def _verificar_concrecion(actor, orden_id, datos, *, de_otro_es_404=False):
    """TODAS las verificaciones de IOT-CNC-MNT, en el orden del caso de uso. Lee sin bloquear: sirve antes de bloquear (rechazo pronto y saber qué bloquear: el resumen) y se repite después (7b). No escribe.
    Lanza ``PermissionDenied``, ``Http404``, un error general (``orden_no_pendiente``, ``orden_de_otro``, ``ordenes_cambiaron``, ``equipos_cambiaron``) o los errores de campo, todos juntos."""
    orden = _orden_a_concretar(actor, orden_id, de_otro_es_404=de_otro_es_404)
    hoy = stock.hoy()
    equipos = _equipos_de_la_orden(orden)
    reservas = list(ReservaInsumo.objects.filter(orden_id=orden.pk, estado=ReservaInsumo.Estado.ACTIVA).select_related("insumo_invernadero__insumo").order_by("pk"))
    # Lo que no cierra con la orden de ahora no es un error de un campo: hay que volver a empezar (7b).
    usados = {}
    for clave, valor in (datos.usados or {}).items():
        reserva_id = _como_entero(clave)
        if reserva_id is None or reserva_id in usados:
            usados = None
            break
        usados[reserva_id] = valor
    if usados is None or set(usados) != {r.pk for r in reservas}:
        raise _error_general("Los repuestos reservados de la orden cambiaron mientras confirmabas. Revisá el resumen y volvé a confirmar.", "ordenes_cambiaron")
    vistos = {_como_entero(k): v for k, v in (datos.estados_vistos or {}).items()}
    cambiados = [_identificador(e) for e in equipos if e.pk in vistos and str(vistos[e.pk]) != e.estado_hardware]
    if cambiados:
        raise _error_general(f"Mientras confirmabas cambió el estado de {', '.join(cambiados)}. Revisá el resumen y volvé a confirmar.", "equipos_cambiaron")
    errores = _Errores()
    fecha = _como_fecha(datos.fecha)
    if fecha is None or fecha < orden.fecha_creacion_orden or fecha > hoy:
        errores.sumar("fecha", f"Indicá cuándo hiciste el trabajo: desde el {orden.fecha_creacion_orden:%d/%m/%Y} hasta hoy.", "fecha_invalida")
        fecha = None
    trabajo = (datos.trabajo or "").strip()
    if not trabajo:
        errores.sumar("trabajo", "Describí el trabajo realizado.", "trabajo_obligatorio")
    elif len(trabajo) > LARGO_DEL_TRABAJO:
        errores.sumar("trabajo", f"El trabajo realizado no puede pasar de {LARGO_DEL_TRABAJO} caracteres.", "trabajo_largo")
    resultados = _verificar_resultados(equipos, datos.resultados, errores)
    usados_validos = _verificar_usados(reservas, usados, errores)
    agregados = _verificar_agregados(orden, reservas, datos.agregados, errores)
    _verificar_sin_stock(reservas, usados_validos, agregados, errores)
    errores.lanzar()
    return _PlanDeConcrecion(orden, orden.invernadero, equipos, resultados, reservas, usados_validos, agregados, fecha, trabajo, _responsables_del_iot(orden.invernadero))


def _verificar_resultados(equipos, crudos, errores):
    """Regla 4 y extensión 5c: un resultado válido por cada equipo de la orden (ni uno menos ni uno de más), y un actuador «activo» que no se pudo reparar no puede tener un comando pendiente. Devuelve ``{equipo_id: resultado}``."""
    resultados, invalido = {}, False
    for clave, valor in (crudos or {}).items():
        equipo_id = _como_entero(clave)
        if equipo_id is None or equipo_id in resultados or not isinstance(valor, str) or valor not in TEXTO_DEL_RESULTADO:
            invalido = True
        else:
            resultados[equipo_id] = valor
    if invalido or set(resultados) != {e.pk for e in equipos}:
        errores.sumar("resultados", "Indicá cómo quedó cada equipo.", "resultado_incompleto")
        return {}
    candidatos = [e for e in equipos if resultados[e.pk] == SIN_REPARAR and e.clase == Hardware.Clase.ACTUADOR and e.estado_hardware == Hardware.Estado.ACTIVO]
    pendientes = set(Comando.objects.filter(actuador_id__in=[e.pk for e in candidatos], estado_comando=Comando.Estado.PENDIENTE).values_list("actuador_id", flat=True)) if candidatos else set()
    for equipo in candidatos:
        if equipo.pk in pendientes:
            errores.sumar("resultados", f"{_identificador(equipo)} tiene un comando pendiente: esperá su resultado (lo puede cancelar el Agrónomo) antes de dejarlo fuera de servicio.", "comando_pendiente")
    return resultados


def _verificar_usados(reservas, usados, errores):
    """Regla 5: la cantidad usada de cada repuesto reservado es 0 o más (puede pasar lo reservado), con los decimales de su unidad. Devuelve ``{reserva_id: Decimal}`` de los válidos."""
    validos = {}
    for reserva in reservas:
        insumo = reserva.insumo_invernadero.insumo
        cantidad = _cantidad_valida(usados.get(reserva.pk), insumo.unidad_medida_insumo)
        if cantidad is None:
            errores.sumar("usados", f"{insumo.nombre_insumo}: indicá la cantidad usada (0 o más, con los decimales que admite su unidad).", "cantidad_invalida")
        else:
            validos[reserva.pk] = cantidad
    return validos


def _verificar_agregados(orden, reservas, crudos, errores):
    """Regla 5: los repuestos no reservados de «Repuestos de hardware», habilitados y activos en el invernadero, cada uno una vez (y que no esté ya reservado), con una cantidad mayor que 0. Devuelve ``[(existencia, Decimal)]``."""
    filas = [(_como_entero(insumo), cantidad) for insumo, cantidad in crudos or []]
    existencias = {
        e.pk: e
        for e in InsumoInvernadero.objects.select_related("insumo").filter(
            pk__in=[i for i, _ in filas if i is not None],
            invernadero_id=orden.invernadero_id,
            estado_insumo_invernadero=InsumoInvernadero.Estado.ACTIVO,
            insumo__estado_insumo=Insumo.Estado.ACTIVO,
            insumo__tipo_insumo__codigo=REPUESTOS_DE_HARDWARE,
        )
    }
    reservados = {r.insumo_invernadero_id for r in reservas}
    validos, vistos = [], set()
    for insumo_id, cantidad in filas:
        existencia = existencias.get(insumo_id)
        if existencia is None:
            errores.sumar("agregados", "Elegí un repuesto de «Repuestos de hardware» habilitado en este invernadero.", "repuesto_invalido")
            continue
        nombre = existencia.insumo.nombre_insumo
        if insumo_id in vistos or insumo_id in reservados:
            errores.sumar("agregados", f"{nombre} está repetido o ya está reservado en la orden: declaralo una sola vez.", "repuesto_repetido")
            continue
        vistos.add(insumo_id)
        valida = _cantidad_valida(cantidad, existencia.insumo.unidad_medida_insumo, minimo_exclusivo=True)
        if valida is None:
            errores.sumar("agregados", f"{nombre}: indicá una cantidad mayor que cero, con los decimales que admite su unidad.", "cantidad_invalida")
            continue
        validos.append((existencia, valida))
    return validos


def _verificar_sin_stock(reservas, usados, agregados, errores):
    """Corrección de la 5b (decisión del estudiante, 29/11/2026): el faltante no impide concretar, salvo que el repuesto NUNCA haya tenido un lote (no hay de dónde descontar: ``registrar_consumo_de_orden`` lo
    rechazaría con un error que no es de la persona). Lo usado (mayor que 0) de un repuesto reservado se rechaza en «usados»; un agregado, en «agregados»."""
    a_descontar = [(r.insumo_invernadero, "usados") for r in reservas if usados.get(r.pk, 0) > 0] + [(e, "agregados") for e, _ in agregados]
    if not a_descontar:
        return
    con_lotes = set(LoteInsumo.objects.filter(insumo_invernadero_id__in=[e.pk for e, _ in a_descontar], es_faltante_sin_lote=False).values_list("insumo_invernadero_id", flat=True))
    for existencia, campo in a_descontar:
        if existencia.pk not in con_lotes:
            errores.sumar(
                campo,
                f"{existencia.insumo.nombre_insumo} nunca tuvo stock registrado en este invernadero: pedile al Agrónomo que registre su ingreso, o quitalo de la lista y anotalo en el trabajo realizado.",
                "repuesto_sin_stock_registrado",
            )


# ---- las lecturas ----


def datos_para_concretar(actor, orden_id):
    """Pasos 1 y 2 de IOT-CNC-MNT: lo que necesita el formulario. Solo lectura. Otro rol o cuenta inactiva, ``PermissionDenied``; una orden que nunca fue de este Técnico o que no existe, ``Http404``; una que ya no está
    «a realizar», el mensaje de la extensión 1a. ``agregables`` son los repuestos habilitados y activos de «Repuestos de hardware» que no están reservados en la orden y que tienen al menos un lote (corrección de la
    5b); ``propuesta`` es la fecha de hoy y, de cada repuesto reservado, lo reservado como usado."""
    orden = _orden_a_concretar(actor, orden_id, de_otro_es_404=True)
    hoy = stock.hoy()
    reservas = list(ReservaInsumo.objects.filter(orden_id=orden.pk, estado=ReservaInsumo.Estado.ACTIVA).select_related("insumo_invernadero__insumo").order_by("pk"))
    habilitados = _repuestos_habilitados(orden.invernadero_id, hoy)
    reservados = {r.insumo_invernadero_id for r in reservas}
    con_lotes = set(LoteInsumo.objects.filter(insumo_invernadero_id__in=[f.insumo_invernadero.pk for f in habilitados], es_faltante_sin_lote=False).values_list("insumo_invernadero_id", flat=True))
    return DatosParaConcretar(
        orden=orden,
        equipos=_ordenar_filas([_fila_de_equipo(e) for e in _equipos_de_la_orden(orden)]),
        reservas=reservas,
        agregables=[f for f in habilitados if f.insumo_invernadero.pk not in reservados and f.insumo_invernadero.pk in con_lotes],
        hoy=hoy,
        fecha_minima=orden.fecha_creacion_orden,
        propuesta=PropuestaDeConcrecion(hoy, {r.pk: r.cantidad_reservada for r in reservas}),
    )


def _faltante(existencia, usado, fecha):
    """Lo que el stock registrado no cubre de ``usado``, a la fecha del hecho (FEFO)."""
    return stock.proponer_lotes_fefo(existencia.pk, usado, fecha).resto if usado > 0 else Decimal("0")


def _lineas_de_uso(plan):
    """Por repuesto, lo reservado, lo usado, lo que vuelve al stock y el faltante (lo que los lotes no cubren: irá al faltante sin lote, extensión 5b). Los reservados primero y después los agregados."""
    lineas = []
    for reserva in plan.reservas:
        usado, existencia = plan.usados[reserva.pk], reserva.insumo_invernadero
        devuelto = reserva.cantidad_reservada - min(usado, reserva.cantidad_reservada)
        lineas.append(LineaDeUso(existencia, existencia.insumo.nombre_insumo, existencia.insumo.unidad_medida_insumo, reserva.cantidad_reservada, usado, devuelto, _faltante(existencia, usado, plan.fecha)))
    for existencia, usado in plan.agregados:
        lineas.append(LineaDeUso(existencia, existencia.insumo.nombre_insumo, existencia.insumo.unidad_medida_insumo, Decimal("0"), usado, Decimal("0"), _faltante(existencia, usado, plan.fecha)))
    return lineas


def resumir_concrecion(actor, orden_id, datos):
    """Paso 5 de IOT-CNC-MNT: las mismas validaciones que ``concretar_mantenimiento`` (reglas 2 a 5, 5c y 7b), sin bloquear ni escribir, con los errores juntos (UI-06). Devuelve ``ResumenDeConcrecion``: los equipos
    que vuelven a funcionar (``activados``: estaban fuera de servicio), los que siguen activos, los que quedan fuera de servicio (``sin_reparar``), el nodo aparte (no cambia de estado), cada repuesto con lo usado,
    lo devuelto y el faltante, y los avisos (extensión 5b)."""
    plan = _verificar_concrecion(actor, orden_id, datos)
    lineas = _lineas_de_uso(plan)
    por_equipo = [(e, plan.resultados[e.pk]) for e in plan.equipos if e.clase != Hardware.Clase.NODO]
    avisos = [
        f"El stock registrado de {linea.nombre} no alcanza: quedará un faltante de {numero_legible(linea.faltante)}. Avisale al Agrónomo para que ajuste el stock."
        for linea in lineas
        if linea.faltante > 0
    ]
    return ResumenDeConcrecion(
        orden=plan.orden,
        fecha=plan.fecha,
        trabajo=plan.trabajo,
        activados=[e for e, r in por_equipo if r == FUNCIONANDO and e.estado_hardware == Hardware.Estado.FUERA_DE_SERVICIO],
        siguen_activos=[e for e, r in por_equipo if r == FUNCIONANDO and e.estado_hardware == Hardware.Estado.ACTIVO],
        sin_reparar=[e for e, r in por_equipo if r == SIN_REPARAR and e.estado_hardware != Hardware.Estado.INACTIVO],
        nodo=next((e for e in plan.equipos if e.clase == Hardware.Clase.NODO), None),
        repuestos=lineas,
        avisos=avisos,
        responsables=plan.responsables,
    )


# ---- concretar ----


def _bloquear_para_concretar(actor, previo):
    """El orden de bloqueo de la concreción (arriba), hasta la orden y sus reservas. ``previo`` es lo verificado sin bloquear."""
    orden = previo.orden
    list(Usuario.objects.select_for_update(no_key=True).filter(pk__in={actor.pk, orden.tecnico_id, *(r.pk for r in previo.responsables)}).order_by("pk"))
    _actor_sigue_activo(actor)
    api_alertas.bloquear_invernadero_para_alertas(orden.invernadero_id)
    list(SistemaIoT.objects.select_for_update(no_key=True).filter(pk__in={e.sistema_id for e in previo.equipos}).order_by("pk"))
    list(Hardware.objects.select_for_update(no_key=True).filter(pk__in=[e.pk for e in previo.equipos]).order_by("pk"))
    existencia_ids = sorted({r.insumo_invernadero_id for r in previo.reservas} | {e.pk for e, _ in previo.agregados})
    _bloquear_repuestos(existencia_ids)
    if existencia_ids:
        list(LoteInsumo.objects.select_for_update(no_key=True).filter(insumo_invernadero_id__in=existencia_ids).order_by("insumo_invernadero_id", "pk"))
    list(OrdenTrabajo.objects.select_for_update(no_key=True).filter(pk=orden.pk))
    list(ReservaInsumo.objects.select_for_update(no_key=True).filter(orden_id=orden.pk).order_by("pk"))


def concretar_mantenimiento(actor, orden_id, datos):
    """IOT-CNC-MNT completo: concreta una orden de mantenimiento (manual o automática) y devuelve ``ResultadoConcrecion``.

    - Antes de bloquear y de nuevo después (extensión 7b): ``_verificar_concrecion`` (reglas 1 a 5, extensiones 1a, 5a, 5c y la corrección de la 5b). Después de bloquear se verifica también que ``actor`` siga activo.
    - Postcondición a: la orden «concretada», con la fecha de resolución de hoy. b: el registro de bitácora «Mantenimiento técnico» (R056). c: «funcionando» y «fuera de servicio» pasa a «activo» y se resuelven sus alertas de
      falla (``pasar_a_activo``); d: «sin reparar» y «activo» pasa a «fuera de servicio» (el nodo y un equipo dado de baja no cambian). e: un consumo de la orden por repuesto usado. f: cada reserva se cierra. h: se reevalúan
      las alertas de stock. i: aviso al responsable del IoT. g: un asiento por consumo, AL FINAL (el ejercicio se bloquea último; ``contabilidad_no_iniciada`` no se atrapa: extensión 7a). j y D-36: UN registro ``concrecion_mantenimiento``."""
    pronto = _verificar_concrecion(actor, orden_id, datos)
    with transaction.atomic():
        _bloquear_para_concretar(actor, pronto)
        plan = _verificar_concrecion(actor, orden_id, datos)  # extensión 7b: todo de nuevo, con lo bloqueado
        if {r.pk for r in plan.responsables} != {r.pk for r in pronto.responsables}:
            raise _error_general("Mientras confirmabas cambió quién recibe el aviso de la orden. Revisá el resumen y volvé a confirmar.", "cambio_simultaneo")
        return _escribir_concrecion(actor, plan)


def _cambiar_estados(plan):
    """Postcondiciones c y d: «funcionando» y «fuera de servicio» pasa a «activo» (y resuelve sus alertas de falla); «sin reparar» y «activo» pasa a «fuera de servicio». El nodo y un equipo dado de baja no cambian.
    Devuelve ``(equipos que cambiaron, sus estados de antes, sus estados de después, alertas resueltas)``."""
    cambiaron, antes, despues, alertas = [], [], [], []
    for equipo in plan.equipos:
        resultado, estado = plan.resultados[equipo.pk], equipo.estado_hardware
        if equipo.clase == Hardware.Clase.NODO or estado == Hardware.Estado.INACTIVO:
            continue
        if resultado == FUNCIONANDO and estado == Hardware.Estado.FUERA_DE_SERVICIO:
            alertas += [a for a in servicio_de_hardware.pasar_a_activo(plan.invernadero.pk, equipo) if a is not None]
            nuevo = Hardware.Estado.ACTIVO
        elif resultado == SIN_REPARAR and estado == Hardware.Estado.ACTIVO:
            equipo.estado_hardware = Hardware.Estado.FUERA_DE_SERVICIO
            equipo.save(update_fields=["estado_hardware"])
            nuevo = Hardware.Estado.FUERA_DE_SERVICIO
        else:
            continue
        cambiaron.append(equipo)
        antes.append(f"{_identificador(equipo)}: {Hardware.Estado(estado).label}")
        despues.append(f"{_identificador(equipo)}: {nuevo.label}")
    return cambiaron, antes, despues, alertas


def _escribir_concrecion(actor, plan):
    """Pasos 4 a 11 de IOT-CNC-MNT (arriba), con todo bloqueado y verificado."""
    hoy = stock.hoy()
    orden, invernadero = plan.orden, plan.invernadero
    cambiaron, antes, despues, alertas = _cambiar_estados(plan)
    funcionando = [e for e in plan.equipos if plan.resultados[e.pk] == FUNCIONANDO]
    sin_reparar = [e for e in plan.equipos if plan.resultados[e.pk] == SIN_REPARAR]
    # La orden y su registro de bitácora (R056).
    partes = [f"{orden.codigo} · {orden.get_tipo_mantenimiento_display()}: {plan.trabajo}."]
    if funcionando:
        partes.append(f"Funcionando: {', '.join(_identificador(e) for e in funcionando)}.")
    if sin_reparar:
        partes.append(f"Sin reparar: {', '.join(_identificador(e) for e in sin_reparar)}.")
    bitacora = Bitacora.objects.create(
        invernadero=invernadero,
        responsable=actor,
        fecha_bitacora=plan.fecha,
        hora_bitacora=timezone.localtime().time(),
        tipo_evento=Bitacora.TipoEvento.MANTENIMIENTO,
        descripcion_evento=_recortar(" ".join(partes), Bitacora._meta.get_field("descripcion_evento").max_length),
    )
    bitacora.sectores.set({e.sector_id for e in plan.equipos if getattr(e, "sector_id", None)})
    orden.estado_orden = OrdenTrabajo.Estado.CONCRETADA
    orden.fecha_resolucion_orden = hoy
    orden.registro_bitacora = bitacora
    orden.save(update_fields=["estado_orden", "fecha_resolucion_orden", "registro_bitacora"])
    # Los repuestos: un consumo por cada uno con cantidad usada mayor que 0 y el cierre de cada reserva (el exceso va en el consumo, D-68 punto 2).
    consumos, textos_de_uso, tocados = [], [], []
    for reserva in plan.reservas:
        usado, existencia = plan.usados[reserva.pk], reserva.insumo_invernadero
        utilizada = min(usado, reserva.cantidad_reservada)
        devuelta = reserva.cantidad_reservada - utilizada
        if usado > 0:
            consumos.append(consumos_de_produccion.registrar_consumo_de_orden(orden, existencia, usado, plan.fecha, actor).consumo)
        consumos_de_produccion.cerrar_reserva(reserva, utilizada, devuelta)
        unidad = existencia.insumo.unidad_medida_insumo
        textos_de_uso.append(f"{existencia.insumo.nombre_insumo}: usado {numero_legible(usado)} {unidad}, devuelto {numero_legible(devuelta)} {unidad}")
        tocados.append(existencia)
    for existencia, usado in plan.agregados:
        consumos.append(consumos_de_produccion.registrar_consumo_de_orden(orden, existencia, usado, plan.fecha, actor).consumo)
        textos_de_uso.append(f"{existencia.insumo.nombre_insumo}: usado {numero_legible(usado)} {existencia.insumo.unidad_medida_insumo} (sin reserva)")
        tocados.append(existencia)
    # Las alertas de stock, ANTES de los asientos: vuelven a bloquear el invernadero y nada puede bloquearse después del ejercicio.
    alertas_creadas = []
    for existencia in tocados:
        reevaluacion = alertas_de_stock.reevaluar_alertas_del_insumo(existencia.pk)
        alertas += reevaluacion.resueltas
        alertas_creadas += reevaluacion.creadas
    # El aviso al responsable del IoT (D-111 punto 14).
    detalle = f"{actor.get_full_name() or actor.email}: {plan.trabajo}"
    visibles = [e for e in sin_reparar if e.estado_hardware != Hardware.Estado.INACTIVO]
    if visibles:
        detalle += f" {', '.join(_identificador(e) for e in visibles)} no se pudieron reparar: dalos de baja desde su ficha o planificá un reemplazo."
    notificaciones.notificar_a_varios(plan.responsables, _recortar(f"Se concretó la orden {orden.codigo}", LARGO_DEL_TITULO), _recortar(detalle, LARGO_DEL_AVISO), excluir=actor)
    # Los asientos, ÚLTIMOS: el ejercicio es lo último que se bloquea (patrón de asientos, sección 2).
    asientos = [a for a in (asentar_consumo_de_mantenimiento(actor, consumo, plan.fecha) for consumo in consumos) if a is not None]
    datos = {
        "fecha_del_trabajo": f"{plan.fecha:%d/%m/%Y}",
        "trabajo_realizado": plan.trabajo,
        "equipos_funcionando": [referencia(e) for e in funcionando],
        "equipos_sin_reparar": [referencia(e) for e in sin_reparar],
        "repuestos_usados": textos_de_uso,
    }
    if alertas:
        datos["alertas_resueltas"] = [referencia(a) for a in alertas]
    cambios = {
        "estado": {"antes": A_REALIZAR, "despues": OrdenTrabajo.Estado.CONCRETADA.value},
        "fecha_resolucion_orden": {"antes": None, "despues": f"{hoy:%d/%m/%Y}"},
    }
    if cambiaron:
        cambios["estado_hardware"] = {"antes": antes, "despues": despues}
    RegistroAuditoria.objects.registrar(
        usuario=actor,
        accion=RegistroAuditoria.Accion.CONCRECION_MANTENIMIENTO,
        afectados=[orden, bitacora, *consumos, *plan.reservas, *cambiaron, *alertas, *alertas_creadas, *asientos],
        detalle={"cambios": cambios, "datos": datos},
    )
    return ResultadoConcrecion(
        orden=orden,
        bitacora=bitacora,
        consumos=consumos,
        asientos=asientos,
        activados=[e for e in cambiaron if e.estado_hardware == Hardware.Estado.ACTIVO],
        sin_reparar=[e for e in cambiaron if e.estado_hardware == Hardware.Estado.FUERA_DE_SERVICIO],
    )
