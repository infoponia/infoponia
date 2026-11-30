# Informe de ``estado_demo`` (DAT-02, paso 4; DAT-03 suma las escenas de la cámara y del pedido de Sur y corrige la pieza CON-04d): SOLO LECTURA. Dice, en castellano, qué fechas usa el guion de la defensa, qué escenas están
# listas, qué piezas del repo están y qué cuentas hay. No escribe nada, no imprime la contraseña ni el token del sistema IoT (solo si fue
# generado y cuándo) y no falla por lo que falte: cada cosa que no encuentra se informa como «no está lista».

import importlib
import inspect
from datetime import timedelta

from django.utils import timezone

from comercial.models import ReservaStock, Suministro
from compras.models import Pedido
from core.models import Usuario
from core.procesos import pasos_diarios
from inventario.models import InsumoInvernadero, LoteInsumo
from iot.models import SistemaIoT
from produccion import extensiones as extensiones_produccion
from produccion.models import Lote, StockCosechado


def _linea(lista, nombre, detalle):
    """«[lista] <nombre>: <detalle>» o «[falta] …»: una escena del guion."""
    return f"  [{'lista' if lista else 'falta'}] {nombre}: {detalle}"


def _lote(invernadero, variedad):
    return Lote.objects.filter(
        invernadero__nombre_invernadero=invernadero, siembra__variedad__nombre_variedad=variedad
    ).select_related("etapa__tipo_etapa").first()


def _escena_ln1():
    lote = _lote("Norte", "Criolla")
    if lote is None:
        return _linea(False, "LN-1", "no está cargado (sección 12)")
    libre = lote.cantidad_actual - extensiones_produccion.reservado_de_lotes([lote.pk])[lote.pk]
    en_maduracion = lote.etapa.tipo_etapa.codigo == "maduracion"
    return _linea(en_maduracion, "LN-1 (Lechuga Criolla, Norte)", f"{libre} plantas libres de {lote.cantidad_actual}, en {lote.etapa.tipo_etapa.codigo}")


def _escena_ln2():
    lote = _lote("Norte", "Morada")
    if lote is None:
        return _linea(False, "LN-2", "no está cargado (sección 12)")
    codigo = lote.etapa.tipo_etapa.codigo
    if codigo == "crecimiento":
        return _linea(True, "LN-2 (Lechuga Morada, Norte)", "en Crecimiento, lista para la transición a Maduración")
    return _linea(False, "LN-2 (Lechuga Morada, Norte)", f"ya está en {codigo}: la escena de la transición ya se hizo")


def _reservas_de(cuit):
    return list(
        ReservaStock.objects.filter(detalle_suministro__suministro__cliente__cuit_cliente=cuit)
        .order_by("fecha_entrega_reserva")
        .select_related("cosecha")
    )


def _suministro_existe(cuit):
    return Suministro.objects.filter(cliente__cuit_cliente=cuit).exists()


def _escena_s1(hoy):
    if not _suministro_existe("30714567809"):
        return _linea(False, "S-1", "no está pactado (sección 13)")
    reservas = _reservas_de("30714567809")
    if not reservas:
        return _linea(False, "S-1 (Súper Del Parque)", "sin reservas")
    primera = reservas[0]
    cosecha = primera.cosecha
    a_realizar = cosecha is not None and cosecha.estado_orden == "a_realizar"
    programada = f"{cosecha.fecha_programada_orden:%d/%m/%Y}" if cosecha is not None else "—"
    return _linea(a_realizar, "S-1 (Súper Del Parque)", f"{len(reservas)} períodos reservados; primera cosecha {'«a realizar»' if a_realizar else 'ya no está a realizar'}, programada para {programada}")


def _escena_s2():
    if not _suministro_existe("30711223300"):
        return _linea(False, "S-2", "no está pactado (sección 13)")
    reservas = _reservas_de("30711223300")
    if reservas:
        return _linea(False, "S-2 (Restaurante El Mensú)", f"ya tiene {len(reservas)} reserva(s): la pre-reserva en vivo ya corrió")
    return _linea(True, "S-2 (Restaurante El Mensú)", "sin reservas, lista para la pre-reserva del paso 40")


def _escena_iot():
    sistema = SistemaIoT.objects.filter(invernadero__nombre_invernadero="Norte").first()
    if sistema is None:
        return _linea(False, "Sistema IoT de Norte", "no está registrado (sección 14)")
    if sistema.token_generado_en is None:
        return _linea(True, "Sistema IoT de Norte", "sin token: generalo en la pantalla (IoT · Sistema IoT · Regenerar token)")
    generado = timezone.localtime(sistema.token_generado_en)
    # Nunca se muestra el valor ni su resumen: solo que existe y cuándo se generó.
    return _linea(True, "Sistema IoT de Norte", f"token generado el {generado:%d/%m/%Y %H:%M} (el valor no se muestra: regeneralo en la pantalla para usarlo en Node-RED)")


def _escena_solucion():
    existencia = InsumoInvernadero.objects.filter(
        invernadero__nombre_invernadero="Norte", insumo__nombre_insumo="Solución nutritiva A"
    ).first()
    if existencia is None:
        return _linea(False, "Solución nutritiva A (Norte)", "no está cargada (sección 7)")
    stock = sum(l.cantidad_disponible for l in LoteInsumo.objects.filter(insumo_invernadero=existencia))
    bajo = stock < existencia.cant_min_insumo
    return _linea(bajo, "Solución nutritiva A (Norte)", f"{_cantidad(stock)} contra un mínimo de {_cantidad(existencia.cant_min_insumo)}")


def _cantidad(valor):
    """Una cantidad sin ceros de más: 12.000 → «12»."""
    return format(valor.normalize(), "f")


def _escena_camara():
    """DAT-03, sección 15: la partida en cámara de LS-2 (Albahaca, Sur), lista para los pasos 20 y 25 mientras esté «disponible»."""
    partida = (
        StockCosechado.objects.filter(lote__invernadero__nombre_invernadero="Sur", lote__siembra__variedad__nombre_variedad="Genovesa")
        .order_by("pk")
        .first()
    )
    if partida is None:
        return _linea(False, "Partida en cámara (LS-2, Sur)", "no está cargada (sección 15)")
    if partida.estado_stock_cosechado != StockCosechado.Estado.DISPONIBLE:
        return _linea(False, "Partida en cámara (LS-2, Sur)", f"ya está {partida.get_estado_stock_cosechado_display().lower()}: la escena del paso 20 ya se hizo")
    return _linea(True, "Partida en cámara (LS-2, Sur)", f"{partida.cantidad_disponible_cosechado} plantas, vence el {partida.fecha_limite:%d/%m/%Y}")


def _escena_pedido_de_sur():
    """DAT-03, sección 16: el pedido de bandejas de Sur con su cotización, lista para los pasos 60 a 62 mientras siga «en cotización»."""
    pedido = (
        Pedido.objects.filter(
            detalles__insumo_invernadero__invernadero__nombre_invernadero="Sur", detalles__insumo_invernadero__insumo__nombre_insumo="Bandeja de cartón x 12"
        )
        .order_by("pk")
        .first()
    )
    if pedido is None:
        return _linea(False, "Pedido de bandejas de Sur", "no está cargado (sección 16)")
    if pedido.estado_pedido != Pedido.Estado.EN_COTIZACION:
        return _linea(False, "Pedido de bandejas de Sur", f"ya está {pedido.get_estado_pedido_display().lower()}: la escena de los pasos 60 a 62 ya se hizo")
    cotizaciones = pedido.cotizaciones.count()
    return _linea(cotizaciones > 0, "Pedido de bandejas de Sur", f"en cotización hasta el {pedido.fecha_limite_cotizaciones:%d/%m/%Y}, con {cotizaciones} cotización(es)")


def _paso_registrado(codigo):
    return any(paso.codigo == codigo for paso in pasos_diarios())


def _asiento_de_la_multa():
    """CON-04d: el asiento de la multa está si ``comercial.servicios.resoluciones`` llama a ``asientos_comerciales.asentar_multa_de_resolucion`` (el servicio
    que asienta la multa; DAT-03 corrigió el nombre: antes buscaba ``registrar_asiento_automatico``, que ``resoluciones`` no llama de forma directa)."""
    modulo = importlib.import_module("comercial.servicios.resoluciones")
    return "asentar_multa_de_resolucion" in inspect.getsource(modulo)


def _lote_existente():
    try:
        modulo = importlib.import_module("produccion.servicios.lotes_existentes")
    except ImportError:
        return False
    return hasattr(modulo, "registrar_lote_existente")


def armar_informe(hoy):
    """Las líneas del informe, en este orden: fechas, escenas, piezas y cuentas."""
    lineas = ["Fechas del guion:"]
    lineas += [
        f"  HOY: {hoy:%d/%m/%Y}",
        f"  HOY+1: {hoy + timedelta(days=1):%d/%m/%Y} (proceso diario con --fecha, paso 40: pre-reserva de S-2)",
        f"  HOY+2: {hoy + timedelta(days=2):%d/%m/%Y} (aviso de la partida en cámara, paso 20; vence el pedido de Sur y recordatorio de validez, pasos 60 y 61)",
        f"  HOY+3: {hoy + timedelta(days=3):%d/%m/%Y} (vence el lote de 3 l del fungicida)",
        f"  HOY+4: {hoy + timedelta(days=4):%d/%m/%Y} (el fungicida ya venció, paso 10; se cancela el pedido de Sur, paso 62)",
        f"  HOY+6: {hoy + timedelta(days=6):%d/%m/%Y} (vence la partida en cámara, paso 20)",
        f"  HOY+8: {hoy + timedelta(days=8):%d/%m/%Y} (primera entrega de S-2)",
        "  (HOY es el día de la carga; los HOY+N se cuentan desde ese día)",
        "Escenas:",
        _escena_ln1(),
        _escena_ln2(),
        _escena_s1(hoy),
        _escena_s2(),
        _escena_iot(),
        _escena_solucion(),
        _escena_camara(),
        _escena_pedido_de_sur(),
        "Piezas del repo:",
        f"  Lote existente (PRD-05): {'está' if _lote_existente() else 'no está'}",
        f"  Pedido automático (CMP-07): {'está' if _paso_registrado('generar_pedidos_automaticos') else 'no está'}",
        f"  Cobro de suministro (COM-08a): {'está' if _paso_registrado('vencer_pagos') else 'no está'}",
        "  Asiento de la multa (CON-04d): " + ("está" if _asiento_de_la_multa() else "no está (la resolución sí)"),
        "Cuentas:",
    ]
    cuentas = list(Usuario.objects.exclude(rol="").order_by("id"))
    lineas += [f"  {cuenta.get_rol_display()}: {cuenta.email}" for cuenta in cuentas] or ["  (ninguna: la carga todavía no se hizo)"]
    return lineas
