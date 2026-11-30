# Listas explícitas de `core/tests/test_autorizacion_general.py` (QA-03; D-NN-qa, punto 6). Cada ruta del proyecto declara sus roles con
# `@rol_requerido` o figura acá con su motivo; una ruta nueva sin ninguna de las dos hace fallar la prueba y obliga a decidir. Las claves son los
# nombres de ruta con su espacio de nombres (`core:inicio`). La prueba falla si una lista nombra una ruta que ya no existe o que sí declara roles.

# Rutas exentas del inicio de sesión (`login_not_required`): la persona todavía no tiene cuenta con sesión, o entra con un enlace o un token.
RUTAS_PUBLICAS = {
    # Sesión y recuperación de la cuenta (SEG-13, USR-INI-SES, USR-REC-CTR, USR-ACP-INV).
    "core:iniciar_sesion": "pantalla de inicio de sesión",
    "core:cerrar_sesion": "cierra la sesión; sin sesión no hay nada que cerrar y no debe fallar",
    "core:recuperar_contrasena": "pide el enlace de recuperación; la persona no puede iniciar sesión",
    "core:recuperacion_enviada": "aviso posterior al pedido de recuperación; sin sesión",
    "core:recuperacion_elegir": "elige la contraseña nueva; la protege el token del enlace validado antes",
    "core:recuperacion_enlace": "valida el enlace de recuperación (uidb64 y token) y redirige",
    "core:invitacion_elegir": "elige la contraseña de una cuenta invitada; la protege el token del enlace validado antes",
    "core:invitacion_enlace": "valida el enlace de invitación (uidb64 y token) y redirige",
    # Salud del servicio (QA-04; D-NN-qa punto 5): sin sesión, para que Render y quien la abra a mano no necesiten cuenta.
    "core:salud": "comprobación de salud de Render; sin sesión y sin tocar la base",
    "core:salud_base": "comprobación manual de la base (SELECT 1); sin sesión, no se carga en Render",
    # Portal del cliente (COM-DCD-FLT; D-65): decide un faltante sin cuenta, por el enlace que recibió por correo.
    "cliente:decision": "portal del cliente; el id del enlace está en la sesión y se vuelve a validar en cada pedido",
    "cliente:listo": "portal del cliente, pantalla de «listo»; usa el enlace de la sesión",
    "cliente:reenviar_acuse": "portal del cliente, reenvío del acuse (COM-06b); usa el enlace de la sesión",
    "cliente:entrada": "portal del cliente; valida el token del enlace y redirige a una URL sin el token",
    # Portal del proveedor (CMP-ENV-COT; D-88): cotiza sin cuenta, por el enlace que recibió por correo.
    "proveedor:enlace": "portal del proveedor; el id del enlace está en la sesión y se vuelve a validar en cada pedido",
    "proveedor:entrada": "portal del proveedor; valida el token del enlace y redirige a una URL sin el token",
    # API HTTPS del nodo central (IOT-03; D-70): sin sesión ni CSRF, la protege el token del nodo.
    "iot_api:lecturas": "API del nodo; autentica con el token del nodo (D-70)",
    "iot_api:estados": "API del nodo; autentica con el token del nodo (D-70)",
    "iot_api:modo": "API del nodo; autentica con el token del nodo (D-70)",
    "iot_api:anuncio": "API del nodo; autentica con el token del nodo (D-70)",
    "iot_api:comandos": "API del nodo; autentica con el token del nodo (D-70)",
    "iot_api:comando_resultado": "API del nodo; autentica con el token del nodo (D-70)",
    "iot_api:ruta_inexistente": "comodín de la API: responde 404 en JSON a cualquier otra ruta de /api/iot/v1/",
}

# Rutas con sesión que no declaran `roles_permitidos`: aceptan a cualquier cuenta con sesión, o controlan el rol adentro de la vista.
RUTAS_SIN_ROLES = {
    "core:inicio": "cualquier cuenta con sesión; muestra el panel del rol y el Administrador pasa a «Cuentas» (USR-INI-SES)",
    "core:elegir_contrasena": "cualquier cuenta con sesión; opera siempre sobre `request.user` y sin contraseña temporal vuelve al inicio (SEG-04)",
    "core:mi_perfil": "cualquier cuenta con sesión; muestra siempre los datos de `request.user` (USR-GST-PRF)",
    "core:cambiar_mi_contrasena": "cualquier cuenta con sesión; cambia solo la contraseña de `request.user` (USR-GST-PRF, regla 3)",
    "core:cambiar_mi_foto": "cualquier cuenta con sesión; cambia solo la foto de `request.user` (USR-GST-PRF, regla 5)",
    "core:quitar_mi_foto": "cualquier cuenta con sesión; quita solo la foto de `request.user` (USR-GST-PRF, regla 5)",
    "inventario:inicio": "redirige a `inventario:existencias`, que sí declara sus roles",
    "produccion:fuera_de_servicio": "controla adentro con `rol_de` (solo Agrónomo; responde 404 al resto, D-30): ver ROLES_DE_RUTAS_MANUALES",
}

# Rutas que controlan el rol adentro de la vista: la prueba (b) también las recorre. `roles` son los permitidos y `codigo` es el
# estado con que se rechaza a los demás (incluido el Administrador). Toda clave debe estar también en RUTAS_SIN_ROLES.
ROLES_DE_RUTAS_MANUALES = {
    "produccion:fuera_de_servicio": {
        "roles": ("agronomo",),
        "codigo": 404,
        "motivo": "«Poner fuera de servicio» (PROD-PNR-FDS): solo el Agrónomo; al Capataz y al Gerente no se les revela la ruta (D-30). "
        "`produccion/views_fuera_de_servicio.py`, `poner_fuera_de_servicio`.",
    },
}
