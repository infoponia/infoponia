# Temas abiertos — InfoPonia

Temas que todavía no tienen tarea ni disparador. Se leen al planificar, no en cada sesión. Cuando un tema pasa a tener
tarea (`docs/tareas/`) o disparador (`docs/disparadores.md`), se saca de acá y se anota adónde fue.

Copiados sin cambios de `docs/estado.md`, «Temas abiertos», el 18/11/2026. Actualizado el 19/11/2026 (lote 0 de la ronda
«Producción 1»).

- Lista cerrada de los casos de uso del 80% y orden de implementación. Tienen plan «Producción 1»
  (`docs/tareas/ronda_produccion_1.md`) y «Comercial 1», con cosecha (`docs/tareas/ronda_comercial_1.md`, 21/11/2026); faltan el del
  IoT (en lotes aparte) y los de compras y contabilidad.
- Ingreso con Google: trabajo futuro, fuera de este bloque.
- Hacer configurables por `.env` el host, el puerto, el nombre y el usuario de la base local.
- Integrar el logo de InfoPonia: favicon y marca en el inicio de sesión. Cuándo: cuando esté el logo definitivo.
- Funciones de pruebas con el mismo nombre y distinto trabajo, que no se unificaron a propósito: `datos_validos`
  (`test_usr_alt_usr.py` arma los datos de un alta; `test_usr_mod_usr.py` toma los datos actuales de una cuenta) y
  `codigos` (`core/tests/concurrencia.py` devuelve todos los códigos de un error; `test_usr_cmb_ctr.py` recibe el
  campo y devuelve solo los de ese campo). Si se renombran, que sea sin cambiar lo que verifica ninguna prueba.
  Cuándo: opcional, sin fecha.
- Búsqueda de la lista de cuentas sin distinguir tildes, con `unaccent` de PostgreSQL. Cuándo: opcional, sin
  fecha.
- Volver a la pantalla pedida después de iniciar sesión (D-29): solo se evalúa el rol. Una cuenta fuera de alcance
  dentro de una pantalla permitida (por ejemplo, `/usuarios/7/`) sigue dando 403; cubrirla exigiría ejecutar la
  pantalla pedida dos veces. Cuándo: sin fecha.
- Alcance de lo que quedó fuera de la ronda «Producción 1» (D-45): asientos contables, cámara de frío, logo, datos de compras.
  Cada uno tiene su disparador en `docs/disparadores.md`; acá queda solo el orden en que se retoman. Cuándo: sin fecha.

## Adónde fueron los demás temas de `estado.md` (18/11/2026)

| Tema | Ahora está en |
|---|---|
| Reparto final de apps | D-37 |
| Tope de pedidos de recuperación de contraseña | USR-09b: `docs/tareas/usuarios/USR-09-seguridad-produccion.md` |
| Tope de intentos de identificación | USR-09b: `docs/tareas/usuarios/USR-09-seguridad-produccion.md` |
| `DEBUG` apagado por defecto (Render ya tiene `DJANGO_DEBUG=0`) | Hecho en USR-09a: D-99 |
| Proveedor del almacenamiento para la foto de perfil | Resuelto el 27/11/2026: D-106 (Cloudflare R2, bucket privado) |
| Logo y nombre de la organización configurables | `docs/disparadores.md`, «Cuando exista PerfilOrganizacion» |
| Estilo del prototipo de producción contra el del sistema | D-47 y la tarea UI-01 (`docs/tareas/ronda_produccion_1.md`) |
| Campana y notificaciones del marco | `docs/disparadores.md`, «Cuando exista la primera notificación», y la tarea NOT-01 (`docs/tareas/ronda_produccion_1.md`; el tema salió de acá el 19/11/2026) |
| Ámbito por invernadero de SEG-13 | `docs/disparadores.md`, «Cuando exista Invernadero» |

## Abiertos desde el lote 2 de la ronda «Producción 1» (19/11/2026)

| Tema | Qué falta | Cuándo |
|---|---|---|
| Actualizar el modelo en Drive (pendientes_MD) | Seis diferencias entre el modelo y los CU de inventario, resueltas a favor del CU (`docs/modelo/inventario.md`, «Diferencias con el caso de uso»; la sexta es del lote 3: la semilla de una variedad dada de baja conserva sus existencias): el «otro» que suma crea lote; el faltante sin lote solo lo regulariza un recuento; «stock inconsistente» mide sin lotes vencidos; R139 es por `InsumoInvernadero` (D-46 corregida); las alertas de vencimiento no se generan sin Agrónomo; la semilla de una variedad dada de baja conserva sus existencias activas. **Aprobadas por el equipo el 19/11/2026** | Pegarlas en pendientes_MD (las pega la persona, no Claude) |
| Alertas sin Agrónomo | La API de alertas (D-41, MD-61) manda toda alerta al Gerente si no hay Agrónomo; CMP-REV-VNC dice que no se genera. Se hizo lo del CU solo para las de vencimiento. **Aprobado el 19/11/2026**: queda así para vencimientos. Falta decidir, más adelante, si se unifica con la API de alertas | Cuando se revise la API de alertas |
| «Stock inconsistente» cuando vence un lote | Con la medida del CU (sin lotes vencidos), un lote que vence puede volver inconsistente un insumo sin que nadie opere, y CMP-REV-VNC no reevalúa esa alerta (no lo pide). Se reevalúa en la próxima operación. **Aprobado el 19/11/2026**: queda como está (se reevalúa en la próxima operación). Revisar si molesta en uso real | Con uso real |
| Cuenta de la carga inicial (MD-90) y valor del ajuste | El asiento está fuera de la ronda; el valor del ajuste se muestra igual (cantidad × precio de referencia) | Cuando exista contabilidad |
| Recepción pendiente en el recuento | El aviso de CMP-AJT-STK sobre la recepción sin cargar es texto fijo: `compras` no existe en la ronda | Con `compras` |
| Costo del cron job de Render | Render cobra un mínimo de 1 dólar por mes por cada cron job (verificado en su documentación el 19/11/2026). Alternativa gratuita, si molesta: ninguna que sea confiable (un hilo dentro del web service muere cuando Render lo duerme) | Al final de la implementación, cuando se arme el único cron job (D-56) |
| Topes de largo de nombre y descripción | 100 y 300 caracteres: los fija esta ronda; los CU no los dicen | Sin fecha |
| Categoría «Infraestructura» | El prototipo no la muestra; el CU y el modelo sí. No tiene insumos en esta ronda. **Resuelto el 20/11/2026:** `iot` **no** la usa (el hardware se asocia a «Repuestos de hardware», R072, `repuestos_de_hardware`). «Infraestructura» queda para reparaciones de la infraestructura del invernadero (por ejemplo de un sector), aunque ese mantenimiento no tenga una orden propia: la usará una ronda futura de mantenimiento | Con la ronda de mantenimiento de infraestructura |

## Abiertos desde el lote 1 de la ronda «Producción 1» (19/11/2026)

| Tema | Qué falta | Cuándo |
|---|---|---|
| ~~Contraste del color principal de la organización~~ | ADM-MOD-ORG deja elegir hasta cuatro colores y D-48 tiñe el sistema con el primero. Un color muy claro vuelve ilegible el texto blanco de los botones. Opciones: no validar (hoy), advertir al guardar, o calcular el color del texto según la luminosidad | **Resuelto por D-110 y UI-09 (30/11/2026):** cada color cumple su papel, con propuesta del mismo tono |
| Nombres de `colorTerciario` y `colorCuaternario` y de dos parámetros «provisionales» | El modelo los marca «a confirmar» | Sin fecha; se usan los nombres de la ficha |
| Nota en `pendientes_CU` (Drive) sobre los asientos | Anotar: «los asientos contables de los seis CU (PROD-CNC-SMB, PROD-CNC-TRN, PROD-REG-MRM, PROD-PNR-FDS, CMP-AJT-STK, PROD-REG-APL) quedan fuera de la ronda Producción 1 (D-45) y se retoman cuando exista contabilidad». Claude no tiene permiso de edición sobre ese documento | Lo anota el estudiante |

## Abiertos desde el lote 3 de la ronda «Producción 1» (19/11/2026)

| Tema | Qué falta | Cuándo |
|---|---|---|
| Actualizar el modelo y el glosario en Drive (pendientes_MD) | MD-69 ya aplicado en la ficha (peso en gramos, sin `densidad`); dos cosas nuevas que no están en el modelo: la sexta diferencia de `modelo/inventario.md` (semilla inactiva con existencias activas) y que `descripcionEtapa` no la usa ningún caso de uso | Al validar el lote 3 |
| Variedades de prueba cargadas a mano | Si en `/admin/` quedaron variedades de la verificación de MAE-03, la migración de INV-03 las rechaza con un mensaje (no les inventa rangos). Hay que borrarlas en local y en Neon antes de mergear INV-03 | Antes de mergear INV-03 |
| Precondición f de PROD-BAJ-VAR (contratos) | No se verifica: `comercial` no existe en la ronda. Una variedad con un contrato abierto se puede dar de baja. Se cierra cuando `comercial` registre su impedimento (`contratos_abiertos`) | Con `comercial` |
| Variedad usada solo en invernaderos sin Agrónomo | Nadie puede modificarla ni darla de baja (la regla 1 de PROD-MOD-VAR pide un Agrónomo de un invernadero que la use; el Gerente no gestiona variedades) hasta que el Gerente asigne uno. Hoy es un caso raro; decidir si el Gerente o cualquier Agrónomo pueden en ese caso | Si molesta en uso real |
| Nombre de la semilla y largos | **Aprobado el 19/11/2026 (D-49).** Los CU no fijan largos: cultivo hasta 40 y variedad hasta 50. Si el Jardín Botánico necesita nombres más largos, hay que subir el del insumo (100) y revisar esa cuenta | Al validar el lote 3 |
| Variedades presentes y «umbral efectivo» | La advertencia de rangos de PROD-MOD-VAR usa las variedades de lotes activos **y de órdenes de siembra a realizar** (la definición de PROD-PNF-SMB); el prototipo y el texto de MOD-VAR hablan solo de lotes. Se tomó la definición de PRD-01 para que los dos avisos coincidan. Desde el 21/11/2026 el umbral se calcula en una sola función de `inventario`, `umbral_efectivo`, que usan PRD-01 y el IoT (`docs/api/variedades.md`, «Umbral efectivo») | Al validar el lote 3 |

## Abiertos desde el lote 4 de la ronda «Producción 1» (20/11/2026)

| Tema | Qué falta | Cuándo |
|---|---|---|
| Costo por planta: regla 15 de 8.9 contra MD-79 y los CU | El modelo divide por la cantidad inicial; PROD-CNC-SMB, PROD-REG-MRM y MD-79 («decidido sin aplicar») dividen por la cantidad **actual** y bajan el costo con la merma. Se aplica el CU (`docs/patrones/costo_del_lote.md`, D-50). Falta pasar MD-79 al modelo y reescribir la regla 15 en Drive (pendientes_MD) | Al aplicar pendientes_MD |
| Nota de «asientos fuera de la ronda» en pendientes_CU (Drive) | Para PROD-CNC-SMB, PROD-CNC-TRN y PROD-REG-MRM (las precondiciones de ejercicio y cuentas y los asientos quedan fuera, D-45). Ya está en la lista del lote 1: **pegala vos**, no tengo escritura en esos documentos | Antes de PRD-01 |
| Pendientes de MD que las fichas ya aplican | MD-73 (prioridad opcional), MD-77 (Agrónomo–Bitácora «registra»), MD-78 (causa «descarte por selección») y MD-79 (costo): «decidido sin aplicar» en Drive, aplicados en `modelo/produccion.md`. Pegalos en pendientes_MD para que Drive quede igual | Al aplicar pendientes_MD |
| Numeración de PROD-PNF-SMB, PROD-CNC-SMB y PROD-CNC-TRN en Drive | El export reinicia la numeración después de las líneas en cursiva y PROD-CNC-TRN todavía tiene los pasos 4 y 5 separados (pendiente 2 de pendientes_CU). Los extractos ya están corregidos | Al aplicar pendientes_CU |
| ~~`OrigenDocumento` no se implementa~~ | **Resuelto el 20/11/2026 (D-52):** se crea en `contabilidad` (tarea CON-01) y `OrdenTrabajo`, `Bitacora` y `MovimientoInsumo` heredan de él. Lo único que sigue fuera son los asientos (D-45) | Cerrado |
| Sin Capataz activo (extensión 3a de PROD-PNF-SMB) | El prototipo deja planificar con un aviso; el CU lo bloquea. Se aplica el CU. Si el Jardín Botánico prefiere poder planificar sin Capataz, hay que cambiar el CU | Sin fecha |
| Panel «Ritmo sostenible» | Está en el prototipo y en ningún caso de uso. Se implementa último, informativo y recortable (PRD-01, paso 9). Decidir si queda, si se hace un CU o si se saca | Al cerrar PRD-01 |
| Habilitar la semilla (extensión 8b) | El CU la ofrece en el paso 8; el prototipo, al elegir la variedad. Mismo efecto; se deja como el prototipo | Sin fecha |
| Cancelar orden en el prototipo | `orden-cancelar` no pide motivo ni muestra resumen; el CU exige ambos. Se aplica el CU | Sin fecha |
| Notificaciones | El CU las manda «fuera de la transacción» y reintenta (extensiones 19a de PNF-SMB, 20a de CNC-SMB, 14a de CNC-TRN, 9b de CNL-ORD). Con D-42 van **dentro** de la transacción y esas extensiones no aplican | Sin fecha |
| Pestaña «Lotes activos» de la ficha | MAE-03 no dejó un punto de extensión para pestañas. PRD-01 agrega `registrar_pestana_de_invernadero` (`api/extensiones_de_maestros.md`); si se necesitara más, se frena | PRD-01 |
| Alerta de plantas comprometidas | La condición 1 (reservas de cosecha) queda fuera (D-45); la condición 2 está programada pero desde Concretar Transición no puede dispararse. Se ejercita con la merma de PRD-03 | PRD-03 |
| Fecha de los movimientos de insumo de una siembra | La fecha efectiva puede ser anterior a hoy; los movimientos y el consumo llevan esa fecha (D-50 punto 7) y `registrar_salida_por_consumo` recibe `fecha` opcional. Si INV-02 ya se programó sin ese parámetro, es un cambio chico en esa función | Antes de PRD-01 |
| Verificación de lote de insumo por fecha | Un lote de insumo que ya estaba vencido en la fecha efectiva (anterior a hoy) lo propone FEFO si no estaba vencido a esa fecha: es lo correcto, pero puede sorprender | Sin fecha |

## Abiertos desde el lote 5 de la ronda «Producción 1» (20/11/2026)

| Tema | Qué falta | Cuándo |
|---|---|---|
| Fecha de activación del sector | `SectorProduccion` no la guarda; PROD-PNR-FDS la necesita para la fecha mínima. Se **deriva** de la auditoría (`alta_sector`, `reactivacion_sector`) y del último `fecha_fin` (D-51 punto 6). Si se quiere un campo propio, es una migración en `maestros` | Si resulta lento o confuso |
| Reparto del costo de una aplicación: MD-28 contra el CU | MD-28 dice «cantidad actual del lote»; PROD-REG-APL dice plantas en los sectores del alcance. Manda el CU (D-51 punto 4). Hay que corregir MD-28 en pendientes_MD | Al pegar las notas |
| Pendientes de MD que las fichas ya aplican | MD-75 (Reubicación), MD-76 (`OcupacionSector` con `reubicacion` y la restricción C9), MD-77 (`Bitacora.sectores`) y MD-28 (imputación): anotarlos como «decididos» en pendientes_MD (Drive, solo lectura para Claude) | Al validar el lote 5 |
| Cuenta «Gastos de Producción» (MD-90) | Sigue siendo una propuesta; sin asientos en la ronda no hace falta | Con `contabilidad` |
| ~~Hardware de un sector fuera de servicio~~ | **Resuelto el 20/11/2026 (IOT-CNS-LEC, regla 8; IOT-ALT-HDW, regla 3):** poner un sector fuera de servicio **no cambia** el estado de su hardware; sus sensores se muestran con la marca «sector fuera de servicio» y **no generan alertas ambientales**. `iot` lo consulta directamente (importa `maestros`, nivel 7 > 3); no hace falta un punto de extensión. PROD-PNR-FDS no se modifica | Cerrado |
| Insumo vencido usado igual | PROD-REG-APL no lo ofrece; se corrige con un ajuste de stock. Queda como está | Sin fecha |
| Vuelta a servicio escribe un `otro_evento` | MAE-03 dice «se registró en la bitácora» y PROD-CNS-BIT no tiene un tipo propio; se usa `otro_evento` con el sector | Si se quiere un tipo propio |
| Inicio del Agrónomo sin caso de uso | Es una sección con indicadores (D-51 punto 10), no un CU. Decidir si se documenta como CU | Sin fecha |
| Consulta de bitácora sin cosecha ni incumplimiento | Esos tipos los suman sus rondas; el Capataz no consulta la bitácora (el CU no lo incluye) | Con cosecha |
| Descripciones legibles | La consulta no tiene detalle, así que todo servicio que escribe bitácora arma su `descripcion_evento` (D-51 punto 8); se corrigieron PRD-01 y PRD-02 | Ya aplicado |

## Abiertos desde la revisión del lote 5 (D-52, 20/11/2026)

| Tema | Qué falta | Cuándo |
|---|---|---|
| `EtapaProductiva` hereda de `OrigenDocumento` en el modelo de dominio | Parece un error del modelo (una etapa es configuración, no un documento). No se implementa. Corregir en el modelo y en pendientes_MD | Al validar el lote 5 |
| R040 derivado | El modelo guarda la asociación Lote–MovimientoInsumo; se deriva por el consumo y sus imputaciones (D-52 punto 6). Anotar en pendientes_MD | Al validar el lote 5 |
| `OrigenDocumento` en pendientes_MD | Anotar que existe desde esta ronda, con `tipo` discriminador, y que `MovimientoInsumo.origen` reemplaza a `movimiento_origen` | Al validar el lote 5 |
| Huecos en el número de orden | `OT-{numero}` viene de una secuencia de PostgreSQL: una transacción deshecha deja un hueco. Si se quisiera sin huecos, se pasa a un contador bloqueado (más lento y con un nivel más de bloqueo) | Sin fecha |

## Abiertos desde la preparación del IoT (20/11/2026)

Lo que el módulo `iot` necesitaba de lo ya documentado y lo que el estudiante decidió el 20 y el 21/11/2026. **Desde el lote IoT 0
(21/11/2026) todos tienen dónde aplicarse**: quedan acá como registro y se tachan cuando la tarea que los aplica se mergea.

| Tema | Qué se decidió | Dónde se aplica |
|---|---|---|
| El IoT y la producción | El IoT va en paralelo con «Comercial 1» y cada tarea espera solo a las de producción que necesita; **IOT-01 e IOT-02 van en paralelo con «Producción 1»** (estudiante, 21/11/2026) | `docs/tareas/ronda_iot_1.md`, sección 2 |
| Neon Free (100 horas de cómputo por mes y suspensión al llegar al límite, verificado el 20/11/2026) | Revisión periódica con un comando a mano mientras se desarrolla; cron job al final, encendido solo para presentar. No se paga un plan | D-71; IOT-04 |
| La revisión periódica genera la alerta y envía el correo de las críticas | Un retraso de hasta 5 minutos no es crítico. El correo sale fuera de la transacción con `core.correo.enviar_correo` (D-54) | D-71; IOT-04 |
| Ficha del nodo y API | Node-RED como nodo de referencia; API `/api/iot/v1/` dentro de InfoPonia, con vistas que devuelven JSON (sin dependencias nuevas) y token guardado como resumen | D-70; contrato v1 en `docs/api/nodo/` (lote I2a, D-74) |
| Cambios permitidos en otras apps | `core`: acciones de auditoría y `core/enlaces.py` si no existe; `maestros`: punto de extensión del estado del IoT, los 14 parámetros y la sección «Módulo IoT» de la pantalla de configuración (IOT-04); `produccion`: el valor `comando` de `Bitacora.TipoEvento` (IOT-05), y la restricción de la prioridad del mantenimiento (IOT-07; el valor `mantenimiento` lo crea PRD-01, D-67 punto 1); `inventario`: solo lectura (R072 y `umbral_efectivo`) | `ronda_iot_1.md`, sección 5; «Permitido fuera de la app» de cada tarea |
| Pendientes de MD del IoT | MD-98 a MD-113 aplicados en el extracto | `docs/modelo/iot.md` |
| Ronda 23 en el documento del modelo | «Copia de modelo_dominio» todavía no tiene la sección 8.24 ni las fichas nuevas; el repo ya las usa | Cuando se aplique la ronda 23 en Drive (sin fecha) |
| Textos de los casos de uso que hay que corregir en «CU extendidos» | IOT-REG-SIS («Temas abiertos»: cita `docs/api_nodo.md` y el simulador); IOT-ENT-INF (regla «Alertas», extensiones 1a, \*b y 5g) e IOT-RSV-CMD (4b.3): el correo sale por la revisión periódica (D-71) | Con los extractos: lote I1 (REG-SIS), I2a (ENT-INF: **ya corregido en `entregar_informacion.md`**, falta pasarlo a Drive) e I3 (RSV-CMD: **ya corregido en `resolver_comando.md`**, falta pasarlo a Drive) |
| Pendientes de Drive fuera del repo | DCU con el paquete IoT; caso 21 de pendientes_CU; correcciones de CU-90 y CU-92 de la «Documentación para la IA» | Sin fecha (no frenan a Claude Code) |
| Interpretaciones de IOT-ENT-INF en el código (lote I2a) | Siete puntos que el caso de uso no resuelve: «cambiado en el invernadero» inicial, histéresis en un umbral angosto, variable del umbral vacía, resolución al quedarse sin umbral, identificador mal formado, reglas de los estados y sector fuera de servicio | D-75 (**validada el 22/11/2026**; falta pasarla a «CU extendidos») |
| Aviso de compatibilidad del actuador, sin JavaScript (IOT-02, D-61) | Con HTMX, el aviso «el nodo no anunció el comando de…» llega al cambiar el identificador o el tipo. Sin JavaScript no hay evento de cambio: aparece al volver a dibujar el formulario y, si el actuador queda incompatible, en el aviso de después de guardar. Interpretación de Claude Code; el caso de uso no distingue | Confirmar con el equipo que alcanza; IOT-ALT-HDW (`docs/casos_de_uso/iot/hardware.md`) |
| Reglas nuevas de la revisión, del panel y de la configuración IoT (lote I2b) | Inactividad, «no registrado» sin mensajes, resúmenes, fotoperíodo, retención, correo y refresco; reglas 2b a 7b de ADM-MOD-CFG | D-76 (**validada el 22/11/2026**; falta pasarla a «CU extendidos», en IOT-ENT-INF y en ADM-MOD-CFG) |
| Correo de una alerta crítica sin enlace | El comando de la revisión no conoce la dirección del sitio (no hay una variable de configuración): el correo dice «entrá a InfoPonia, menú «Alertas»» (D-76, punto 7) | Si se agrega una variable con la dirección pública (por ejemplo con USR-09) |
| Revisión que corre poco | Con el cron apagado fuera de las presentaciones (D-71), la primera corrida después de mucho tiempo resume y calcula todo lo pendiente antes de borrar (D-76, puntos 4 a 6): puede tardar más. Medirlo en la primera presentación | Al armar el cron (disparador «Cuando se arme el cron único») |
| Interpretaciones de comandos y reglas (lote I3) | Doce puntos que IOT-EMT-CMD, IOT-RSV-CMD, IOT-CNL-CMD y las reglas no fijan | D-78 (**validada el 22/11/2026**; falta pasarla a «CU extendidos») |
| MAE-02c en dos versiones | La PR #46 trajo una MAE-02c sin el enlace de D-62; los lotes tenían otra con él. Se unieron en los documentos (decisión del estudiante, 22/11/2026), pero **la PR #47 programó la versión de `main`**, sin el punto de enlaces, sin la ruta que abre y redirige y con un solo `tipo` en `consultar_alertas` | **Resuelto en MAE-02d** (22/11/2026; D-62, tercera enmienda, validada). COM-03b e IOT-04 ya pueden usar el enlace |
| Contador de pedidos con varios procesos | La caché local cuenta por proceso de gunicorn (D-70, punto 5): con más de un proceso, el límite real se multiplica | Si cambia el despliegue (sin fecha) |
| La orden de mantenimiento automática (lote I4) | Se cancela solo desde la ficha, con el alcance del IoT; sufijos de la alerta; aviso y sección del Inicio para el Técnico (estudiante, 22/11/2026). Claude sumó cinco puntos: el largo de la alerta, los avisos solo con la cuenta activa, sus textos, «Cancelarla» marcada al volver a activar, y el traspaso y las asignaciones de la cuenta | D-79 (puntos 1 a 4 vigentes; **5 a 9, a validar**); IOT-07 |
| Textos y permisos que hay que pasar a «CU extendidos» (lote I4) | IOT-RSV-CMD: los textos de la alerta en 4b.4a y 4b.4b (D-79, punto 3). PROD-CNL-ORD: el mantenimiento del IoT lo cancela quien tiene el alcance del IoT, también el Gerente sin Agrónomo activo (D-79, punto 2), y su tema abierto «Alerta que originó un mantenimiento» queda respondido por D-73 (punto 4) | En Drive (no frena a Claude Code) |
| ~~`produccion` frente al tipo `mantenimiento`~~ | ~~IOT-07 supone que `cancelar_orden_incluida` acepta una orden sin reservas ni sectores de cualquier tipo, y que la bandeja y las listas de órdenes filtran por tipo~~ | **Resuelto en la documentación (lote C5b, D-67 punto 1):** lo hace y lo prueba PRD-01 («Tipos de orden futuros» de su «Límites»), que además crea el valor `mantenimiento`. Se tacha del todo cuando PRD-01 se mergee |


## Abiertos desde UI-01 (20/11/2026)

| Tema | Qué falta | Cuándo |
|---|---|---|
| `.mono` | La tarea UI-01 pedía quitar `.mono`; se conservó con la definición del prototipo (solo cifras tabulares) porque el prototipo lo usa unas 40 veces y la tarea pide poder copiar su HTML. Corregir el texto de UI-01 | Al validar UI-01 |
| D-29 contra el prototipo | `.btn-ghost` (contraste AA del borde) y los avisos breves (radio de 6 px, animaciones, posición abajo en menos de 760 px) conservan D-29 y difieren del prototipo. Decidir si D-29 se actualiza al aspecto v2 y se ajustan las pruebas `test_d29_` | Sin fecha |
| Íconos | `core/templatetags/iconos.py` no estaba en «Permitido fuera de la app» de UI-01; se le agregaron los 20 íconos del prototipo que faltaban para que las tareas de la ronda no toquen `core`. Anotarlo como permitido en la tarea | Al validar UI-01 |
| `.mnav` del prototipo | El prototipo la deja siempre oculta (su `display:none` va después de la media query). En el sistema se mostraba en menos de 760 px y UI-05 la reemplazó por el botón «Menú» (`<details>`). Corregir el prototipo | Sin fecha |
| ~~Color de la organización~~ | Las variantes oscura y clara salen de `color-mix()` (D-48, ver arriba); si MAE-04 quiere otro cálculo o validar el contraste del color elegido, se decide ahí | **Resuelto por D-110 y UI-09 (30/11/2026)** |
| Revisión visual de UI-01 | No hubo navegador en la sesión: las pantallas de `core` (usuarios, auditoría, Mi perfil) conservan su HTML con los componentes v2 que ya usaban; falta confirmar a mano que ninguna se vea con el aspecto viejo | Revisión a mano de UI-01 |



## Abiertos desde NOT-01 (20/11/2026)

| Tema | Qué falta | Cuándo |
|---|---|---|
| «Todos los roles» (D-42) | D-42 dice que todos los roles ven la campana, pero `docs/casos_de_uso/usuarios.md` («Pantallas») la define para los seis roles operativos y dice que el Administrador no la tiene. Se implementó sin campana para el Administrador (`core:campana` le da 403). Corregir D-42 | Al validar NOT-01 |
| Textos de los avisos | D-42 y el paso 7 decían «con el texto de D-42» sin traer ninguno. Se usaron los aprobados: «Quedó a cargo de <invernadero>» / «El Gerente le asignó el rol de <rol>. Recibe: <descripción>: <cantidad>, … o No recibe nada pendiente.»; «Pendientes que esperan al Gerente» / «Tiene N pendiente(s). … o No tiene pendientes.»; y el de la ventana de baja del Gerente. Escribirlos en D-42 y en `docs/api/notificaciones.md`, cuyo ejemplo dice «lo asignó como Agrónomo» | Al validar NOT-01 |
| D-14 en el alta del Gerente | El paso 5 pide que, sin Gerente activo, la notificación se omita y el alta no falle. En `alta_usuario` el destinatario es el Gerente recién creado, que ya es el activo (D-09): ese caso no existe ahí y solo aplica a `notificar_al_gerente` (probado en la API). Corregir el texto del paso 5 | Al validar NOT-01 |
| Respaldo de severidad (MD-109) | `items_de_campana` toma la severidad del tipo registrado y, si el código ya no está registrado, la que se guardó con la alerta, en vez de fallar y romper la campana de todas las pantallas. D-42 y el paso 6 no lo preveían. Anotarlo en D-42 y en `docs/api/alertas.md` | Al validar NOT-01 |
| Aviso antes del traspaso | `modificar_invernadero` calcula `_aviso_de_personal` antes de guardar y traspasar (después ya no queda nada en la persona saliente) y solo si hay al menos un rol entrante no nulo; con el cambio confirmado, `contar_traspaso` ahora también se llama, una vez por rol entrante. El paso 7 decía «ya armado por `_aviso_de_personal`» sin precisar cuándo | Al validar NOT-01 |
| Punto rojo y marca de lectura | El panel marca como leídas, al cerrarse, las 30 notificaciones mostradas solo si se vio la pestaña «Notificaciones» mientras estuvo abierto (el prototipo, solo si esa pestaña estaba a la vista al cerrar). El punto rojo sigue a D-42 (alerta activa no leída o notificación sin leer) y no al prototipo, que lo muestra con cualquier alerta | Revisión a mano de NOT-01 |
| `test_campana_alertas.py` | `maestros/tests/test_campana_alertas.py` lo piden el paso 6 y «Hecho cuando», pero no figura entre los «Archivos nuevos» de «Límites». Agregarlo | Al validar NOT-01 |
| Docstring de `no_leidas` | El docstring de `AlertaQuerySet.no_leidas` (`maestros/models.py`) dice «las que cuenta la campana, tarea de notificaciones». No se tocó porque `maestros/models.py` no estaba en «Permitido fuera de la app». Cambiarlo por «las que prenden el punto rojo de la campana, NOT-01 y D-42» | La próxima tarea que toque `maestros/models.py` |
| Abrir una alerta desde la campana | El enlace de cada alerta lleva a la ficha del invernadero y no llama a `abrir_alerta`: la alerta sigue «no leída» y el punto rojo no se apaga. Está en `docs/disparadores.md` («Cuando exista la primera notificación o alerta», punto 4) | ~~MAE-02c~~ Hecho el 22/11/2026 |

## Abiertos desde MAE-02c (22/11/2026)

- **Fuera de «Permitido fuera de la app»:** `config/urls.py` (`path("alertas/", ...)`, aprobada al planificar) y `core/tests/urls_prueba_acceso.py` (la misma línea; sin ella fallan dos pruebas de `core` que arman el marco con ese URLconf, como con MAE-04 e INV-01). Agregar ambos a «Permitido fuera de la app» de la tarea.
- **La entrada «Alertas» no tiene contador.** La tarea lo pedía y `core.menu` no lo admite. Corregir el texto de la tarea o decidir ampliar el menú (disparador nuevo en `docs/disparadores.md`).
- **Nombre de un tipo no registrado.** La tarea no decía qué mostrar: se muestra el código guardado (columna, filtro y detalle). La severidad sale de la guardada (MD-109). Anotarlo en el extracto y en `docs/api/alertas.md`.
- **Una regla de CSS nueva** (`.alerta-punto`, en `maestros/static/maestros/css/alertas.css`): no hay una clase equivalente para un punto dentro de una fila.
- **Alertas de un invernadero inactivo.** La consulta no filtra por el estado del invernadero (R3 habla del estado de la alerta; `para` tampoco): figuran en el listado. Al Agrónomo, el detalle no le ofrece «Ver invernadero» (esa ficha no está en su alcance). Decidir si una baja de invernadero debería sacarlas del listado.
- **El detalle solo responde a GET** (HEAD da 405) y no se cachea, porque abrirlo cambia la lectura. Escribirlo en R7 del extracto.
- **Filtros inválidos:** un `invernadero` no numérico, negativo, cero o fuera de rango da una lista vacía con el mensaje del filtro, sin error.
- **R4 y el prototipo.** El extracto atribuye «la más reciente primero» a `alertas()` del prototipo, pero este conserva el orden previo dentro de cada nivel. Se implementó lo que dice R4.
- **Sigue pendiente** el docstring de `AlertaQuerySet.no_leidas` (esta tarea no tocó `maestros/models.py`).
- **Pendientes de Drive** (no tengo escritura): la postcondición de CU-46 con la propuesta A, «Solo cambia el estado de lectura de la alerta que el usuario abre; el listado y la búsqueda no cambian nada» (pendientes_CU), y el origen de la alerta (R6) cuando existan Hardware, Telemetría, Merma y SolicitudRevisión.
- **Sin verificar:** HTMX en vivo y el aspecto de las pantallas en un navegador real (no hay pruebas de navegador, por regla).

## Abiertos desde MAE-02d (22/11/2026)

- **Comando `cargar_datos_de_verificacion`** (`maestros/management/commands/`, con sus pruebas): lo exige CLAUDE.md, pero no estaba en «Permitido fuera de la app» ni en ningún documento. Va en `maestros` porque `core` no puede importar sus modelos (A1). No crea ni toca ningún Gerente (D-09). Los correos llevan siempre el número (`agronomo@prueba1.local`). Las próximas tareas lo amplían: si una app de nivel mayor tiene que hacerlo, decidir si se muda. Agregarlo a «Permitido fuera de la app» de la plantilla de tarea. *(Actualización 23/11/2026, IOT-03: ya se decidió: el comando es uno solo, en `core`, con una función por app; la de `maestros` vive en `maestros/verificacion.py`; `docs/patrones/datos_de_verificacion.md`.)*
- **`maestros/servicios/invernaderos.py`** no figuraba en los pasos, pero es donde vive `items_de_campana` (paso 5).
- **`ItemDeAlerta` en `core/extensiones.py`:** su comentario dice que `url` lleva «a la ficha del invernadero» (ya no es cierto desde MAE-02c). No se tocó (nada de `core`); corregir cuando se toque ese archivo.
- **Un registrante registrado en dos pasos:** la misma función para `("a",)` y después para `("a", "b")` queda como dos pares y se la llama dos veces. No pasa con el uso previsto; si una app registra en dos pasos, agrupar por función.
- **Base de pruebas `test_infoponia`:** hubo que recrearla una vez (sin `--keepdb`, autorizado) por una historia de migraciones inconsistente tras integrar PRD-02 (`produccion.0002` antes de `core.0020`). Si el CI o otro equipo ve el mismo error, es lo mismo.
- **Sin verificar:** el paso por `alertas:ir` desde la campana con una app real (ninguna registra enlaces todavía): lo cubren las pruebas con registrantes falsos, incluida la de punta a punta.

## Abiertos desde MAE-03 (20/11/2026)

- **Agrónomo ajeno:** la «Verificación a mano» y el paso 4 de la tarea decían que ve los sectores sin acciones; manda la regla 1 de PROD-CNS-SCT y D-28: recibe 403. Texto corregido en la tarea.
- **Modelo (`docs/modelo/maestros.md`):** `nombre_sector` de hasta 40 caracteres y los códigos de perfil `hoja_verde`, `pastura`, `frutos_grandes`, `frutos_pequenos`, `flores` y `hierbas` no estaban fijados. Pasar a la ficha.
- **Notificación de PROD-MOD-CLT b:** el CU no fija el texto. Título «Cambió el cultivo {anterior}», detalle «{Nombre Apellido} lo renombró a {nuevo}. Sus variedades siguen igual.»; una sola llamada a `notificar_a_varios`, sin el invernadero de cada destinatario (el prototipo lo incluía). Se notifica solo a Agrónomos activos de invernaderos activos, sin el actor. Pasar al CU.
- **Regla 4 de PROD-MOD-SCT y de PROD-BAJ-SCT:** la advertencia se dispara cuando el sector activo es el último de su tipo (como `ultimoAviso`), aunque no haya lotes ni variedades afectados; un sector fuera de servicio no la dispara. En la baja, los impedimentos van antes que la advertencia. Aclarar en el CU.
- **API de `maestros`:** se hizo `registrar_efecto_de_baja_de_sector` y no `pasar_a_fuera_de_servicio` (queda para PRD-04). `bloquear_sectores` verifica también que el invernadero esté activo. `variedades_de_cultivos` usa lo propio de `maestros` también para un cultivo que el registrante no trae.
- **Interfaz:** el menú «⋯» es un `<details>` propio de `maestros` (no existe el componente en `core`). «Volver a activar» muestra un texto genérico (la fecha y el motivo son de PRD-04). «Renombrar» muestra siempre el aviso de semillas e invernaderos: sin JavaScript no se sabe si el nombre cambió.
- **Al Gerente, toda ruta de cultivos le da 404, también con otro método HTTP** (no 405), para no delatar la ruta.

## Abiertos desde MAE-04 (21/11/2026)

- ~~**Contraste del color principal:** el sistema no valida el contraste; un color muy claro hace ilegible el texto blanco de los botones (ADM-MOD-ORG; fuera de alcance de MAE-04).~~ **Resuelto por D-110 y UI-09 (30/11/2026).**
- **Permisos explícitos fuera de «Límites»:** `core/tests/test_usr_ini_ses.py` (solo `test_d24…`, que ahora vacía el punto de extensión de identidad), `core/tests/urls_prueba_acceso.py` (una línea, `path("configuracion/", include("maestros.urls_configuracion"))`) y `config/urls.py` (una línea para `/configuracion/`). Quien agregue otra entrada del menú de `maestros` tiene que sumarla también a ese urlconf de prueba.
- **Lo implementado distinto de lo escrito:** la entrada del menú se registra con `registrar_entrada` desde `ready()` (al final del menú del Gerente), no en `core/menu.py`; las rutas están en `maestros/urls_configuracion.py` (la tarea no fijaba la URL); la rama real es `feature/mae-04-configuracion-y-organizacion`.
- **Decisiones de aplicación sin documento:** colores guardados en mayúsculas; error de orden de colores en el color cargado fuera de orden; opcional vacío como nulo en la auditoría; guardar sin cambios confirma igual el aviso; tope de cada parámetro igual al entero de la columna. Pasar a la ficha de `PerfilOrganizacion` y a ADM-MOD-ORG.

## Abiertos desde INV-01 (21/11/2026)

- **Permisos explícitos fuera de «Límites»:** una línea `path("inventario/", include("inventario.urls"))` en `config/urls.py` y otra en `core/tests/urls_prueba_acceso.py`.
- **Lo implementado distinto de lo escrito:** el menú se registra con `registrar_entrada` desde `InventarioConfig.ready()`, no en `core/menu.py`; la tarea pide «filtros» pero el prototipo no los tiene en el catálogo ni en las categorías, así que no se hicieron; la baja de categoría confirma en una ventana (el prototipo usa un aviso directo); la rama real es `feature/inv-01-tipos-de-insumo-y-catalogo`; los textos del prototipo («Ingrese», «Habilítelo») pasan al voseo del sistema.
- **Decisiones de aplicación sin documento:** las 15 del «Cierre» de la tarea (`tipo_movimiento`, `CheckConstraint` extra de `TipoInsumo`, `isnull=False` explícito, unidades en minúscula en la base, `max_length=30`, claves de `motivo_ajuste`, clave de alertas `insumo:<id>`, lote inicial como `ajuste_positivo`/`carga_inicial`, claves de auditoría, aviso MOD-INS en una llamada, insumo de un invernadero sin Agrónomo no gestionable, bloqueos solo si cambia el valor, baja sobre habilitaciones de invernaderos inactivos, orden de categorías, pantallas). Pasar a la fila de decisiones si el equipo las confirma.

## Abiertos desde DIA-01 (21/11/2026)

- **Lo implementado distinto de lo escrito, o que la tarea no decía:**
  - Solo un registro idéntico de un paso (código, nombre, orden y función) es idempotente; el mismo código y la misma función con otro nombre u otro orden dan `RuntimeError`. D-56 y la tarea solo nombraban el código con otra función y el orden repetido.
  - `--fecha` exige `AAAA-MM-DD` con ceros: `strptime` acepta `2026-1-5`, por eso se compara además con `isoformat()`.
  - Los textos de la salida del comando (encabezado «Proceso diario del AAAA-MM-DD.», cierre «Pasos correctos: N · fallidos: N.», «No hay pasos registrados.») no estaban fijados en D-56. Conviene anotarlos en D-56 si INV-02 o el cron los usan.
  - La fecha se valida antes que `--listar`: `--listar --fecha 2026-13-01` da error. Sin pasos registrados, `--solo <cualquier código>` dice «No hay pasos registrados.» y termina en 0, en lugar de «código inexistente».
- **Pendiente para INV-02 y las demás apps:** registrar sus pasos con `registrar_paso_diario` desde su `AppConfig.ready()`. Si registran un orden que ya usa otro paso, `ready()` lanza `RuntimeError` al arrancar: es lo buscado, pero conviene que lo sepan.

## Abiertos desde INV-02 (21/11/2026)

- **Lo implementado distinto de lo escrito, o que la tarea no decía** (detalle en el «Cierre» del archivo de la tarea):
  - Rama distinta de la de la tarea; prefijo de pruebas de extensión: la tarea pide `test_extension_...` y `.claude/rules/pruebas.md` pide `test_ext_...`.
  - `reevaluar_alertas_del_insumo` recibe el id (`docs/api/stock.md`), no el objeto (`docs/patrones/stock.md`): unificar el patrón.
  - Servicios de `InsumoInvernadero`: validación después de los bloqueos; `habilitar_insumo` siempre reevalúa; los ganchos de la baja filtran `reservas_activas` y auditan con el actor de la baja.
  - `registrar_salida_por_consumo`: `ValueError` ante datos inválidos, consolida lotes repetidos, crea o incrementa el faltante y no audita.
  - Ajuste: recuento de todos los lotes, no se sube un lote vencido, tope del faltante como destino, huella con lotes y reservas, sin `cambios` si el stock neto no cambia, redondeo mitad hacia arriba, se puede ajustar la existencia activa de una semilla dada de baja.
  - Vencimientos: sin Agrónomo activo no se alerta (manda el CU sobre D-41); audita con `usuario=None` por alerta creada; el paso diario lanza el error al terminar; el comando importa `_leer_fecha` de `proceso_diario`.
- **Cambio de criterio en el paso 8 de INV-02 (revisión a mano, 21/11/2026):** la tarea decía «la pantalla se actualiza tras cada dato». Ahora el ajuste valida y calcula solo con «Ver resumen» y «Confirmar ajuste»; los selectores redibujan sin validar. Corregir la frase del paso 8 de la tarea y, si hay un caso de uso con ese texto, también ahí.
  - Dos pruebas de INV-01 cambiadas (redirect del inicio de `/inventario/` y del alta de insumo).
  - La tarea dice que de «Cuando existan los pedidos de `compras`» «los tres puntos ya existen»: la sección tiene dos.
- **Para decidir:** si D-41 (sin Agrónomo, la alerta va al Gerente) debe corregirse o si la revisión de vencimientos es la excepción que fija el CU.
- **Sin verificar:** HTMX en vivo y el aspecto de las pantallas en un navegador real (no hay pruebas de navegador, por regla).

## Abiertos desde MAE-05 (21/11/2026)

- **Fuera de «Permitido fuera de la app», con permiso expreso del estudiante:** el ícono `truck` en `core/templatetags/iconos.py` (una línea, copiada de `logistica_transportista.html`).
- **«Transportistas» sin etiqueta en la auditoría.** `RegistroAuditoria.ETIQUETAS` (`core/models.py`, fuera de lo permitido) no tiene la clave `transportistas`: el detalle de `modificacion_invernadero` se ve con la clave tal cual. Sumarla en una tarea chica de `core`.
- **Cuenta reactivada de un Transportista con fila en un invernadero inactivo (D-55, punto 8).** Queda activo en un invernadero inactivo: no se puede quitar (regla 5 de PROD-MOD-INV), pero sí trasladar. Ningún documento lo cubre; decidir si el invernadero inactivo debe dejar quitarlo.
- **Interpretaciones sin texto en la tarea:** el origen de un traslado se bloquea con `select_for_update(no_key=True, of=("self",))` y puede estar inactivo; `candidatos` devuelve `Candidato(transportista, invernadero)` y ordena en la base (`Lower(...)`, con collation); un id que no es de un Transportista da 404; quitar a un inactivo también notifica; sin elegir a nadie la ventana dice «Elegí un transportista.»; el texto del impedimento va en singular y plural («Tiene 1 transportista activo» / «Tiene N transportistas activos»), no con «(s)»; el contador de «Personal por asignar» dice «1 pendiente».
- **Sin traducción de `IntegrityError`.** La restricción única es un respaldo: el bloqueo de la cuenta la hace inalcanzable y la tarea no da un código para ella.
- **La ventana «Agregar» no resalta el candidato elegido.** Usa radios nativos dentro de `label.opt`; el prototipo marca la opción con `aria-pressed`, que hoy no se actualiza sin JavaScript.
- **Sin verificar:** HTMX en vivo y el aspecto de las pantallas en un navegador real (no hay pruebas de navegador, por regla).

## Abiertos desde el lote C6 de «Comercial 1» (22/11/2026)

| Tema | Qué falta | Cuándo |
|---|---|---|
| ~~D-68, puntos 5 a 9~~ | Los propuso Claude en el lote C6 (los puntos 1 a 4 los validó el estudiante antes de escribir). Los más discutibles: guardar `SolicitudRevision.entrega` aunque el modelo la deduzca (punto 5); la tabla `IntentoFallido`, que el modelo no tiene (punto 6); `cant_perdida` y `cant_devuelta` en la línea (punto 7); la vigencia calculada del enlace de confirmación (punto 8) | **Validados el 22/11/2026** |
| Estado de paso entre COM-06a y COM-06b | Las entregas de suministro concretadas en ese lapso reciben el comprobante sin enlace y quedan «no confirmado» para siempre (COM-06b no les crea enlace). No rompe datos | Programar COM-06b enseguida de COM-06a |
| COM-04a suma lo de `produccion` de las entregas | Decisión del estudiante (D-68, punto 3): COM-04a, ya escrita y validada en el C5b, suma la sección 10 de `docs/api/produccion.md`. Si COM-04a ya se hubiera programado, lo haría COM-06a con otra migración de `produccion` | Al programar COM-04a |
| Exceso de envases: la utilizada real | Con la opción A, `ReservaInsumo.cantidad_utilizada` guarda la utilizada **topeada** en la reservada; la real queda en el consumo (que la incluye) y en la auditoría. Una consulta futura de «utilizado por orden» tiene que leer el consumo, no la reserva | Al escribir una consulta de envases |
| Aviso a «quien registra los asientos manuales» | COM-ATN-ENR (postcondición b) lo pide; ese rol es de la ronda de contabilidad. Hasta entonces se avisa a los Gerentes activos y al Vendedor | Ronda de contabilidad |
| Planificada de una línea concretada | Después de concretar, la planificada se lee como `entregada + perdida + devuelta` (las reservas de un detalle rechazado quedan «liberadas» y ya no la dan). Lo que COM-05a1 calcula de las reservas vale solo «a realizar» | Ya resuelto en el código (D-68, punto 7) |
| Correo del intento fallido al cliente | COM-CNC-ENT 4a dice «notifica al cliente»: se hace por correo, con el resultado en `estado_aviso_cliente` y el reintento del paso 50 (como los demás correos de la entrega) | — |
| Pendientes de Drive del lote C6 | pendientes_CU: nada nuevo de los casos de uso (los cambios son del código). pendientes_MD: proponer que el modelo registre los intentos fallidos (D-68, punto 6; tema abierto de COM-RSV-QJA). MD-132, MD-136 y MD-137 ya están en «MD · Cambios… (comercial)» | Al pegar en Drive |

## Abiertos desde el lote C7 de «Comercial 1» (22/11/2026)

| Tema | Qué falta | Cuándo |
|---|---|---|
| D-69, puntos 9 a 17 | Los propuso Claude con el lote (los puntos 1 a 8 los validó el estudiante antes de escribir). Los más discutibles: guardar lo descontado y lo reintegrado en la solicitud (punto 9); la copia de la resolución en `Anulacion` (punto 10); el disparo de COM-RSV-SUM con `on_commit` en el mismo pedido (punto 13); la severidad `CRITICA` de «suministro resuelto» (punto 14) | **Cerrado el 25/11/2026:** los validó el estudiante al empezar COM-07a |
| Estado de paso entre COM-07a y COM-07b | Una aceptación que supera los tolerados deja el contrato «vigente» con más incumplimientos que los tolerados; el paso 33 de COM-07b lo resuelve en su primera ejecución. Mientras tanto, la pre-reserva y la planificación siguen actuando sobre ese contrato (lo que creen, COM-RSV-SUM lo deshace). No rompe datos | Programar COM-07b enseguida de COM-07a |
| Notificaciones sin enlace (D-42) | La regla 6 de COM-CNS-SRV pide abrir la ficha desde la notificación; hoy la notificación nombra la solicitud y la pestaña la busca por número (D-69, punto 16). El Gerente tiene la alerta, que sí tiene enlace | Cuando las notificaciones tengan enlace |
| Recordatorio de solicitudes pendientes | Temas abiertos de COM-EVL-DSC y de COM-RSV-QJA: no hay plazo ni recordatorio; mientras tanto, el contador de la pestaña y el grupo del panel | Al decidirlo con el Jardín Botánico |
| Quién ejecuta el reintegro | «El reintegro se considera hecho al aceptar» (los dos casos de uso): nadie recibe un aviso para hacerlo. Hoy queda en la ficha (monto y medio) y en el comprobante | Al decidirlo con el Jardín Botánico; la ronda de contabilidad |
| La alerta «período sin cobertura completa» al resolver un contrato | COM-RSV-SUM no lo dice; COM-07b la resuelve (regla 7 de 8.18). Anotarlo en pendientes_CU | Al pegar en Drive |
| Un registro de auditoría por COM-RSV-SUM | La postcondición m pide que las cancelaciones de PROD-CNL-ORD dejen «sus propios logs»; el código deja uno solo con todo lo afectado (como COM-CNL-CVT, D-36). Anotarlo en pendientes_CU | Al pegar en Drive |
| `avisar_agronomo` en las dos cancelaciones incluidas | Argumento nuevo de COM-07b (por omisión `True`): el Agrónomo recibe una sola notificación por invernadero en una resolución (situación 9 de COM-RSV-SUM) | Al programar COM-07b |
| El extracto de COM-RSV-SUM | El plan decía `comercial/suministro.md`; va en `comercial/resolucion.md` porque `suministro.md` ya pasa de mil líneas y COM-07b no necesita leer COM-PCT-SUM ni COM-MOD-SUM. `suministro.md` remite al nuevo | — |
| Pendientes de Drive del lote C7 | pendientes_CU: COM-EVL-DSC v0.3 con la extensión 6d (MD-115) y «Lo sigue: COM-ANL-SRV»; COM-ANL-SRV v0.2 con la alerta (D-69 punto 4), los bloqueos 2a y 2c (punto 5) y la bitácora (punto 6); COM-CNS-SRV, regla 6 (punto 16); COM-RSV-SUM, las dos filas de arriba. pendientes_MD: el tipo de bitácora «anulación de una resolución»; que MD-115 diga que el descuento y el reintegro se registran en la solicitud | Al pegar en Drive |

## Abiertos desde el lote C8 de «Comercial 1» (23/11/2026)

| Tema | Qué falta | Cuándo |
|---|---|---|
| D-94 completa | La propuso Claude con el lote (el estudiante pidió escribirlo sin validar el corte antes). Los más discutibles: el corte en tres (punto 1), R154 como `LineaPago` y no `Entrega.pago` (punto 2), la fecha del cobro que corrige uno anulado (punto 10) y las fechas del indicador de faltantes y rechazos (punto 15) | Al validar el lote C8 |
| Número de la decisión del C8 | El contexto del C8 decía «desde D-80», pero D-80 a D-83 ya las usaron IoT y producción. Con la regla de `docs/decisiones/README.md` («Numeración») es **D-94**; si al abrir el PR está tomada, se renumera | Al abrir el PR del lote |
| Estado de paso entre COM-08a y COM-08b | Un cobro mal registrado no se puede anular; la extensión 2b de COM-ANL-SRV bloquea para siempre la anulación de una solicitud cuya entrega se cobró con descuento; COM-CNL-CVT sigue rechazando `venta_con_entregas_concretadas`. No rompe datos | Programar COM-08b enseguida de COM-08a |
| R154 en el modelo | Entrega → PagoCliente = 0..1 no admite el cobro anulado y el correcto de la misma entrega (MD-136): pasa a 0..\*, con a lo sumo un pago vigente. Anotarlo en pendientes_MD | Al pegar en Drive |
| La fecha del cobro anulado (7a de COM-ANL-CBR) | COM-REG-CBR v0.2 dice «sin fechas retroactivas»; PCU 14 decide que propone la del cobro anulado. D-94 (punto 10) la acota: solo el Gerente, solo las entregas del cobro anulado, una vez. Anotarlo en pendientes_CU (COM-REG-CBR v0.3) | Al pegar en Drive |
| La indemnización por día después de modificar la cláusula | El atraso se calcula con la cláusula del suministrado **al cobrar** (regla del caso de uso); MD-132 fijó el vencimiento, no el monto por día. Si COM-MOD-SUM cambia ese monto, las entregas ya vencidas y sin cobrar usan el nuevo. Confirmar con el Jardín Botánico si debería ser el vigente al concretar | Al validar el lote C8 |
| La alerta «pago en mora» con el invernadero dado de baja | La API no crea alertas de un invernadero inactivo: la entrega queda en mora sin alerta (el aviso al Vendedor y el correo salen igual). El Gerente la ve en «Cobranza» | Si el Jardín Botánico lo pide |
| Fechas del indicador 7 de COM-CNS-EST | El modelo no guarda la fecha de la decisión del cliente ni la del rechazo: D-94 (punto 15) usa `fecha_pendiente_decision`, la concreción de la entrega y la cancelación de la venta. Anotarlo en pendientes_CU | Al pegar en Drive |
| Índice para las estadísticas | Si `test_com_cns_est.py` muestra consultas lentas por `fecha_resolucion_orden`, hace falta un índice en `OrdenTrabajo` (migración de `produccion`): no entra en COM-08c | Al programar COM-08c |
| `ordenes_cancelables` y las cosechas | El código de PRD-01 cruza `TIPOS_DE_PRODUCCION` con `TIPOS_QUE_CANCELA_PRODUCCION` y no lista cosechas; D-67 (1e) esperaba que COM-04a las mostrara. Corrección del C8: COM-02 ya no le pone `exclude` y COM-04a la cambia para que liste todos los de `TIPOS_DE_PRODUCCION`, con la acción «Cancelar» de `comercial` en la fila de una cosecha. A validar | Al validar el lote C8 |
| Pendientes de Drive del lote C8 | pendientes_CU: COM-REG-CBR v0.3 («en mora»; la fecha de 7a; «Lo sigue: COM-ANL-CBR»; COM-VNC-PAG como paso 30); COM-VNC-PAG v0.2 («pago en mora»; la regla 7 definida); COM-CNS-EST (fechas del indicador 7). pendientes_MD: R154 en 0..\* | Al pegar en Drive |

## Abiertos desde INV-03 (22/11/2026)

- **Lo implementado distinto de lo escrito, o que la tarea no decía** (detalle en el «Cierre» del archivo de la tarea):
  - **Reactivar es una página de confirmación**, no un botón directo como en el prototipo: la tabla de variedades la arma `inventario` para `maestros` sin recibir el pedido y no puede llevar un formulario con CSRF. Escribirlo en PROD-MOD-VAR (regla 9) si se acepta.
  - **Fuera de «Permitido fuera de la app»:** `core/tests/urls_prueba_acceso.py` (la misma línea de rutas que `config/urls.py`; sin ella las pruebas de interfaz de `core` no resuelven los enlaces).
  - **Tres pruebas existentes adaptadas:** `maestros/tests/test_cultivos_concurrencia.py` (usa `crear_variedad(cultivo, "Crespa")`) y dos de `maestros/tests/test_extensiones_sectores.py` (`test_ext_semillas_sin_registrantes_son_cero` y `test_ext_uso_de_cultivo_sin_registrantes_no_hay_invernaderos`, que ahora aíslan el punto con `mock.patch.object`): con `inventario` instalado esos puntos ya tienen registrante. La fábrica `crear_variedad` también cambió (valores por defecto válidos).
  - **`gestion_de` y `acciones_de`** en `inventario/servicios/variedades.py`: la regla de `puede_gestionar` y `acciones_permitidas` para toda la tabla en una consulta; las dos de antes delegan en ellas.
  - **`habilitar` de INV-02** acepta una semilla activa que llega con `?insumo=`; la lista general sigue sin semillas.
  - **El comando de pruebas de migración** de la tarea no incluía `core` (la migración `core/0016` también se prueba): corregir la tarea.
- **Hueco conocido:** la precondición f de PROD-BAJ-VAR (contratos) no se verifica hasta que `comercial` registre `contratos_abiertos`.
- **`reactivar_variedad` no reevalúa las alertas de stock** de las existencias que quedaron activas (la baja sí). Decidir en PRD-01.
- **`habilitar_insumo` (INV-02) no mira la variedad de una semilla:** la ventana entre habilitar y dar de baja la variedad la cubre la baja con `cambio_simultaneo` (no reintenta, para no bloquear fuera de orden).
- **Variedad sin Agrónomo:** si todos los invernaderos que usan una variedad están sin Agrónomo, nadie la gestiona hasta que el Gerente asigne uno.
- **`renombrar_semillas(actor, cultivo, nombre_anterior)`:** `nombre_anterior` no se usa (el nombre de la semilla se arma con el cultivo y la variedad). Sacarlo de la firma de `docs/api/extensiones_de_maestros.md` o usarlo.
- **Prueba de espacios al borde:** documenta la frontera entre la base (no recorta) y el servicio (recorta antes de comparar).
- **Cruce de concurrencia agregado:** alta de una variedad contra el renombre de su cultivo (la tarea no lo pedía).
- **Sin verificar:** HTMX en vivo y el aspecto de las pantallas en un navegador real (no hay pruebas de navegador, por regla).

## Abiertos desde H2 (20/11/2026)

| Tema | Qué falta | Cuándo |
|---|---|---|
| Registrar H2 en el modelo de Drive | Ítem nuevo de pendientes_MD: `OrdenTrabajo.motivoCancelacion` (texto, obligatorio al cancelar, 1 a 300) y `fechaResolucionOrden` también como fecha de cancelación; ya aplicado en `docs/modelo/produccion.md` (Diferencias n.º 17). Pegalo vos: no tengo escritura en Drive | Antes de cerrar la ronda del modelo |
| Aviso al Vendedor con el motivo (PROD-CNL-ORD, postcondición l) | Fuera de la ronda (D-45). La versión 0.1 del CU no menciona el motivo en ese aviso; ajustarla en Drive (pendientes_CU). Se programa con Cosecha | Cuando exista Cosecha |

## Abiertos desde la planificación de «Comercial 1» (21/11/2026, lotes C0 y C1)

| Tema | Qué falta | Cuándo |
|---|---|---|
| Dónde viven los servicios de cosecha y cámara (P5 de TEC) | D-37 ya ubica los modelos (`Cosecha` y `StockCosechado` en `produccion`, `ReservaStock` en `comercial`). Falta registrar que los casos de uso que tocan reservas viven en `comercial` (regla A3) y resolver que D-56 ubica el paso 20 («vencer partidas en cámara») en `produccion`, aunque PROD-VNC-CAM toca reservas. Detalle en `docs/tareas/ronda_comercial_1.md`, sección 8 | ~~Lote C2~~ **Resuelto en el lote C2: D-59** (vigente) |
| Enlace de una alerta en la campana | `items_de_campana` (`maestros`) lleva toda alerta a la ficha del invernadero, y `Origen` (C5) solo tiene cuatro valores. Comercial necesita llevar a su pantalla y orígenes nuevos (MD-122, MD-133, MD-134). Coordinar con el IoT y con MAE-02c | ~~Lote C3~~ **Resuelto en el lote C3: D-62** (vigente) |
| Cambio de Vendedor de un invernadero | Al asignar otro Vendedor, sus contratos vigentes o abiertos pasan al nuevo (regla 3 de 8.22). Si el saliente conserva otros invernaderos, pendientes_CU (caso 22, MD-46) dice que el Gerente decide contrato por contrato; un suministro puede tomar stock de varios invernaderos del Vendedor. Falta decidir si se hace en la ventana de PROD-MOD-INV (`maestros`, por punto de extensión) o con un caso de uso propio | ~~Lote C2~~ **Resuelto en el lote C2: D-60** (vigente; cambia la regla 8 de 8.21, a corregir en pendientes_MD) |
| PCU, sección 5, en Drive | Dice que antes de comercial va una ronda de contabilidad; D-57 (con PCU 16) dice que no. Corregirlo en pendientes_CU (lo pega el estudiante) | Al pegar PCU |
| Vehículo de un Transportista dado de baja | Ningún caso de uso dice qué pasa con el vehículo cuando se da de baja la cuenta de su transportista: COM-01 lo deja asignado (se ve con la marca «Inactivo» y se puede quitar en COM-MOD-VEH), y Planificar Entrega no lo toma porque el transportista está inactivo. Decidir si la baja de la cuenta debe liberar el vehículo | Lote C5 (COM-05), con la baja de un Transportista |
| Ícono `truck` y MAE-05 | El bloque «Logística» del prototipo de MAE-05 usa el ícono `truck`, que no está en `core/templatetags/iconos.py`, y MAE-05 no tiene ese archivo en «Permitido fuera de la app». COM-01 lo agrega si falta | Al programar MAE-05 |
| Ficha del vehículo | El prototipo no la tiene; COM-01 la arma con el estilo de la ficha del cliente (COM-CNS-VEH, regla 2) | Revisión a mano de COM-01 |

## Abiertos desde el lote C2 de «Comercial 1» (21/11/2026)

| Tema | Qué falta | Cuándo |
|---|---|---|
| Correo a quien no tiene cuenta | `core.correo.enviar_correo` (USR-10) espera una cuenta (`.pk`, `.email`). El comprobante de COM-REG-CVT va a un cliente, que no tiene cuenta: COM-02 le pasa un `Destinatario` de `comercial`, y el registro de una falla dice «cuenta N» con el id del cliente. Si molesta, una función hermana en `core` que reciba solo la dirección (decisión aparte) | Cuando lo usen COM-03 o COM-04 (enlaces al cliente) |
| Comprobante sin reintento automático | La extensión 16a de COM-REG-CVT pide reintentar; no hay cola de envíos. COM-02 guarda el estado y ofrece «Reenviar comprobante» a mano | Si se agrega una cola (fuera del alcance de USR-10) |
| Notificaciones de PROD-ASG-STK | El caso de uso las envía después de confirmar y las reintenta (paso 10, 10a); en el código van dentro de la transacción (D-42), sin reintento. Ya es la regla de todo el sistema («Notificaciones», lote 4) | Al pegar PCU: anotarlo en el caso de uso |
| Alerta de PROD-ASG-STK 5a | El caso de uso pide una alerta propia en una transacción aparte. Se usa la `sin_capataz` de `maestros` (D-41), que ya existe mientras falte el Capataz. Corregir el caso de uso en su próxima versión | Al pegar PCU |
| Recálculo por concurrencia (8a de PROD-ASG-STK) | Con los bloqueos de `docs/patrones/stock_maduro.md` no hace falta: el cálculo ya se hace sobre el stock vigente. Quitar la extensión en la próxima versión del caso de uso | Al pegar PCU |
| Una venta de varios invernaderos | Tema abierto de PROD-ASG-STK: con la regla 7 de 8.6 un detalle puede tomar stock de varios invernaderos (una cosecha y una entrega por cada uno). Observarlo en el uso real | Revisión a mano de COM-02 y COM-05 |

## Abiertos desde el lote C3 de «Comercial 1» (21/11/2026)

| Tema | Qué falta | Cuándo |
|---|---|---|
| Meses del ajuste de un detalle **agregado** al modificar | COM-MOD-SUM cuenta los meses «desde la primera entrega del detalle nuevo»; no distingue el sucesor del agregado con 5b. Se aplica a los dos (`fecha_base_ajuste`, `suministro.md`) | ~~Validación del lote C3~~ **Validado por el estudiante el 21/11/2026** |
| Detalle que se queda sin períodos al acortar la duración | Ningún caso de uso lo dice: COM-03 lo pasa a «finalizado» con su último período como fecha de fin | ~~Validación del lote C3; anotarlo en COM-MOD-SUM al pegar PCU~~ **Validado por el estudiante el 21/11/2026** |
| Contrato con todo finalizado | COM-MOD-SUM no dice qué pasa con el estado del contrato al terminar todos sus detalles: COM-03 lo finaliza si no queda ningún período pendiente; si queda, lo hace COM-06 al concretar el último (disparador «Cuando exista Entrega», punto 5) | Al pegar PCU |
| Detalle finalizado con un período de la ventana que pierde su reserva | Si se cancela la cosecha de un período de un detalle ya finalizado (terminado por COM-MOD-SUM), la pre-reserva no lo vuelve a tomar (solo toma detalles vigentes, PROD-PRR-SUM). Lo trata PROD-CNL-ORD (qué hace con lo no cubierto) | ~~COM-04~~ **Propuesta en D-64, punto 8 (lote C4):** el período con fecha ≤ `fecha_fin_detalle` de un detalle finalizado todavía se debe; la pre-reserva y la cámara lo vuelven a tomar. **Validado el 21/11/2026** |
| Numeración de COM-MOD-SUM | En el documento de Drive los pasos 7 a 12 se numeran otra vez desde 1; las extensiones los citan como 7 a 12. La copia del repo los numera 7 a 12 | Al pegar PCU (corregir el documento) |
| Reintentos de correo y notificaciones en suministros | COM-PCT-SUM 15a, COM-MOD-SUM 11a y PROD-PRR-SUM 5a piden reintentar: no hay cola. Se resuelve igual que en COM-02 («Reenviar comprobante» a mano; notificaciones dentro de la transacción) | Si se agrega una cola |
| Invernadero de la alerta de período | D-63, punto 3: el de la primera reserva del período o el activo de menor id del Vendedor. Ver en el uso real si conviene otra regla | Revisión a mano de COM-03 |
| Calendario en el comprobante | La variación 15a pide «calendario de entregas»; un contrato largo puede tener cientos de fechas. El comprobante muestra primera y última fecha, cantidad de entregas y tramos de precio | ~~Validación del lote C3~~ **Validado por el estudiante el 21/11/2026** |
| COM-RSC-SUM y COM-ANL-RSC en Drive | Los dos casos de uso nuevos están solo en el repo (`suministro.md`). Pasarlos a Drive con la tabla de casos de uso, la propuesta MD-140 y el glosario (texto en el LEEME del lote) | Al pegar PCU y pendientes_MD |
| Plazo de la rescisión | Se conservan los períodos de la ventana de pre-reserva (14 días con la configuración actual). Confirmar con el Jardín Botánico (tema abierto de COM-RSC-SUM) | Revisión a mano de COM-03 |

## Abiertos desde el lote C4 de «Comercial 1» (21/11/2026)

| Tema | Qué falta | Cuándo |
|---|---|---|
| Detalle confirmado que pierde producto de cámara | ~~Ningún caso de uso lo trata~~ **Decidido por el estudiante el 21/11/2026 (opción b, D-64 punto 13):** se intenta cubrir y, si no alcanza, el detalle vuelve a pendiente y el cliente decide de nuevo | Al pegar PCU (PROD-REG-MRM y PROD-VNC-CAM) |
| Orden de la bandeja del Capataz | PROD-CNC-CSC (paso 2) ordena por prioridad y después por fecha; la bandeja de PRD-01, por fecha, prioridad e id, en grupos «Vencidas», «Hoy», «Próximas». COM-04 usa la de la bandeja (una sola para todas las órdenes) | **Validado por el estudiante el 21/11/2026**; falta pegarlo en Drive |
| Numeración de PROD-MOD-CSC y PROD-VNC-CAM en Drive | Los pasos que siguen a la repetición se numeran otra vez desde 1; las extensiones los citan con la numeración seguida. Las copias del repo los numeran seguido | **Validado por el estudiante el 21/11/2026**; falta pegarlo en Drive |
| Asignación de cámara «en segundo plano» | PROD-ASG-CAM pide segundo plano y reintento; no hay cola: corre con `on_commit` en el mismo pedido y la recupera el paso diario 25 (D-64 punto 9) | Si se agrega una cola de tareas |
| Cosechas vencidas sin concretar | Los dos casos de uso de la cosecha lo dejan abierto; la bandeja y la lista las muestran en «Vencidas», sin aviso automático | Con el Jardín Botánico |
| Merma en cámara: ¿alerta o notificación al Agrónomo? | La extensión 10c de PROD-REG-MRM dice «notifica»; la regla 2 de 8.9, «alerta». COM-04 usa la alerta `comercial_merma_camara_reservada` (D-64 punto 10) | **Validado por el estudiante el 21/11/2026**; falta pegarlo en Drive |
| Correo del enlace que no sale | **Validado el 21/11/2026.** D-65 punto 6: el Vendedor puede decidir por el cliente si el envío falla (suma a la extensión 1a de COM-DCD-FLT). No hay reenvío | Al pegar PCU (COM-DCD-FLT); el reenvío, mejora futura |
| Partidas cerradas en la pestaña «Cámara» | Se muestran las agotadas y vencidas de los últimos 30 días (para que la tabla no crezca); el caso de uso no lo fija | Revisión a mano de COM-04 |

## Abiertos desde el lote C5a de «Comercial 1» (22/11/2026)

| Tema | Qué falta | Cuándo |
|---|---|---|
| ~~D-66 y la tercera enmienda de D-62~~ | ~~Las propuso Claude en el lote C5a. Las más discutibles: el corte de COM-05 (punto 1), el agrupamiento de una compra-venta (punto 7) y la restricción de `ReservaInsumo` (punto 8); en D-62, que la campana pase por `alertas:ir` solo con el enlace de una app (punto 3)~~ | **Validadas el 22/11/2026** |
| ~~Riesgo con PRD-01: las entregas son órdenes~~ | ~~COM-05a supone que la lista de órdenes, las cancelables y la bandeja de PRD-01 excluyen `tipo = entrega`, que `cancelar_orden` la rechaza, que `cancelar_orden_incluida` acepta una orden sin sectores ni Capataz y que el registrante de reservas de insumo cuenta todas las órdenes~~ | **Resuelto en la documentación (lote C5b, D-67 punto 1):** los seis puntos están en PRD-01 con sus pruebas; COM-05a1 y COM-05a2 ya no lo completan. Se tacha del todo cuando PRD-01 se mergee |
| La campana y `alertas:ir` | MAE-02c (PR #47) dejó la campana yendo al detalle. MAE-02d suma `alertas:ir` solo para las alertas con enlace de una app (D-62, tercera enmienda, punto 3) | Al programar MAE-02d |
| Acceso al envasado «desde la notificación» | PROD-PNF-ENV (1a y un requisito especial) pide un acceso directo desde la notificación de COM-PNF-ENT; las notificaciones no tienen enlace (D-42). El texto dice dónde está | pendientes_CU (PROD-PNF-ENV); o ampliar `core.notificaciones` con un enlace (cambio de D-42) |
| Entre COM-05a y COM-05b (desde el C5b: entre COM-05a1 y COM-05b) | Mergeada COM-05a y no COM-05b, un transportista con entregas no se puede quitar ni trasladar (`transportista_con_entregas`) y todavía no hay «Asignar transportista»; tampoco se concretan (COM-06). No rompe nada: es un estado de paso | Programar COM-05b enseguida de COM-05a |
| ~~Exceso de envases al concretar~~ | ~~La regla 21 de 8.8 admite usar más envases que los reservados; PRD-01 tiene restricciones que lo impiden~~ | **Cerrado en el lote C6 (D-68, punto 2, opción A, 22/11/2026):** las restricciones no cambian; el exceso va en el consumo del envase |
| ~~Números de decisión de «Comercial 1»~~ | ~~Quedan D-67 a D-69 para los lotes C5b a C8~~ ~~El C5b usó D-67: quedan D-68 y D-69 para C6 a C8~~ ~~El C6 usó D-68: queda D-69 para C7 y C8~~ | **Cerrado el 22/11/2026:** el C7 usó D-69; ~~el C8 empieza en D-80~~ el C8 toma la siguiente libre al escribirse: **D-94** (23/11/2026; `docs/decisiones/README.md`, «Numeración») |
| ~~D-66, punto 3: los datos copiados en `Entrega`~~ | `contrato`, `modalidad_entrega` y `direccion_destino` se guardan en la entrega aunque se deducen de sus detalles. Preocupación del estudiante: que no coincidan. Respuesta del 22/11/2026: las tres son claves que apuntan a las mismas filas (no copian valores), se escriben una sola vez al crear la entrega y su fuente no cambia (una compra-venta no se modifica; COM-MOD-SUM no cambia la dirección de un detalle: crea un sucesor con la misma, MD-131). Propuesta de refuerzo: una sola función las escribe, el servicio rechaza un detalle de otro contrato, modalidad o dirección, y `verificar_invariantes_de_entregas` lo revisa en cada prueba que escribe. La otra opción es no guardarlas y calcularlas desde los detalles | **Cerrado el 22/11/2026: opción A** (guardarlas con los refuerzos; D-66, punto 3) |
| Pendientes de Drive del lote C5a | pendientes_CU: COM-PNF-ENT (D-66 punto 7; la postcondición n de PCU 8 ya está decidida) y PROD-PNF-ENV (1a). «CU extendidos»: la tercera enmienda de D-62 no toca casos de uso. pendientes_MD: nada nuevo (lo del modelo es del código, `docs/modelo/comercial.md`, «Pendientes de MD») | Al pegar en Drive |

## Abiertos desde el lote C5b de «Comercial 1» (22/11/2026)

| Tema | Qué falta | Cuándo |
|---|---|---|
| ~~D-67~~ | ~~La propuso Claude en el lote C5b. Las más discutibles: crear en PRD-01 los cinco valores del tipo y probar con órdenes sueltas (punto 1d); `cancelar_orden` también rechaza la cosecha (punto 1b); los nombres COM-05a1 y COM-05a2 (punto 2); cancelar los detalles confirmados sin entregar (punto 4)~~ | **Validada el 22/11/2026** |
| ~~La cosecha en `TIPOS_DE_PRODUCCION` desde PRD-01~~ | ~~Lo pidió así el estudiante (lista final con las tres), pero COM-02 oculta las cosechas hasta COM-04a: queda un `exclude` temporal en COM-02 (D-67, punto 1e). La otra opción es que PRD-01 deje la constante con siembra y transición y que COM-04a sume la cosecha (sin `exclude`)~~ | **Cerrado el 22/11/2026:** queda como está (la constante con las tres y el `exclude` temporal de COM-02), por el traspaso del Capataz (D-67, alternativas) |
| Estados de paso entre las partes | Entre COM-03a y COM-03b, un suministro reserva solo los períodos de la ventana (no hay pre-reserva diaria). Entre COM-04a y COM-04b, lo que entra a la cámara no se asigna solo (el paso 25 lo recupera después). Entre COM-04a y COM-04c, una venta «pendiente de decisión del cliente» no tiene enlace ni pantalla para decidir. Entre COM-05a1 y COM-05a2, las entregas no tienen envasado ni aparecen en el panel ni en las fichas. Ninguno rompe datos | Programar cada parte enseguida de la anterior |
| COM-CNL-CVT: los detalles «confirmados» | El caso de uso dice que no se cancelan porque están «ya entregados»; en el sistema un detalle se confirma también al aceptar un faltante, antes de entregarse. Se cancelan los confirmados sin línea en una entrega concretada (D-67, punto 4) | **Validado el 22/11/2026.** Falta pegarlo en pendientes_CU (COM-CNL-CVT, regla «Detalles afectados») |
| COM-CNL-CVT: la descripción con «otro» | El caso de uso la deja opcional siempre; con «otro» sin descripción el motivo no dice nada. Sugerencia: obligatoria con «otro», como en la rescisión (COM-RSC-SUM) | pendientes_CU (decide el estudiante) |
| COM-CNL-CVT con entregas concretadas | La extensión 6a cobra lo entregado con `PagoCliente` (desde el lote C6 lo crea COM-06a, D-68 punto 4; el cobro de 6a sigue en COM-08); antes de COM-06 no puede darse. COM-05b rechaza `venta_con_entregas_concretadas` y COM-06 y COM-08 lo completan (`docs/disparadores.md`, «Cuando exista Entrega», punto 9). Entre COM-06 y COM-08 una venta de varios invernaderos con una entrega concretada no se puede cancelar | Al escribir C6 y C8 |
| ~~«La cancelación de entregas en PROD-CNL-ORD» del pedido del lote C5b~~ | ~~La «Cancelación de una entrega» ya la trajo el lote C5a (COM-05a1). Se interpretó como la inclusión desde COM-CNL-CVT (cosechas y entregas de la venta, con el aviso al cliente por el comprobante): sección nueva de `cancelar_orden.md`~~ | **Cerrado el 22/11/2026:** el estudiante confirma que está cubierto (sección «la compra-venta cancelada» de `cancelar_orden.md`) |
| Pendientes de Drive del lote C5b | pendientes_CU: COM-CNL-CVT (los dos de arriba); COM-ASG-TRP: la regla de «Transportista en el invernadero» ya está aplicada en el extracto (igual a 3a). pendientes_MD: nada nuevo (MD-130 ya está; las restricciones son del código) | Al pegar en Drive |

## Abiertos desde PRD-01 (22/11/2026)

- **Lo implementado distinto de lo escrito, o que la tarea no decía** (detalle en el «Cierre» de `docs/tareas/produccion/PRD-01-siembra-ordenes-y-bandeja.md`):
  - **Semillas en «Habilitar insumo» (desvío de INV-02, corregido en PRD-01 con permiso explícito del estudiante, 22/11/2026):** INV-02 sacó las semillas de la lista de «Habilitar insumo» y del botón del Catálogo (solo se habilitaban desde «Qué sigue» de la variedad), contra la regla 2 de CMP-HAB-IIN y la regla 3 de CMP-CNS-INS («incluidas las semillas»). Un segundo Agrónomo no podía habilitar la semilla de una variedad ya creada y la extensión 8b de PROD-PNF-SMB quedaba sin salida. Ahora la lista de `inventario:habilitar` y el botón del Catálogo incluyen las semillas activas, y PRD-01 enlaza a `inventario:habilitar?insumo=<semilla>&invernadero=<invernadero>` (`ErrorDeProduccion.datos`). Tocó `inventario/views_existencias.py`, `inventario/templates/inventario/catalogo/lista.html` y tres pruebas (dos de INV-02/INV-03 cambiadas y cinco nuevas). Falta anotarlo en el «Cierre» de INV-02 y en el de INV-03 (el parche de `?insumo=` ya no hace falta).
  - **`OrdenTrabajo.tipo_orden`, no `tipo`** (D-81): `OrigenDocumento` ya tiene `tipo` y Django no admite el mismo nombre en la hija. Corregir `docs/modelo/produccion.md`, `docs/api/produccion.md` y las tareas COM-02, COM-05a1/a2 e IOT-07 (el valor, `OrdenTrabajo.Tipo`, y las constantes no cambian).
  - **Una línea de `contabilidad/models.py`** (archivo mergeado, con permiso): `OrigenDocumento.save()` valida con `OrigenDocumento.Tipo.values` y no con `self.Tipo`, que `OrdenTrabajo.Tipo` tapaba. Sin migración.
  - **`traspasar` devuelve las instancias tocadas** (D-81): actualizar `docs/api/extensiones_de_maestros.md` (contrato) y el último párrafo del «Traspaso del Técnico» de `docs/casos_de_uso/iot/mantenimiento_automatico.md`.
  - **Cuatro códigos de error que no estaban en `docs/api/produccion.md`:** `insumo_no_elegible`, `prioridad_invalida`, `descripcion_larga` y `variedad_inactiva`. Agregarlos a la sección 1.
  - **Textos de los impedimentos y avisos** (baja de sector, de invernadero y de variedad; avisos de cambio de tipo): los casos de uso no traen el texto literal; son de PRD-01, en voseo.
  - **`ordenes_cancelables` filtra por `TIPOS_DE_PRODUCCION` y por `TIPOS_QUE_CANCELA_PRODUCCION`:** no lista cosechas, que se cancelan por `comercial.cancelar_cosecha` (D-64). `docs/api/produccion.md` (secciones 2 y 9) dice que lista los de `TIPOS_DE_PRODUCCION`: corregir o decidir en COM-04a.
  - **Traspaso del Capataz:** pasan al entrante todas las órdenes «a realizar» del invernadero que no sean suyas (no solo las del saliente), para que también las reciba quien se asigna después de un rol vacío (MD-60).
  - **17b de PROD-CNC-SMB:** el total de los lotes elegidos no puede superar lo consumido y lo que no cubren sale del «faltante sin lote» (el caso de uso dice a la vez «igual» y «lo que no cubren sale del faltante»).
  - **Siete pruebas existentes adaptadas** porque ahora `produccion` registra sus puntos de extensión: dos de `inventario/tests/test_stock_lectura.py` y las cinco de `ExtensionesDeSectoresTests` en `maestros/tests/test_extensiones_sectores.py`. Solo se aísla la lista de registrantes; no cambia lo que afirman.
  - **Fechas de etapas posteriores a la primera:** `None` hasta PRD-02 (ver `docs/disparadores.md`, «Cuando exista TransicionEtapa»).
- **Pantallas: lo que se corrigió del prototipo** (D-61): el Capataz, sin menú lateral, llega a «Mis órdenes» desde el Inicio y su enlace «Ver todas»; el Gerente ve la lista y el detalle en solo lectura; «Cancelar orden» suma el motivo y el resumen; «Concretar siembra» permite elegir los lotes de insumo (17b). **Revisar con el estudiante** si la bandeja del Capataz necesita una entrada de menú propia en el marco de celular.
- **Panel «Ritmo sostenible»** (`ritmo`, `ritmoPanel` del prototipo): recortado (paso 9). No está en ningún caso de uso. Decidir si se retoma o se descarta.
- **Pruebas que la tarea pedía y no están:** «precio de referencia vacío» (`InsumoInvernadero.referencia_precio` es obligatorio y mayor que cero desde INV-01; `docs/patrones/costo_del_lote.md` dice que no lo es: corregirlo). «Cancelar contra planificar otra transición» pasa a PRD-02. «Concretar contra cancelar» quedó en `test_cancelar_concurrencia.py`.
- **Hueco en `inventario`:** `registrar_salida_por_consumo` solo manda lo que falta al «faltante sin lote» si recibe algún lote de la existencia; con una existencia sin ningún lote no se puede registrar el consumo. No pasa en el flujo normal (reservar exige haber tenido stock y los lotes no se borran). Decidir si `inventario` suma un parámetro `resto`.
- **Sigue abierto de INV-03:** si `reactivar_variedad` debe reevaluar las alertas de las existencias activas (`docs/disparadores.md`, «Cuando exista PRD-01», punto 2).


## Abiertos desde PRD-02 (22/11/2026)

- **Lo implementado distinto de lo escrito, o que la tarea no decía** (detalle en el «Cierre» de `docs/tareas/produccion/PRD-02-transicion-de-etapa.md`):
  - **`TransicionEtapa.bitacora_de_transicion`, no `bitacora`** (D-83, aprobada el 22/11/2026): `OrigenDocumento` ya tiene el accesorio `bitacora` hacia su hija `Bitacora` y Django lo rechaza (`models.E006`). Corregir `docs/modelo/produccion.md` (ficha `TransicionEtapa`, R080) y `docs/api/produccion.md`.
  - **Tres códigos de error que no estaban en `docs/api/produccion.md`** (D-83): `causa_invalida` (campo `causa`), `descripcion_larga` (campo `descripcion`, hasta 300 caracteres en la merma) y `lote_sin_plantas` (extensión 4a de PROD-CNC-TRN). Agregarlos a la sección 1.
  - **`lotes_trasladables(actor)` devuelve todos los lotes del Agrónomo con su `motivo`** (`ultima_etapa`, `transicion_a_realizar` o `sin_capataz`), no solo los trasladables, para que la pantalla los muestre deshabilitados con su explicación (extensiones 3a y 3b). `docs/api/produccion.md`, sección 2, dice «los lotes trasladables».
  - **Datos que la persona vio:** `DatosDeTransicion` suma `cantidad` y `etapa_actual_id` y `DatosDeConcrecionDeTransicion`, `cantidad`; si cambiaron al confirmar, `cambio_simultaneo` con el dato nuevo (13a, 13b y 13c), comparados después de bloquear el lote. Documentarlos en `docs/api/produccion.md`.
  - **Tipos de alerta de la merma:** la documentación no daba nombre ni severidad. `produccion_merma_umbral` = «Merma sobre el umbral» (crítica) y `produccion_plantas_comprometidas` = «Plantas comprometidas por una transición» (advertencia), los del prototipo. Las descripciones nunca pasan de 200 caracteres (se acorta el nombre de la variedad con «…»).
  - **Umbral de merma:** se alerta si la merma acumulada **supera** el porcentaje y el lote **no tuvo** una alerta de umbral (decisión del estudiante, 22/11/2026), no «al cruzarlo por primera vez»: así un lote que ya estaba por encima la recibe aunque el Gerente haya bajado el porcentaje. `merma.md` (PRD-03) dice «al cruzar»: alinearlo.
  - **«Con el porcentaje en 0»** (prueba pedida por la tarea): la configuración admite de 1 a 100; se probó con la merma acumulada en 0 % (solo descarte por selección) y con el umbral en 1 %.
  - **`Bitacora.descripcion_evento` de la merma** = «Merma de 12 plantas por plaga.» más la descripción del Capataz (hasta 300 caracteres).
  - **Restricciones de la base que cumplen los servicios:** `cant_transferido` y `fecha_transicion` se cargan juntas y la cantidad es positiva en la base; que sean nulas si y solo si la orden no está concretada (el estado vive en el padre) y que `Merma.tipo_evento` sea «merma» los garantizan los servicios.
  - **Planificar:** «otra transición a realizar» se mira con el lote bloqueado (no en la pasada previa), para que planificar otra no se rechace de más mientras la cancelación de la anterior está por confirmarse.
  - **Auditoría:** `cancelacion_orden` no lleva el lote entre los afectados (no cambia); `concrecion_transicion` solo registra `cantidad_actual` y `costo_acumulado` del lote si hubo merma (D-36 rechaza un cambio sin diferencia).
  - **Notificación de la concreción:** va al Agrónomo a cargo del invernadero (el CU dice «responsable del invernadero»), aunque la haya planificado InfoPonia; sin Agrónomo activo no se avisa a nadie.
  - **`resumen_de_cancelacion`** suma `lote`, `etapa_origen` y `etapa_destino` (nombres; `None` en una siembra): `docs/api/produccion.md`, sección 2.
  - **Pruebas:** `python manage.py test produccion --keepdb --tag migracion` no corre ninguna (la tarea no tiene migraciones de datos). La condición 2 de plantas comprometidas queda probada solo por función hasta PRD-03.
- **Pantallas: lo que se corrigió del prototipo** (D-61): se sacó el recálculo al escribir (`trCalc`, `ctCalc`) a favor de «Continuar», «Actualizar fechas», «Ver resumen» y «Confirmar»; la descripción de la causa «Otra» es opcional (como en el CU); la causa aparece al pedir el resumen cuando faltan plantas. **«Repartir por mí» (`tr-auto`) no se implementó:** repartir automáticamente al planificar necesita una regla que ningún caso de uso define; si se quiere, hay que documentarla (L9).

## Abiertos desde IOT-03 (23/11/2026)

- **Lo implementado distinto de lo escrito, o que la tarea no decía** (detalle en el «Cierre» de `docs/tareas/iot/IOT-03-api-del-nodo-lecturas.md`):
  - **Auditoría:** manda D-36 (`datos` y `cambios` arriba, no `cambios` dentro de `datos`); un mensaje que solo resolvió «nodo sin comunicación» se audita con `mensaje: "comunicacion"`, que el caso de uso no prevé. `RegistroAuditoria.ETIQUETAS` no se amplió: la pantalla de Auditoría muestra las claves de `datos` y `cambios` tal cual.
  - **«Lectura inválida»:** el valor lleva la unidad del sensor (`999 °C`) y los límites van sin unidad (`-10 a 60`): el extracto no lo precisa.
  - **Respuesta del anuncio:** los actuadores salen ordenados por identificador (sin distinguir mayúsculas), como en el ejemplo; `docs/api/nodo/mensajes.md`, sección 4, no fija el orden.
  - **Contador de pedidos** (D-70, punto 5): vive en la caché por proceso de gunicorn; con más de un proceso, cada uno cuenta aparte. Anotarlo si cambia el despliegue.
  - **Lista de Hardware:** hace 21 consultas con 3 equipos y 21 con 8 (no crecen con la cantidad); la prueba compara las dos cantidades y no fija el 21, que incluye las del marco de la página.
  - **Cargador de datos de verificación:** `temp-vieja` (sensor dado de baja) no se carga hasta que IOT-06 traiga `baja_hardware`; el motivo `equipo_dado_de_baja` no se prueba a mano.


## Abiertos desde PRD-03 (23/11/2026)

- **Lo implementado distinto de lo escrito, o que la tarea no decía** (detalle en el «Cierre» de `docs/tareas/produccion/PRD-03-eventos-del-lote-merma-aplicacion-bitacora.md`):
  - **`registrar_aplicacion` devuelve `ResultadoDeAplicacion(aplicacion, lineas)`** y no `AplicacionInsumos` (`docs/api/produccion.md`, sección 6): así el Agrónomo ve montos, reparto y faltante (paso 13) y el Capataz recibe `None`. Se aprobó con el estudiante.
  - **Agregados no previstos:** `produccion/servicios/alcance.py` (quién registra y dónde, compartido por los tres casos de uso), `aplicaciones.plantas_del_alcance` (lo que la pantalla guarda como `plantas_vistas`, extensión 12a) y `lotes` y `sectores` en `PaginaDeBitacora` (opciones de los filtros).
  - **Extensión 4b:** no hay código `sin_lotes_activos`: `lotes_con_merma_posible` devuelve la lista vacía y la pantalla informa y deshabilita el formulario.
  - **Códigos de error nuevos** (no estaban en `docs/api/produccion.md`, sección 1): ver «Contrato de los servicios» del Cierre; incluye `descripcion_obligatoria`, `sin_sectores`, `sin_insumos`, `insumo_no_aplicable`, `insumo_repetido`, `reparto_supera_lote`, `distribucion_incompleta`, `lote_no_activo` y `filtro_invalido`.
  - **Extensión 12a:** un insumo que ya no es aplicable da `cambio_simultaneo` solo si la línea trae `lotes_vistos` (lo que la persona vio); sin eso, `insumo_no_aplicable`. La pantalla guarda lo que mostró el resumen y «Ver resumen» no lo compara.
  - **Evento sin etapa:** un «otro evento» no guarda `etapa` aunque lleve lote (el caso de uso no la pide); `PROD-CNS-BIT` no la muestra.
  - **Un Agrónomo consulta también los invernaderos dados de baja que tenía a su cargo** (regla 2 de PROD-CNS-BIT: la baja conserva el historial); el caso de uso solo lo dice para el Gerente («cualquiera registrado»).
  - **`siembras.py` (PRD-01):** se corrigió el orden de bloqueos (`Insumo` antes que `InsumoInvernadero`, `docs/patrones/stock.md`, sección 5). Hasta entonces una siembra y una aplicación sobre el mismo insumo podían trabarse entre sí.
  - **`core/models.py`:** se agregaron etiquetas de auditoría que todavía no se usan todas (`evento`, `alcance`, `monto_consumo`, `cantidad_consumida`, `faltante_sin_lote`) y `core/tests/urls_prueba_acceso.py` incluye `produccion.urls` por la entrada «Bitácora» del menú del Gerente.
  - **Merma contra poner el sector fuera de servicio:** sin prueba hasta PRD-04 (disparador nuevo).
  - **Cargador de datos de verificación:** la primera corrida habilitó en «Verificación Producción» un insumo «abono» que ya existía en la base del estudiante (sin stock); no se borró. Los insumos de prueba llevan «(prueba)» en el nombre para no chocar con datos propios.
  - **Montos en pantalla** con coma decimal («$160,00»), como el resto del sistema; los de la auditoría, como texto con punto.


  ## Abiertos desde PRD-04 (23/11/2026)

- **Agujeros libres de un destino y las órdenes que se cancelan:** la tarea («sin contar los de las órdenes que se cancelan») y el extracto («no se cuentan como libres») admiten dos lecturas. PRD-04 tomó la conservadora: lo que comprometen esas órdenes NO se cuenta como libre, para no depender del orden y no pasarse de la capacidad. Falta confirmarlo y dejar una sola redacción.
- **Motivo de las órdenes canceladas:** «Sector fuera de servicio: <sector>. <motivo>» (tarea y `cancelar_orden.md`); el extracto de PROD-PNR-FDS dice «Sector <nombre> fuera de servicio: <motivo>». Corregir el extracto.
- **Inicio del Agrónomo:** sin el filtro por invernadero del prototipo, y «Insumos por vencer» cuenta solo las alertas activas `inv_insumo_por_vencer` (el prototipo suma también los vencidos). Disparador nuevo en `docs/disparadores.md`.
- **Auditoría de la vuelta a servicio:** `modificacion_sector` (de `maestros`) no incluye el registro «Fuera de servicio» entre sus afectados; incluirlo exige tocar `maestros`.
- **`maestros`, fuera de lo listado:** se tocaron `sectores/_tarjeta.html` y `sectores/_ventana_baja.html` (entradas pedidas por la tarea) con permiso del estudiante. El punto `registrar_efecto_de_baja_de_sector` ya existía desde MAE-03: corregir el texto de la tarea y de `extensiones_de_maestros.md` («lote 5») que lo presentan como nuevo.
- **Pruebas ajustadas** sin debilitar reglas: `test_modelos_aplicacion` (tipos de bitácora), `test_extensiones_sectores` (lista vacía a propósito), `test_registrantes_de_core` (solo la sección del Capataz) y `test_prod_cns_bit` (lista del filtro).
- **`docs/api/produccion.md`:** sumar el código `sector_no_activo`, `DatosDeFueraDeServicio` y los registrantes `efecto_de_vuelta_a_servicio`, `efecto_de_baja_de_sector`, `efecto_de_baja_del_invernadero` y `seccion_de_inicio_del_agronomo`.
- **Fecha mínima:** sin registro de auditoría de alta o reactivación (datos cargados a mano) ese componente no cuenta.
- **Descripción de la `Reubicacion`:** lleva las plantas por destino («… a Germinación 2 (25) y Germinación 3 (10).»).
- **Cargador de verificación:** el sector ya fuera de servicio es de Maduración (el ciclo de la variedad de prueba exige un sector de cada etapa) y no se vuelve a sacar de servicio uno que ya se activó.

## Abiertos desde la documentación de Contabilidad, Compras y Estadísticas (23/11/2026)

- **Numeración de decisiones.** Contabilidad, Compras y Estadísticas usan D-84 a D-93 (aprobadas); la del lote C8 de Comercial, escrita como
  D-84, pasó a **D-94** en el mismo paquete (regla de `docs/decisiones/README.md`).
- **Indicadores de estadísticas (D-93).** Son provisorios: se revisan después de la entrevista a un productor (H26).

## Abiertos desde IOT-04 (23/11/2026)

- **Alertas del Gerente en el panel (regla 7 de IOT-CNS-LEC vs R007 de MAE-02).** El panel arma las alertas con `consultar_alertas(actor, …)`, como dice el documento (opción a); `Alerta.objects.para` le da al Gerente solo las `para_gerente`, y las del IoT van al Agrónomo
  mientras esté activo: el Gerente que mira un invernadero con Agrónomo ve «0 alertas». Por eso el bloque dice «Las alertas de este invernadero las recibe {Agrónomo}; vos las recibís si no tiene un Agrónomo activo.». **Alternativa (b), a decidir con el análisis:** una consulta propia del panel para que
  el Gerente vea todas las del invernadero (la regla 7 y la regla 1 dicen que consulta todo).
- **Paso 9 de la «Verificación a mano» de IOT-04 vs D-76 punto 5.** El paso decía que `--ahora` calculaba «el fotoperíodo de hoy»; manda D-76 (el día en curso nunca se calcula; un día D se calcula desde D+1 a la 01:00). Resuelto en la tarea; queda a modo de registro.
- **La reserva del correo antes de enviar (D-76 punto 7, corregido el 23/11/2026).** Costo: un proceso que muere entre reservar y enviar pierde ese correo (no hay duplicados). Mientras dura el envío, el panel muestra «Notificada por correo». `intentos_correo` cuenta fallos.
- **Advertencia 5b de la retención.** Viaja por la sesión y no por `django.contrib.messages`: `core/templates/core/base_con_sesion.html` dibuja todo mensaje que no es de error con el estilo de éxito (un `warning` sale verde). Si se quiere un estilo de advertencia para los mensajes, es un cambio de `core`.
- **Sin sesión con HTMX.** El proyecto no tiene un patrón para un pedido HTMX sin sesión (solo para la contraseña temporal, con `HX-Redirect`): manda el `LoginRequiredMiddleware` (302 al inicio de sesión) y HTMX mete esa pantalla dentro del panel que se refresca. Decidir un patrón común (por ejemplo, `HX-Redirect`).
- **Guardados simultáneos desde la pantalla de configuración (límite conocido, igual que MAE-04).** El formulario manda todos los campos: un formulario viejo puede pisar un campo que otra persona acaba de cambiar (gana el último). El servicio solo toca lo que recibe.
- **El menú lateral de «IoT»** apunta a `/iot/`, que redirige a «Monitoreo»: mejora menor (apuntarlo directo).
- **Tabla de «Situación de un sensor» (`consultar_lecturas.md`).** Se sumó la fila 4b «Sin lecturas» (el sensor tiene último mensaje pero la retención ya borró sus lecturas); corregida en el extracto el 23/11/2026.
- **Un Agrónomo dado de baja no recibe el correo** (se pide cuenta activa y con email); si la alerta no tiene a quién mandarse, suma un intento y deja un `logger.warning`. D-76 punto 7 no lo dice: sumarlo a la decisión si se confirma.
- **Auditoría de la revisión.** Los afectados son solo las alertas (como dice el extracto): una corrida que solo borra lecturas deja `afectados` vacío y el sistema va en `datos`.
- **Retención.** El «un solo `DELETE` por sistema» es un `queryset.delete()` del ORM (lee los ids y borra por lotes, por las claves `PROTECT`).
- **Panel.** El identificador de un sensor no es un enlace a su ficha (solo los actuadores tienen «Ver equipo»); el enlace «Registrar este equipo» lleva el identificador en minúsculas (el de la clave de la alerta); los grupos de sensores van siempre abiertos (el botón de plegar del prototipo no se implementa).

## Abiertos desde COM-01 (23/11/2026)

- **Una prueba de `maestros` se tocó.** `maestros/tests/test_datos_de_cuenta_transportista.py`, clase `DatosDeCuentaDelTransportistaTests`, se aísla del «Vehículo» de `comercial` con `mock.patch.object(core.extensiones, "_DATOS_DE_CUENTA", [...])`. La tarea decía que ninguna prueba de `maestros` cambia; con un segundo registrante de `datos_de_cuenta` es inevitable. Cada app que se sume a ese punto tendrá que aislar esas cuatro pruebas o filtrar por etiqueta.
- **Cuentas del cargador.** `transportista2@prueba5.local` rompe el patrón `<rol>@prueba<N>.local` (hace falta un segundo Transportista). Y `docs/patrones/datos_de_verificacion.md` dice «Hoy: `maestros` e `iot`» y «la siguiente app usa `prueba4`»: ya están `produccion` (orden 15, `prueba4`) y `comercial` (orden 20, `prueba5`).
- **Menú del Gerente.** Queda «Panel de control, Producción, IoT, Comercial…»: el prototipo pone «Comercial» antes de «IoT», pero la prueba de IOT-01 exige «IoT» justo después de «Producción» y el orden sigue al de `INSTALLED_APPS`. No se cambió nada de `core`.
- **«Dirección en uso» ya escrita.** El extracto de clientes la daba por completar en COM-02 y COM-03; la rama (corregir crea otra y deja inactiva la anterior; no se borra) está en `modificar_cliente` y se prueba con `mock.patch`. Falta solo la consulta de `direcciones_en_uso`.
- **Si se desactiva o se borra una dirección, su corrección se ignora.** El formulario manda siempre la corrección de todas las direcciones existentes (sin cambios no pasa nada, D-28); lo resuelve el servicio.
- **Contratos de código que fijaron las pruebas** (los revisó el estudiante antes de implementar): `DatosDeCliente` (`desde_post` con `nueva-<i>-<campo>`, `corregida-<id>-<campo>`, `desactivar`, `borrar`) y `DatosDeVehiculo`; códigos `cuit_de_cliente_activo|inactivo` (con `params["cliente_id"]`), `direccion_repetida|invalida|en_uso`, `correo_con_suministro_vigente`, `patente_invalida|repetida`, `capacidad_invalida`, `capacidad_menor_que_la_carga`, `transportista_invalido|con_vehiculo|con_entregas`, `vehiculo_en_ruta|inactivo|no_inactivo` y `cambio_simultaneo`. COM-02 y COM-03 los reutilizan al volver a COM-REG-CVT y COM-PCT-SUM (`volver`).
- **Notificaciones de vehículo.** El extracto da «con {tipo} {patente} ({capacidad} kg)»; el código dice «con camioneta AE123CD (800 kg)» (tipo en minúscula y `texto_capacidad`).
- **Bloqueos de vehículos.** Cuentas (quien actúa y los transportistas que entran o salen, en una consulta y por id) y después el vehículo. Con un solo Gerente activo (D-09), todo el ABM de vehículos queda serializado por su cuenta: las carreras de patente y de transportista las resuelve el bloqueo y la base queda como respaldo.
- **Búsqueda sin `unaccent`.** La búsqueda de clientes y de vehículos usa `icontains`, como pide el extracto (la ya anotada falta de `unaccent`).


## Abiertos desde COM-02 (23/11/2026)

- **`detalle_de_cosechas` sí se llama en COM-02.** `docs/api/extensiones_de_produccion.md` decía «nadie lo llama en COM-02»; la condición 1 de la merma (`produccion/servicios/mermas.py`, `_alerta_por_reservas_de_cosecha`) lo usa para nombrar en la alerta las cosechas «a realizar» sin cobertura (extensión 10a de PRD-MER). Sin registrante, la alerta sale sin los códigos.
- **El comprobante lo envía el servicio, no la vista.** `compra_venta.md` (paso 16) decía que la vista llama a `enviar_comprobante`. Lo hace `registrar_compra_venta`, fuera de su `transaction.atomic()`. La venta nace `pendiente_envio` (con correo) o `para_imprimir` (sin correo); el envío la pasa a `enviado`. Si falla y registró el Gerente, el Vendedor responsable recibe «El comprobante de CV-… quedó pendiente de envío.». COM-03 y COM-04b deben seguir este mismo patrón.
- **`detalle_de_orden` devuelve 404 para una cosecha hasta COM-04a.** La tarea solo pedía ocultarla de la bandeja y de la lista (`exclude(tipo_orden=COSECHA)`); en `produccion/servicios/ordenes.py` se agregó el mismo `exclude` con el comentario «hasta COM-04a» para no abrir una ventana que no existe. COM-04a debe quitar las tres líneas.
- **«Agregar variedad» no agregaba el renglón (corregido en COM-02).** `_analizar` descartaba los renglones en blanco también en el cálculo de pantalla. Ahora, con `estricto=False`, se conservan sin validar; al resumir y registrar se ignoran. `FormularioDeCompraVenta.cargadas` cuenta los renglones con algo cargado (resumen y `puede_revisar`). COM-03 (suministro) tiene un formulario igual: reutilizar este criterio.
- **Códigos y campos de error de COM-REG-CVT que fijó el código** (para COM-03 y COM-05): `vendedor_obligatorio|invalido|inactivo`, `cliente_obligatorio|inactivo`, `fecha_obligatoria|invalida|pasada`, `modalidad_invalida`, `direccion_obligatoria|no_valida`, `invernadero_obligatorio|no_habilitado`, `variedad_obligatoria|repetida|inactiva`, `cantidad_invalida`, `supera_disponible`, `precio_invalido`, `sin_renglones`, `stock_insuficiente`, `cambio_simultaneo`, `comprobante_no_pendiente`, `cliente_sin_correo`. Campos: `vendedor`, `cliente`, `fecha_pactada`, `modalidad`, `direccion`, `invernadero`, `renglon-<i>-variedad|cantidad|precio` y `__all__`.
- **Formatos que aceptan los campos.** Precio con coma o punto decimal («1.500,50» y «1500.50»); fecha `aaaa-mm-dd` o `dd/mm/aaaa`.
- **La lista de contratos filtra el cliente también por texto** (`cliente_q`, además de `cliente`).
- **«Una venta contra la baja del invernadero»** solo prueba que la baja rechaza antes la venta con retiro (`invernadero_no_habilitado`). Que una reserva de cámara impida la baja llega con COM-04 (partidas).
- **La fábrica `orden_suelta` de `produccion` pone prioridad «media» a la cosecha** (la restricción «cosecha ⇒ prioridad» la exige); ninguna prueba existente cambió.

## Abiertos desde CMP-01 (23/11/2026)

- **El tipo del proveedor no se cambia** (decisión del estudiante en la sesión; el extracto de CMP-MOD-PRV no lo nombra y el prototipo tampoco lo deja cambiar). Como el CUIT es único entre activos e inactivos, un proveedor cargado con el tipo equivocado no tiene corrección posible, ni dándolo de baja y volviendo a cargarlo. Decidir si se permite cambiarlo (y qué pasa con la razón social o el nombre y el apellido).
- **Categorías dadas de baja:** el vínculo se conserva al modificar (regla 4 de CMP-MOD-PRV), así que el Gerente no puede ver ni quitar esos vínculos: la ficha y el formulario solo muestran las categorías activas. Decidir si hace falta una forma de verlos o quitarlos.
- **`core/models.py` más allá de «Límites»:** la tarea decía «solo las acciones»; `docs/patrones/auditoria.md` (paso 3) pide también las etiquetas, y se sumaron `tipo_proveedor` y `especialidades` a `ETIQUETAS` (`cuit` y `razon_social` ya las había sumado COM-01) y `tipo_proveedor` a `VALORES_VISIBLES` (aprobado por el estudiante). Conviene que «Límites» de las tareas que auditan por primera vez nombre las etiquetas.
- **El CUIT se audita con los 11 dígitos**, sin guiones, como `cuit_organizacion` en `perfil.py`; los guiones se agregan al mostrar (D-58).
- **Hueco de documentación:** «Leer» de CMP-01 no traía los archivos de vistas, formularios y plantillas de cultivos (`maestros/views.py`, `maestros/forms.py`, `maestros/templates/maestros/cultivos/`) que hacen falta para copiar el patrón de pantallas; el estudiante autorizó leerlos. Conviene listarlos en «Leer» de las tareas de pantallas de ABM, o resumir el patrón en `docs/patrones/abm.md`.
- **Funciones privadas de `maestros` reutilizadas:** `compras` importa `_actor_sigue_activo`, `_error_general` y `_tiene_contenido` de `maestros.servicios.invernaderos`, como ya hace `inventario`. Si se quiere evitar importar nombres privados, hay que hacerlas públicas en una tarea de `maestros`.
- **Pestañas de «Compras»:** hoy tienen solo «Proveedores» (`compras/templates/compras/proveedores/_pestanas.html`); cada tarea de la ronda suma la suya y, cuando sean varias, conviene mover la barra a una plantilla de `compras/`.
- **Esquema de verificación nuevo (D-95).** Se retiraron `core/verificacion.py`, el comando `cargar_datos_de_verificacion`, los `<app>/verificacion.py` de `maestros`, `iot`, `produccion` y `comercial` y sus pruebas (incluida `comercial/tests/test_verificacion.py`), y `docs/patrones/datos_de_verificacion.md`. Quedan sin tocar `docs/decisiones/D-56.md` y `docs/decisiones/D-94.md` (históricas; D-94 pide ampliar el cargador de `comercial`: ya no aplica) y las 69 tareas que traen «Verificación a mano» o nombran el cargador: manda `CLAUDE.md` (se ignora y cada paso a mano se convierte en un recorrido). Las secciones de `docs/historial.md` y `docs/revisiones_pendientes.md` que hablan de cargadores son historial.


## Abiertos desde COM-03a (23/11/2026)

- **Cantidad sin cubrir de un período.** `docs/patrones/stock_maduro.md` (sección 7) la escribe con `Σ cantidad_reservada`; se usa la cantidad **cubierta** (`min(cosechada, reservada)` en un lote ya cosechado), igual que COM-02 y la regla 10 de 8.8. Corregir el patrón.
- **`simular_varias` y `_leer_varias`.** El patrón nombra solo `simular`; la verificación acumulada de varias variedades y fechas hace una consulta por tabla. Sumarlas a la sección 7.
- **`rige_desde`.** Su definición está en `suministro.md:833` (COM-MOD-SUM), que «Leer» de COM-03a no listaba. Sumarla a «Leer».
- **Marca «Al límite» y su aviso.** El prototipo la pone con 1 tolerado restante; se pone también con todos usados (incumplimientos ≥ tolerados − 1). Con 0 tolerados, el aviso es texto propio: «El contrato no tolera incumplimientos: el primero lo resuelve y se aplica la multa.». Anotarlo en pendientes_CU (COM-CNS-SUM, regla 9).
- **Texto de la baja de variedad** (cambia el de COM-02): «Tiene contratos abiertos: N compra-ventas y M suministros.», sin el número que vale 0 y con singular.
- **Traspaso.** `contar` suma «Suministros vigentes: M» y `traspasar` devuelve compra-ventas y suministros. `pendientes_del_cliente` informa primero los suministros.
- **Superposición (9d).** La casilla «Continuar igual» es por detalle y, sin ella, el servicio rechaza con `superposicion_sin_confirmar` (también al Gerente).
- **Códigos de error y campos** (los reutilizan COM-03b y COM-05): `vendedor_obligatorio|invalido|inactivo|sin_invernaderos`, `cliente_obligatorio|inactivo|sin_correo`, `duracion_invalida`, `tolerados_invalidos`, `multa_invalida`, `plazo_pago_invalido`, `indemnizacion_pago_invalida`, `variedad_obligatoria|inactiva`, `direccion_obligatoria|no_valida`, `cantidad_invalida`, `periodo_invalido`, `fecha_obligatoria|invalida|fuera_de_rango`, `mecanismo_invalido`, `precio_invalido`, `porcentaje_invalido`, `meses_invalidos`, `plazo_entrega_invalido`, `indemnizacion_retraso_invalida`, `cantidad_minima_invalida`, `indemnizacion_faltante_invalida`, `par_repetido`, `superposicion_sin_confirmar`, `supera_disponible` (9e, al revisar), `stock_insuficiente` (14a, al confirmar), `sin_detalles`, `cambio_simultaneo`. Campos: `vendedor`, `cliente`, `duracion`, `tolerados`, `multa`, `plazo_pago`, `indemnizacion_pago`, `detalle-<i>-<campo>` y `__all__`.
- **`Suministro.solicitud_resolucion` no se crea** (lo crea COM-07a con su restricción).
- **El comprobante de COM-02** se tocó solo en su plantilla (le faltaba la hoja de estilos del sistema); también `comercial.css` (el CUIT del cliente y el resumen angosto del formulario de COM-02).
- **Selector «Compra-ventas / Suministros»** como dos enlaces en vez de un `<select>` (D-61). El prototipo lo tenía como `<select>`.
- **Prueba ajena a la tarea:** `produccion…test_prod_reg_apl…consumo_originado_en_el_consumo` falla después de las 21 h en Argentina (compara la fecha UTC del movimiento con la local). Arreglarla en una tarea de `produccion` o `inventario`.
- **Prueba visual retirada.** `comercial/tests/test_visual_suministros.py` (Playwright) importaba `core.tests.visual`, que nunca se versionó, y rompía el descubrimiento de pruebas del CI. Se borró por D-96; las correcciones de aspecto que encontró siguen en el «Cierre».
- **Pendientes de Drive.** pendientes_CU: COM-CNS-SUM (regla 9 y el aviso con 0 tolerados). pendientes_MD: nada nuevo.

## Abiertos desde CMP-02a (23/11/2026)

- **`Referrer-Policy: same-origin`, no `no-referrer` (D-88 punto 4 y D-65 punto 3).** Con `no-referrer`, Chromium manda `Origin: null` en los POST del mismo sitio y el CSRF de Django los rechaza: el portal no podía enviar una cotización en un navegador real (lo encontró una verificación con navegador real, antes de D-96; el cliente de Django no lo ve). Se corrigieron D-88, D-65 y los dos patrones; COM-04c (portal del cliente) tiene que usar `same-origin`. Solo se verificó en Chromium: falta probar Safari (iPhone) y Firefox con el portal real.
- **Cotizaciones visibles desde que llegan** (regla 6 de CMP-CNS-PED y prototipo; decisión del estudiante, 23/11/2026). «Cómo se aplica» de `docs/casos_de_uso/compras/pedidos.md` dice «solo después del final del día de la fecha límite»: hay que corregirlo.
- **Regla 4c de CMP-RLZ-PED incompleta a propósito:** `ya_pedido` cuenta solo los pedidos «en cotización»; la parte de la orden «pendiente de aprobación» la completa CMP-03, que crea `OrdenCompra` (disparador en `docs/disparadores.md`).
- **Correo de invitación que falla:** el aviso va en la pantalla del paso 13 con el texto de D-88 punto 6, y la ficha marca «No se pudo enviar»; no hay notificación de campana para quien actuó (H21; decisión del estudiante). No hay reintento automático: es «Reenviar invitación» (CMP-02b).
- **Aviso de pedido cubierto:** va a `destinatarios_por_destino` (D-87 punto 3: el Agrónomo activo de cada invernadero de destino o, si falta, el Gerente), no solo «al Agrónomo que realizó el pedido» como dice CMP-ENV-COT; y es una notificación **dentro** de la transacción (D-42), no «fuera» como dice el caso de uso: así no queda un aviso de algo que se revirtió.
- **El pedido se muestra como `P-0031`** (el de «Cómo se aplica» de CMP-02b), no `PED-0031` del prototipo (decisión del estudiante).
- **Tolerancia del 100 %:** con `porc_tolerancia_cobertura_pedido = 100` el mínimo de cada detalle es 0 y todo pedido queda «cubierto» sin cotizaciones; como el aviso sale al pasar de «no cubierto» a «cubierto», nunca sale. Decidir si «cubierto» exige al menos una cotización. No se probó ese borde.
- **Cobertura exacta:** el mínimo `pedida × (1 − tolerancia)` no se redondea a dos decimales (el prototipo redondea en `tolMin`); manda el caso de uso. El unitario mostrado es el de cuatro decimales redondeado a dos; si unitario × cantidad no da el total, se muestra solo el total (D-89 punto 7).
- **El filtro «InfoPonia» de la auditoría** (`consultar_auditoria`, `usuario` nulo) trae también los registros de los actores externos (proveedor mediante enlace, y el cliente cuando exista COM-04c). No se tocó `core/servicios.py` (fuera de «Permitido fuera de la app»): conviene filtrar por `rol` (o sumar «Proveedor (mediante enlace)» como opción).
- **`core` más allá de «Permitido fuera de la app»** (aprobado por el estudiante): `ETIQUETAS` y `VALORES_VISIBLES` (los roles externos y los estados del pedido) y las dos plantillas de auditoría (`registro.html` y `_tabla_auditoria.html`). **Choque con COM-02 al bajar `main`:** `ETIQUETAS` ya traía `detalles`, `lineas` y `monto_estimado` de la compra-venta; repetirlas las pisaba en silencio y cambiaba el texto de aquellas pantallas. Se sacaron las repetidas y las líneas de la cotización usan su propia clave (`lineas_cotizadas`). Una prueba de CMP-01 cambió con permiso: «Compras» abre en «Pedidos».
- **Migración de `core` renumerada a 0028:** COM-02 también creó una `0027` (`0027_comercial_compra_venta`); la de CMP-02a (`0028_acciones_de_pedido`) depende de ella y `compras` 0002, de la 0028.
- **Nombres que difieren de los patrones:** `docs/patrones/enlace_del_proveedor.md` (sección 1) llama `enlace_vigente(token)` a lo que es `enlace_por_token(token)` más `situacion_del_enlace(enlace)` (que dice si sirve, está en solo lectura o por qué no sirve); `crear_enlace(invitacion, construir_url)` y `enviar_invitacion(enlace_id, url)` reciben la URL absoluta (la vista pasa `request.build_absolute_uri`), no el token. `anular_enlaces_de_pedido`, `anular_enlaces_de_proveedor` y `reemplazar_enlace` son de CMP-02b.
- **«Nuevo pedido» es un formulario que se vuelve a dibujar con cada botón** (sin JavaScript ni HTMX: `interfaz.md` prohíbe validar y recalcular mientras se escribe). El selector del catálogo (extensión 3a) agrupa por invernadero y **no tiene buscador por nombre ni por tipo** (la «Lista de tecnología» 3a lo menciona); el filtro propuesto de proveedores por categoría sí está completo. En un celular, la tabla de «insumos bajo el mínimo» scrollea adentro (el caso de uso piensa la interfaz del Agrónomo para computadora).
- **El portal y el correo de invitación hablan de «usted»** (como el prototipo); las pantallas internas, de «vos». Un token inexistente da 404 con «Este enlace no es válido»; uno que no sirve da 200 con el motivo y sin datos del pedido.
- **Pruebas:** en un `TestCase` el `on_commit` no corre solo y la redirección sigue antes de `captureOnCommitCallbacks`; las pruebas de las pantallas y el recorrido lo reemplazan por una llamada inmediata, que es lo que pasa en producción. `panelAgr` trae por ahora solo «Insumos bajo el mínimo» y «Esperando cotizaciones»; «Pedidos por resolver» es de CMP-03.

## Abiertos desde CMP-02b (24/11/2026)

- **7a de CMP-CNL-PED dice «el Sistema reintenta el envío»; D-88 punto 6 dice que no hay reintento automático.** Se implementó D-88 (la cancelación permanece y el correo que falla no se reintenta). Corregir la extensión 7a del extracto.
- **La cancelación manual no genera notificación de campana.** Quien actúa es el único Agrónomo del pedido y los proveedores se enteran por correo. Confirmar si el Gerente debería recibir un aviso.
- **«En curso» de H20** en `docs/api/extensiones_de_inventario.md` («abierto o con cotizaciones, no cancelado, no vencido sin cotizaciones, sin orden aprobada») no coincide con D-87 punto 5 y el caso de uso («en cotización»). Se implementó lo segundo; corregir el párrafo.
- **Reenviar solo hasta la fecha límite:** la regla 7 de CMP-CNS-PED y el prototipo no lo dicen; agregarlo a la regla.
- **Las cancelaciones automáticas se auditan como InfoPonia** aunque haya quien dio la baja (CMP-CNL-PED: «con actor=None»); la persona figura en el registro de la baja o del traspaso. Aclararlo en «Cómo se aplica».
- **El traspaso cancela aunque el Agrónomo saliente siga activo.** El disparador «Cuando exista OrdenTrabajo, MantenimientoIoT, Contrato o Pedido» decía «si el saliente sigue activo»; MD-62 no lo condiciona.
- **La ventana de baja de cuentas de `core` no muestra `Asignacion.cantidad`.** CMP-02b pone el número en el texto de lo que pasa; PRD-01 tiene el mismo hueco con las órdenes del Capataz.
- **El «Ver detalle» de `Impedimento.url`** es genérico (no «Ver pedido»), porque CMP-03 lo usará para las órdenes.
- **Prototipo:** `c_pedcnl` dice que las cotizaciones «se conservan como consulta» (el caso de uso las descarta) y no tiene resumen antes de confirmar (el caso de uso lo pide, paso 4).
- **Prueba paralela:** `TypeError: cannot pickle 'traceback' object` con `--keepdb --parallel` tras una migración nueva: es el clon desactualizado de la base de pruebas (`.claude/rules/pruebas.md`), no un fallo intermitente. Corregir la nota de IOT-05.

## Abiertos desde D-96 (23/11/2026)

- **La verificación vuelve a ser a mano** (pedido del estudiante: mirar capturas consumía demasiados tokens). Se retiraron Playwright, `core/tests/visual.py`, `requirements-dev.txt` y las pruebas visuales de CMP-01 y CMP-02a; siguen el recorrido con el cliente de Django, la revisión de migraciones y el retiro de los cargadores (D-95, puntos 1.a, 1.c y 3). Se reactivó la regla M5 y `docs/revisiones_pendientes.md`, con las secciones de CMP-01 y CMP-02a.
- **Lo que se pierde:** un defecto de aspecto o de comportamiento del navegador ya no lo ve una prueba. Por eso toda tarea con pantallas públicas o formularios lleva el paso de «navegador real» (ventana privada y enviar hasta el final): con `Referrer-Policy: no-referrer` el portal de CMP-02a no podía enviar nada y solo lo mostró un navegador real.
- **Tareas con la verificación en el esquema viejo:** `docs/tareas/comercial/COM-02-stock-maduro-y-compra-venta.md` (y las demás de comercial) nombran el cargador `cargar_datos_de_verificacion` y los «Datos para verificar», retirados en D-95 y que no vuelven: sus pasos de «Verificación a mano» valen, pero los datos se crean a mano. COM-02 no tiene sección en `docs/revisiones_pendientes.md` ni fila en el historial: las completa quien la cerró.

## Abiertos desde IOT-05 (23/11/2026)

- **`ahora` es un parámetro más** en `datos_para_emitir(actor, invernadero_id, ahora, actuador_id=None)`, `cancelar_comando_incluido(comando, motivo, ahora, responsable=None)` y `segundos_para_cancelar(comando, ahora)`: la firma de `emitir_comando.md` y `cancelar_comando.md` no lo trae (los servicios no leen la hora). Corregir los extractos.
- **La regla 2 y la regla 5 de IOT-CNL-CMD usan el mismo código (`comando_en_curso`) y el mismo mensaje** («El nodo acaba de retirar el comando: no se canceló. Podés cancelarlo cuando venza el intento (en n s).»): el servicio no distingue «se retiró hace un rato» de «se retiró entre la pantalla y la confirmación». La ventana de cancelar sí dice «El nodo puede estar ejecutándolo: podés cancelarlo en n s.».
- **Los códigos de error de `validar_comando` los comparte IOT-06** (reglas de actuación): `accion_no_disponible`, `accion_incompatible`, `valor_requerido`, `valor_invalido` y `valor_de_mas`. Quedan nombrados en su docstring; IOT-06 los reusa tal cual.
- **Texto de «configuración incompatible» por un rechazo (4f)**, que ningún documento fijaba: «{tipo} {identificador} · el nodo rechazó {COMANDO} (acción «{acción}»)[: {detalle}]». Falta en `entregar_informacion.md`, «Alertas: textos y origen» (D-97).
- **El contrato no define las razones de un `informado_en` inválido o futuro** en el resultado de un comando (`respuestas_y_errores.md`, sección 4b solo lista las de `resultado`, `detalle` y `estado`). Se usó «tiene que ser una fecha ISO 8601 con zona horaria» y «es más de 5 minutos posterior a la hora de InfoPonia». Sumarlas a la sección 4b.
- **La emisión usa una sola URL** (`comandos/`, con `paso` = `refrescar`, `resumen` o `emitir`) y la ventana de cancelar es `comandos/<id>/cancelar/`; los extractos no fijan las rutas.
- **La emisión bloquea el tipo antes que el invernadero** (D-82 y D-97): `emitir_comando.md` y D-78 punto 11 no nombran el tipo.
- **El filtro «Tipo» de la bitácora (PROD-CNS-BIT) no ofrece «Comando»**: `bitacora.TIPOS_DE_FILTRO` está fuera de «Permitido fuera de la app» de IOT-05. Los registros se listan igual. Sumarlo en otra tarea (ver `docs/disparadores.md`, «Cuando exista PROD-PNR-FDS»).
- **«Actuadores operativos» del panel no resta a un actuador que espera un comando:** cuenta su situación sin el comando pendiente (la fila sí muestra «Comando pendiente»). Confirmar con `consultar_lecturas.md`.
- **El retiro audita una vez por retiro**, con los hechos juntos (`datos.hechos`), y no un registro por comando (D-97).
- **Prueba paralela intermitente:** un primer intento de `python manage.py test iot produccion core --keepdb --parallel …` terminó con `TypeError: cannot pickle 'traceback' object` (el runner no puede mostrar un fallo). No se reprodujo en cuatro corridas más; si reaparece, correr en serie para ver el fallo.


## Abiertos desde COM-03b (24/11/2026)

- **D-64, punto 8 queda para COM-04a** (decisión del estudiante): la pre-reserva toma solo detalles «vigentes». Si una modificación ocurre antes de la corrida del día, el período que entra hoy en la ventana del detalle finalizado queda sin reservar y el calendario lo muestra «Reservado» (sin alerta). `pre_reserva.md` y la sección 7 del patrón de stock ya decían «desde COM-04».
- **Enlace del Agrónomo = la ficha del invernadero, explícito** (`maestros:invernadero`): la segunda enmienda de D-62 hace del detalle de la alerta el enlace *por omisión* y `pre_reserva.md` dice «la ficha del invernadero (enlace por omisión)». Corregir el texto de `pre_reserva.md`.
- **Comprobante único del estado actual** (sin columnas nuevas): `enviar_comprobante(contrato, tipo, cambios)` cambia asunto e introducción (modificación, rescisión, rescisión sin efecto); «Reenviar» deduce la constancia de la rescisión de `motivo_rescision`. Después de dejarla sin efecto no hay marca: ver `docs/disparadores.md`.
- **Rescisión sin períodos conservados (2a):** `fecha_ultima_entrega_rescision` y `fecha_rescision` valen hoy (la restricción `suministro_rescision_completa` exige la fecha). Decirlo en COM-RSC-SUM (pendientes_CU).
- **Rescisión después de una modificación:** `periodos_conservados` ignora los detalles finalizados por una modificación, cuyos períodos de la ventana se siguen entregando. Ver `docs/disparadores.md` (COM-05a1 y COM-06) y aclararlo en COM-RSC-SUM.
- **D-63, punto 4:** el aviso al Vendedor y al Gerente por falta de invernaderos activos sale una sola vez por texto. **«Se resuelve al llegar su fecha»:** la consulta con auditoría `pre_reserva_periodo` al empezar la corrida del día siguiente.
- **`asignar` usa `stock.hoy()`:** con `proceso_diario --fecha` la cosecha programada toma la fecha real de hoy, no la simulada (código de COM-02).
- **Detalle sin ningún período hasta la nueva fecha de fin** (acortar la duración): pasa a «finalizado» con `fecha_fin_detalle` = la nueva fecha de fin. COM-MOD-SUM solo dice «su último período».
- **Quién cambia el Vendedor:** un Vendedor que manda `vendedor` distinto del actual recibe `PermissionDenied`; mandar el actual no es un cambio.
- **Concurrencia:** la pre-reserva usa una transacción por período, así que «pre-reserva primero» solo garantiza el primer período frente a una modificación o rescisión que llegue en el medio.
- **`huella` y `conservados` en `None` no se comparan** en `rescindir_suministro` y `dejar_sin_efecto_rescision`.
- **Códigos y campos de error** (los reutilizan COM-04, COM-05 y COM-07): ver el «Cierre» de la tarea, punto 14.
- **Pruebas existentes reescritas:** `test_regla_10_las_acciones_de_la_ficha_son_solo_las_que_existen_en_com_03a` (ahora `…_sin_las_de_otras_tareas`) y `test_regla_ningun_boton_lleva_a_un_403`: «Modificar suministro» ya existe en la ficha del Vendedor.
- **Tema abierto con el Jardín Botánico:** que un preaviso igual a la ventana de pre-reserva (14 días) sea aceptable para modificar y rescindir.
- **Pendientes de Drive.** pendientes_CU: COM-RSC-SUM (2a con la fecha de hoy; el cierre y la rescisión después de una modificación); COM-ANL-RSC (los códigos `sin_rescision` y `rescision_cerrada`); COM-MOD-SUM (detalle sin períodos hasta la nueva fecha de fin; Vendedor solo el Gerente); PROD-PRR-SUM (el aviso de D-63 punto 4 una sola vez; el enlace del Agrónomo). pendientes_MD: nada nuevo.

## Abiertos desde IOT-06 (24/11/2026)

- **`iot/verificacion.py` y el cargador de datos de verificación** (la tarea pedía sumar `norte/sectorA/temp-vieja` y un paso del motivo `equipo_dado_de_baja`): no se hizo, porque D-95 los retiró. El paso del motivo `equipo_dado_de_baja` se cubre en las pruebas (`test_iot_baj_hdw.py`) y en los pasos 26 y 27 de la «Verificación a mano».
- **`comandos.filas_de_comandos`** es un nombre público nuevo sobre `_filas_de` (IOT-05), para reutilizar el aspecto de la lista de comandos en la ficha de la regla. Está fuera de «Permitido fuera de la app»: confirmar o moverlo.
- **El historial de la ficha de una regla muestra los últimos 25 comandos** y enlaza a «Comandos» con el origen «Regla de actuación» (el extracto no fija un límite).
- **«Activar» el sistema es un botón directo** (un POST, sin ventana, como `sys-activar` del prototipo); desactivar y dar de baja llevan ventana. El extracto no dice cuál.
- **Las pantallas de Hardware, Comandos y Reglas de un sistema dado de baja** dicen «no tiene Sistema IoT» (`sistema_del_invernadero` solo ve el vigente): el historial de un sistema dado de baja no tiene pantalla propia.
- **Panel de monitoreo:** el enlace a las reglas de actuación (punto 7 de «Cuando existan actuadores, comandos y reglas del IoT», de `docs/disparadores.md`) quedó sin hacer: la tarea no lo pedía.
- **Migración renumerada:** la de IOT-06 era `core` 0031 y pasó a 0032 al traer `main` (CMP-02b trajo la suya).

## COM-04a (24/11/2026): lo que se implementó distinto de lo escrito
- **Máximo al concretar (8b de PROD-CNC-CSC):** el texto dice «reservada + stock libre sin contar esta reserva», que cuenta dos veces las plantas de la propia reserva. Se implementó **cantidad actual − lo que reservan las demás órdenes**. Corregir el extracto (`cosecha.md`) y el documento de Drive.
- **Plantas no cosechadas ni perdidas:** quedan como stock libre y `asignar` puede volver a reservarlas al cubrir el faltante (no excluye los lotes de la cosecha, a diferencia de la cancelación). Confirmar si es lo querido.
- **Costo de lo cosechado:** `costo_de_la_merma` (si se cosecha todo, el costo entero) y costo por planta de 4 decimales para el movimiento y la partida; `docs/patrones/costo_del_lote.md` dice «Cosecha: fuera de la ronda».
- **Bitácora `cosecha`:** `sectores` = todos los del lote (también los de 0 plantas); la merma de las perdidas lleva la fecha de hoy, no la efectiva.
- **Códigos y contratos nuevos** (`docs/api/produccion.md` y `docs/api/extensiones_de_produccion.md` no los nombran): `supera_maximo`, `supera_no_cosechadas`, `cosecha_cambio`, `cosecha_resuelta`, `cosecha_duplicada` (se verifica **antes** que lo demás), `lotes_no_alcanzan`, claves `cv:<id>` y `sum:<id>:<fecha>`, `EntradasDeComercial` con 2 campos (COM-05a2 suma `envasado`).
- **Sectores:** se bloquean directo y no con `bloquear_sectores` (que rechaza un sector fuera de servicio).
- **Baja del invernadero:** una partida «disponible» la impide aunque su lote esté finalizado (D-64 punto 12); una prueba de concurrencia de COM-02 se ajustó.
- **Cancelar cosecha** es una página, no una ventana (D-47). `detalle_de_orden` abre las cosechas (API, sección 9).
- **Invariantes de las fábricas:** lo cubierto de un lote cosechado es `min(cosechada, reservada)` (regla 9 de 8.8); en producción `cantidad_sin_cubrir` ya lo hacía.

## Abiertos desde IOT-07 (24/11/2026)

- **Claves de auditoría del extracto.** `mantenimiento_automatico.md` y la tarea decían `desde` y `equipos` para la cancelación; esas claves ya existen con otro sentido (reactivación y baja del sistema). Se usaron `cancelada_desde` y `equipos_de_la_orden` (más `orden_mantenimiento`, `sin_orden`, `ordenes_canceladas` y `ordenes_mantenidas`). Hay que corregir el extracto y la tarea. Tocó `core/models.py` (solo `ETIQUETAS` y `VALORES_VISIBLES`, sin migración), fuera de «Permitido fuera de la app»: autorizado por el estudiante.
- **`produccion/tests/fabricas.py`** (fuera de «Permitido fuera de la app», autorizado): `orden_suelta` pone prioridad `media` también al mantenimiento, porque la restricción nueva `ordentrabajo_prioridad_en_mantenimiento` la exige. Sumarlo a «Permitido fuera de la app» de la tarea.
- **El Inicio del Técnico muestra solo el identificador de cada equipo** (el extracto pedía «identificador y descripción»: la descripción vive en cada subtipo y costaría una consulta por equipo).
- **El Inicio usa `timezone.localdate()`** para marcar las órdenes vencidas: el punto de extensión de `core` solo recibe al usuario, no la fecha.
- **El orden de bloqueo del traspaso y de dos operaciones del mismo actor no se puede probar con barrera.** Todas empiezan por las cuentas, y el Agrónomo es común, así que se serializan antes del invernadero: invertir el orden no las hace fallar. Solo la prueba de escalamiento contra cancelación (`test_d78_el_escalamiento_corre_entero_antes_de_que_la_cancelacion_tome_el_invernadero`) discrimina (con el orden invertido, bloqueo mutuo). Se descartó la prueba de barrera del traspaso.
- **Restricción `ordentrabajo_prioridad_en_mantenimiento` en Neon.** No hay mantenimientos anteriores a IOT-07, pero conviene confirmar antes del despliegue que ninguna orden de tipo mantenimiento tenga la prioridad vacía (la migración 0007 fallaría).
- **La baja con varias órdenes** da un impedimento por orden en el equipo y uno solo con la lista en el sistema; los códigos de error nuevos (`decisiones_incompletas`, `orden_no_cancelable`, `ordenes_cambiaron`, `orden_no_pendiente`, `cambio_simultaneo`, `motivo_obligatorio`, `motivo_largo`) no estaban en el extracto.
- **Si la alerta ya tiene otra orden (R048, 0..1)**, la orden nueva se crea sin alerta.

## USR-11 (24/11/2026): lo que se implementó distinto de lo escrito

- **Pruebas de servicio en un archivo aparte.** La tarea pedía extender las pruebas del ABM de cuentas; están en `core/tests/test_usr_11_rol_contador.py` (alta, reactivación, baja, consulta y concurrencia del Contador). Cambió una prueba existente: el `<select>` del alta ahora espera seis roles.
- **`docs/casos_de_uso/usuarios.md` sigue diciendo "cinco roles"** en la regla 1 de USR-ALT/MOD/BAJ/CNS-USR y "nunca más de un Gerente activo" en SEG-15. Manda `usuarios_rol_contador.md`; conviene actualizar `usuarios.md` en la próxima ronda de documentación.
- **Menú del Contador.** El prototipo (`NAV.con`) le da «Panel de control», «Compras» y «Contabilidad»; D-85 punto 6 dice solo «Panel de control» y «Contabilidad», y las dos entradas las registran CON-03a y compras. Hoy el menú es solo «Panel de control».
- **No existe `docs/modelo/core.md`.** `Usuario` y los roles están en D-01, D-09, D-11 y D-85, y el Contador también en `docs/modelo/contabilidad.md` (MD-114, R010). Pendiente decidir si se crea un extracto de `core`.
- **La ventana de reactivación** (`_ventana_confirmar.html`) usa la variable `titular_activo` en lugar de `gerente_activo`.

## CMP-03 (24/11/2026): lo que se implementó distinto de lo escrito

- **Las pruebas «aprobar contra la baja del proveedor» y «contra la baja del invernadero» son invariantes, no carreras.** Una orden no terminada ya impide las dos bajas (H20 y H22), así que la baja se rechaza siempre y no hay resultado que dependa del orden de bloqueo; las carreras reales son generar contra la baja del proveedor y dos aprobaciones del mismo insumo (esta última solo falla al sacar a la vez los bloqueos del invernadero, de la existencia y de los proveedores y el de `sumar_transito`).
- **La generación audita con un solo registro** (`generacion_orden_compra`: pedido, cotizaciones, orden y detalles); las postcondiciones g y h del caso de uso piden dos.
- **«Mañana vence la cotización» (paso 61)** se tomó como `fecha_validez == hoy + 1` y se recuerda solo la primera elegible; el documento no dice qué día cuenta como «mañana» ni qué pasa con varias (D-100, a validar).
- **«Órdenes rechazadas» del Inicio del Agrónomo** muestra las de los últimos 7 días (el criterio del prototipo `panelAgr`): ningún documento lo fija.
- **`cancelar_pedido_automaticamente` acepta `hoy` y `aviso`** (opcionales): sin `hoy`, `--fecha` no podría simular la fecha de cierre; sin `aviso`, el paso 62 no podría usar el texto de D-87.
- **Textos de CMP-03 redactados al implementar:** los correos de descarte y de aprobación y las notificaciones de la orden (pendiente de aprobación, aprobada, rechazada) y de los pasos 60 y 61; los documentos fijan qué dicen, no sus palabras.
- **La lista de órdenes no tiene paginación** (como la de pedidos): con muchas órdenes conviene paginarla.

## COM-04c (24/11/2026): lo que se implementó distinto de lo escrito

- **`ROL_CLIENTE_ENLACE` y `rol_externo` ya existían** (CMP-02a): COM-04c no los tocó y no creó `core/tests/test_auditoria_rol_externo.py`; lo cubre `core/tests/test_registro_auditoria.py::test_d88_*`.
- **`URL_DEL_SITIO` y la ruta `/cliente/`:** la tarea no los listaba en «Permitido fuera de la app». Se sumó el ajuste `URL_DEL_SITIO` en `config/settings.py` (de la variable de entorno; con DEBUG vale `http://localhost:8000`) y `path("cliente/", …)` en `config/urls.py`, con permiso del estudiante, porque el paso diario 20 manda el correo sin un pedido web delante. Documentar el ajuste en `docs/patrones/enlace_del_cliente.md` (sección 3, punto 4 dice «`settings` del sitio»).
- **El actor de `cancelar_cosecha_incluida` en la extensión 1a es el Vendedor** (la doc dice siempre `None`): así el aviso al Capataz y al Agrónomo dice «cancelada por <Vendedor>».
- **El aviso «registrá vos la decisión» no lleva URL** (`notificar` no tiene ese campo): el botón está en la ficha de la venta y en «Faltantes para decidir».
- **COM-DCD-FLT bloquea las partidas de las líneas de todos los detalles pendientes**, no solo las de los rechazados, para que 6b sea confiable frente a una merma o una asignación sobre un detalle aceptado. El orden de bloqueo no cambia. Documentar en `docs/patrones/bloqueos.md`.
- **Dos detalles de la misma venta sin cubrir en un mismo caso de uso** crean el enlace dos veces: el primero queda `reemplazado` y su correo no sale; sin correo del cliente, el Vendedor puede recibir dos avisos iguales. Raro; aceptado.
- **Sin HTMX en el flujo del cliente ni del Vendedor:** páginas completas y un POST (`Vary: HX-Request`); el respaldo sin JavaScript es el único camino. `interfaz.md` pide HTMX donde haga falta: acá no hizo falta.
- **La prueba «merma en cámara contra la decisión del cliente»** está en `test_com_dcd_flt.py` (`ComDcdFltConcurrenciaTests`, comparte el escenario) y no en `test_camara_concurrencia.py`, que lo anota en su encabezado.
- **Planificar la entrega (paso 7 y postcondición m de COM-DCD-FLT)** no se hace: es de COM-05a1 (`docs/disparadores.md`, «Lo que deja COM-04c»).
- **Se agregó** «Faltantes para decidir (N)» en la lista de Contratos del Vendedor y `estado_del_faltante` para la ficha (D-61: el prototipo no tiene la pantalla del Vendedor).
- **Pendiente de la tanda (no es un desvío): la pasada manual en navegador real** (ventana privada; CSRF real, `Origin` y los encabezados de `/cliente/`) queda para cuando se cierre la tanda de «Comercial 1», y **cargar `URL_DEL_SITIO` en Render** (sin barra final; por ejemplo `https://<servicio>.onrender.com`). Sin la variable, los enlaces del cliente quedan «No se pudo enviar» y el Vendedor decide por él. Pasos 3 y 14 de la «Verificación a mano» de COM-04c.

## CON-02 (24/11/2026): lo que se implementó distinto de lo escrito

- **El asiento automático nunca se rechaza por la fecha** (D-102, diferencia con D-84 punto 5): ejercicio cerrado, anterior al primer ejercicio o futura van al abierto con la fecha de hoy y la descripción aclara la fecha real. El texto («Fecha del hecho: dd/mm/aaaa (motivo); se registra con la fecha de hoy.») y el recorte a 300 caracteres no estaban en ningún documento.
- **`total_por_cuenta_en_periodo(tipo=None)`** devuelve el saldo según la naturaleza de la cuenta; la API decía solo «suma de los movimientos» (D-102).
- **Migraciones:** `contabilidad` 0004 (esquema) y 0005 (datos), y `core` 0038; la tarea y D-84 punto 7 decían 0002 y 0003 (ocupadas). El «carga las 18» del paso 2 era un error de tipeo: son 19 cuentas.
- **`DEBE` y `HABER`** viven en `contabilidad/constantes.py` (como importa la API) y `cuentas.py` los reexporta (como dice la tarea).
- **`ResultadoApertura`** tiene dos campos más (`cantidad_creados` y `cantidad_cerrados_solos`) para el resumen del paso diario cuando hay varias vueltas; **`crear_primer_ejercicio`** suma `hoy` opcional y devuelve el ejercicio existente si ya hay uno.
- **Auditoría:** la documentación no fijaba las claves de cada acción; siguen D-36. La cuenta del movimiento es `cuenta_contable` (no `cuenta`), y `estado_ejercicio` y `tipo_movimiento` tienen su propia lista en `VALORES_VISIBLES`.
- **Textos nuevos de aviso:** «El ejercicio N.º X se cerró solo» y «Se cerró solo porque venció el siguiente (terminó el dd/mm/aaaa).».
- **`saldo_por_cuenta`** devuelve las 19 cuentas, también las sin movimientos; las pruebas del libro están en `test_libro.py` y no en las de asientos.
- **`docs/api/auditoria.md` no existe:** se ignoró esa mención de «Leer» de la tarea.
- **Dos pruebas de otras tareas se ajustaron** porque CON-02 cambió su premisa: la de COM-02 que preguntaba si existía el modelo `AsientoContable` (ahora comprueba que la venta no deje asientos) y la de INV-02 que afirmaba que el paso 10 era el primero del proceso diario (ahora acepta solo el paso 5 de contabilidad antes).

## COM-05a1 (24/11/2026): lo que se implementó distinto de lo escrito

- **`Entrega.contrato` se llama `contrato_entrega`:** `contrato` choca con la relación inversa `OrigenDocumento.contrato` (la hija `Contrato`; Django lo rechaza, E006), igual que `tipo_orden` y `tipo_contrato` (D-81). Corregir `docs/modelo/comercial.md` («Entrega»), `docs/casos_de_uso/comercial/entregas.md` y las tareas COM-05a2, COM-05b y COM-06 donde nombran `contrato`.
- **`DetalleEntrega` nace con `cant_entregada` y `monto_pagar` (vacíos):** el modelo los lista sin la marca de COM-06a; COM-06a no tiene que crearlos, solo escribirlos.
- **El «último correo» que reintenta el paso 50** (D-66, punto 12) se deduce de las fechas, sin columna nueva: es el del cambio de fecha si la fecha programada es posterior a la prometida y a la de creación. Las entregas que la misma corrida planificó o reasignó no se reintentan en esa corrida (su correo sale con `on_commit`). Documentar en `entregas.md`, «Ejecución diaria».
- **Una entrega puede tener varias `AlertaComercial`:** si la alerta «entrega sin transportista» ya estaba resuelta y la baja de la cuenta del transportista (u otro hecho) deja otra vez la entrega sin transportista, se crea una alerta nueva. `AlertaComercial.entrega` no es único; quien busque «la alerta de la entrega» tiene que tomar la última o la activa. Anotarlo en `docs/modelo/comercial.md`.
- **La lista de entregas se adelantó al bloque de servicios** de la tarea (paso 8) porque los registrantes arman su URL con `reverse("comercial:entregas")`. Sin consecuencias.
- **Se completó la lista (D-61):** estados vacíos distintos con y sin filtros, páginas de 50, formulario GET con «Filtrar» y redibujado de solo la tabla con HTMX (ver «Pantallas: lo que se corrigió del prototipo» en la tarea).
- **Pruebas de enganches como clases nuevas** al final de cada archivo de pruebas existente (no métodos sueltos dentro de las clases viejas); las pruebas con datos reales de los vehículos y de la logística están en `test_extensiones_entregas.py` y los `mock.patch` de `test_com_mod_veh.py` y `test_com_baj_veh.py` siguen como estaban. Pruebas existentes ajustadas: ver «Pruebas existentes cambiadas» del Cierre de la tarea.
- **«Verificación a mano» de la tarea nombraba un cargador (`comercial/verificacion.py`)**, retirado en D-95: se ignoró; los datos los crea el estudiante.
- **Pendiente de la tanda (no es un desvío): el paso de «navegador real»** de la «Verificación a mano» (paso 9: ventana privada, la lista de entregas con el Vendedor y con el Gerente y «Filtrar» hasta el final con JavaScript) **queda pendiente para el cierre de la tanda de «Comercial 1»**, junto con la pasada de COM-04c (`URL_DEL_SITIO` en Render). El cliente de Django no ve el JavaScript ni el redibujado con HTMX.
- **Sigue abierto (no es de esta tarea):** `periodos_conservados` mira solo los detalles «vigentes» (`docs/disparadores.md`, «Cuando se programen COM-05a1 y COM-06», punto 1): un contrato con períodos de un detalle finalizado por una modificación puede quedar «rescindido» con entregas pendientes. COM-05a1 solo agregó que el cierre espera las entregas «a realizar».

## CON-03a (24/11/2026): lo que se implementó distinto de lo escrito

- **La entrada «Contabilidad» del menú no está en `core/menu.py`:** la tarea («Permitido») la ubicaba ahí; se registra desde `ContabilidadConfig.ready()` con `core.menu.registrar_entrada`, el patrón vigente (D-40, regla A4 de D-37). En `core/menu.py` solo cambió un comentario.
- **Tres aserciones de pruebas de `core` se actualizaron** (el menú del Contador ahora es «Panel de control, Contabilidad, Compras»): dos líneas en `core/tests/test_rol_contador_vistas.py` y una en `core/tests/test_recorrido_rol_contador.py`. No estaban en «Permitido».
- **«Deja de aceptar asientos»** («Hecho cuando») se lee con D-102 punto 1: el ejercicio cerrado no recibe ningún asiento; un automático con fecha de su rango va al abierto con la fecha de hoy y la aclaración, y uno manual o un contraasiento se rechaza (`fecha_en_ejercicio_cerrado`).
- **Un asiento o un ejercicio inexistente dan 404** (la documentación no lo dice; sigue D-28).
- **«Quién registró» el asiento** se muestra con el nombre y el rol de la cuenta (la documentación dice solo «quién lo registró»).

## Lo implementado distinto de lo escrito en CMP-04 (24/11/2026)

- **Pruebas de CMP-03 actualizadas:** en `compras/tests/test_cmp_cns_odc.py`, «por recibir» y «con reclamo sin emitir» dejan de ser atajos ignorados (se agregaron sus pruebas) y la ficha de una orden aprobada ofrece «recibir» y «cerrar» al Gerente.
- **«Queda para pagar» en el resumen del cierre** se calcula con la regla de la postcondición e de CMP-CRR-FLT sin la bandeja ni el aviso (CMP-05, D-91): CMP-05 tiene que usar la misma regla.
- **Alertas del resumen de la recepción:** `reevaluar_alertas_del_insumo` no tiene modo lectura (agregarlo tocaba `inventario` fuera de «Límites»): `compras` calcula con `stock.existencias` cuáles se resolverán.
- **La auditoría de la recepción no lista las alertas resueltas por el stock** (la función de ingreso no devuelve la reevaluación).
- **Extensión 9a:** el servicio no recibe lo que la pantalla vio que faltaba; devuelve `linea_no_pendiente` o `supera_lo_pendiente` con lo que falta ahora, sin distinguir «cambió» de «te pasaste».
- **Códigos de error que el caso de uso no nombra:** `linea_ajena`, `linea_repetida`, `vencimiento_no_aplica`, `inconveniente_repetido`, `orden_no_recibible`, `cantidad_invalida`, `sin_lineas`, `motivo_obligatorio` y `destino_inactivo`.
- **`cerrar_con_faltante` acepta líneas de varias órdenes** en una sola operación (el paso 2 las presenta agrupadas por orden).
- **Recepción contra la baja del destino:** el caso de uso la nombra, pero no hay prueba propia: la baja del insumo y del invernadero ya la impide una orden no terminada (D-87 punto 5); el bloqueo del invernadero de la recepción no lo detecta ninguna prueba (dos capas se respaldan).
- **Archivos de pruebas:** la valorización está en `test_cmp_reg_rcp.py` y las funciones de `inventario` en `test_ingreso_por_recepcion.py` (el caso de uso nombra `test_valorizacion.py` y `test_stock_compras.py`).
- **Correo al proveedor** de la recepción y del cierre (postcondición h y R1): lo pide el caso de uso y no figuraba en la lista de la tarea.

## CON-04b (24/11/2026): lo que se implementó distinto de lo escrito

- **El libro muestra el origen de un ajuste sin enlace.** El punto de extensión `registrar_enlace_de_origen` (CON-03a) no tiene registrante para `movimiento_de_insumo`: inventario no tiene pantalla de movimientos y no registra el enlace. La ficha dice «Movimiento de insumo» sin enlace. La «Verificación a mano» original pedía «con su enlace al movimiento»; no se hizo.
- **El valor del ajuste y los asientos pueden diferir en centavos.** El «valor del ajuste» del resumen se redondea una sola vez sobre la diferencia total (regla «Valor del ajuste»); cada asiento se redondea por movimiento (D-92 punto 5). Con varios movimientos y precios con centavos, la suma de los asientos puede diferir del valor en uno o dos centavos.
- **No existe una referencia en cero.** La base prohíbe un precio de referencia en $ 0 (CHECK `insumo_invernadero_precio_positivo`), así que el «importe cero» de H11 solo sale de redondear (por ejemplo, 0,001 kg × $ 0,01). La documentación y el pedido de la tarea lo nombraban como caso posible.
- **`hoy` como argumento en el servicio de ajuste.** `calcular_ajuste` y `confirmar_ajuste` aceptan `hoy=` (sin él, `stock.hoy()`): la fecha del ajuste y del asiento es esa y el servicio no lee la hora solo. La documentación no lo nombra. Un ajuste es siempre de hoy, así que su asiento nunca lleva la aclaración de H10 (D-102).

## COM-05a2 (24/11/2026): lo que se implementó distinto de lo escrito

- **«Verificación a mano» de la tarea nombraba un cargador (`comercial/verificacion.py`)**, retirado en D-95: no se creó; los datos los crea el estudiante (la tarea ya trae la «Verificación a mano» reescrita).
- **La migración de `core` es la 0042 (`0042_comercial_envasado`)**, no la 0041 que decía el borrador: al traer `main` apareció `0041_acciones_de_recepcion` (CMP-04). Corregir `docs/tareas/comercial/COM-05a2-…` y `docs/estado.md` donde digan «`core` 0041» para esta tarea.
- **«Entregas de hoy» del panel no lleva filtro de fecha:** «Cada uno lleva a la lista con su filtro», pero la lista de entregas de COM-05a1 no tiene filtro por fecha; el indicador abre la lista de «A realizar» (por fecha). «Sin transportista» sí va filtrado (`?transportista=_`). Si se quiere, sumar un `?hasta=` a la lista.
- **«Entregas sin envasado» cuenta también las entregas en curso** (la tarea no las excluye) y solo las de invernaderos activos a cargo del Agrónomo.
- **«Entrega planificada» gana en el calendario** sobre «Pasado», «Reservado» y «Sin cobertura completa», también para una entrega atrasada (la regla 6 de COM-CNS-SUM no dice qué pasa si coinciden).
- **La ficha del suministro** muestra la confirmación («No confirmada») y deja monto, vencimiento y pago en «—» hasta COM-06 y COM-08 (como dice la regla 7).
- **Se completó (D-61):** estado vacío del grupo «Entregas» del panel; «Revisar» deshabilitado mientras haya errores (y el servidor igual los rechaza); el peso de «Carga de los próximos días» en rojo si supera la capacidad; el resumen con «Volver a la carga» y «Cancelar» (ver «Pantallas: lo que se corrigió del prototipo» en la tarea).
- **Prueba existente cambiada:** `test_vehiculos_vistas.py`, `test_regla_1_la_lista_muestra_las_columnas_de_com_01` afirmaba que «Entregas a realizar» no estaba; ahora afirma que está (la columna es de esta tarea). Además, `produccion/tests/test_modelos_produccion.py` reemplazó la prueba «único aunque una esté cancelada» por la restricción nueva, y las tuplas de `entradas_de_comercial` de `produccion/tests/test_extensiones.py` y `comercial/tests/test_extensiones_de_produccion.py` ganaron `envasado`.
- **«Entrega en curso» (3b) no se puede probar a mano** hasta COM-06 (la ruta la inicia COM-06a): solo la cubren las pruebas.
- **Pendiente de la tanda (no es un desvío): el paso de «navegador real»** de la «Verificación a mano» (paso 12: ventana privada, «Envasado» con el Agrónomo, agregar un envase, «Revisar» y «Confirmar envasado» hasta el final, y comprobar con JavaScript que «Agregar», «Quitar», «Buscar» y «Actualizar» solo redibujan la carga) **queda pendiente para el cierre de la tanda de «Comercial 1»**, junto con COM-04c (`URL_DEL_SITIO` en Render) y COM-05a1. El cliente de Django no ve el CSRF, el encabezado `Origin` ni el JavaScript.
- **Sigue abierto (no es de esta tarea):** los temas abiertos del caso de uso (quién envasa, recordatorio, entrega que se achica, cantidad sugerida) y que las notificaciones no tienen enlace al envasado (D-42; va a `pendientes_CU`, D-66).


## COM-05b (25/11/2026): lo que se implementó distinto de lo escrito

- **«Verificación a mano» de la tarea nombraba un cargador (`comercial/verificacion.py`)**, retirado en D-95: no se creó; los datos los crea el estudiante (la tarea ya trae la «Verificación a mano» reescrita).
- **Permisos:** un actor sin acceso (rol, alcance o cuenta inactiva) recibe `PermissionDenied` (403 con mensaje), como el resto de `comercial`; `entregas.md` y `compra_venta.md` hablaban de un código `sin_permiso`. Los servicios releen la cuenta de la base (el objeto del pedido puede estar viejo). Corregir los dos extractos.
- **«Ver cómo queda» sin JavaScript es un `POST` a `calcular/`**, no «la misma página con la tarjeta» por GET: así el token de CSRF no queda en la URL. Corregir `entregas.md`, «Pantallas».
- **El comprobante de cancelación sale después de la transacción** (como el paso 16 de COM-REG-CVT), no con `on_commit` como dice `compra_venta.md`: así el aviso de la pantalla sabe si salió. PROD-ASG-CAM sí va en `on_commit`. Sin el correo del sistema queda «pendiente de envío» y «Reenviar comprobante» reenvía el de cancelación.
- **Restricción de la base de más:** `compra_venta_motivo_cancelacion_valido` (el motivo dentro de su lista cerrada), que no está en `docs/modelo/comercial.md`; sigue la convención de los `*_estado_valido`. Agregarla a la ficha de `CompraVenta`.
- **`faltantes._rechazar_detalle` pasó a `liberar_reservas_de_detalle`** (con el motivo de la partida y el de la cosecha como parámetros) para que COM-DCD-FLT y COM-CNL-CVT no dupliquen la liberación; sin cambio de conducta (sus pruebas no cambiaron). Anotarlo en `cancelar_orden.md`, «la compra-venta cancelada».
- **8a y 8b de COM-CNL-CVT dan el mismo código `venta_cambio`** (la huella incluye el estado de cada cosecha, reserva, línea y entrega y los enlaces vigentes); las distingue el mensaje. Quedan aparte `venta_no_cancelable`, `entrega_en_curso` y `venta_con_entregas_concretadas`.
- **`DatosDeAsignacion.bloqueo`:** una entrega que no se asigna (retiro, concretada, cancelada o en curso) abre la pantalla con el motivo y «Ver la lista de entregas», sin candidatos; el servicio la rechaza con `entrega_sin_envio`, `entrega_no_a_realizar` o `entrega_en_curso`.
- **Se completó (D-61):** todos los transportistas del invernadero con su motivo (los que no cumplen, deshabilitados); el aviso de 4b distinto para el Gerente y el Vendedor; el resumen de la cancelación en ventana (HTMX) o página con «Volver» y «Confirmar cancelación»; motivo como botones de opción; «Imprimir comprobante» en la ficha de una venta cancelada de un cliente sin correo (ver «Pantallas: lo que se corrigió del prototipo» en la tarea).
- **Pruebas existentes cambiadas** (la regla cambió; ninguna se debilitó): `test_extensiones_entregas.py`, `test_entregas_vistas.py` y `test_recorrido_entregas.py` (el enlace de la alerta lleva a la asignación; «Cambiar transportista» ya existe), `test_compra_ventas_vistas.py` (la ficha ofrece «Cancelar compra-venta») y `test_com_cns_cvt.py` (regla 5: la acción `cancelar`).
- **Una entrega «en curso» no se puede probar a mano** hasta COM-06 (la ruta la inicia COM-06a): la asignación y la cancelación con una entrega en curso solo las cubren las pruebas.
- **Pendiente de la tanda (no es un desvío): el paso de «navegador real»** de la «Verificación a mano» (paso 19: ventana privada con sesión, asignar un transportista y confirmar una cancelación hasta el final; con JavaScript, al elegir un transportista solo se redibuja «Cómo queda» y «Revisar y cancelar» abre la ventana) **queda pendiente para el cierre de la tanda de «Comercial 1»**, junto con el de COM-05a1 y COM-05a2.
- **Sigue abierto (no es de esta tarea):** la extensión 6a de COM-CNL-CVT (cobro de lo entregado) y su asiento, de COM-06 y COM-08b; la sugerencia de pedir la descripción con «Otro» y la cancelación de los confirmados sin entregar van a `pendientes_CU` (D-67, punto 4).

## Lo implementado distinto de lo escrito en CMP-05 (25/11/2026)

- **`OrigenDocumento.Tipo.PAGO` y `contabilidad/0007_tipo_pago`** no estaban en «Permitido fuera de la app» (D-91 punto 1 lo pide): ya se agregaron a la tarea.
- **Nombre de la acción de auditoría:** `registro_pago_proveedor` (la tarea) y no `alta_pago` (`pagos.md`): corregido en `pagos.md`.
- **Comprobante:** «Qué resuelve» de la tarea decía «fecha, medio, comprobante»; el modelo, D-91 y el caso de uso no tienen comprobante. Corregido en la tarea. «Comprobante del pago» queda como **mejora futura** (columna en `Pago` y decisión nueva); el campo «Número de comprobante» del prototipo no se implementó (`docs/pendientes_prototipo.md`).
- **`test_valorizacion.py` no existía** (`pagos.md` decía «lo amplía»): se creó. Corregido en `pagos.md`.
- **Errores de la fecha y de las cuentas del pago** (5b y 8b): los lanza `ErrorContable` (`fecha_futura`, `fecha_en_ejercicio_cerrado`, `fecha_anterior_al_primer_ejercicio` con `campo="fecha"`; `cuenta_inexistente`), no `ErrorDeCompras`; la pantalla los muestra junto al campo. Códigos nuevos de `ErrorDeCompras` que el caso de uso no nombra: `sin_pago_pendiente`, `proveedor_ajeno`, `pago_ya_registrado` (con `datos["pago_id"]`), `medio_obligatorio` y `medio_invalido`.
- **Texto de 5a:** «Elegí el medio de pago.» (voseo del proyecto), no «Elija…» del prototipo.
- **`LineaDePago.no_aceptada`** suma los inconvenientes que no son «otro»: el caso de uso solo dice «lo no aceptado por daño».
- **Correo (9a):** como en CMP-04, no se reintenta (`enviar_correo` registra la falla y el pago queda registrado).
- **Ícono del menú:** `cart`; no hay uno de dinero en `core/templatetags/iconos.py` (fuera del permitido).
- **Quién ve el formulario:** `detalle_del_pago` y `resumir_pago` exigen ser el responsable contable; el Gerente con un Contador activo mira la bandeja, la ficha y el Inicio de compras, pero no el formulario (403).
- **Entrada del menú, no pestaña:** «Pagos a proveedores» es una entrada junto a «Contabilidad» (D-87 punto 6), no una pestaña de «Compras»; el prototipo la ocultaba al Gerente con Contador activo y D-91 punto 6 pide que la vea en solo lectura.
- **Prueba de CMP-03 actualizada** (no se debilitó): en `test_cmp_cns_odc.py`, `con_pago_pendiente` deja de ser un atajo ignorado (su prueba está en `test_pagos_vistas.py`).
- **Pasada manual en navegador real** (paso 22 de la «Verificación a mano»): enviar el pago hasta el final. El cliente de Django no ve el CSRF, el encabezado `Origin` ni el JavaScript.


## CMP-06 (corrección de recepción y reclamos; 25/11/2026)

- **`CorreccionRecepcion.recepcion_corregida`, no `recepcion`:** el nombre choca con el accesorio de la herencia multitabla (error E006 de Django; lección de D-83). `Recepcion` accede con `correcciones`. Corregir `docs/modelo/compras.md` («CorreccionRecepcion») y `docs/casos_de_uso/compras/correccion_y_reclamos.md`.
- **«Límites» de la tarea incompleto:** faltaban `contabilidad` (`OrigenDocumento.Tipo.CORRECCION_DE_RECEPCION` y su migración, hoy 0009), `inventario/tests/fabricas.py` (el tipo nuevo en `SALIDAS`) y la advertencia de que `inventario` 0004 **no es «solo de `choices`»**: el valor tiene 34 caracteres, la columna era de 30 y pasó a 40, y la restricción de tipos se reescribe. Corregir el archivo de la tarea y D-90 punto 2.
- **Extensión 10a** de CMP-COR-RCP («el Sistema reintenta el envío») contradice D-88 punto 6 (no hay cola de reintentos). Se implementó D-88: el correo no se reintenta (lo mismo para la emisión del reclamo). Corregir la extensión.
- **Quién ve los reclamos:** el caso de uso solo nombra al Gerente; el servicio deja al Agrónomo ver los de sus invernaderos (solo lectura), porque la ficha de la orden y la del proveedor llevan a ellos. El Contador no. Confirmar o restringir.
- **La alerta «recepción con inconvenientes»** sigue llevando a la ficha de la orden (CMP-04), que ahora tiene la sección «Reclamos» con el enlace al reclamo; la regla 4 de CMP-EMT-RCL admite los dos caminos. Llevarla directo a la ficha del reclamo cambia una prueba de `test_recorrido_recepcion.py`: queda como mejora.
- **Lo máximo corregible** con correcciones sucesivas: `min(lo que el lote conserva, lo que la recepción ingresó en él − lo ya corregido de ese lote)`; D-90 punto 4 no dice cómo contar lo ya corregido. Códigos de error nuevos de `ErrorDeCompras`: `pago_registrado`, `sin_lineas`, `linea_repetida`, `linea_ajena`, `linea_cerrada_con_faltante`, `cantidad_invalida`, `supera_lo_corregible` (con `datos["maxima"]`), `reclamo_ya_emitido`, `reclamo_ya_cerrado` y `reclamo_sin_emitir`.
- **Alertas del resumen:** corregir sube el tránsito lo mismo que baja el stock, así que «bajo el mínimo» no puede reactivarse; solo «stock inconsistente». La postcondición e («se reactivan las que correspondan») lo permite pero conviene aclararlo.
- **Emitir y cerrar** son botones de un formulario POST con la explicación al lado (el prototipo usaba ventanas): sin ventana de confirmación aparte. Si se quiere confirmar antes de emitir (sale un correo), es una pantalla más.
- **Correos nuevos** (`correccion.txt`, `reclamo.txt`): su texto exacto no estaba especificado más allá de la lista de tecnología 10 y de la postcondición c de CMP-EMT-RCL.
- **Pasada manual en navegador real** (paso 25 de la «Verificación a mano»): corregir, emitir y cerrar hasta el final. El cliente de Django no ve el CSRF, el encabezado `Origin` ni el JavaScript.

## CON-03b (asientos manuales y contraasientos; 25/11/2026)

- **Orden de la fecha y la autorrecuperación** (decisión del estudiante del 25/11/2026): el extracto de CON-REG-ASI valida la fecha (paso 2) antes de la autorrecuperación (paso 3); se invirtió, porque D-84 punto 2 pesa más y, si no, una fecha válida se rechazaría como «ejercicio cerrado» cuando el abierto venció y nadie abrió el siguiente. Vale para `registrar_asiento_manual` y `contraasentar`. Los `resumir_*` no escriben: calculan en memoria el ejercicio que se abriría (`ejercicios.destino_previsto`). Aclarar en el extracto y en D-84.
- **`faltan_movimientos` es un error en el manual.** D-84 punto 6 («el servicio devuelve `None`, no falla») vale para el automático; el extracto de CON-REG-ASI (5c) pide un error para el manual. Aclarar en D-84.
- **Contraasentar un asiento de un ejercicio cerrado se permite.** `docs/disparadores.md` y el prototipo (`e.est!=='cerrado'`) dicen que no se ofrece; el caso de uso («cualquier asiento») y C3 (la fecha en cualquier ejercicio abierto o en cierre) dicen que sí. Manda el caso de uso (L7). **Confirmado por el estudiante el 25/11/2026.**
- **La fecha del aviso al Gerente es la del contraasiento** (el extracto dice «el dd/mm/aaaa» sin aclarar cuál).
- **Funciones que no estaban en `docs/api/asientos.md`:** `resumir_asiento_manual`, `resumir_contraasiento`, `datos_para_correccion`, `ejercicios.destino_previsto` y `ErroresContables`; se agregaron a esa API.
- **Texto de la ficha de un asiento de un ejercicio cerrado:** se mantiene «es solo de consulta» (lo exige una prueba de CON-03a) y se suma, a quien puede contraasentar, que puede corregirlo con una fecha de un ejercicio abierto o en cierre.
- **El motivo del contraasiento es la descripción tal cual** (el prototipo anteponía «Contraasiento del asiento N.º X: »); máximo 300 caracteres (el modelo), no 150.
- **Una fila con cuenta y sin importe se marca como error**; una fila totalmente vacía se omite (H11). El extracto solo habla del importe cero.
- **Los atajos precargan dos filas** (Caja/Capital Inicial y Caja/Ventas); el extracto dice «sugieren cuentas».
- **Dos pruebas de CON-03a reemplazadas** (no debilitadas): las acciones ya no están escondidas «hasta CON-03b».
- **Toque en `core/models.py`** (autorizado, solo el diccionario `ETIQUETAS`): `anula` y `aviso_al_gerente`. Sin migración.
- **Pasada manual en navegador real** (paso 39 de la «Verificación a mano»): registrar y contraasentar hasta el final; el cliente de Django no ve el CSRF, el encabezado `Origin` ni el JavaScript.

## COM-06b (confirmación del cliente; 25/11/2026): lo que se implementó distinto de lo escrito

- **El aviso de «no llegó» va al Vendedor y al responsable contable** (el Contador activo o, sin Contador, el Gerente), sin el Gerente que atiende (decisión del estudiante): la tarea y `confirmacion.md` decían «los Gerentes activos y el Vendedor». Cierra el disparador 1 de «Cuando exista el rol Contador» (`docs/disparadores.md`).
- **Errores** con `ValidationError` y `code` por campo (patrón de `comercial`); **`registrar_respuesta` recibe `DatosDeRespuesta`** (con `QuejaPedida`).
- **Un invernadero de origen dado de baja no crea alertas:** la queja se registra igual, sin alerta (como la discrepancia de COM-06a); el invariante «una alerta por solicitud» no cubre ese caso.
- **Si el correo del enlace no sale no se avisa al Vendedor:** hay reintento (paso 50); las entregas concretadas antes de COM-06b siguen recibiendo el comprobante sin enlace.
- **El formulario del cliente es una sola página** (la respuesta, las tres quejas con casillas y el motivo); el acuse de «no recibí» no lleva el motivo; `acuse_enviado` es `None` si corre dentro de una transacción mayor.
- **Regla 5 de COM-ATN-ENR:** `_tiene_cobro_vigente` devuelve siempre `False` hasta COM-08a. «Atender» es solo del Gerente.
- **Pasada manual en navegador real** (paso 11 de la «Verificación a mano»): el cliente de Django no ve el CSRF, el encabezado `Origin` ni el JavaScript.

## COM-07a (solicitudes de revisión; 25/11/2026): lo que se implementó distinto de lo escrito

- **Errores:** el extracto los llama `ErrorComercial(codigo, mensaje, campo)`, pero esa clase no existe; se usan `ValidationError` con `code`, `PermissionDenied` y `Http404`, como COM-06a y COM-06b. Corregir los extractos (`solicitudes.md` y, por el mismo motivo, `cobranza.md`, `rutas.md` y `resolucion.md`) o crear la clase.
- **`Suministro.cantidad_incumplimientos >= 0`** ya existía (COM-03); la migración suma solo «`solicitud_resolucion` no nula ⇒ resuelto». Las tres restricciones de `SolicitudRevision` de COM-06a se conservan y las nuevas son separadas.
- **Un solo código para los cambios:** `cambio_simultaneo` no se usa; todo cambio entre el resumen y la confirmación es `solicitud_cambio`, con qué cambió. Dos aceptaciones simultáneas del mismo contrato: la segunda se rechaza con `solicitud_cambio` porque la huella incluye el contador, y con el resumen nuevo el contador sube a 2 (extensión 8b).
- **`resolver_si_corresponde` se llama en toda aceptación** (con `on_commit`), no solo al superar los tolerados; en COM-07b decide la función.
- **El contador al anular** usa `Greatest(contador − 1, 0)`: nunca baja de 0.
- **El filtro de cliente de la lista es de texto** (nombre, razón social o CUIT); el extracto dice «el buscador de clientes de COM-02».
- **«Reenviar aviso» e «Imprimir comprobante»** los pueden usar el Gerente y el Vendedor del contrato (no son evaluar ni resolver). Un Vendedor inactivo no recibe avisos (D-42).
- **«Anular resolución» es una página** (la ventana del prototipo, con el respaldo sin JavaScript) y los campos del panel están siempre visibles; el medio del reintegro se elige en el resumen.
- **`concrecion.enlaces_de_alertas`** quedó sin registrar (lo reemplaza `solicitudes.enlaces_de_alertas`): se puede borrar en una limpieza.
- **Las pérdidas (`Merma`) de la ficha** se leen sin prueba con una merma real; los bloqueos 2a y 2b se prueban con una fábrica y con `mock.patch` hasta COM-07b y COM-08a.
- **Cuatro pruebas existentes cambiadas** (no debilitadas): dos de `test_confirmacion_vistas.py` (el enlace de la alerta de queja y el título de la sección de la ficha del suministro), una de `test_rutas_vistas.py` (el título y las aserciones de la sección) y una de `test_modelos_concrecion.py` (la aceptada válida lleva descontado y reintegrado).
- **Pasada manual en navegador real** (paso 16 de la «Verificación a mano»): evaluar y anular hasta el final; el cliente de Django no ve el CSRF, el encabezado `Origin`, el desplegable propio ni el JavaScript.

## COM-07b (resolución del suministro por incumplimientos; 25/11/2026): lo que se implementó distinto de lo escrito

- **La descripción de la alerta «suministro resuelto» es de 200 caracteres, no de 500:** `maestros.Alerta.descripcion_alerta` admite 200 y la tarea no puede tocar `maestros`. Lleva el contrato, el cliente, los incumplimientos, la solicitud, la multa y lo que se deshizo (sin el Vendedor, los invernaderos ni las fechas, que están en los avisos y en la auditoría). Si se quiere el texto completo del caso de uso, hay que ampliar el campo (cuando se modifique `maestros.Alerta`; `docs/disparadores.md`, «Lo que deja COM-07b»).
- **El disparo común no deja el registro de «descartado» (2b):** COM-07a llama a `resolver_si_corresponde` en TODA aceptación, y dejar un `resolucion_suministro_descartada` por cada una llenaría la auditoría. `resolver_si_corresponde` sale sin hacer nada si el contrato no supera los tolerados; `resolver_suministro` sí deja el registro 2b (el disparo que llega con el contrato ya sin superarlos, por ejemplo tras una anulación, y la llamada directa). El extracto debería decir que el registro lo deja `resolver_suministro`.
- **`faltantes.liberar_reservas`:** la liberación de reservas (partidas, cosechas y reservas «liberada») se sacó de `liberar_reservas_de_detalle` a una función que sirve también a los suministros (`origen` y `avisar_agronomo`), para no duplicar la lógica (`cancelar_orden.md`). `liberar_reservas_de_detalle` la llama y no cambió su comportamiento.
- **El invariante `verificar_invariantes_de_resolucion`** es una función aparte, no una ampliación de `verificar_invariantes_de_reservas` (como pide la tarea): las pruebas de COM-07a dejan contratos «resueltos» con `update` y con las reservas sin tocar, y se romperían.
- **`dar_por_atendida_la_resolucion`** vive en `resoluciones.py` (con `resolucion_sin_atender` y `enlaces_de_alertas`); `suministros.dar_por_atendida_la_resolucion` solo la llama, como dice la tabla del extracto. Si el contrato nunca tuvo la alerta, devuelve también `alerta_resuelta`. `sin_permiso` es `PermissionDenied` (403), como en COM-07a.
- **Errores:** el extracto nombra `ErrorComercial`, que no existe: se usan `ValidationError` con `code` y `PermissionDenied` (ver COM-07a).
- **El aviso de resolución al cliente** usa `enviar_comprobante(tipo="resolucion")` (asunto, plantilla `resolucion_suministro.txt` y `datos_del_comprobante["resolucion"]`); al resolverse, `Contrato.estado_comprobante` se reescribe («pendiente de envío» o «para imprimir»), como COM-CNL-CVT con su comprobante de cancelación; el comprobante de registro queda en la página imprimible, que no muestra la resolución.
- **Detalles «finalizados»:** las reservas de un detalle «finalizado» (reemplazado por una modificación) no se tocan, como pide el paso 3.1 del caso de uso (solo los detalles «vigentes»).
- **Pruebas existentes cambiadas (no debilitadas):** `test_recorrido_solicitudes_de_revision.py` (COM-07a esperaba el contrato «vigente» como estado de paso: ahora la aceptación lo resuelve y la prueba lo verifica con la solicitud que lo provocó). Las de COM-04a, COM-05a1 y COM-05b no se tocaron.
- **Las fábricas de COM-07a** (`BaseDeSolicitudes.armar`) dejan «lista para entrega» la reserva de una entrega ya concretada (en el sistema real queda «entregada»): las pruebas de resolución la ponen «entregada» antes de resolver. Conviene corregir la fábrica cuando se toque COM-07a.
- **Migración:** `core` 0050 (solo `choices`; `sqlmigrate` es un no-op). El número se confirma al abrir el PR (`git fetch`; en `origin/main` la última es la 0049).
- **Lo que el caso de uso manda a `pendientes_CU`** y sigue sin anotarse allí: la alerta «período sin cobertura completa» se resuelve con el contrato (paso 4.6) y un solo registro de auditoría para el caso de uso con sus cancelaciones (paso 4.8; la postcondición m pedía «sus propios logs»).
- **Sin prueba:** el rendimiento con 10 detalles en menos de 5 segundos (`@tag("rendimiento")`, opcional en la tarea).
- **Pasada manual en navegador real** (paso 10 de la «Verificación a mano»): «Dar por atendida» y el aviso breve; el cliente de Django no ve el CSRF, el encabezado `Origin` ni el JavaScript.

## COM-08a (cobro de suministros y mora; 25/11/2026): lo que se implementó distinto de lo escrito

- **`EstadoDePago` es un `str` con atributos, no una tupla** (D-94 punto 4 y `cobranza.md`: «`EstadoDePago(estado, saldada, cobro)`»; decidido por el estudiante): vale «pendiente», «en_mora» o «pagada» y trae `.estado`, `.saldada` y `.cobro` (`CobroDeEntrega` con el código, la fecha y quién lo registró). Se compara, se hashea y se muestra como el texto de siempre, así `clientes.py`, `solicitudes.py`, las plantillas y `test_extensiones_entregas.py` siguen andando sin tocarse. La clave de una entrega de compra-venta sigue estando, con `None` (el documento decía que no está, «como hoy»).
- **`verificar_invariantes_de_cobros()` está en `comercial/tests/fabricas.py`**, junto a los demás `verificar_invariantes_de_*`: `comercial/tests/invariantes.py` (que nombra `cobranza.md`, «Pruebas») no existe.
- **2b de COM-ANL-SRV exige un cobro vigente real, no «pagada»** (`solicitudes.md`: «aceptada con `monto_descontado > 0` y la entrega “pagada”»). Una entrega *saldada* (monto a cobrar 0, MD-125) cuenta como «pagada» pero no tiene un cobro que anular: el bloqueo «Primero anulá el cobro» dejaba la anulación sin salida y pisaba a 2c (lo mostraron tres pruebas que ya existían: `test_post_b_la_anulacion_guarda_una_copia_de_la_resolucion_anulada`, `test_ext_2c_…` y `AnularTests.test_con_un_bloqueo_solo_el_mensaje_y_volver`). `Lectura` suma `cobro` (`CobroDeEntrega` o `None`); `pagada` (que incluye a la saldada) sigue gobernando 6a (el reintegro), con el mismo resultado numérico.
- **La descripción de la alerta «pago en mora» es de 200 caracteres, no de 500:** `maestros.Alerta.descripcion_alerta` admite 200 y la API recorta (como COM-07b con «suministro resuelto»). Con una razón social larga se pierde el final (la solicitud pendiente).
- **Errores:** el extracto nombra `ErrorComercial`, que no existe: se usan `ValidationError` con `code` (en `__all__` o en el campo: `entregas`, `medio_pago`) y `PermissionDenied`, como COM-07a y COM-07b.
- **El comprobante de cobro y el aviso de mora al cliente están en `cobranza.py`** (`enviar_comprobante_de_cobro` y `enviar_aviso_de_mora`, con las plantillas `comprobante_de_cobro.txt` y `aviso_mora.txt`), no en `comprobantes.py` (tipos `cobro` y `aviso_mora`): igual que los avisos de las solicitudes, que están en `solicitudes.py`. Los dos se mandan con `on_commit` y su resultado queda en `PagoCliente.estado_aviso_cliente` y `Entrega.estado_aviso_mora`.
- **El aviso al Vendedor cuando cobra el Gerente** lista solo las entregas de **ese** Vendedor (agrupadas por contrato) y lo que suman, con «con $ … de atraso» solo si lo hubo; el documento decía «el total cobrado» del cobro. Con entregas de contratos de Vendedores distintos, cada uno recibe lo suyo.
- **El texto de la solicitud pendiente** (alerta, aviso al Vendedor y correo): «discrepancia pendiente» o «queja pendiente» según el tipo; el documento solo da el ejemplo de la queja.
- **«Revisar y registrar» se deshabilita solo mientras no haya ninguna entrega elegida**, no «mientras falte el medio» (`cobranza.md`, «Pasos bloqueados»): el medio se valida al apretarlo (`.claude/rules/interfaz.md`: las validaciones corren en los botones de acción) y sin JavaScript un botón no podría habilitarse al elegir el medio.
- **El cliente se elige con un desplegable de los clientes con deuda**, no con el buscador de COM-02 (`cliPick`), y **los grupos de «Por cobrar» se despliegan con `<details>`** (sin JavaScript) en lugar del botón `cobtog`.
- **El paso 30** devuelve `procesados` = las entregas candidatas de la parte 1 y `detalle` = «N correos de mora pendientes» (sin singular). La parte 2 reintenta solo las entregas que **siguen** en mora.
- **Consultas:** `cobranza.md` pide «una consulta para los grupos y otra para las entregas de los grupos abiertos» y «dos consultas para toda la lista»; `clientes_con_deuda` y `entregas_cobrables` usan un número fijo (una por tabla: entregas, solicitudes aceptadas, pendientes y alertas), sin consultas por fila (lo prueban `test_regla_sin_consultas_por_fila` y `test_regla_una_consulta_por_tabla_igual_con_una_y_con_cinco_entregas`).
- **El cobro y la aceptación de una solicitud de la misma entrega ya se serializan en las cuentas** (las dos toman al Vendedor del contrato), antes de llegar al invernadero y a la entrega. Por eso la prueba que detecta un orden de bloqueo invertido es la del paso 30 contra el cobro (el paso 30 no toma cuentas); está explicado en `test_cobranza_concurrencia.py`. Lo comprobé invirtiendo el orden a propósito.
- **`modificar_suministro` actualiza `indemnizacion_retraso_dia` sin bloquear las entregas:** el cambio y un cobro del mismo contrato quedan en fila por la cuenta del Vendedor, que los dos bloquean primero.
- **Pruebas de COM-06b y COM-07a reemplazadas** (mismas reglas y mismas aserciones, con un cobro real en lugar de `mock.patch`): `test_com_anl_srv` (2b y 2c), `test_com_evl_dsc` (6a y 8b), `test_com_rsv_qja` (6a) y `test_com_atn_enr` (regla 5, que simulaba `_tiene_cobro_vigente`).
- **D-94 tenía dos líneas «Estado»** (la de arriba «aprobada el 23/11/2026» y la última «propuesta (a validar con el lote C8)»): se dejó una sola.
- **Migraciones:** `comercial` 0013 (con `RunSQL` de `comercial_cobro_numero_seq` y su reverso) y `core` 0051 (solo `choices`; `sqlmigrate` es un no-op). El número se confirma al abrir el PR (`git fetch`; en `origin/main` las últimas son `comercial` 0012 y `core` 0050).
- **Entorno de pruebas:** con `--parallel`, una prueba que **falla** hace caer el ejecutor con `TypeError: cannot pickle 'traceback' object` (falta `tblib`) y no muestra cuál; para ver las fallas hay que correr en serie. Le pasa también al CI si una prueba falla.
- **Sin prueba:** el envío real por SMTP, la migración hacia atrás y lo que solo ve un navegador (pasos 12, 13 y 17 de la «Verificación a mano»).

## CON-04a (asientos de producción; 25/11/2026): lo que se implementó distinto de lo escrito

- **Paso 5 («Resúmenes») sin pantallas.** Ningún extracto muestra el asiento en un resumen o una ficha y el Capataz no ve valores. No hay bloque «Asiento contable» (decidido con el estudiante el 25/11/2026).
- **«Con su enlace al origen» sin enlace.** El origen de los cinco asientos es una fila de bitácora y las pantallas de producción no las abre el Contador (404, D-30). `produccion` registra en `contabilidad` un **texto** («Consumo · …», «Merma del lote L-n · …»). Si más adelante hay una pantalla de consulta para el Contador, se le puede sumar la dirección.
- **La cuenta de un consumo de aplicación se decide por el resultado:** un insumo «como costo de los lotes» sin lotes de plantas en el alcance (extensión 10c) asienta contra Gastos de Producción, igual que uno «como gasto».
- **La descripción del asiento** no estaba escrita: se usa la `descripcion_evento` del consumo o de la merma, recortada a 300 caracteres.
- **Fecha del asiento:** la de la merma (hoy) en PROD-REG-MRM; la efectiva en la transición y en el fuera de servicio; la de hoy en la aplicación (D-92 punto 4).
- **`DESCRIPCION_DE_CUENTA`** (`contabilidad/cuentas.py`) no se tocó: coincide con `plan_de_cuentas.md`, pero «Productos en Proceso» dice que las transiciones la mueven (Debe) y la transición no asienta por sí misma, solo su merma. «Gastos de Producción» sigue figurando como «propuesta (MD-90)» en el extracto de la aplicación.
- **Defecto previo corregido:** `registrar_merma` y `concretar_transicion` agregaban `costo_acumulado` a la auditoría aunque no cambiara (lote con costo $ 0, que PRD-05 permite) y la auditoría lo rechaza (D-36). Ahora solo se registra si cambió.
- **Auditoría:** los asientos van en `datos["asientos"]` (lista; siembra, aplicación y fuera de servicio) o `datos["asiento"]` (uno; merma y transición).
- **Pendiente de CON-04c:** la cosecha, la entrega y la merma de la cámara llaman a `aplicar_merma` y todavía no asientan.
- **Pasada manual en navegador real** (paso 16 de la «Verificación a mano»): el cliente de Django no ve el CSRF, el encabezado `Origin` ni el JavaScript de los formularios de concreción, merma, aplicación y fuera de servicio.

## CMP-07 (pedido automático por stock bajo; 25/11/2026): lo que se implementó distinto de lo escrito

- **Textos de los avisos 3a y 5a** no estaban escritos: los aprobó el estudiante el 25/11/2026 (en D-104, punto 9).
- **«Una vez por día y por invernadero» (3a)** se resuelve sin columna: no se repite el aviso a una cuenta con una notificación del mismo título (lleva la fecha de `hoy`). La 5a usa el mismo mecanismo por idempotencia.
- **5a se evalúa antes que 3a:** sin Agrónomo activo se avisa solo al Gerente y no se revisa a los proveedores.
- **`URL_DEL_SITIO` vacía:** `enviar_invitacion` (CMP-02a) no manda un correo con un enlace relativo; el enlace queda «pendiente de envío». El pedido manual siempre pasa una URL absoluta, así que no cambia.
- **Extensión 5b:** si tras bloquear no queda ningún proveedor activo, o cambió el Agrónomo a cargo, o el invernadero pasó a inactivo, no se crea nada ni se avisa; la próxima corrida lo trata (con el nuevo Agrónomo, o como 3a). Si otro pedido tomó solo algunos insumos, se piden los demás.
- **Auditoría:** el `datos` de `alta_pedido` lleva `origen` («automático») y `porc_margen_pedido_automatico`; se agregó la etiqueta de este último en `RegistroAuditoria.ETIQUETAS` (`core/models.py`, con permiso del estudiante).
- **Refactor:** `registrar_pedido` se parte en `_crear_pedido` (privada de `pedidos.py`) para compartir el alta con el paso; el pedido manual no cambia.
- **`D-104.md`** tenía el título «D-NN» estando ya en `main`: se corrigió a «D-104» y se agregó su fila al índice.

## COM-08b (anular un cobro y cobrar lo entregado al cancelar; 25/11/2026): lo que se implementó distinto de lo escrito

- **`Anulacion.pago` se llama `pago_cliente`** (con `related_name="anulacion_de_cobro"`): `compras.Pago` también es hija de `OrigenDocumento` y le da a esa clase el acceso inverso `pago`, así que `Anulacion.pago` falla con el error E006; el `related_name` no puede ser `anulacion`, que `PagoCliente` ya hereda de `OrigenDocumento`. Corregido en D-94 (punto 11), `docs/modelo/comercial.md`, `cobranza.md` y `solicitudes.md`; va a pendientes_MD. Las restricciones: `anulacion_solicitud_o_pago`, `anulacion_pago_con_fecha` y `anulacion_estado_con_solicitud`.
- **Eran dos las pruebas que esperaban `venta_con_entregas_concretadas`**, no una: la de COM-05b y la de COM-06a (`ComCnlCvtConEntregaConcretadaRealTests`); las dos se reemplazaron. También cambiaron dos de COM-08a: `test_reevaluar_mora…se_asegura_una_alerta_nueva_sin_correo` (su armado: el invariante nuevo pide la `Anulacion` de un pago anulado) y `test_cobros_registrados_lista_el_cobro_con_su_monto_y_el_atraso` (afirmaba que la lista no tenía «Anular»). La fábrica `cobro(estado="anulado")` crea su `Anulacion`.
- **«Anular» es una página** (`anular.html`), no la ventana de `MODALS.anlcbr`, igual que «Anular resolución» de COM-07a; vuelve a la ficha del cobro anulado, que ofrece «Registrar el cobro correcto» (no hay una «pantalla final» aparte).
- **La huella de la anulación** (la documentación no la define) suma el estado del pago, cada línea con su vigencia, el estado en que quedaría cada entrega y la fecha de hoy. **La huella del cobro** suma la fecha del pago (la del cobro anulado en 7a).
- **Los límites de 7a** (D-94, punto 10) se verifican antes de bloquear y otra vez bajo bloqueo: solo el Gerente, la anulación es la de un cobro con `cliente_pago_en_fecha`, la fecha no es futura, las entregas son del cobro anulado (`fecha_no_admitida`) y la anulación se usa una vez (`anulacion_ya_usada`, respaldado por la unicidad de `anulacion_corregida`). `anulacion_para_registrar` es solo del Gerente: el Vendedor recibe 403.
- **Lo entregado en cero** (todo rechazado al recibir): la cancelación no cobra, no pide medio y deja la venta «cancelada» (`concretada` exige un pago mayor que cero). La documentación no lo dice.
- **El medio de pago de 6a se valida después de la huella bajo bloqueo:** así una entrega que se concretó mientras tanto se informa como `venta_cambio` y no como un medio faltante (`test_ext_8a_cada_causa…` no cambia). Con una entrega que se concreta en medio y cierra la venta, la cancelación recibe `venta_no_cancelable`.
- **`_bloquear_para_cancelar` bloquea también las entregas concretadas** de la venta (`compra_venta.md` decía que «ya se bloquean con las demás»: solo se bloqueaban las «a realizar»).
- **`cancelar_compra_venta` recibe `hoy`** (por omisión, el de hoy).
- **La sección «Cobro de lo entregado»** muestra los cuatro medios de `PagoCliente.medio_pago` como botones de opción (el prototipo traía tres) y el motivo pasa a la sección 4.
- **Pruebas de concurrencia:** anulación y cobro comparten las cuentas del Gerente y del Vendedor y quedan en fila ahí, y el paso 30 no puede competir por una entrega ya cobrada: invertir el orden de bloqueo de la anulación no lo detecta ninguna prueba con dos hilos. Por eso hay dos pruebas **sondeadas** que detienen la anulación en cada punto y miran con `NOWAIT` qué filas tiene tomadas (fallan si se invierte el orden; se comprobó). «Anular contra registrar el cobro correcto de la misma anulación» se probó como dos cobros correctos a la vez de la misma anulación.
- **Entorno:** con `--parallel`, una prueba que falla hace caer el ejecutor con `TypeError: cannot pickle 'traceback' object` (falta `tblib`); y una base de pruebas clonada sin la migración nueva de otra tarea falla con «no existe la columna …» (recrearla con `--noinput` y sin `--keepdb`).
- **Pasada manual en navegador real** (paso 13 de la «Verificación a mano»): anular y cancelar con cobro hasta el final; el cliente de Django no ve el CSRF, el encabezado `Origin` ni el JavaScript.

## EST-01 · lo implementado distinto de lo escrito (26/11/2026)

1. **Merma, «en producción al inicio»:** usa `Siembra.fecha_siembra` y no `fecha_resolucion_orden` (D-93 punto 3.2 + D-103; decisión del estudiante). Se propuso enmendar el texto de D-93 (hecho en la nota del 26/11/2026).
2. **Firmas:** `ordenes_a_tiempo` y `estadisticas_de_produccion` reciben `hoy` y `solo_produccion`; la segunda devuelve el período anterior, los invernaderos del alcance y las comparaciones («Cómo se aplica» de `estadisticas.md` no los nombra).
3. **`cosecha_disponible()`:** una sola función para los indicadores 1 (cosechadas) y 4, en lugar de un `disponible()` por indicador (D-93 punto 5). Como COM-04a ya está en `main`, es un respaldo.
4. **«Últimos 3 meses»** toma el último día del mes cuando el día no existe (31/05 → 28/02): D-93 no lo dice.
5. **Mermas:** las de cámara no descuentan lo que había «al inicio» y la de «daño en la entrega» sí cuenta como perdida (lectura literal de D-93 punto 3.2); con una entrega dañada de un lote ya cosechado podría restar dos veces (se frena en 0, nunca negativo). Revisar tras la entrevista al productor (H26).
6. **«No disponible» de la cosecha:** hoy la cosecha existe, así que ese texto solo se ve en la prueba que lo simula (`test_d93_punto_5_*`).
7. **`Siembra.capataz` nulo** (tema abierto de la sección de PRD-05): EST-01 no lo lee.
8. **Entorno:** con `--parallel`, una prueba que falla oculta el error real (`cannot pickle 'traceback' object`, falta `tblib`): para ver el fallo, correr sin `--parallel`.

## EST-02 · lo implementado distinto de lo escrito (26/11/2026)

1. **Indicador 7, «Dados de baja»** (decidido por el estudiante): D-93 punto 4.7 dice «una fila por invernadero activo… y la fila del total». Hay además una fila agrupada «Dados de baja» (solo si esos invernaderos tuvieron actividad en el período) y el total es el de toda la organización, igual al de EST-01 para el Gerente (que cuenta todos los invernaderos del alcance). Motivo: coherencia con EST-01 y no perder la historia de un invernadero dado de baja en el período. Se propone enmendar el texto de D-93 punto 4.7 (una nota, como la del 26/11/2026 sobre el punto 3.2).
2. **Valor de la merma en cámara:** D-93 punto 4.7 lo define como «el importe de sus asientos» (Pérdidas por Mermas contra Productos Terminados), y esos asientos los crea CON-04c (`asentar_merma_de_partida`: origen la merma, cantidad perdida × costo del `MovimientoStock`, `ROUND_HALF_UP`), ya en `main` cuando se cerró EST-02. El «—» significa «todavía falta un asiento que debería existir», no «nunca habrá asiento»: solo cuentan las mermas de cámara con costo mayor que cero. Lo descubierto: la `Merma` no guarda su costo; está en su `MovimientoStock` `merma_en_camara` (origen: la merma), con la cantidad y el costo por planta de la partida. «Debería tener asiento» = cantidad × costo por planta, redondeado a centavos con `ROUND_HALF_UP`, mayor que cero (H11: el importe cero no genera asiento); una merma de costo cero aporta $ 0,00 y no fuerza el «—». Se verificó contra CON-04c: redondea igual y su origen es la merma, que es lo que lee EST-02. Las mermas de cámara anteriores a CON-04c no tienen asiento: el valor dice «—» mientras haya alguna en el período (no hay migración que las asiente: D-92 punto 1, sin asientos hacia atrás).
3. **Indicador 9, cómo se reparte la compra:** el asiento de una recepción es uno solo por el total y no se puede repartir por proveedor ni por categoría. Se reconstruye la historia de cada línea de orden (recepciones y correcciones por orden de id, que es la secuencia de `OrigenDocumento`) y cada hecho vale `valor_recibido(después) − valor_recibido(antes)` (D-89 punto 4): el mismo importe de su asiento (una prueba lo compara con los asientos reales). Un proveedor o una categoría pueden dar negativo si la corrección del período es sobre una recepción anterior. Si algún día se permite corregir fuera del orden de registro o una recepción retroactiva, hay que revisar este supuesto.
4. **Firmas con `hoy` y `pestana`:** `por_invernadero(periodo, hoy, solo_produccion)` y `estadisticas_consolidadas(actor, pestana, periodo, comparar, hoy, solo_produccion)`; «Cómo se aplica» de `estadisticas.md` las nombra sin esos parámetros y sin `merma_en_camara(periodo)` (parte del punto 4.7).
5. **Sin gráficos «por mes» del libro** (decidido por el estudiante): ni «Ingresos y egresos por mes» (Resultados) ni «Ventas y compras por mes» (Resumen). D-93 punto 4.10 no los nombra y el punto 7 pide consultas fijas por bloque. «Compras por mes» sí está.
6. **Consultas del libro:** `libro(periodo)` hace 2 consultas más 2 por cada cuenta de resultado del plan (hoy 10: 22), porque `total_por_cuenta_en_periodo` busca la cuenta y suma en dos consultas. Es un número fijo (el plan está en el código), pero si el plan crece, crece. Una consulta propia agrupada por cuenta lo bajaría a 3, a costa de repetir la regla de naturaleza de la cuenta del libro.
7. **Menú:** el Gerente entra por «Estadísticas» a las consolidadas (el prototipo abre en «Resumen») y no a producción; el Agrónomo sigue entrando a la de EST-01. Cambió la prueba `test_regla_menu_la_entrada_es_del_agronomo_y_del_gerente` de EST-01 (el destino del Gerente), con aviso en el Cierre.
8. **Libro desde las consolidadas:** el libro filtra de a un ejercicio; si el período cruza dos, cada enlace lleva un ejercicio («Ejercicio 1», «Ejercicio 2»), con las fechas recortadas al inicio del ejercicio. No hay una vista del libro que cruce ejercicios.

## CON-04c (asientos de cosecha, cámara y entregas; 26/11/2026): lo que se implementó distinto de lo escrito

Decisiones del estudiante del 26/11/2026:

1. **La merma de un lote en pie dentro de la cosecha (ext. 10a de PROD-CNC-CSC) se asienta en CON-04c**, reutilizando `asientos_de_produccion.asentar_merma` (Debe Pérdidas por Mermas / Haber Productos en Proceso por `ResultadoMerma.costo`, fecha de la merma). La tabla de la tarea no la nombraba; el «Cierre» de CON-04a (diferencia 10) la dejaba para esta tarea.
2. **Lo devuelto a una partida ya vencida en la entrega (regla 29 de 8.6) asienta como un vencimiento** (Debe Pérdidas por Mermas / Haber Productos Terminados por cantidad × costo de la partida), también el de una partida nueva que nace vencida. COM-CNC-ENT no mencionaba su asiento.
3. **En la entrega de una compra-venta se sigue la regla «Venta registrada por entrega» de COM-CNC-ENT y no la fila (h) de la tarea** (que decía Deudores por Ventas / Ventas por el monto total para todas): las no últimas debitan Deudores por Ventas / Haber Ventas; la última cobra con Caja (efectivo) o Banco c/c y cancela lo acumulado en Deudores; siempre se suma Costo de Producción Vendida / Productos Terminados. CON-04d ya excluía este cobro («va dentro del asiento compuesto de la entrega: CON-04c»).
4. **Transición (D-92 punto 1, sin asientos hacia atrás):** si una compra-venta tiene entregas anteriores sin asiento, el Haber a Deudores es solo por las que sí tienen asiento y el resto se reconoce en Ventas en la entrega final, para que Deudores nunca quede con saldo contrario. Con la primera entrega ya asentada y la última después, el resultado es el normal.

Otras diferencias:

5. **El asiento de la cosecha es por movimiento y con su costo** (D-92 puntos 5 y 6): `cantidad × costo_unitario` del `MovimientoStock`, no un recálculo con el costo del lote.
6. **El paso 4 de la tarea («Resúmenes») no tiene pantallas:** ningún extracto muestra el asiento en un resumen y el del resumen de `cncent` del prototipo es «Solo prototipo» (`rutas.md`). Igual que en CON-04a.
7. **«Con sus enlaces»** (la «Verificación a mano» original): el origen de los asientos es un texto sin dirección (D-30 no admite un enlace que lleve a un error; el Contador no abre esas pantallas).
8. **Costo de lo entregado:** se valoriza por origen (lote cosechado o partida), sin promedios (regla «Costo de lo entregado, perdido o devuelto»); un lote existente sin costo (PRD-05) da importe 0 y la línea se omite.
9. **Las marcas «Fuera de esta ronda · contabilidad»** de `cosecha.md`, `camara.md`, `merma.md` y `rutas.md` quedan falsas (ver el punto 7 del M3); la tarea no permitía tocarlas.
10. **Pruebas de otras tareas que cambiaron** (sin debilitarlas): las `Base` y los `armar` de `comercial/tests` que pasan por estos servicios cargan el plan de cuentas (13 pruebas de concurrencia de COM-04b, COM-05a, COM-05b, COM-07 y COM-08 fallaban sin él).
11. **Entorno:** con `--parallel`, una prueba que falla oculta el error real (`cannot pickle 'traceback' object`, falta `tblib`).

## COM-08c (estadísticas comerciales; 26/11/2026): lo que se implementó distinto de lo escrito

1. **Rango máximo de 366 días:** D-94 punto 15 no dice cómo se cuenta. Se cuentan los dos extremos (`hasta − desde + 1 ≤ 366`, `hasta ≤ hoy`, `desde ≤ hasta`), la misma convención que `estadisticas/periodos.py` (EST-01 y EST-02, D-93 punto 2), para que las tres pantallas acepten y rechacen lo mismo. `comercial` (nivel 6) no puede importar de `estadisticas` (nivel 8, A1): la convención está repetida en `comercial/servicios/estadisticas.py` y una prueba de la app `estadisticas` (`estadisticas/tests/test_convencion_de_periodo.py`; ni las pruebas de `comercial` pueden importar de `estadisticas`) compara los límites con `periodos.validar`. Si cambia uno, esa prueba avisa.
2. **Filtros inválidos del Gerente:** D-94 solo nombra `vendedor_no_admitido` para el Vendedor. Un Vendedor sin contratos o con un id que no existe, y un invernadero que no existe, dan error (`vendedor_no_admitido`, `invernadero_fuera_de_alcance`) en vez de ignorar el filtro y mostrar «todo» en silencio.
3. **Variedades sin plantas vendidas:** una línea entregada en 0 (rechazo al recibir) no figura en «Ventas por variedad» ni en «Clientes con más compras» (va al indicador 7); sí cuenta en las «entregas concretadas» de la tarjeta. D-94 punto 15 dice «Σ cant_entregada por variedad» sin aclarar este borde.
4. **Enlaces de la regla 10:** no llevan el rango (las pantallas de destino filtran por otra fecha: la de la solicitud o la pactada). El 5 lleva `estado=aceptada` (y `vendedor`); el 7, solo el Vendedor; el 4, `estado=concretada` y el invernadero, no el rango ni el Vendedor (la lista de entregas no los admite); los 3 y 8, el Vendedor y, en el 8, el cliente, no el invernadero; el 6, nada (es una foto). No se agregaron filtros a otras pantallas. Si se quiere que lleven el rango, hay que agregar el filtro por fecha de resolución a «Solicitudes» y el rango a «Entregas» (tarea aparte).
5. **Filtro inválido:** el motivo se muestra en el cuerpo (con «Corregí el filtro para ver las estadísticas.») y no debajo de cada campo, para que con HTMX, que solo redibuja el cuerpo, siempre se vea.
6. **Índice posible en `OrdenTrabajo`:** las consultas filtran por `(estado_orden, fecha_resolucion_orden)`; un índice sería una migración de `produccion` y no se agregó. La prueba de rendimiento mide la cantidad de consultas, no el tiempo: si con una base grande es lenta, se agrega.

## CON-04d (asientos de cobros, indemnizaciones y multas; 26/11/2026): lo que se implementó distinto de lo escrito

Decisiones del estudiante del 26/11/2026:

1. **Fecha del asiento del cobro que corrige uno anulado (7a).** Lleva la `fecha_pago` (la del cobro anulado), no la actual, según D-92 punto 4; si cae en un ejercicio cerrado, lo resuelve D-102. La postcondición d de COM-REG-CBR dice «fecha actual» (es anterior a 7a) y la tabla de la tarea dice «fecha del cobro». Prueba: `test_d92_cobro_7a_asienta_con_la_fecha_del_cobro_anulado` y `test_d102_cobro_7a_con_el_ejercicio_de_esa_fecha_cerrado…`.
2. **Sin transición para Deudores por Ventas.** Las entregas anteriores a CON-04c sin asiento solo existen en datos de desarrollo y de prueba; lo real entra por la carga inicial (D-92 punto 1). El cobro y los demás asientos acreditan Deudores igual. (CON-04c había hecho una transición solo para la última entrega de una compra-venta.) Prueba: `test_d92_cobro_de_entrega_sin_asiento_de_concrecion_va_contra_deudores`.
3. **Pantallas con el asiento real.** Donde decía «Fuera de esta ronda · contabilidad» (resumen y ficha del cobro, anular cobro, resumen de la cancelación, resumen y anulación de solicitudes, ficha del suministro resuelto y COM-ATN-ENR) se muestra el asiento real: las líneas que se registrarán en los resúmenes y «Asiento N.º X» con sus líneas en las fichas; texto sin enlace y solo a los roles que ya ven importes en esa pantalla. Pruebas: `test_tarea_con04d_…` de las vistas.
4. **Re-aceptación de una solicitud cuya aceptación anterior se anuló** (choque con R012, un origen un asiento): no asienta y avisa al responsable contable («Registrar el asiento de SR-…») para que lo registre a mano, con constancia en la auditoría (`asiento_manual_pendiente`). Si después se anula esa re-aceptación, no hay contraasiento (el original ya se revirtió) y se avisa («Revertir a mano el asiento de SR-…»). **Un origen nuevo exigiría modelo y migración: queda para una decisión aparte.** Pruebas: `test_tarea_con04d_reaceptacion_…` y `test_tarea_con04d_anular_reaceptacion_no_contraasienta_de_nuevo`.
5. **H21 en COM-ATN-ENR.** Se siguió H21 (D-85 punto 7): a quien actúa no se le notifica. Sin Contador, el responsable contable es el Gerente que atiende y no queda ningún aviso. **La frase «el Gerente sin Contador sí» de «Hecho cuando» de CON-04d y «(y al Gerente)» de su tabla no se pueden cumplir sin excepcionar H21.** El Vendedor ya no recibe el aviso (D-85 punto 8, D-92 punto 11).

Diferencias con la documentación:

6. **Riesgo del contraasiento automático.** `registrar_asiento_automatico` no vincula el contraasiento con el original por `anula` (la restricción `asiento_no_es_automatico_y_contraasiento` lo impide: un asiento no puede tener `origen` y `anula`). Consecuencias: el asiento original **no figura «Anulado»** en el libro, y el Contador podría contraasentar a mano el mismo cobro o la misma solicitud y revertirlo **dos veces**. Un candado exigiría un cambio de modelo (por ejemplo, permitir `anula` en un asiento con origen, o una restricción única sobre lo revertido). Pendiente de decisión.
7. **Pruebas que no se escribieron** (también en «No pude verificar» del Cierre): la concurrencia del asiento de 6a; el orden de bloqueo (el ejercicio como último bloqueo) en las anulaciones de cobro y de resolución (solo el Gerente anula y es uno solo: dos anulaciones quedan en fila en su cuenta); la numeración con dos resoluciones de suministro a la vez.
8. **Marcas «Fuera de esta ronda · contabilidad» que quedan falsas:** `docs/casos_de_uso/comercial/cobranza.md` («Cambios ya decididos», «Cómo se aplica», «Pruebas», «Para más adelante», «Solo prototipo»), `solicitudes.md`, `compra_ventas.md` («La extensión 6a (COM-08b)») y `confirmacion.md` (regla 1 y «Cómo se aplica»), y los «Cómo se aplica» de `resolucion.md` (solo se cerró el tema abierto del pago de la multa, permitido por la tarea). Los comentarios de `comercial/models.py` que dicen «fuera de la ronda, D-57» también.
9. **`contabilidad/cuentas.py`** (`DESCRIPCION_DE_CUENTA`): «Indemnizaciones por Atraso en el Pago» dice que la mueven «el pago en mora (COM-VNC-PAG, COM-REG-CBR)», pero COM-VNC-PAG (paso 30) solo alerta y no asienta; la mueve el cobro. No se tocó `contabilidad/`.
10. **`docs/patrones/bloqueos.md`**: COM-ATN-ENR toma «las cuentas (el Gerente y el Vendedor)»; ahora toma el Gerente y el responsable contable (el Vendedor ya no recibe el aviso).
11. **COM-ATN-ENR, regla 1:** «los asientos de la venta y del costo» de la ficha son, ahora, el asiento de la entrega, los de sus mermas y consumos de envase y el del cobro vigente (cada uno con su título), como texto sin enlace; la entrega anterior a CON-04c muestra «Sin asientos».
12. **Base de pruebas con `--keepdb`.** El `flush` de los `TransactionTestCase` (concurrencia) borra los datos de catálogo que cargan las migraciones: tras correr concurrencia, las pruebas de `demo` dan `KeyError: 'Ventilador'` hasta recrear la base de pruebas; y `test_prod_asg_stk.test_post_a_b_c_d…` espera `^OT-\d{4}$` y falla cuando la secuencia de la base pasa de 9999. Ninguna es de esta tarea: pasan con la base de pruebas nueva. Se corrigió además una falla previa: la `Base` de `test_com_atn_enr` no heredaba `PlanDeCuentasMixin` (18 errores con `--keepdb`, también en `main`).

## EST-03 (estadísticas comerciales en las consolidadas; 26/11/2026): lo que se implementó distinto de lo escrito

1. **Qué se compara con el período anterior** (hueco de EST-CNS-CNS, decidido por el estudiante): el extracto dice que las consolidadas comparan con el período anterior, pero no qué pasa con la cobranza de COM-CNS-EST (indicador 6), que es una foto a hoy y daría lo mismo en los dos períodos. Se comparan los **totales**: ventas ($, entregas y plantas), % a tiempo (en puntos), promedio de retraso, intentos fallidos, incumplimientos aceptados (cantidad y total indemnizado) y los cuatro conteos de faltantes y rechazos. La **cobranza** se muestra «a la fecha», sin comparación ni variación, y las filas por variedad y por cliente no se comparan. Falta decidir si pasa a una D-NN o a una enmienda de D-93 punto 2 (ver «Cierre» de EST-03).
2. **Firma:** `comerciales(actor, periodo, hoy)`. «Cómo se aplica» de EST-CNS-CNS dice `comerciales(periodo)` y la tarea, `consolidadas.comerciales(actor, periodo)`: hacen falta el `actor` (`estadisticas` de `comercial` verifica el alcance y el rol) y `hoy` (la cobranza es una foto a hoy), como el resto de EST-02. Hay que corregir ambos textos.
3. **Regla 9 de COM-CNS-EST** («sin comparaciones entre períodos»): vale para la pantalla de Comercial; en las consolidadas manda EST-CNS-CNS regla 2 con D-93 punto 2. No es una contradicción, pero el extracto de COM-CNS-EST podría aclararlo.
4. **Prototipo `stCom`:** muestra indicadores del libro («Cobrado», «Venta promedio por entrega», «Ventas por mes», tabla «Entregas del período»); mandan los de COM-CNS-EST (L7, D-61). La pestaña copia el marcado de «Comercial › Estadísticas» (COM-08c), no el de `stCom`.
5. **Dependencia de plantilla:** `estadisticas/templates/estadisticas/_comercial.html` carga los filtros de plantilla de `comercial` (`{% load comercial %}`: `pesos`, `porcentaje`, `miles`, `un_decimal`, `ancho_de_barra`) para mostrar los números con el mismo formato. Es una dependencia de `estadisticas` (nivel 8) hacia `comercial` (nivel 6), permitida por A1; si esos filtros se mueven o se renombran, esta pestaña se rompe (la cubren las pruebas de la vista).
6. **Prueba de EST-02 que cambió:** `test_pestanas_la_pantalla_ofrece_resumen_produccion_compras_y_resultados` exigía que NO estuviera «Comercial» («llega con EST-03»); ahora exige las cinco pestañas en orden. El texto del paso 1 de la «Verificación a mano» de EST-02 y el comentario de su vista decían «llega con EST-03»: se actualizaron.

## USR-07 (foto de perfil y logo; 27/11/2026): lo que se implementó distinto de lo escrito

1. **`STORAGES["staticfiles"]`.** D-106 (punto 4) decía «sigue siendo el de WhiteNoise (D-29)», pero `settings.py` no definía `STORAGES`: WhiteNoise sirve los estáticos como middleware y el almacenamiento era el `StaticFilesStorage` de Django. Se dejó ese (no cambia nada) y se corrigió el texto de D-106. D-29 no lo dice; lo decía la sección «Leer» de la tarea («D-29: `STORAGES["staticfiles"]` no se toca»), que sigue siendo cierta.
2. **Archivos fuera de las apps**, autorizados por el estudiante y no listados en «Permitido»: `.github/workflows/pruebas.yml` (cuatro variables de R2 falsas: el CI corre `check` y `makemigrations --check` con `DJANGO_DEBUG=0`, que sin ellas no arranca), `config/urls.py` (sirve `media/` solo con DEBUG y disco local), `.gitignore` (`media/`) y `.env.example` (las cuatro variables, comentadas).
3. **Límite conocido de los archivos huérfanos.** Si la operación de la foto o del logo corre dentro de una transacción de afuera que se deshace después de que la operación terminó, el archivo nuevo ya guardado queda en el almacenamiento (Django no tiene «al deshacer»). Ninguna vista lo hace; se cumple D-106 punto 7 cuando la operación es la transacción exterior.
4. **El error de una foto no válida** se muestra como aviso breve (D-29) y no debajo de la foto, como en el prototipo (`S.photoErr`): se vuelve a Mi perfil con una redirección. Aprobado por el estudiante. Los errores del logo sí van debajo de su campo.
5. **Posible mejora futura: miniatura de la foto en la lista de cuentas.** USR-CNS-USR regla 3 («datos visibles de cada cuenta … foto de perfil si tiene») se cubrió en la ficha; la lista sigue sin foto (aprobado por el estudiante).
6. **Foco con el teclado en «Elegir foto» y «Tomar foto».** Son etiquetas de un campo de archivo oculto con `.sr`, como en el prototipo: con Tab el foco llega al campo, pero puede no verse. A revisar en la verificación a mano (paso 28).
7. **Comando de pruebas de la tarea:** se sumaron `core.tests.test_usr_mod_usr` (regla 8), `maestros.tests.test_configuracion_vistas` (la pestaña; su prueba «la pestaña no tiene logo», de D-45, pasó a comprobar que lo tiene) y el recorrido `maestros.tests.test_recorrido_foto_y_logo` (en `maestros` por A3).

## CON-05 (iniciar el ejercicio contable; 26/11/2026): lo que se implementó distinto de lo escrito (en curso: se completa al cerrar la tarea)

1. **Contraasiento del asiento de apertura (DECISIÓN PENDIENTE; el estudiante, 26/11/2026: queda permitido por ahora, sin cambiar código):** ni CON-INI-EJE ni la regla 15 de 8.20 dicen nada. La regla 17 de 8.20 y CON-CTR-ASI permiten anular «cualquier asiento que no sea contraasiento y no esté anulado», y el de apertura es de tipo `manual` (sin origen ni contraasiento). Hoy `contraasentar` lo acepta como a cualquier otro: crea el N.º 2 con Debe y Haber invertidos, con la fecha elegida (ejercicio abierto o en cierre), y avisa al Gerente; el ejercicio conserva su apertura N.º 1, así que «nunca un ejercicio sin su apertura» se sigue cumpliendo. Falta decidir si se debe impedir, o advertir en la pantalla del contraasiento, que se está anulando el capital inicial.
2. **Paso diario 5 sin ningún ejercicio:** dice «contabilidad no iniciada» (la tarea y el caso de uso decían «sin cambios»; ajuste del estudiante, 26/11/2026). Con ejercicio y nada que abrir sigue diciendo «sin cambios». Actualizar la tarea (hecho) y el caso de uso en el Drive.
3. **Cierre previsto en la pantalla «Iniciar ejercicio»:** el extracto pide recalcularlo con HTMX al cambiar la fecha; `.claude/rules/interfaz.md` prohíbe recalcular con `change` en campos de fecha. Se resolvió con un botón «Calcular cierre» y el texto de la regla; el resumen del paso 5 también lo muestra. Corregir el extracto.
4. **Extensión 1b.4 (volver a la operación):** el extracto dice que los datos de la operación «se cargan de nuevo»; el «Cómo se aplica» solo pide `?volver=<URL>`. Se implementó así: en la ventana HTMX, «Iniciar ejercicio» abre la pantalla de inicio en otra pestaña (la operación queda con lo escrito y se confirma de nuevo); en una página completa, `?volver=` con el `Referer` del mismo sitio y «Volver a la operación» en el paso 8 (ahí los datos se escriben de nuevo). Actualizar el caso de uso en el Drive.
5. **`ResultadoApertura.primero_creado`** se conserva y queda siempre en `None` (la apertura ya no crea el primer ejercicio); `docs/api/asientos.md` lo describe como si lo creara.
6. **`resumir_contraasiento`** también lanza `contabilidad_no_iniciada` (el plan solo nombraba el registro); evita un 404 antes del motivo real.
7. **Código de la orden de trabajo (OT-…) y una prueba de `comercial` que asume cuatro dígitos (sin resolver, a decidir):** `comercial/tests/test_prod_asg_stk.py::ReservasYCosechasTests::test_post_a_b_c_d_una_reserva_activa_con_su_cosecha_para_cada_invernadero_con_lotes` (línea 367) exige `^OT-\d{4}$`, pero el código de la orden se arma con el **id** de la fila: pasados 9999 la prueba falla sin que el código haya cambiado (pasa con `--parallel` y con una base nueva; falló con `--keepdb`). La de `iot` se corrigió en CON-05 (`\d{4,}`). Falta decidir si se hace lo mismo acá.
8. **Convención de las fábricas de `contabilidad` (CON-05, paso 5):** `contabilidad/tests/fabricas.py::ejercicio(ABIERTO, …)` reemplaza al ejercicio que dejó `iniciar_contabilidad_para_pruebas()` cuando todavía no tiene asientos (si no, las pruebas que arman su propio escenario de ejercicios chocarían con la restricción de un solo abierto: eran 80 en la corrida de prueba). Un ejercicio cerrado o en cierre no reemplaza nada. Está documentada en el docstring y probada en `test_fabricas.py`.
9. **Demo (CON-05, paso 5):** la sección 11 de `docs/demo/datos_de_la_demo.md` y `demo/carga.py::cargar_contabilidad` inician la contabilidad con `iniciar_ejercicio` (actor `contador1`, el primer día del mes de HOY, Caja y Capital Inicial de $ 1.000.000,00). La guía de la demo y `estado_demo` no mencionan el asiento de apertura: el asiento N.º 1 del libro de la demo pasa a ser el de apertura y los demás se numeran después.
10. **Códigos y mensajes que se sumaron al implementar CON-INI-EJE (CON-05):** el código de error `fecha_invalida` (la fecha de inicio no es una fecha; ya está en la lista de `ejercicio.md`) y el mensaje propio del Gerente con un Contador activo («Lo inicia el Contador: mientras haya un Contador activo, el Gerente no inicia la contabilidad.», función `ejercicios.exigir_quien_inicia`), distinto del de «registrar asientos». El caso de uso no los nombra: sumarlos a `ejercicio.md` en el Drive.

## UI-02 (red de pantallas, celular, contraste, enlaces y textos; 27/11/2026): lo que se implementó distinto de lo escrito

1. **Tope de la red: 1.000, no 120**, y la red falla si una cuenta lo alcanza (decisión del estudiante al revisar el paso 1). Con 120 las diez cuentas llegaban al tope y el 64 % del recorrido era `/campana/?next=<página>`; ahora los valores de consulta que son una ruta cuentan como uno solo (`clave_de_recorrido`) y en la línea de base van como `*`. El recorrido completo: 2.015 pedidos y 1.289 pantallas en unos 65 s.
2. **La comprobación (c) de la red también corre sobre las rutas sueltas**, no solo sobre las pantallas del recorrido.
3. **Patrones ampliados** (pedido del estudiante): además de los cuatro de la tarea, `MD-NN`, `UX-NN`, `CU-NN` y «regla N de».
4. **Escaneo de cadenas de servicios y vistas con `ast`** (pedido del estudiante; la tarea pedía solo plantillas y `messages.*`). Excluye docstrings y las cadenas de `raise ValueError/RuntimeError/TypeError` (errores de programación que ninguna vista muestra).
5. **Variables de entorno de la red:** `RED_PANTALLAS_DIAS`, `RED_PANTALLAS_TOPE` y `RED_PANTALLAS_INFORME` (además de `RED_PANTALLAS_ESCRIBIR`).
6. **Dos «volver» fuera de la lista** pasaron al ícono `back`: `comercial/entregas/asignar.html` y `comercial/entregas/no_reconocida.html` (usaban «‹»).
7. **Cinco textos en servicios, sin cambio de lógica** (permiso explícito del estudiante; la cita quedó en un comentario): `maestros/servicios/invernaderos.py` (dos, «regla 3/4 de 8.22»), `produccion/servicios/registrantes.py` («regla 3 de 8.22») y `comercial/servicios/cosechas.py` (dos, «PROD-CNL-ORD»). Antes y después en el «Cierre» de la tarea.
8. **`a.kpi,a.opt{color:inherit;text-decoration:none}`** en la hoja común (las tarjetas de indicadores y las opciones que son enlaces se veían en azul y subrayadas). `estadisticas.css` todavía repite `.est a.kpi`: es de UI-08.
9. **`DESCRIPCION_DE_CUENTA`:** «Productos en Proceso» ya no dice que la mueven las transiciones (solo su merma asienta) e «Indemnizaciones por Atraso en el Pago» dice que la mueve el cobro con atraso (cierra el punto 9 de CON-04d y la nota de CON-04a sobre Productos en Proceso). **Falta** alinear el extracto `docs/casos_de_uso/contabilidad/plan_de_cuentas.md`, que conserva los textos viejos con códigos.
10. **Docstring de `registrar_cobro`** (`comercial/servicios/cobranza.py`) dice «No crea el asiento (D-57)», pero lo crea desde CON-04d. No se tocó (es un servicio).
11. **Decimales con punto en «Concretar siembra»:** el filtro `cantidad` de `produccion` muestra «2.5 L», no «2,5 L». Para UI-04 o UI-08.

## UI-03 (accesibilidad; 28/11/2026): lo que se implementó distinto de lo escrito

1. **`.sr` en lugar de sumar `.sr-only`**: la clase de core ya existía; los `.sr-only` de IoT e Inventario quedan (decisión del estudiante).
2. **El control de etiquetas de la red saltea los campos con `aria-hidden="true"`** (el `username` oculto para el administrador de contraseñas).
3. **Concretar cosecha ya tenía las etiquetas** que la revisión (UX-11) daba por faltantes; no se cambió.
4. **La columna del medio del Libro diario y otras cinco columnas sin título no eran de acciones**: llevan su nombre, no «Acciones».
5. **`.vacio h2` va en `infoponia.css`** y no en `iot.css` (decisión del estudiante, opción b).
6. **Los `h3.ped-sub` (Registrar recepción) y `h3.sec-h` (formulario de Sistema IoT) pasaron a `h2`** y toman el espaciado del `h2` de página
   (0,14 px), como los `h2.ped-sub` y `h2.sec-h` que ya existían.
7. **`desplegable.js` anuncia como inválido todo desplegable con error**, no solo los de Nuevo invernadero.
8. **Pendiente para UI-06:** Django pone `aria-describedby="id_<campo>_error"` en los campos con error, pero el `.err` de `_campo.html` no tiene
   ese `id`.
9. **Sin `tblib`, `--parallel` tumba la corrida ante cualquier falla** en vez de informarla. Agregarlo a las dependencias de desarrollo necesita
   permiso.

## UI-05 (menú y tablas del celular; 28/11/2026): lo que se implementó distinto de lo escrito

1. **Vehículos y Faltantes (Comercial) se apilaron aunque la tarea no los nombra**, a pedido del estudiante: la revisión (UX-02) dice «listas de Comercial».
   Misma receta: la clase `tabla-apilable` y `data-rotulo`, sin CSS nuevo. Son 21 tablas en 19 plantillas.
2. **No se tocaron** Auditoría, IoT (hardware, reglas, tipos, comandos, monitoreo), Producción, Estadísticas ni las tablas de ficha y de resumen.
3. **`data-rotulo` también en la primera celda** (el título de la tarjeta, que el CSS no rotula): así la prueba de la red es una sola regla («toda celda de datos»).
4. **Siguen con desplazamiento horizontal:** el libro de gestión (las tres tablas), el plan de cuentas y Existencias de Inventario (filas de `colspan`, de movimiento y de lote).
5. **Los portales ya se apilaban** con `data-etiqueta` y su propio CSS (`comercial.css`, `compras.css`): el mismo patrón con otro nombre. Unificarlo es de UI-08.
6. **La entrada activa del menú se marca por prefijo de URL** (ya era así): en «Bitácora» están activas «Producción» y «Bitácora» a la vez, en el menú lateral y en «Menú».
7. **Una prueba de IoT contaba los `<details>` de la página** y el marco ahora suma el del botón «Menú»: la cuenta lo excluye (`data-menu-celular`).
8. **Lector de pantalla:** cambiar el `display` de una tabla puede hacer que algunos navegadores dejen de anunciarla como tabla; sin verificar (paso 16).

## UI-06 (resumen y errores a la vista; 28/11/2026): lo que se implementó distinto de lo escrito

1. **Foco en el error (decisión del estudiante: A).** El `div.err` queda después del campo: con el foco en el error, Tab pasa al campo siguiente y hace falta Shift + Tab para volver al campo.
   **Alternativa B para UI-08:** llevar el foco al control del `.fld`. Riesgos: los desplegables propios de D-24 (el foco iría al botón del desplegable, no al `<select>` oculto), los errores generales sin campo (no tienen control) y la necesidad de `aria-describedby` en cada campo con error (cambio de todas las apps).
2. **Candidato para UI-08:** altas largas con los errores abajo, en el celular (hay que desplazarse hasta el error y volver al campo).
3. **Tres etiquetas de plantilla más de las escritas** (`llevar_vista`, `llevar_vista_fila`, `llevar_vista_una_vez`, además de `primer_error`): la tarea no las nombra; salieron de que los portales, las filas anidadas y los resúmenes por HTMX no tienen un único diccionario de errores.
   `llevar_vista_una_vez` solo marca en una respuesta a un envío (POST): «Concretar entrega» abre diciendo que falta el medio de pago y habría robado el foco al cargar.
4. **Sin marca, a propósito:** «Habilitar insumo» (es una ventana: `abrirVentana` maneja el foco), el resumen de «Iniciar ejercicio» (es la página entera) y los resúmenes en ventana (compra-venta, suministros). «Emitir comando» (IoT) marca el título «Resumen del comando», no el cuadro.
5. **Deuda de mantenimiento:** los textos de los servicios se repiten en ocho vistas (con la cita del archivo y la línea) para mostrar juntos los obligatorios. Las pruebas de `test_ui06_obligatorios_juntos.py` comparan cada texto con el que da el servicio: si uno cambia y el otro no, avisan.
6. **Fuera de alcance (no se tocó):** errores en voseo en el portal del cliente (`confirmacion.py:226`, `faltantes.py:283`, `views_cliente.py:114`; es de UI-04); `required` sin `novalidate` en la ventana de cancelar orden de IoT (`_ventana_cancelar_orden.html`: el navegador frena el envío antes que el servicio);
   selectores con `hx-post` sin `data-sin-envio-en-curso` (Nueva siembra, ajuste, el radio de transición); selectores de dirección de maestros y clientes con `hx-get` sin `show:none`; el «Ver resumen» de pago lleva `data-sin-envio-en-curso` y dice «Guardando…»;
   en «Concretar entrega» con HTMX los errores de cada campo no se redibujan (solo el resumen).
7. **Quedaron afuera de «obligatorios juntos»** (decisión del estudiante): la fecha de «Poner fuera de servicio» (viene cargada) y el medio de pago de «Cancelar compra-venta» (depende de que haya cobro: repetiría una regla del servicio).
8. **Pruebas con `--keepdb`:** la numeración de órdenes de la base de pruebas se acumula entre corridas completas y, pasadas unas diez, un código llega a 5 dígitos. Tres pruebas existentes comprobaban exactamente 4 (`test_com_reg_cbr.py`, `test_modelos_cobranza.py`, `test_prod_asg_stk.py`) y pasaron a `\d{4,5}` a pedido del estudiante.
   Si aparece otra, recrear la base de pruebas (`--noinput`, sin `--keepdb`).

## UI-10 (acciones de «Producción»; 29/11/2026): lo que se implementó distinto de lo escrito

1. **«Hecho cuando» a 360 px.** La tarea pedía la cabecera en un renglón también en el celular; con `btn` como está (sin CSS nuevo) los tres botones miden unos 380 px y el ancho útil son unos 328 px, así que bajan a dos renglones, sin desborde (el contenedor envuelve). Decisión del estudiante (29/11/2026): se acepta; la tarea y UI-08d lo reflejan. Medidas estimadas leyendo el CSS, no medidas en un navegador.
2. **`?invernadero=` de «Lote existente».** D-112 punto 3 decía «con `?invernadero=` si se eligió uno». Se implementó solo si el elegido está entre los disponibles (si no, la pantalla abriría con un error). Decisión del estudiante (29/11/2026); D-112 se corrigió.
3. **Fuera de lo que la tarea permitía de forma explícita**, con permiso del estudiante: se quitó `hay_lotes_existentes` y su consulta de la vista `lista` (código muerto), y se actualizaron dos pruebas de `comercial` (`test_cosechas_vistas.py`, `test_recorrido_cosechas.py`) que buscaban «Planificar cosecha» en la lista.
4. **Estado vacío de la lista** (`_tabla_de_ordenes.html`): ya no dice «planificá una siembra nueva»; manda a «Nueva orden» solo a quien tiene ese botón (el Gerente no).
5. **Tarjeta del Capataz.** La bandeja dice «Registrar en bitácora» (D-112 punto 4) y lleva a una pantalla titulada «Nuevo registro»; el pulido de textos lo revisa UI-08d.
6. **Notificación de `comercial` desactualizada.** «Está en Producción › Envasado.» (`comercial/servicios/entregas.py:484`; la afirman `test_com_pnf_ent.py:471, 517 y 520`): desde UI-10 el camino es Producción › Nueva orden › Envasado. Es de `comercial`: corregirla (y esas pruebas) en una tarea de `comercial` o en UI-08f.

## Abiertos desde el lote de mantenimiento técnico manual (29/11/2026, D-111)

| Tema | Qué falta | Cuándo |
|---|---|---|
| Orden de trabajo genérica (sin hija) | `OrdenTrabajo` no es abstracta en el modelo, pero ningún caso de uso crea una sin hija (por ejemplo, una limpieza). **Límite conocido** por elección del estudiante (29/11/2026): alcanzan «sector fuera de servicio» (PROD-PNR-FDS) y «Otro evento» de la bitácora (PROD-REG-EVT). Hay que dejarlo escrito en el informe como límite | Informe final |
| ~~D-111, a validar~~ | ~~Los puntos que se apartan de CU-05 y CU-06 preliminares~~ **Validados por el estudiante el 29/11/2026** (puntos 5, 9, 10 y 13, con la cuenta nueva 5.1.08) | — |
| D-112, a validar | Cómo se agrupan las acciones de «Producción»: Envasado aparte dentro de «Nueva orden», el lote existente en «Nuevo registro», la bandeja del Capataz sin cambios | Antes de UI-10 |
| Textos para «CU extendidos» | IOT-PNF-MNT, IOT-CNS-MNT e IOT-CNC-MNT completos; la marca de la regla 7 de IOT-MOD-HDW; los dos temas abiertos resueltos de PROD-CNL-ORD; la línea de la etapa 1 de IOT-RSV-CMD | Ya (D-111 aprobada) |
| pendientes_MD | La cuenta 5.1.08 en el plan (MD-118); R056 de 1 a 0..1 del lado del mantenimiento; el tipo de evento «Mantenimiento técnico» de la bitácora; las reglas «un equipo en una sola orden a realizar», «calibración solo sensores» y «el reemplazo reserva una unidad del insumo del equipo» (R072) | Ya (D-111 aprobada) |
| Historial del Técnico | El Técnico ve solo lo «a realizar» (en su Inicio); lo concretado lo ve el Agrónomo en la pestaña «Mantenimiento» | Mejora futura |

## IOT-08a (planificar y consultar mantenimientos técnicos; 29/11/2026): lo que se implementó distinto de lo escrito

Ya corregido en `docs/casos_de_uso/iot/mantenimiento_manual.md` («Correcciones de la aplicación de IOT-08a») y en el punto 15 de D-111; queda por trasladar a «CU extendidos» (Drive).

1. **Auditoría:** `datos.equipos_de_la_orden` (referencias) y no `equipos` (esa clave ya significa «Equipos dados de baja»); `cambios.estado_hardware` para los equipos sacados de servicio.
2. **`DatosDeMantenimiento`** suma `tecnico_id` (solo se compara con el Técnico del invernadero ya bloqueado; nunca asigna) y `desde_post`.
3. **`propuesta_de_reemplazo`** devuelve `PropuestaDeReemplazo(repuestos, sin_repuesto)` y no una lista.
4. **Códigos de error nuevos:** `sin_sistema`, `equipos_obligatorios`, `tipo_invalido`, `prioridad_invalida`, `fecha_invalida`, `descripcion_obligatoria`, `descripcion_larga`, `repuesto_repetido`, `cantidad_invalida` y `reemplazo_sin_repuestos`.
5. **Quien solo consulta:** las lecturas dan `PermissionDenied` (la vista avisa y vuelve a la lista); planificar y su resumen dan `fuera_de_alcance`, como la cancelación.
6. **«Quién la planificó» (Gerente)** se lee del registro de auditoría porque `agronomo` es nulo si planifica el Gerente (D-111, punto 2); una mejora futura sería un campo propio. *(IOT-08b, 29/11/2026: lo mismo pasa con el trabajo realizado y el resultado de cada equipo de una orden concretada: el modelo no tiene dónde guardarlos y la ficha los lee del registro de auditoría `concrecion_mantenimiento`; mejora futura: un campo o una tabla propia para las dos cosas.)*
7. **El aviso al Técnico** escribe la prioridad en minúscula («Prioridad alta.»), como la orden automática.
8. **El cambio de equipos no redibuja los repuestos** (solo el de tipo); «Proponer un repuesto por equipo» lee los equipos tildados al tocarlo.
9. ~~**`mantenimiento_automatico.md`**~~ *(resuelto por IOT-08b el 29/11/2026: «Cancelar la orden desde la ficha», el resumen, las bajas y el Inicio del Técnico están al día)* («Cancelar la orden desde la ficha», el resumen con el aviso de la alerta) quedaba por actualizar: ahora el aviso «La alerta «comando fallido» sigue activa…» solo sale si la orden tiene esa alerta y sigue activa (no estaba en «Permitido fuera de la app»).
10. **`VALORES_VISIBLES["cancelada_desde"]["iot"]`** pasa de «Ficha del equipo (IoT)» a «IoT» (la orden también se cancela desde su ficha).
11. **Concurrencia:** ninguna prueba discrimina el orden de bloqueo de los repuestos respecto del invernadero (con el orden invertido a propósito siguieron pasando: las cuentas del actor serializan antes, igual que el traspaso de IOT-07); queda garantizado por el código y por `docs/patrones/bloqueos.md`.
12. **Pruebas de IOT-02 a IOT-07 actualizadas** (autorizado, ninguna debilitada): `test_inicio_tecnico`, `test_mantenimiento_vistas`, y la lista exacta de pestañas en `test_comandos_vistas` y `test_monitoreo_vistas`.

## UI-07 (portal del cliente por partes, monto de la compra-venta y Monitoreo de IoT; 29/11/2026): lo que se implementó distinto de lo escrito

1. **Nueva compra-venta: el «—» del monto y el monto viejo (límite conocido).** La tarea decía «mientras el formulario cambió desde el último «Actualizar»». Eso solo se detecta en el navegador (un script que escuche cantidad y precio) y la regla de INV-02 prohíbe recalcular o validar al escribir, así que el estudiante eligió que lo decida el servidor: `monto_calculado` (`comercial/views_contratos.py`, `_contexto`) es verdadero si hay al menos un renglón cargado y todos los cargados tienen cantidad y precio válidos **en el último redibujo**. **Límite:** si después de «Actualizar» la persona cambia un número, el monto viejo queda a la vista hasta el próximo «Actualizar»; el monto real lo muestra siempre la ventana de «Revisar y registrar». Mejora futura (si se quiere): un script chico que ponga «—» al tocar cantidad o precio, sin pedidos ni validación.
2. **La ayuda «Se calcula al tocar «Actualizar»»** se ve una vez, en el resumen lateral (y solo si el botón «Actualizar» existe); en cada renglón, el subtotal «—» la lleva solo para lectores de pantalla (`.sr`), para no alargar la pantalla a 360 px.
3. **Edición de dos vistas** (la tarea listaba solo plantillas y CSS, autorizado por el estudiante, solo presentación): `comercial/views_contratos.py` (`monto_calculado`) e `iot/views_monitoreo.py` (`hay_lecturas`, la misma función arma la página y el fragmento del refresco de 30 s).
4. **Monitoreo sin ninguna lectura:** un solo «Todavía no llegaron lecturas del nodo.» y las tarjetas con identificador, sector y situación, sin el «—», el «hace…» ni el recuadro por sensor. Con al menos una lectura, las tarjetas son las de siempre (los sensores sin dato conservan «Sin lecturas en este período» o «Todavía no informó datos»).

## IOT-08b (concretar un mantenimiento técnico; 29/11/2026): lo que se implementó distinto de lo escrito

1. **Auditoría:** las claves de `datos` son `fecha_del_trabajo`, `trabajo_realizado`, `equipos_funcionando`, `equipos_sin_reparar` y `repuestos_usados` (el extracto decía `fecha`, `funcionando`, `sin_reparar` y `repuestos`; este último ya significa «Repuestos reservados»). El nodo figura en las dos listas de equipos aunque no cambie de estado.
2. **`DatosDeConcrecion`** suma `estados_vistos` (extensión 7b) y `desde_post`. Códigos nuevos: `equipos_cambiaron`, `repuesto_sin_stock_registrado` y los de campo de cada regla (`docs/casos_de_uso/iot/mantenimiento_manual.md`, «Correcciones de la aplicación de IOT-08b»).
3. **5b:** el faltante no impide concretar, salvo que el repuesto nunca haya tenido un lote (decisión del estudiante): «Agregar repuesto usado» ofrece solo los que tienen un lote y, si llega uno sin lotes, `repuesto_sin_stock_registrado`. No se tocó `produccion` ni `inventario`: `registrar_consumo_de_orden` lanzaría un `cambio_simultaneo` poco claro con una existencia sin ningún lote.
4. **Orden de las alertas de stock y los asientos:** la reevaluación va antes de los asientos (el extracto las ponía al revés): vuelve a bloquear el invernadero y nada puede bloquearse después del ejercicio.
5. **Un repuesto «de precio $ 0» no existe** (la base exige `referencia_precio > 0`): el monto $ 0,00 sale por redondeo y ese consumo no tiene asiento ni exige el ejercicio.
6. **Prueba de «contabilidad no iniciada»** en `iot/tests/test_iot_cnc_mnt.py` (no en `contabilidad/tests/test_contabilidad_no_iniciada.py`, como decía la tarea): A1 de D-37.
7. **Varios Gerentes activos no puede existir** (D-09, `un_solo_gerente_activo`): la prueba del aviso se escribió para el único Gerente activo y uno anterior, inactivo.
8. **Nombre del nodo sin unificar en IOT-08a:** el formulario de planificar y los textos del servicio lo nombran con su nombre; la ficha de la orden, el resumen de planificar y la lista (`ficha.html`, `planificar.html`, `_tabla.html`) usan `identificador_equipo|default:"Nodo central"`. IOT-08b usa el nombre (helper `identificador_de`) en lo suyo y en el Inicio. Propuesta: que la ficha, el resumen y la lista también usen el nombre; hay que cargar el nodo (`NodoCentral`) en vez del `Hardware` pelado.
9. **Middleware de «contabilidad no iniciada» para el Técnico:** el texto («La contabilidad no está iniciada. Pedile al Contador o al Gerente que la inicie. La operación no se registró.») le dice qué pasó, a quién avisar y que no se registró nada, y no ofrece el botón. Se verificó con una prueba de vista y no se propone cambiarlo.
10. **Pruebas de IOT-02 a IOT-08a que cambiaron (autorizado, ninguna debilitada):** `test_iot_cns_mnt` (el Técnico ve «Concretar»), `test_inicio_tecnico` (la línea, «Ver y concretar»), `test_iot_baj_hdw`, `test_iot_baj_sis`, `test_mantenimiento_vistas` y `test_recorrido_mantenimiento` (los textos de las bajas); de otras apps: `produccion/tests/test_prod_cns_bit.py` (el filtro suma «Mantenimiento técnico») y las de `contabilidad` que contaban 19 cuentas.
11. **`isdigit()` sin `isascii()` en código de IOT-08a** (`iot/views_mantenimiento.py` líneas 46, 148, 157 y 217, y `datos_para_planificar`): dejaba pasar «²» (`int("²")` da `ValueError`, un 500 por una URL o un POST). Se arregló con una prueba por lugar y con `_como_entero`.

### Propuesta para una pasada futura de robustez: el mismo defecto (`isdigit()` sin `isascii()`) en tareas anteriores

`str.isdigit()` acepta dígitos como «²» que `int()` no entiende: un 500 alcanzable por una URL o un POST. Criterio de arreglo: `isascii() and isdigit()` (como `iot/views_comandos.py:40` y `iot/views_monitoreo.py:32`). Sin tocar en IOT-08b (son de tareas anteriores):

| Archivo y línea | Qué recibe |
|---|---|
| `iot/views_hardware.py:183` | `tipo_actuador_id` del formulario del equipo |
| `iot/views_hardware.py:213` | `tipo_actuador_id` (mismo formulario, vuelve a leerlo) |
| `iot/views_hardware.py:345` | `decision_<id>` de volver a activar |
| `iot/servicios/reglas.py:500` y `:502` | `sensor_id` y `actuador_id` del filtro de reglas |
| `iot/servicios/comandos.py:789` | `actuador_id` del filtro de comandos |
| `iot/servicios/hardware.py:869` | el sector del filtro del hardware |
| `iot/api/vistas.py:61` | el largo del pedido (`Content-Length`) |

(Las dos últimas filas y `reglas.py:502` / `comandos.py:789` las encontró un `grep` al arreglar lo de IOT-08a; no se verificó cuáles llegan realmente a un `int()` sin otra defensa.)

## QA-01 (etiqueta de migración y contadores; 29/11/2026): lo que se implementó distinto de lo escrito

1. **`--noinput` en el segundo comando de «Hecho cuando».** `python manage.py test core.tests.test_usr_ini_ses --tag migracion` pregunta si recrea `test_infoponia` cuando quedó una base de un `--keepdb`, y sin teclado falla con `EOFError`. Se corrió con `--noinput` (base `test_…`, D-101). Falta agregarlo al comando de la tarea (o a `.claude/rules/pruebas.md`).
2. **Una `TransactionTestCase` sin etiqueta: `UsrAltUsrInvitacionEnvioTests`** (`core/tests/test_usr_alt_usr.py:1326`; D-35 y D-14: la invitación se envía fuera de la transacción). No mueve el esquema ni usa hilos, así que ni `concurrencia` ni `migracion` le cuadran, y la regla «Etiquetas» de `pruebas.md` dice que toda `TransactionTestCase` lleva una. A decidir: etiquetarla igual, precisar la regla («salvo las que no mueven el esquema ni usan hilos») o pasarla a `TestCase` (cambiaría lo que prueba).
3. Sin otros anchos fijos de contador en `*/tests/`: las ~30 aserciones con `:04d` arman el esperado con el formato de producción y valen con más de 4 dígitos.

## QA-03 (pruebas generales de autorización; 30/11/2026): lo que se implementó distinto de lo escrito

1. **`produccion:fuera_de_servicio` rechaza con 404, no con 403** (D-30: al Capataz y al Gerente no se les revela la ruta). La tarea pedía 403 para las rutas que controlan adentro; la prueba (b) exige el código de cada una en `ROLES_DE_RUTAS_MANUALES` (404 acá). Decidido por el estudiante. Su vista está en `produccion/views_fuera_de_servicio.py`, no en `produccion/views.py` como decía «Leer».
2. **Rutas que permiten al Administrador (10)**, pese a D-10 («ninguna pantalla de negocio lo incluye»; son las de gestión de cuentas y auditoría): `core:usuarios`, `core:usuario_nuevo`, `core:usuario`, `core:usuario_modificar`, `core:usuario_restablecer`, `core:usuario_reactivar`, `core:usuario_baja`, `core:usuario_quitar_foto`, `core:auditoria` y `core:auditoria_registro`. En las otras 220 rutas con roles el Administrador recibe 403.
3. **403 que lanza un servicio a un rol permitido (21 pares, 8 rutas): lista informativa que puede crecer.** No está en ningún archivo de datos; sale de correr la prueba (`rechazos_de_servicio`) y está en el «Cierre» de la tarea con ruta, rol, mensaje y origen: `core:desvincular_cuenta` y `core:cambiar_de_cuenta` (los 7 roles; el id ficticio no es de su grupo), `comercial:compra_venta_reenviar_comprobante` y `comercial:suministro_reenviar_comprobante` (Gerente y Vendedor; contrato fuera de alcance), `compras:pago_nuevo`, `contabilidad:iniciar` y `contabilidad:cierre` (Gerente, con un Contador activo). Una ruta nueva con alcance o con la regla del Contador va a sumar pares sin que falle nada.
4. **Los 404 por rol dentro de rutas ya permitidas no los cubre la prueba general.** `_ocultar_al_gerente` (`maestros/views.py`, `inventario/views_variedades.py`, `produccion/views.py`) da 404 al Gerente en pantallas que el decorador le permite; la prueba (b) solo mira a los roles no permitidos, así que esas siguen en las pruebas de cada caso de uso.
5. **Pruebas nombradas por la tarea** (`test_qa03_…`) mientras D-01-qa no tenga número en `main`; al asignarse, decidir si se renombran (regla «Nombres» de `pruebas.md`).
6. **`core/tests/datos/` sin `__init__.py`**, igual que `demo/tests/datos/`; el módulo se importa como paquete de espacio de nombres. Si el CI lo rechazara, agregar el archivo vacío.

## QA-02b (orden de nombres con acentos; 30/11/2026): lo que se implementó distinto de lo escrito

1. **Colación `es-x-icu`, no `und-x-icu`.** D-01-qa punto 4 y la tarea decían `und-x-icu`; con ella «Ñandú» queda antes de «Núñez» (trata la ñ como una n con tilde) y la tarea pide que vaya después. Neon ofrece las dos (comprobación A, 30/11/2026, PostgreSQL 17.12). Se corrigieron el punto 4 de D-01-qa y la tarea.
2. **El ayudante lleva `Lower`:** `Lower(Collate(campo, "es-x-icu"))`, no `Collate(campo, ...)` solo, para que «vera» y «Vera» sigan empatando y desempate el `pk`, como antes.
3. **La lista de `seccion_de_inicio` sale de `transportistas_sin_invernadero`** (`maestros/servicios/invernaderos.py`); `seccion_de_inicio` solo la llama. La tarea nombraba la segunda.
4. **Orden de nombres con acentos fuera de transportistas.** Quedan sin cambiar unas 44 `order_by` con `Lower(...)` y 39 por campo de nombre sin `Lower`, 5 `ordering` en `Meta` de modelos ya mergeados y unos 15 `sorted(...)` en Python con `.lower()`: en Neon (`C.UTF-8`) las letras con acento salen al final. Empezar por `Invernadero.transportistas` (`maestros/models.py`, `Lower("last_name")`; modelo mergeado: necesita permiso). Hay nombres con tilde en pruebas de `inventario` (`test_variedades_lectura.py`), `core` (`test_usr_mod_usr.py`, `test_usr_cns_usr.py`, `test_aud_cns_reg.py`) y `maestros`; ninguna se revisó para ver si compara el orden, y pueden fallar bajo `C.UTF-8` (QA-02). Cuándo: después de QA-02, si el equipo quiere extender `core.orden.por_texto`.
5. **Pruebas del ayudante nombradas `test_d_qa_…`** mientras D-01-qa no tenga número en `main`; al asignarse, decidir si se renombran.

## QA-05 (bordes y aserciones; 30/11/2026): lo que se implementó distinto de lo escrito

1. **El segundo camino de H-11 es otra llamada directa al servicio, no la vista.** La tarea sugería «por la vista o desde otro servicio»; en la corrección de stock, la merma de lote y la cámara los llamadores (`compras.servicios.correcciones`, `registrar_merma`, `comercial`) rechazan el valor antes de llegar a la línea del borde, así que solo se llega con una llamada directa con otro escenario y otro valor límite. La entrega saldada sí va por otro llamador (`resumen_de_cobro`).
2. **Bordes de H-11 sin segunda prueba (fuera de alcance por indicación del estudiante):** el día límite de `inventario/servicios/vencimientos.py` y el máximo con igualdad de `iot/servicios/lecturas.py`. El importe de −$1 del asiento **manual** se salteó: ya tiene dos pruebas independientes (`test_con_reg_asi.py` y `test_con_ini_eje.py`).
3. **`produccion/servicios/camara.py::egresar_de_partida` con cantidad cero (`cantidad < 1`, línea 179) no tiene ninguna prueba.** No está en el informe; no se cubrió.
4. **20 pruebas siguen sin aserción, ni siquiera a través de un ayudante** (lista una por una en el «Cierre» de QA-05): modelos y restricciones, comandos con código de salida 0 e iot. Decidir cuáles pasan a una tarea.
5. **`--parallel` se cae al primer fallo** (`TypeError: cannot pickle 'traceback' object`: falta `tblib`, que no se agregó por la regla de no sumar dependencias). Las demostraciones de mutación de QA-05 corrieron sin `--parallel`. Decidir si se agrega `tblib` a las dependencias de desarrollo.
6. **Las 10 aserciones de H-06 no se demostraron con mutación** (la tarea la pide solo para los pasos 1 y 2). La de `test_iot_cnl_cmd.py` suma el resultado explícito (0 s y comando «cancelado»), no más sensibilidad: la función es aritmética y la excepción de `cancelar` ya detectaba cualquier error realista.

## QA-02 (el CI se parece a producción; 30/11/2026): lo que se implementó distinto de lo escrito

1. **La rama no existía.** El estudiante dijo que estaba en `feature/qa-02-ci-parecido-a-produccion`, pero el árbol estaba en `main` y la rama no figuraba; se creó desde `main` con `git switch -c`, sin tocar el historial.
2. **Sin recorrido `test_recorrido_*` ni `sqlmigrate`.** «Límites» solo permite tocar `pruebas.yml` y `settings.py`, y no hay pantallas ni migración: lo que hace de recorrido es la corrida del CI. Decidir si `CLAUDE.md` debe eximir de forma expresa a las tareas de solo CI.
3. **El paso 2 imprime todas las bases de `pg_database`** (ordenadas por nombre), no solo la de la conexión: la tarea no lo especificaba. Así el log muestra también `template0`, `template1` y `postgres`.
4. **Comentarios extra en el workflow:** uno por cada paso nuevo, la clave falsa y el orden de la base, además del que pedía la tarea.
5. **Pruebas con acentos fuera de transportistas bajo `C.UTF-8`.** QA-02b dejó sin revisar las pruebas de `inventario`, `core` y `maestros` con nombres con tilde que podrían comparar un orden. Si alguna falla en la primera corrida del PR, va a una tarea aparte (paso 7 de QA-02).

## QA-06 (matriz de trazabilidad; 30/11/2026): lo que se implementó distinto de lo escrito

1. **La rama no existía.** El estudiante dijo que estaba en `feature/qa-06-matriz-de-trazabilidad`, pero el árbol estaba en `main` (una versión atrás de `origin/main`) y la rama no figuraba; se creó desde `origin/main` con `git switch -c`, sin tocar el historial, y se le quitó el upstream (`git branch --unset-upstream`) para que un `git push` no apunte a `main`. Es la segunda vez (ya pasó en QA-02): conviene revisar cómo se crea la rama antes de empezar.
2. **Sin recorrido `test_recorrido_*` ni `sqlmigrate`.** El comando es de solo lectura, sin vistas, roles ni migración. Lo que hace de recorrido es correrlo sobre el repositorio real, dos veces, y con una base inalcanzable. Es el mismo caso que el punto 2 de QA-02: decidir si `CLAUDE.md` debe eximir de forma expresa a las tareas sin pantallas.
3. **Tres documentos no analizables, sin código inventado.** `iot/mantenimiento_automatico.md`, `maestros/alertas.md` (tiene `## CU-46 · …`, pero sus reglas R1 a R9 están en otro formato) y `usuarios_rol_contador.md`. Falta decidir el encabezado y las secciones estándar que habría que agregarles (propuesto en el «Cierre» de QA-06).
4. **Pruebas sin caso de uso asignable: 2767, de las que 243 citan un elemento.** No se tocaron ni se contaron como cobertura (decisión del estudiante en el Paso 0). Si el número sigue alto, proponer una tarea nueva para etiquetarlas (código del caso de uso en el nombre del archivo o en su cabecera). La lista por app está en la matriz.
5. **El «365 de 432» del informe no se reproduce.** Contando como el informe dice, el comando da 519 extensiones con prueba nombrada `test_ext_<n><letra>` (de 745 extensiones únicas). No se pudo reconciliar la diferencia: el informe no dice cómo contó. Tomar la cifra de la matriz como línea de base.
6. **Pruebas que faltan, fuera de alcance de QA-06** (las propone el estudiante): `USR-INI-SES` regla 6 (la identificación no se audita, SEG-14; no hay ninguna prueba) y `COM-ANL-SRV` extensión `*a` (cancelar antes de confirmar). Quedan 570 elementos sin prueba que la cite por revisar.
7. **Las extensiones `*a` y `*b` casi nunca se citan por su identificador** (77 de las 580 sin prueba): se prueban como «lectura que no escribe» o «garantía atómica». Decidir si se citan igual que las demás o si se excluyen de la matriz.
8. **Formatos de los documentos.** Las extensiones se escriben de cinco formas y las postcondiciones de dos; el comando las lee todas, pero unificarlas simplificaría el lector. Quedan 135 citas de postcondición a una letra que el documento no tiene (por ejemplo `IOT-ENT-INF`, que usa otro formato para las letras `q` a `z`) y `PROD-REG-MRM` está repartido en dos documentos (`merma.md` y `transicion.md`).
9. **No verificado en Linux.** Las pruebas fijan UTF-8, `\n`, rutas con `/` y orden por punto de código, pero la matriz solo se generó en Windows. Para comprobarlo: correr el comando en el CI y comparar el hash con el del repositorio.

## QA-04 (ruta de salud; 30/11/2026): lo que se implementó distinto de lo escrito

1. **La red de pantallas se regeneró.** La tarea decía «si no se cuelga de rutas nuevas, no la toques», pero `demo/tests/test_red_de_pantallas.py` pide toda ruta sin parámetros con las 10 cuentas, así que `/salud/` y `/salud/base/` entraron en la línea de base: `demo/tests/datos/pantallas_esperadas.json` suma 20 filas (código 200) y nada más. Los archivos de `demo/` no figuraban en «Permitido tocar». Decidido por el estudiante. Si una ruta que no es una pantalla (responde `text/plain`) sigue entrando en la red, evaluar excluirla de `EXCLUIDAS`.
2. **Textos de `/salud/base/`.** La tarea solo decía «texto fijo»: 200 → `ok`, 503 → `base no disponible`. Los eligió el estudiante.
3. **El recorrido va en un archivo aparte** (`core/tests/test_recorrido_salud.py`, como pide `pruebas.md`); «Permitido tocar» solo nombraba `core/tests/test_salud.py`. Decidido por el estudiante.
4. **`/salud/base/` es pública y consulta la base.** Cualquiera que conozca la URL puede despertar a Neon o gastar horas de cómputo. D-01-qa punto 5 lo acepta; queda registrado por si algún día hace falta limitarla (por ejemplo, con un secreto en la URL o desde un monitor propio). Pedido del estudiante.
5. **Contraseña temporal.** Una cuenta con sesión abierta y contraseña temporal recibe 302 a «elegir contraseña» al pedir `/salud/` (`ContrasenaTemporalMiddleware`, SEG-04). A Render no le afecta, porque no manda cookie. Si importara, se marca la vista con `@permitido_con_contrasena_temporal`; no se hizo para no ampliar la tarea.
6. **El archivo de la decisión se llama `docs/decisiones/D-01-qa.md`**, no `docs/decisiones/D-NN-qa.md` como dicen la cabecera del informe y las tareas QA. Decidir si se corrige el nombre citado o el del archivo.
7. **Pruebas nombradas `test_qa04_…`** mientras D-01-qa no tenga número en `main`; al asignarse, decidir si se renombran (regla «Nombres» de `pruebas.md`).
8. **El `--parallel` local se cae al mostrar un fallo** si falta `tblib` en el entorno de quien corre (está en `requirements.txt`, `tblib==3.2.2`): el corredor no puede serializar el traceback. No es un cambio del repositorio; se arregla con `pip install -r requirements.txt`.

## DAT-03 (procesos automáticos en la demo; 30/11/2026): lo que se implementó distinto de lo escrito

1. **CON-04d en `estado_demo`.** La pieza buscaba `registrar_asiento_automatico` en `comercial/servicios/resoluciones.py` y siempre decía «no está (la resolución sí)», aunque CON-04d ya está en `main` (la multa asienta con `asientos_comerciales.asentar_multa_de_resolucion`). Se corrigió, con las pruebas, por decisión del estudiante; sigue siendo una heurística de texto: si cambia el nombre del servicio hay que actualizarla.
2. **Correo a agronomo2.** El pedido de la sección 16 manda correo a proveedor3 (invitación y acuse), pero a agronomo2 le llega una notificación dentro del sistema («Pedido … cubierto»), no un correo. La guía lo dice así.
3. **Costo de LS-2: 4800,00** (120 por planta, igual que LS-1 y LN-2). Al cosechar, el costo pasa a la partida y `costo_acumulado` del lote queda en 0,00.
4. **Pruebas existentes que cambiaron** (ninguna se debilitó): `test_carga_lotes` (los tres lotes de la sección 12 y LS-2 aparte), `test_comando` y `test_carga_base` (de 14 a 16 secciones) y `test_estado_demo` (de 6 a 8 escenas y CON-04d «está»).
5. **La carga de la sección 16 usa `settings.URL_DEL_SITIO`** (como el paso 63): sin ella el enlace queda relativo y la invitación al proveedor no sale.
6. **Sin verificar:** la fecha exacta del vencimiento del pago (paso 30), el texto y la fecha del aviso de entrega atrasada (paso 50) y la revisión IoT con Node-RED; la guía los marca «a verificar en vivo».
7. **Pasos sin escena precargada:** 5, 27, 30, 33, 35 y 50 (el 35 por decisión del estudiante: reservaría stock de LS-1 y dejaría una cosecha pendiente en Sur). El motivo de cada uno está en el «Cierre» de DAT-03.
8. **Heredados de DAT-02, vigentes:** `pactar_suministro` no recibe `hoy` (la carga tiene que correr el mismo día que se calcula HOY) y la decisión de la demo sigue en `D-01-demo.md` (la asignación del número real es del cierre de DAT-01).

## UI-09 (los cuatro colores de la organización; 30/11/2026): lo que se implementó distinto de lo escrito

1. **Valores por defecto de `:root`.** El paso 4 de la tarea pedía `--marca = var(--primary-dark)`, `--fondo-marca = var(--primary-soft)` y el punto de los indicadores en el acento también en `:root` «para que sin color todo se vea como hoy»: se contradecía (hoy el logo y el avatar usan el principal, el ingreso es gris y el punto es gris). Manda «sin colores, el sistema se ve exactamente como hoy»: en `:root` van los valores de hoy (`--marca` y `--acento` = `--primary`, `--acento-soft` = `--primary-soft`, `--fondo-marca` = `--background`, `--acento-punto` = `--border-strong`) y lo que completa D-110 punto 6 se escribe en el `<style>` del marco solo si hay al menos un color. Corregir el texto del paso 4 en el archivo de la tarea (decidido con el estudiante).
2. **`modificar_perfil` devuelve `Resultado(perfil, advertencias)`**, como `modificar_configuracion` (antes devolvía la fila). Se adaptaron dos pruebas de logo.
3. **Muestras «no casi iguales» (D-110 punto 8).** El contraste de 1,3:1 de `casi_iguales` no sirve para decidir si dos muestras del mismo papel se distinguen: los colores que cumplen un papel ocupan un rango corto de luminancia (principal y acento de 0 a 0,153, marca de 0 a 0,181 y fondo de 0,823 a 1), y caben a lo sumo 6 con 1,3:1 entre todos y ni siquiera 2 fondos. La prueba pide una distancia RGB mínima (40; 8 en el fondo) y al menos 5 familias de tono de 20°. El aviso de los colores 1 y 3 (D-110 punto 4) sigue con 1,3:1.
4. **Variable nueva `--acento-punto`** (el punto de `.kpi .k::before`): D-110 dice que el punto usa el acento, pero «sin colores, como hoy» exige que siga gris.
5. **Franja de marca solo en los comprobantes de contratos y suministros** (los dos documentos sueltos). Cobranza, rutas y solicitudes son pantallas dentro del marco, con el cuadro de marca en el encabezado: no llevan franja (decidido con el estudiante).
6. **«Usar este color» sin JavaScript:** alcanza con el código propuesto escrito en el mensaje (con «#»); un enlace que recargue el formulario perdería lo escrito en los otros campos (opción que permitía la tarea).
7. **Pruebas existentes cambiadas por la regla nueva** (ninguna se debilitó): colores de entrada `#2E7D32` y `#AABBCC` (no cumplen su papel) por `#1A6B3C` y `#445566`; `test_d48_el_color_secundario_no_tine_el_sistema` reescrita (el color 2 va solo a `--marca`); dos pruebas de logo usan `.perfil` del `Resultado`. Detalle en el «Cierre» de la tarea.
8. **Sin verificar por código:** el aspecto, el JavaScript de las muestras y la vista previa, la impresión a PDF de la franja y los portales en un navegador (pasos de la «Verificación a mano»).
9. **`docs/qa/matriz_trazabilidad.md` no se regeneró** con las pruebas nuevas de UI-09 (la corrida del comando es de quien cierre QA-06).

## UI-04 (textos y detalles; 30/11/2026): lo que se implementó distinto de lo escrito

Copiado el 21/12/2026 del «Cierre» de la tarea, que no se había volcado al mergear el PR #124. Lo que dice «Pendiente para UI-08» pasa a la ronda «Rediseño 1», que reemplaza a UI-08.

1. **Paso 7:** el parcial recibe `base` (los filtros, como ya hacía `contabilidad/_paginacion.html`) y no las URL ya armadas: es más simple que armar la URL con `with`/`add`. Un solo estilo de enlace, `btn btn-ghost btn-sm`: **cambian de aspecto** las listas de `comercial` (Clientes, Cobranza, Compra-ventas, Entregas, Solicitudes, Suministros y su calendario), que usaban un enlace de texto. Con una sola página el parcial no se ve, salvo en Auditoría, Comandos y Mantenimiento (`siempre`), que ya mostraban su total.
2. **UX-31:** el espacio que no corta no se puso en el filtro `pesos` (unas 40 pruebas buscan «$ 1.500,50»): los importes de la ficha van en `<span class="nowrap">`. Pendiente para UI-08.
3. **UX-32:** el botón oculto «Revisar pedido» de Nuevo pedido no se tocó (es lo que hace que Enter revise el pedido).
4. **UX-20:** «Pagos a proveedores» se registra en `compras/apps.py`, no en `core/menu.py`.
5. **Archivos fuera de «Permitido» aprobados en el plan:** `compras/apps.py`, `core/forms.py` y `contabilidad/forms.py` (placeholders), `iot/servicios/hardware.py` y `monitoreo.py`, `faltantes.py`/`confirmacion.py`/`cotizaciones.py` y los asuntos de siete servicios (solo texto), `core/static/core/css/infoponia.css` (reglas `.menu a` y `.kb > summary`, repetidas de `sectores.css`: UI-08 las unifica) y `core/templatetags/iconos.py`.
6. **Avatar:** las cuentas vinculadas (menú de cuenta, Mi perfil y ficha de usuario) siguen con la sigla del rol; la tarea no las nombraba.
7. «Ingresá una cantidad válida.» de `inventario/unidades.py` se reemplaza solo en `cotizaciones.py`; `inventario` no se tocó.
8. **Pendientes que no entraban:** Concretar transición sigue con el planificado en `placeholder` (UX-33 nombra solo la siembra); en Monitoreo, dos sensores del mismo tipo y sector se ven iguales (el identificador está en el `title`).

## UI-11 (ventanas fuera de `<main>`; 21/12/2026): lo que se implementó distinto de lo escrito

1. **Eran tres plantillas, no dos.** El control de las fuentes encontró también `core/mi_perfil.html`: el `<template data-encuadre>` del editor de foto estaba en `contenido`. Se movió al bloque `ventanas` (paso 4 de la tarea); `encuadre_foto.js` lo busca en todo el documento y no se tocó.
2. **El control de la red es el sexto**, no el quinto: UI-05 ya había sumado el de `data-rotulo` a `CONTROLES_DE_ACCESIBILIDAD`.
3. **El control de las fuentes no lee un `{% include %}` con nombre variable** (la ventana del Monitoreo de IoT, `plantilla_de_ventana`): esa la cubre la red de pantallas.

## UI-12 (valores base y hoja de estilos; 21/12/2026): lo que se implementó distinto de lo escrito

1. **27 `btn-danger` quedan fuera de ventanas** (de 49; 22 están dentro de una). La regla de la hoja los resuelve en dos: dentro de una ventana, fondo `--estado-critico` y texto blanco; fuera, borde y texto `--estado-critico` sobre `--superficie-interna`. Están en `comercial` (clientes, cobranza ×2, contratos ×2, solicitudes, suministros y vehículos), `compras` (órdenes ×3, pedidos ×2 y proveedores), `contabilidad` (contraasiento), `core` (usuarios), `inventario` (existencias y variedades), `iot` (hardware, mantenimiento, sistema ×2 y tipos), `maestros` (cultivos e invernaderos ×2) y `produccion` (fuera de servicio). **Propuesta:** ordenarlos app por app en UI-17; la ficha Boton no dice que UI-17 los reubique, así que hay que decidirlo. Cuando no quede ninguno afuera, la regla queda solo con el fondo rojo.
2. **Pruebas no listadas en la tarea:** `maestros/tests/test_identidad_organizacion.py`, `comercial/tests/test_compra_ventas_vistas.py` y `comercial/tests/test_suministros_vistas.py` buscaban `--marca` y `--primary`; se actualizaron a los nombres nuevos. Falta sumarlas a la lista del paso 4 de la tarea.
3. **Pesos:** 600, 650 y 550 pasan a 700 y 500 a 400, salvo `.mono` (IBM Plex Mono 500), como hace el navegador con las 26 reglas de 500 y 600 de los CSS de las apps, que no se tocaron. **`.kpi .v` va en 24 px por `bundle.css`**, no por cercanía.
4. **Aviso breve (`.toast`):** solo los colores pasan a tokens; el radio de 6 px, la franja de 4 px y la cruz de 28 px quedan para UI-15.
5. **Los `.alert-ok` verdes de comercial y compras** (`#f4faf5/#c6e3cb/#1f5a2b`) son de estado y quedan para UI-17.
6. **`core/colores.py`** sigue validando contra los fondos viejos (`#F5F6F8`, `#F9FAFB`): el 12 % suave y los fondos nuevos llegan en UI-13. **`--status-info` y `--status-ok-fg`** siguen sin definirse (`iot.css` y una plantilla), como antes.

## UI-13 (marco de oficina y colores de la organización; 21/12/2026): lo que se implementó distinto de lo escrito

1. **`menu` en el contexto sigue siendo la lista plana de entradas** (`texto`, `url`, `icono`, `grupo`, `activo`); la usan pruebas y plantillas viejas. Los grupos van en `menu_agrupado`. La tarea decía que `menu` pasaba a ser la lista de grupos.
2. **Íconos del menú sin cambiar.** La ficha Menu pide otros; cambiarlos exige tocar `core/iconos.py`, que no está en «Permitido». Queda para una tarea que lo permita.
3. **Título de la pestaña del navegador** «Pantalla · Módulo · Organización»: cada pantalla redefine entero `{% block titulo %}` con su «· InfoPonia». Se hace con UI-17 (por pantalla).
4. **La fecha va en minúsculas** («sábado 12 de diciembre»), como dice la tarea; la ficha BarraSuperior la muestra con mayúscula inicial.
5. **`.cv-resumen` (de `comercial.css`) se sobrescribe desde `infoponia.css`** para quedar debajo de la barra fija; lo correcto sería editar `comercial.css`, que no está en «Permitido».
6. **Los enlaces «Ayuda» y «Política de privacidad» del pie no están** hasta UI-22.
7. **`core/views.py`:** el docstring de la lista de usuarios todavía dice «Usuarios y seguridad».
8. **`TEXTOS_DE_LOS_PAPELES`** (`maestros/forms.py`) dice solo lo que el código hace hoy (D-109 punto 7). **UI-14** (cabecera del celular de campo, color 2) y **UI-21** (franja de los comprobantes impresos) tienen que actualizar el texto de «Marca». *Resuelto en parte por UI-14 (21/12/2026): el texto ya dice «cabecera del celular de campo»; lo de los comprobantes sigue siendo de UI-21.*
9. **Con solo el color 1 cargado, el menú (60 % con negro) y el bloque del título (80 % con negro) quedan con un contraste cercano a 1,3 entre sí:** 1,31 con el azul pizarra, 1,29 con Violeta y 1,07 con `#112233`. El aviso de los colores 2 y 3 no lo detecta, porque solo mira colores escritos. Es lo validado en D-01-ui, punto 4: no se cambió.
10. **El aviso de 2 y 3 mide luminancia**, igual que el de 1 y 3 (D-110, punto 4): un verde y un azul de luminancia parecida (`#1A6B3C` y `#1F60C0`) avisan aunque el tono sea distinto.
11. **Muestra «Turquesa»:** pasa de `#117B67` a `#0F7262`. Con la suave al 12 %, `#117B67` da 4,39:1 y ya no cumple como principal; la propuesta `#0F7260` quedaba a 38,3 de «Verde bosque» y la prueba de muestras exige 40, así que se usó `#0F7262`.
12. **Punto de `.kpi .k`:** sale el del acento; las variantes de estado (atención, crítico, información) conservan su punto.
13. **Fuera de «Permitido», con permiso del estudiante:** `maestros/static/maestros/css/colores.css`, `maestros/forms.py`, la vista previa y una frase de `_organizacion.html`, y una línea de `maestros/views.py`.

## UI-14 (marco de campo, pantallas sin sesión y portales; 21/12/2026): lo que se implementó distinto de lo escrito

1. **«Un rol de oficina no consulta nada» (`assertNumQueries`):** la prueba comprueba que el registrante de `invernaderos_de_cuenta` **no se llama**; el procesador de contexto hace otras consultas de sesión que no son de esta tarea.
2. **«Leer» pide la sección «Pantallas» de `docs/patrones/enlace_del_cliente.md` y de `enlace_del_proveedor.md`,** y ninguno de los dos la tiene: solo dicen «plantilla base propia, sin menú ni campana». Alcanzó con eso; conviene corregir «Leer» o escribir la sección.
3. **`test_usr_ini_ses.py` no tenía pruebas que buscaran «Sistema de gestión InfoPonia»:** no hubo nada que actualizar (el paso 4 de la tarea las daba por existentes).
4. **`.portal-marca` desapareció como clase:** el bloque de marca es `.auth-brand`, común al ingreso y a los portales. `test_colores_en_el_marco.py` solo afirma `.portal` con `fondo-marca`, que se conserva.
5. **Segunda línea de la cabecera de campo:** la fecha y el invernadero van como texto blanco sobre la cabecera y solo «En línea» lleva etiqueta blanca (como en `bundle.css`); la tarea decía que los tres iban dentro de la etiqueta.
6. **`--header-height` y `--footer-height`** se redefinen solo bajo `.shell.field` (más alto el de campo), porque la prueba de UI-12 fija los de `:root`.
7. **El recorrido arma los dos portales con las fábricas** de COM-04c y CMP-02a sobre la demo, y no con «un enlace nuevo sobre una entrega de la demo»: la demo no trae compra-ventas con faltante ni un pedido abierto a cotizar.
8. **El invernadero de la cuenta de campo es solo el activo, para todos los roles.** Un Transportista cuyo invernadero está inactivo no lo muestra en la cabecera, pero **sí** en Mi perfil y en la ficha de la cuenta, con la insignia «Inactivo» (`status-neutral`): es historial (D-55, punto 8).
9. **Fuera de «Permitido», con permiso del estudiante:** `core/templates/core/_firma_infoponia.html` (parcial nuevo), `transportistas_sin_invernadero` y `invernaderos_de_cuenta` en `maestros/servicios/invernaderos.py`, `datos_de_cuenta` en `maestros/servicios/transportistas.py`, `DatoDeCuenta.marca` en `core/extensiones.py`, `mi_perfil.html` y `usuarios/ficha.html`, y el texto de «Marca» en `maestros/forms.py` con su prueba. La regla 5 de PROD-CNS-INV y el «Estado» de D-55 se actualizaron en el mismo PR.
10. **Sin tarjeta de 420 px en los portales** (D-88, punto 4) y sin leafmark; el ingreso conserva su tarjeta.

## UI-15 (componentes comunes; 22/12/2026): lo que se implementó distinto de lo escrito

1. **Paginación, «corridas sin cambios» (paso 4):** las pruebas que solo buscaban «Página N de M» pasan sin tocarlas (`comercial.tests.test_entregas_vistas`, `comercial.tests.test_suministros_vistas`, `iot.tests.test_comandos_vistas`, `iot.tests.test_iot_cns_mnt`). Las que afirmaban el texto viejo se actualizaron cambiando solo el texto (lista en el «Cierre» de la tarea).
2. **`por_pagina`:** ninguna de las 12 listas pasa `por_pagina` y UI-15 no las toca, así que todas muestran solo «N registros», sin «Mostrando X a Y de N». Cada subtarea de UI-17 tiene que pasarle `por_pagina` a su lista; el parcial ya lo soporta.
3. **«Más filtros» sin JavaScript en el celular:** el `<details>` funciona solo, con la cantidad aplicada, pero `data-filtro-a-la-vista` (pasar los filtros al panel en el celular, lo que preveía el plan) no se implementó. Lo hace la primera subtarea de UI-17 que use la barra de filtros nueva.
4. **Redondeo del filtro `pesos` de `comercial`:** usa `texto_de_pesos` (`comercial/servicios/compra_ventas.py`), que se usa en correos, mensajes y auditoría. Redondea con `ROUND_HALF_EVEN` (el de `Decimal` por defecto) y escribe el negativo con «-»; los de `contabilidad` e `inventario` usan `ROUND_HALF_UP` y «−», y `resumen.js` los sigue. Va a CMP-08 (servicios, con su parada de pruebas): unificarlo con `ROUND_HALF_UP` y «−».
5. **Extremos de la paginación:** «Anterior» en la primera página y «Siguiente» en la última son un `span` atenuado con `aria-hidden="true"`, no un enlace (decisión del estudiante, 22/12/2026).
6. **Aviso breve:** los mensajes de Django que llegan juntos se unen en un solo aviso (uno a la vez, D-01-ui punto 9); si alguno es de error, el combinado es de error (`role="alert"`, sin barra ni temporizador).
7. **Selector:** la opción elegida no lleva marca extra (ya va en negrita y con fondo, no solo color). El detalle en dos renglones (`data-detalle`) todavía no lo manda ninguna pantalla.
8. **Resumen lateral:** atributos agregados que la tabla no traía: `data-resumen-lineas`, `data-resumen-cuenta` y `data-resumen-nombre`. Ninguna pantalla lo usa todavía.
9. **`nivel` opcional** en el título de `_que_va_a_pasar` y `_estado_vacio` (2 por defecto), para no saltar niveles.
10. **`.alert-info`** se coloreó (el componente Aviso la usa; antes no tenía regla).
11. **`.sec-num`:** UI-13 lo había pasado al color 1 con fondo suave; la ficha Seccion y esta tarea piden blanco sobre el color 1, y se actualizó su regla y su prueba.
12. **Lista del celular:** el código va a 16 px y no a 18 como dice la ficha, porque `test_ui12_valores` exige la escala de D-01-ui.
13. **Opciones:** la ficha decía «`<button aria-pressed>`»; son radios dentro de `fieldset` + `legend`, porque `interfaz.md` prohíbe `aria-pressed` fuera de las pestañas.
14. **Sin tocar:** `.cv-resumen` de `comercial`, `comercial.css` y las reglas viejas `.kpi.warn/.danger .k::before` (las sacan UI-16 y UI-17).
