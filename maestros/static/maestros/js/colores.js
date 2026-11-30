// Elegir los cuatro colores de la organización sin escribir códigos (UI-09, D-110 punto 8). Todo corre en el navegador y no le pide nada al servidor:
// la vista previa no valida mientras se escribe (regla de INV-02); lo que vale es la validación del servidor al tocar «Guardar cambios». Sin JavaScript
// queda el campo del código, como siempre. Los eventos van delegados en `document`: sobreviven a que HTMX reemplace el formulario con sus errores.
(function () {
  "use strict";

  var RRGGBB = /^#[0-9a-fA-F]{6}$/;
  var PAPELES = ["principal", "marca", "acento", "fondo"];

  function formulario() { return document.getElementById("form-organizacion"); }

  function campoDe(papel) { return document.querySelector('[data-color-papel="' + papel + '"] input[data-color-codigo]'); }

  function valido(valor) { return RRGGBB.test((valor || "").trim()); }

  // Pone el valor del campo del código (el que se envía) y deja todo lo demás en consonancia.
  function ponerColor(contenedor, valor) {
    var campo = contenedor.querySelector("input[data-color-codigo]");
    campo.value = valor;
    sincronizar(contenedor);
    actualizarVistaPrevia();
  }

  // Marca la muestra que coincide con el código, el color del selector «Personalizado» y el cuadro de color de al lado del campo.
  function sincronizar(contenedor) {
    var campo = contenedor.querySelector("input[data-color-codigo]");
    var valor = campo.value.trim().toUpperCase();
    var muestras = contenedor.querySelectorAll("[data-muestra]");
    var hayCoincidencia = false;
    muestras.forEach(function (boton) {
      var coincide = valido(valor) && boton.dataset.muestra.toUpperCase() === valor;
      boton.setAttribute("aria-checked", coincide ? "true" : "false");
      boton.tabIndex = coincide ? 0 : -1;
      hayCoincidencia = hayCoincidencia || coincide;
    });
    // Un solo botón del grupo entra con Tab (el elegido; si ninguno, el primero), como en un grupo de opciones.
    if (!hayCoincidencia && muestras.length) { muestras[0].tabIndex = 0; }
    var selector = contenedor.querySelector("input[type=color]");
    if (selector && valido(valor)) { selector.value = valor.toLowerCase(); }
    var cuadro = contenedor.querySelector("[data-color-cuadro]");
    if (cuadro) { cuadro.style.background = valido(valor) ? valor : ""; }
    var sin = contenedor.querySelector("[data-sin-color]");
    if (sin) { sin.setAttribute("aria-pressed", valor === "" ? "true" : "false"); }
  }

  // La vista previa usa los colores escritos que son válidos; para los demás, los valores del sistema (el CSS da el valor por defecto).
  function actualizarVistaPrevia() {
    var previa = document.querySelector("[data-previa]");
    if (!previa) { return; }
    PAPELES.forEach(function (papel) {
      var campo = campoDe(papel);
      if (campo && valido(campo.value)) { previa.style.setProperty("--pv-" + papel, campo.value.trim()); }
      else { previa.style.removeProperty("--pv-" + papel); }
    });
  }

  function revelar() {
    var f = formulario();
    if (!f) { return; }
    f.querySelectorAll("[data-solo-js]").forEach(function (el) { el.hidden = false; });
    f.querySelectorAll("[data-color-papel]").forEach(sincronizar);
    actualizarVistaPrevia();
  }

  document.addEventListener("click", function (evento) {
    var objetivo = evento.target.closest("[data-muestra], [data-sin-color], [data-usar-propuesta]");
    if (!objetivo) { return; }
    var contenedor = objetivo.closest("[data-color-papel]");
    if (!contenedor) { return; }
    if (objetivo.hasAttribute("data-muestra")) { ponerColor(contenedor, objetivo.dataset.muestra); }
    else if (objetivo.hasAttribute("data-sin-color")) { ponerColor(contenedor, ""); }
    else { ponerColor(contenedor, objetivo.dataset.usarPropuesta); contenedor.querySelector("input[data-color-codigo]").focus(); }
  });

  document.addEventListener("input", function (evento) {
    var objetivo = evento.target;
    var contenedor = objetivo.closest && objetivo.closest("[data-color-papel]");
    if (!contenedor) { return; }
    if (objetivo.matches("input[type=color]")) { ponerColor(contenedor, objetivo.value.toUpperCase()); }
    else if (objetivo.matches("input[data-color-codigo]")) { sincronizar(contenedor); actualizarVistaPrevia(); }
  });

  // Flechas entre las muestras de un mismo color (grupo de opciones con un solo tabulador).
  document.addEventListener("keydown", function (evento) {
    var boton = evento.target.closest && evento.target.closest("[data-muestra]");
    if (!boton) { return; }
    var teclas = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 };
    if (!(evento.key in teclas)) { return; }
    var grupo = Array.prototype.slice.call(boton.closest("[data-color-papel]").querySelectorAll("[data-muestra]"));
    var siguiente = grupo[(grupo.indexOf(boton) + teclas[evento.key] + grupo.length) % grupo.length];
    evento.preventDefault();
    siguiente.focus();
    siguiente.click();
  });

  document.addEventListener("DOMContentLoaded", revelar);
  document.addEventListener("htmx:afterSettle", revelar);
  if (document.readyState !== "loading") { revelar(); }
})();
