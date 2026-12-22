/* Resumen lateral en vivo (ficha ResumenLateral; D-01-ui, punto 8; UI-15).
 *
 * Se completa en el navegador, con lo que ya está en la página: copia lo elegido, cuenta las filas y multiplica cantidad por precio.
 * No hace pedidos al servidor ni valida: lo que vale lo calcula y lo valida el servidor al tocar la acción. Lo que el navegador no
 * sabe queda en «—».
 *
 * Atributos que lee (todos opcionales; sin ellos no hace nada):
 *   data-resumen-valor="<name>"   en el resumen: copia el texto visible de lo elegido en el campo <name> (opción de un <select>,
 *                                 etiqueta de un radio, o el valor de un campo de texto).
 *   data-resumen-linea            en cada fila del formulario; adentro, [data-cantidad] y [data-precio] (campos con coma decimal y
 *                                 punto de miles) y, si hay, [data-resumen-nombre] con el nombre de la fila.
 *   data-resumen-lineas           en el resumen: recibe una fila «nombre · 20 × $ 1.200,00 · subtotal» por cada línea completa.
 *   data-resumen-total            en el resumen: recibe la suma de los subtotales, o «—» si una línea es inválida.
 *   data-resumen-cuenta           en el resumen: recibe la cantidad de líneas con algo cargado.
 *
 * El dinero se calcula con enteros (BigInt) escalados, nunca con float (CLAUDE.md, convenciones). El subtotal se redondea a 2
 * decimales igual que el servidor (ROUND_HALF_UP, también en negativos: Math.round no lo hace igual) y un negativo lleva «−»
 * (U+2212), como los filtros «pesos». core/tests/datos/resumen_casos.json fija los casos, y una prueba hace el mismo cálculo en Python.
 */
(function () {
  "use strict";

  var MENOS = "\u2212";
  var VACIO = "\u2014";

  /* «1.200,50» → {unidades: 120050n, escala: 2}; null si no es un número válido (vacío incluido). Sin float. */
  function leerNumero(texto) {
    var t = String(texto == null ? "" : texto).replace(/\s+/g, "");
    if (t === "") return null;
    var negativo = false;
    if (t.charAt(0) === "-" || t.charAt(0) === MENOS) { negativo = true; t = t.slice(1); }
    else if (t.charAt(0) === "+") { t = t.slice(1); }
    var partes = t.split(",");
    if (partes.length > 2) return null;
    var entero = partes[0];
    var decimales = partes.length === 2 ? partes[1] : "";
    /* El punto es separador de miles: solo vale en grupos de tres («1.200», «12.345.678»). */
    if (entero.indexOf(".") !== -1) {
      if (!/^\d{1,3}(\.\d{3})+$/.test(entero)) return null;
      entero = entero.replace(/\./g, "");
    }
    if (!/^\d+$/.test(entero) || (decimales !== "" && !/^\d+$/.test(decimales))) return null;
    var valor = BigInt(entero + decimales);
    return { unidades: negativo ? -valor : valor, escala: decimales.length };
  }

  /* cantidad × precio, redondeado a 2 decimales con ROUND_HALF_UP (en negativos, el medio se aleja del cero). Devuelve centavos (BigInt). */
  function subtotalEnCentavos(cantidad, precio) {
    var producto = cantidad.unidades * precio.unidades;
    var escala = cantidad.escala + precio.escala;
    if (escala <= 2) return producto * (10n ** BigInt(2 - escala));
    var divisor = 10n ** BigInt(escala - 2);
    var negativo = producto < 0n;
    var absoluto = negativo ? -producto : producto;
    var cociente = absoluto / divisor;
    if ((absoluto % divisor) * 2n >= divisor) cociente += 1n;
    return negativo ? -cociente : cociente;
  }

  /* 120050n → «$ 1.200,50»; un negativo lleva «−» delante. */
  function pesos(centavos) {
    var negativo = centavos < 0n;
    var absoluto = negativo ? -centavos : centavos;
    var texto = absoluto.toString();
    while (texto.length < 3) texto = "0" + texto;
    var entero = texto.slice(0, -2).replace(/\B(?=(\d{3})+(?!\d))/g, ".");
    return (negativo ? MENOS : "") + "$ " + entero + "," + texto.slice(-2);
  }

  /* El texto de una cantidad o un precio tal como lo escribió quien carga, sin ceros de más ni espacios. */
  function textoDe(campo) {
    return (campo.value || "").trim();
  }

  function campoDeLinea(linea, atributo) {
    var el = linea.querySelector("[" + atributo + "]");
    if (!el) return null;
    if (el.matches("input,select,textarea")) return el;
    return el.querySelector("input,select,textarea");
  }

  /* El texto visible de lo elegido en el campo <nombre> del formulario. */
  function textoElegido(formulario, nombre) {
    var campos = formulario.querySelectorAll('[name="' + nombre + '"]');
    for (var i = 0; i < campos.length; i++) {
      var c = campos[i];
      if (c.type === "radio" || c.type === "checkbox") {
        if (!c.checked) continue;
        var etiqueta = c.closest("label") || (c.id && formulario.querySelector('label[for="' + c.id + '"]'));
        return etiqueta ? etiqueta.textContent.replace(/\s+/g, " ").trim() : c.value;
      }
      if (c.tagName === "SELECT") {
        var opcion = c.options[c.selectedIndex];
        return opcion && opcion.value !== "" ? opcion.textContent.replace(/\s+/g, " ").trim() : "";
      }
      return (c.value || "").trim();
    }
    return "";
  }

  function recalcular(resumen) {
    var ambito = resumen.closest(".with-aside") || document;

    /* 1) Lo elegido: se copia tal cual se ve. */
    resumen.querySelectorAll("[data-resumen-valor]").forEach(function (destino) {
      var texto = textoElegido(ambito, destino.getAttribute("data-resumen-valor"));
      destino.textContent = texto || VACIO;
    });

    /* 2) Las líneas: cantidad × precio. */
    var lineas = ambito.querySelectorAll("[data-resumen-linea]");
    var total = 0n;
    var invalida = false;
    var cuenta = 0;
    var filas = [];
    lineas.forEach(function (linea) {
      var campoCantidad = campoDeLinea(linea, "data-cantidad");
      var campoPrecio = campoDeLinea(linea, "data-precio");
      if (!campoCantidad || !campoPrecio) return;
      var textoCantidad = textoDe(campoCantidad);
      var textoPrecio = textoDe(campoPrecio);
      if (textoCantidad === "" && textoPrecio === "") return; /* fila sin cargar: no cuenta */
      cuenta += 1;
      var cantidad = leerNumero(textoCantidad);
      var precio = leerNumero(textoPrecio);
      if (!cantidad || !precio) { invalida = true; return; }
      var subtotal = subtotalEnCentavos(cantidad, precio);
      total += subtotal;
      var nombreEl = linea.querySelector("[data-resumen-nombre]");
      var nombre = nombreEl ? (nombreEl.matches("select") ? textoElegidoDe(nombreEl) : (nombreEl.value || nombreEl.textContent || "")).replace(/\s+/g, " ").trim() : "";
      filas.push({
        nombre: nombre,
        /* «20 × $ 1.200,00»: el precio unitario se muestra con 2 decimales (precio × 1, redondeado igual). */
        cuenta: textoCantidad + " \u00d7 " + pesos(subtotalEnCentavos(precio, { unidades: 1n, escala: 0 })),
        subtotal: pesos(subtotal)
      });
    });

    var destinoLineas = resumen.querySelector("[data-resumen-lineas]");
    if (destinoLineas) {
      destinoLineas.textContent = "";
      filas.forEach(function (f) {
        var fila = document.createElement("div");
        fila.className = "fila";
        var izquierda = document.createElement("span");
        if (f.nombre) { izquierda.appendChild(document.createTextNode(f.nombre)); izquierda.appendChild(document.createElement("br")); }
        var ayuda = document.createElement("span");
        ayuda.className = "hint";
        ayuda.textContent = f.cuenta;
        izquierda.appendChild(ayuda);
        var derecha = document.createElement("b");
        derecha.className = "mono";
        derecha.textContent = f.subtotal;
        fila.appendChild(izquierda);
        fila.appendChild(derecha);
        destinoLineas.appendChild(fila);
      });
    }
    var destinoCuenta = resumen.querySelector("[data-resumen-cuenta]");
    if (destinoCuenta) destinoCuenta.textContent = String(cuenta);
    var destinoTotal = resumen.querySelector("[data-resumen-total]");
    if (destinoTotal) destinoTotal.textContent = invalida || cuenta === 0 ? VACIO : pesos(total);
  }

  function textoElegidoDe(select) {
    var opcion = select.options[select.selectedIndex];
    return opcion && opcion.value !== "" ? opcion.textContent : "";
  }

  function recalcularTodos() {
    document.querySelectorAll("aside.recap").forEach(recalcular);
  }

  /* Solo escucha para volver a calcular: no hay ningún pedido acá. htmx:afterSettle cubre las filas que el servidor vuelve a dibujar. */
  document.addEventListener("input", recalcularTodos);
  document.addEventListener("change", recalcularTodos);
  document.addEventListener("htmx:afterSettle", recalcularTodos);
  document.addEventListener("DOMContentLoaded", recalcularTodos);
  if (document.readyState !== "loading") recalcularTodos();

  /* Para las pruebas con Node y para quien necesite el mismo cálculo (no se usa en las pantallas). */
  window.InfoPoniaResumen = { leerNumero: leerNumero, subtotalEnCentavos: subtotalEnCentavos, pesos: pesos };
})();
