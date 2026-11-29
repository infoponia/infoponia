# UI-07 · Portal del cliente por partes, monto de la compra-venta y Monitoreo de IoT (D-109, tanda 3c)

Estado: hecha (pendiente de PR y revisión a mano) | App: core (toca plantillas de `comercial` e `iot`) | Rama: feature/ui-07-portal-compra-venta-e-iot | Ronda: —

Depende de: UI-02 (red de pantallas) y UI-06 (si se cruza con sus marcas `data-llevar-vista` en el portal). Si no están mergeadas,
frená.

Una tarea es un bloque funcional (D-44): se hace de corrido en una sesión y un PR. Aprobado el plan, no pidas permiso
paso por paso. Si algo que necesitás no está en «Leer», frená (L9).

**Esta tarea no cambia lo que el sistema hace.** Rige la regla de no romper de D-109 (punto 2). El portal del cliente es una
pantalla pública con token de un solo uso (D-65): no se cambia el token, la sesión del enlace, los nombres de campos ni las
validaciones del servidor. Mostrar u ocultar partes es solo de presentación; sin JavaScript el formulario queda exactamente como hoy.

## Hallazgos incluidos

| ID | Qué |
|---|---|
| UX-26 | Portal del cliente: las quejas y «Si no recibió…» se ven siempre, con «*» |
| UX-28 | Nueva compra-venta: «$ 0,00» y «—» mientras la ventana de confirmación dice el monto real |
| UX-13 | Monitoreo de IoT: una caja de ancho completo por variable con una tarjeta de un tercio; «Sin lecturas» repetido |

Detalle en `docs/revision_interfaz_2026-11-27.md`.

## Leer

- Decisiones: D-109 (puntos 2, 3, 9 y 10), D-65, D-29; las decisiones de IoT que cite la plantilla de Monitoreo para el panel
  (búscalas en `docs/decisiones/README.md` antes de tocarla, L5)
- Revisión: `docs/revision_interfaz_2026-11-27.md`, filas UX-13, UX-26 y UX-28
- Reglas: .claude/rules/interfaz.md (también «Validaciones e interacción HTMX (desde INV-02)»), .claude/rules/pruebas.md;
  patrones docs/patrones/verificacion_a_mano.md y docs/patrones/enlace_del_cliente.md
- Código: portal del cliente en `comercial/templates/comercial/cliente/` (`confirmacion.html`, `_confirmacion_bloques.html`, `base.html`)
  y su vista; Nueva compra-venta en `comercial/templates/comercial/contratos/` (`formulario.html`, `_cuerpo.html`, `_resumen.html`) y su
  vista; Monitoreo en `iot/templates/iot/monitoreo/_panel.html` (y la plantilla que lo incluye) con `iot/static/iot/css/iot.css`.
  Confirmá los nombres con Grep: pueden haber cambiado.

## Límites

- Crea modelos: ninguno. Migraciones: ninguna.
- Permitido fuera de `core`: esas plantillas y CSS; un script propio chico para el portal, si hace falta, cargado con `static_v`; las
  pruebas que afirmen lo que cambia.
- Dependencias nuevas: ninguna.
- Fuera de alcance: recalcular la compra-venta mientras se escribe (prohibido por la regla de INV-02).

## Pasos (en este orden; corré las pruebas del paso antes de seguir)

1. **Portal del cliente (UX-26).** Con JavaScript: «Quejas» se muestra solo con «Sí, la recibí pero tengo quejas», y «Si no recibió
   la entrega…» solo con «No recibí la entrega»; las partes ocultas no se envían como obligatorias (si el servidor ya las ignora según
   la opción, solo se ocultan; **no** se cambia la validación del servidor). Sin JavaScript, todo visible como hoy. Las partes ocultas
   usan `hidden`, para que los lectores de pantalla tampoco las lean.
   Pruebas: el HTML del servidor trae las tres partes (respaldo sin JavaScript); los envíos de hoy (conforme, con quejas y no recibida)
   siguen dando el mismo resultado.
2. **Monto de la compra-venta (UX-28, D-109 punto 10).** Mientras el monto no se calculó (el formulario cambió desde el último
   «Actualizar»), el resumen lateral y el subtotal de cada línea muestran «—» con la ayuda «Se calcula al tocar «Actualizar»», en vez
   de «$ 0,00». Cuando la vista calculó el monto, se ve el monto como hoy. **No se agrega ningún recálculo por escritura.**
   Pruebas: la pantalla sin calcular no dice «$ 0,00» en el monto estimado; después de «Actualizar», dice el monto.
3. **Monitoreo de IoT (UX-13).** Las tarjetas de sensor van en una grilla (`repeat(auto-fill, minmax(280px, 1fr))` o similar), agrupadas
   por variable con un rótulo, en lugar de una caja de ancho completo por variable. Si ningún sensor tiene lecturas, un solo estado vacío
   («Todavía no llegaron lecturas del nodo») en lugar de uno por sensor. No cambian los datos, los estados, los umbrales ni los
   gráficos. Grep de las clases y los `id` que usan el refresco automático cada 30 s y las pruebas de IoT: no se renombran.
   Pruebas: la pantalla sin lecturas trae un solo estado vacío; con lecturas trae una tarjeta por sensor con su estado.
4. Red de pantallas entera, comando de pruebas y M1 a M4.

## Hecho cuando

- El portal muestra solo lo que corresponde a la opción elegida, y sin JavaScript sigue como hoy.
- La compra-venta nunca muestra «$ 0,00» como monto sin calcular.
- Monitoreo usa el ancho de la pantalla y tiene un solo estado vacío.
- Comando de pruebas: python manage.py test --parallel --exclude-tag concurrencia --exclude-tag migracion

## Verificación a mano (la completa Claude Code al cerrar)

No hay migración. El recorrido por prueba (`test_recorrido_portal_y_compra_venta` y `test_recorrido_monitoreo_por_variable`) ya hace de punta a punta, con el cliente de Django, lo que el servidor entrega; **mostrar y ocultar las partes del portal es JavaScript y el ancho de la pantalla es de un navegador**: por eso esta revisión es para ver y sentir, no para descubrir reglas. Los pasos marcados «lo cubre una prueba» ya están verificados en lo que el servidor hace.

**Antes de empezar**

1. En la terminal con el entorno virtual activo: `python manage.py runserver` (no hay migración nueva). Para el portal, el correo tiene que salir por la consola: con `CORREO_CONSOLA=1` en tu `.env` los correos aparecen enteros en la terminal del `runserver` (con un correo real, en la casilla). Abrí `http://localhost:8000`.
2. **Cuentas** (las contraseñas las sabés; no están en el repo): un **Gerente**, un **Vendedor** con un invernadero activo, un **Transportista** con vehículo (para concretar la entrega del portal) y el **Agrónomo** del invernadero «Norte».
3. **Qué crear a mano para el portal** (los pasos 1 a 3 de «Antes de empezar» de la «Verificación a mano» de COM-06b; si ya tenés una entrega concretada con su enlace sin usar, alcanza con ella). En resumen: un **cliente** «Verdulería Norte» (persona jurídica, CUIT válido de ejemplo `30-71234567-8`) con **tu correo** y una dirección de envío activa; **dos suministros** de ese cliente con un detalle de la misma variedad (100 plantas por período, primera entrega hoy, plazo de pago de 15 días, plazo de entrega de 1 día, cantidad mínima 50); producto en la cámara (200 plantas por lo menos); y las dos entregas «a realizar» para hoy, con el Transportista asignado. Con el **Transportista**: «Mi ruta» › **Iniciar ruta** › «Concretar» (Llegaron 100, Recibió 100, «No usé envases») › **Confirmar entrega**. Por cada entrega llega **un correo** con el enlace: copiá el enlace de la terminal.
4. **Qué crear a mano para la compra-venta:** el **Vendedor** con un cliente activo con dirección de envío (el mismo «Verdulería Norte» sirve) y una variedad con stock para dentro de 3 días (por ejemplo, 100 plantas en Maduración o en la cámara).
5. **Qué crear a mano para Monitoreo:** el **sistema IoT** del invernadero «Norte» registrado (IoT › Sistema IoT) con un sensor de **temperatura** (`norte/sectorA/temperatura`), uno de **humedad** (`norte/sectorA/humedad`) y uno de **nivel de la solución** (`norte/tanque1/nivel`), y **sin** haber arrancado Node-RED todavía (el nodo sin comunicarse). Para el estado con lecturas, `docs/api/nodo/escenarios.md`, «Antes de empezar» y **escenario 1** («El nodo se conecta»: desplegar los flujos de Node-RED).
6. **Para mirar el ancho:** F12 › «Alternar barra de herramientas de dispositivos» (Ctrl+Mayús+M) › «Dimensiones: Responsivo» y poné **1366** × 768; después **360** × 740.

**Portal del cliente (UX-26)**

1. **Con JavaScript: solo lo que corresponde.** Abrí el enlace de la primera entrega en una **ventana privada** (sin sesión). *Tiene que verse:* la dirección cambia a `/cliente/enlace/` (sin el token); la entrega, el total y las tres opciones sin elegir; **ni «Quejas» ni el motivo de «No recibí» están a la vista**, y tampoco ningún «*». Elegí **«Sí, la recibí y estoy conforme»**: sigue sin aparecer nada. Elegí **«Sí, la recibí pero tengo quejas»**: aparece solo «Quejas · una por tipo» (con «Estado de la mercadería» y «Otro»; «Retraso» solo si llegó con retraso). Elegí **«No recibí la entrega»**: desaparece «Quejas» y aparece solo el motivo («Cuéntenos qué pasó», con «*»). Volvé a «con quejas»: vuelve «Quejas». Al cambiar de opción, la pantalla **no salta** ni te saca el foco de la opción elegida, y no aparece ningún error. *Lo cubre una prueba (el servidor):* `test_ui07_cada_data_parte_coincide_con_el_value_de_su_radio`; lo que se ve con JavaScript no lo cubre ninguna prueba.
2. **Responder «con quejas» hasta el final** (navegador real). En la misma ventana privada: «con quejas», marcá «Estado de la mercadería» con el producto y el motivo «Llegó con las hojas golpeadas.», y «Otro» con el producto y el motivo «Faltó el remito.». **Revisar y enviar**: el resumen «presenta 2 quejas» con la advertencia de que el enlace no podrá volver a usarse. **Cambiar la respuesta**: vuelve el formulario con las dos quejas marcadas y **solo «Quejas» a la vista** (el motivo de «No recibí» sigue oculto). **Revisar y enviar** y **Enviar respuesta**. *Tiene que verse:* «Gracias. Recibimos su respuesta.» con los dos números `SR-…`; llega el acuse por correo (en la terminal); en la ficha del suministro la entrega figura «Confirmada» con dos quejas «Pendiente de revisión». Si aparece «Prohibido (403)», «Verificación CSRF fallida» o un error en la consola (F12), avisá: lo más probable es un encabezado que el cliente de Django no ve. *Lo cubre una prueba (el servidor):* `test_ui07_con_quejas_y_no_recibi_registran_como_antes`, el recorrido (pasos 1 a 6).
3. **El error sigue funcionando.** Con el enlace de la segunda entrega: «con quejas», marcá «Otro», el producto y **dejá el motivo vacío**; **Revisar y enviar**. *Tiene que verse:* el error «El motivo es obligatorio para este tipo de queja.» junto al campo, la vista llevada al error, lo que habías elegido todavía marcado, y **«Quejas» a la vista** (la opción «con quejas» sigue elegida tras recargar la página). No se registró nada.
4. **«No recibí» hasta el final.** En esa pantalla: «No recibí la entrega», motivo «No llegó nada a la sucursal.», **Revisar y enviar** (el resumen dice que no recibió y que la entrega no quedará confirmada) y **Enviar respuesta**. *Tiene que verse:* «Gracias…» y que la entrega sigue «No confirmada» en la ficha del suministro; el Gerente tiene su alerta crítica. *Lo cubre una prueba:* `test_ui07_con_quejas_y_no_recibi_registran_como_antes`.
5. **Sin JavaScript** (obligatorio en esta tarea). Desactivá JavaScript (F12 › Ctrl+Mayús+P › «Disable JavaScript») y volvé a abrir un enlace nuevo (creá otra entrega concretada, o usá uno sin usar). *Tiene que verse, igual que antes de esta tarea:* **las tres opciones y las dos partes a la vez** («Quejas · una por tipo» con «Complete esta parte solo si recibió la entrega pero tiene quejas.», y «Si no recibió la entrega, cuéntenos qué pasó *»). Elegí una opción: **no** cambia nada en la pantalla. Completá solo la parte que corresponde («con quejas» y una queja con motivo; dejá vacío el motivo de «No recibí») y **Revisar y enviar**: pasa al resumen sin error (el servidor ignora la parte que no corresponde). Enviá hasta el final. Volvé a activar JavaScript. *Lo cubre una prueba:* `test_ui07_el_html_del_servidor_trae_las_tres_opciones_y_las_dos_partes`.
6. **Lector de pantalla (opcional).** Con Narrador (Win+Ctrl+Intro) en el formulario con JavaScript: con «conforme» elegido, el lector **no** lee «Quejas» ni «No recibí la entrega»; con «con quejas», lee «Quejas».

**Nueva compra-venta (UX-28)**

7. **Pantalla vacía.** Entrá con el **Vendedor** a «Comercial» › «Contratos» › **Nueva compra-venta**. *Tiene que verse:* en el resumen de la derecha, «Monto estimado» con **«—»** y debajo «Se calcula al tocar «Actualizar».»; **en ningún lugar «$ 0,00»**. *Lo cubre una prueba:* `test_ui07_la_pantalla_inicial_no_dice_cero_pesos`.
8. **Escribir cantidad y precio: sigue en «—».** Elegí el cliente «Verdulería Norte», **Fecha pactada** dentro de 3 días y **Envío a domicilio** con su dirección. En «3 · Variedades» elegí una variedad. En «Cantidad» escribí `30` y en «Precio unitario ($)» `1500,50`, **sin tocar nada más**. *Tiene que verse:* el subtotal del renglón sigue en «—», y «Monto estimado» sigue en «—» con «Se calcula al tocar «Actualizar».»; la pantalla **no se mueve ni muestra errores** mientras escribís (regla de INV-02). *Lo cubre una prueba:* `test_ui07_con_la_variedad_elegida_y_sin_cantidad_sigue_en_raya`.
9. **Tocar «Actualizar».** *Tiene que verse:* el subtotal del renglón `$ 45.015,00`, «Monto estimado» `$ 45.015,00`, y **desaparece** la ayuda «Se calcula…». Tocá **Revisar y registrar**: la ventana dice **el mismo monto**, `$ 45.015,00`. *Lo cubre una prueba:* `test_ui07_despues_de_actualizar_dice_el_monto`, el recorrido (pasos 4 y 5).
10. **Cantidad inválida.** Cambiá la cantidad por `treinta` y tocá **Actualizar**. *Tiene que verse:* el error «Ingresá un número entero de plantas.» en el renglón y el monto en «—» (no una suma ni un cero). *Lo cubre una prueba:* `test_ui07_una_cantidad_o_un_precio_invalidos_dejan_la_raya`.
11. **Límite conocido (mirá y decidí si te alcanza).** Con el monto calculado, cambiá la cantidad de `30` a `40` **sin** tocar «Actualizar»: el monto de la pantalla sigue en `$ 45.015,00` hasta que toques «Actualizar»; la ventana de **Revisar y registrar** siempre dice el monto real. Está anotado en `docs/temas_abiertos.md` (UI-07, punto 1).
12. **Dos renglones y la ayuda.** Tocá **Agregar variedad** y elegí otra variedad sin cantidad. *Tiene que verse:* «Monto estimado» en «—» (no la suma del primer renglón sola) y la ayuda **una sola vez**, en el resumen; el renglón nuevo muestra «—» en su subtotal, sin texto de ayuda a la vista. *Lo cubre una prueba:* `test_ui07_un_renglon_valido_y_otro_incompleto_no_muestran_una_suma_parcial`.
13. **Por rol.** El **Gerente** ve lo mismo (con «Vendedor responsable» arriba). El **Agrónomo**, al escribir la dirección `/comercial/contratos/compra-ventas/nueva/` a mano, ve «403». *Lo cubre una prueba:* el recorrido (`test_recorrido_por_rol_…`).
14. **Sin JavaScript** (opcional). Sin JavaScript, escribí cantidad y precio y tocá **Actualizar**: la página se recarga con el monto; antes de eso, «—».

**Monitoreo de IoT (UX-13)**

15. **Con el nodo sin comunicarse.** (Sin Node-RED arrancado.) Entrá con el **Agrónomo de «Norte»** a «IoT» › «Monitoreo», a **1366 px**. *Tiene que verse:* en «Sensores», **un solo** aviso azul «Todavía no llegaron lecturas del nodo.», y debajo las **tres variables en tarjetas con su rótulo** (Temperatura, Humedad, Nivel de la solución, cada una con «1 sensor») **lado a lado en la misma fila** (no una caja de ancho completo por variable con una tarjeta chica adentro). Cada tarjeta muestra el identificador del sensor, su sector y su situación («Sin confirmar»), **sin** «—» grande ni el recuadro «Sin lecturas en este período» ni «Todavía no informó datos». «Sensores con problema: 0 de 3» sigue como siempre. *Lo cubre una prueba:* `test_ui07_sin_lecturas_hay_un_solo_aviso_y_una_tarjeta_por_sensor_con_su_situacion`.
16. **Lo mismo a 360 px.** Poné 360 de ancho: las tres variables pasan **una debajo de otra**, cada tarjeta ocupa el ancho disponible, **no hay barra de desplazamiento horizontal** en la página, y los textos largos (identificador del sensor, umbral) se parten en vez de salirse de la tarjeta.
17. **Con lecturas.** Arrancá Node-RED (`docs/api/nodo/escenarios.md`, escenario 1) y **esperá** sin tocar la pantalla (menos de un minuto, más el refresco de 30 s). *Tiene que verse:* el aviso **desaparece solo** con el siguiente refresco; cada tarjeta muestra su valor grande, «hace N minutos» y su gráfico; los actuadores, el umbral efectivo y las alertas se ven como antes; nodo «En línea». A 1366 px, las variables comparten fila según cuántos sensores tengan; a 360 px, una por fila. *Lo cubre una prueba (el servidor):* `test_ui07_el_refresco_trae_el_aviso_y_con_la_primera_lectura_ya_no`; el refresco real no lo cubre ninguna.
18. **Con algunas lecturas.** Si podés, parando el flujo del sensor de humedad o registrando un sensor nuevo sin lecturas: el aviso general **no** aparece y el sensor sin dato muestra su estado de siempre («Sin lecturas en este período»). *Lo cubre una prueba:* `test_ui07_con_una_sola_lectura_entre_varios_sensores_desaparece_el_aviso`.
19. **El refresco no cierra lo abierto.** Abrí «Parámetros IoT» (el desplegable al final) y esperá más de 30 s: sigue abierto (el refresco espera). Cerralo: el panel vuelve a refrescarse. Tocá **Actualizar** y cambiá el **Período** a «Últimos 7 días»: el panel se redibuja sin recargar la página y sin perder las tarjetas por variable.
20. **Por rol.** El **Gerente** que mira «Norte» ve lo mismo (solo consulta). Un **Capataz** o un **Vendedor**, por la dirección `/iot/monitoreo/`, ve «403». *Lo cubre una prueba:* el recorrido (pasos 2 y 5) y `AccesoAMonitoreoVistaTests`.
21. **Lector de pantalla (opcional).** Con Narrador, los rótulos «Temperatura», «Humedad» y «Nivel de la solución» se leen como encabezados de tercer nivel bajo «Sensores».

## Cierre (la completa Claude Code al cerrar)

**Qué se hizo**

- **Portal del cliente (UX-26).** `_confirmacion_bloques.html` marca «Quejas» (`data-parte="con_quejas"`) y «No recibí» (`data-parte="no_recibi"`); `confirmacion.html` carga, solo en el formulario, `comercial/js/confirmacion.js` con `static_v`. El script lee la opción elegida y pone `hidden` a la parte que no corresponde (al cargar, al cambiar y después de un intercambio de HTMX); no hace pedidos, no valida y no toca nombres de campos, token ni sesión. El servidor, sus validaciones y el HTML sin JavaScript no cambian: todo visible como hoy. No se tocó nada «obligatorio» porque el formulario es `novalidate` y el servicio ya descarta lo que no corresponde (`datos_de_respuesta`).
- **Monto de la compra-venta (UX-28).** `views_contratos._contexto` suma `monto_calculado` (hay al menos un renglón cargado y todos los cargados tienen subtotal en este redibujo). `_cuerpo.html`: sin calcular, el resumen muestra «—» y «Se calcula al tocar «Actualizar».» (si el botón existe); el subtotal sin calcular ya era «—» y suma la ayuda solo para lectores de pantalla. Sin recálculo por escritura (INV-02).
- **Monitoreo (UX-13).** `views_monitoreo._contexto_del_panel` suma `hay_lecturas`; `_panel.html` agrupa por variable (`.sgrupo` con rótulo `h3`, cantidad, estado y umbral) y muestra un solo «Todavía no llegaron lecturas del nodo.» si ninguna tiene lecturas, sin «—», «hace…» ni recuadro por sensor; `iot.css` reemplaza `.gcard*` por `.sensores`/`.sgrupo` (flex proporcional a la cantidad de sensores) y la grilla `.sensgrid` a `minmax(min(280px,100%),1fr)`. Datos, estados, umbrales, gráficos e indicadores no cambian.

**Diferencias con la tarea (autorizadas por el estudiante)**

1. Se editaron dos vistas, que la tarea no listaba: `comercial/views_contratos.py` (`monto_calculado`) e `iot/views_monitoreo.py` (`hay_lecturas`). Solo presentación: ningún servicio, cálculo, validación, ruta ni permiso cambió. El fragmento del refresco de 30 s sale de la misma función que la página, así que el aviso se va con la primera lectura (probado).
2. «Sin calcular» se decide en el servidor («en el último redibujo»), no en el navegador. **Límite conocido:** si después de «Actualizar» se cambia un número, el monto viejo queda a la vista hasta el próximo «Actualizar»; el monto real lo muestra siempre la ventana de «Revisar y registrar». Anotado en `docs/temas_abiertos.md`.

**Pantallas: lo que se corrigió del prototipo (D-61)**

- *Compra-venta, ayuda en cada renglón:* la tarea pedía «—» con la ayuda en el resumen y en el subtotal de cada línea. Con varios renglones la ayuda repetida alarga la pantalla, sobre todo a 360 px, y no pude mirar el celular (D-96); decidí dejar la ayuda visible **una vez**, en el resumen, y en cada renglón solo el «—» con la ayuda para lectores de pantalla (`.sr`). Si al revisar a 360 px te parece que conviene verla en cada renglón, es un cambio de una línea en `_cuerpo.html`.
- *Monitoreo, sin ninguna lectura:* se omiten «—», «hace…» y el recuadro por sensor (el aviso único lo dice); las tarjetas conservan identificador, sector y situación.
- *Monitoreo, rótulo de variable:* pasa de `<b>` a `<h3>` (D-109 punto 8: títulos sin saltos de nivel); `.gcard`/`.gh`/`.gb` se reemplazan (solo los usaba `_panel.html`; `.gh` además chocaba con la tarjeta global de `infoponia.css`).

**Pruebas**

- Comando de la tarea (`python manage.py test --keepdb --parallel --exclude-tag concurrencia --exclude-tag migracion`, con la base del entorno): **Ran 11897 tests … OK**. La línea de base antes de empezar (red de pantallas y módulos tocados): 216 pruebas OK.
- **Red de pantallas:** pasa sin cambios; `demo/tests/datos/pantallas_esperadas.json` no se tocó (ningún código de respuesta cambió).
- **Nuevas:** `comercial/tests/test_ui07_portal_y_monto.py` (portal por partes con la guarda de que cada `data-parte` coincide con el `value` de su radio; el script sin pedidos ni validación; los tres envíos de hoy; monto sin calcular, calculado, inválido y mixto), `comercial/tests/test_recorrido_portal_y_compra_venta.py`, `iot/tests/test_ui07_monitoreo.py` (un solo aviso, una tarjeta por sensor, caso mixto, `hay_lecturas` con una lectura entre diez sensores, refresco, nombres que no se renombran) e `iot/tests/test_recorrido_monitoreo_por_variable.py`.
- **Pruebas existentes que cambiaron:** ninguna. Ninguna afirma `.gcard`/`.gh` ni los textos que se movieron; las que afirman «$ 45.015,00» o los dos bloques del portal en el HTML del servidor siguen igual. Ninguna se borró ni se debilitó.

**Verifiqué**

- Los dos recorridos con el cliente de Django (portal por partes con quejas y sin recibir; compra-venta del «—» al monto y por rol; Monitoreo del nodo sin lecturas a la primera lectura, con el refresco): verdes.
- Sin migración: no hay `sqlmigrate` que correr.
- Nombres del refresco y de las pruebas de IoT (`#panel` con su `hx-*`, `.sensgrid`, `.sens`, `#form-periodo`, `#ventana-confirmar`): sin renombrar, afirmados por prueba.
- Cada uso de lo compartido: `_cuerpo.html` solo lo incluye `formulario.html` y todas las vistas usan `_contexto`; `_confirmacion_bloques.html` solo `confirmacion.html`.

**Lo cubre una prueba:** ver las marcas «lo cubre una prueba» de cada paso de la «Verificación a mano».

**No pude verificar**

- Lo que hace el script en un navegador (mostrar y ocultar las partes, el foco, Narrador), el ancho a 1366 px y a 360 px (la grilla de Monitoreo y la compra-venta), el refresco real de 30 s y el CSRF/`Origin` real del portal: no abro un navegador (D-96). Están en la «Verificación a mano».
- No hizo falta correr en serie: `--parallel` funcionó en este entorno.
