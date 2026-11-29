// Portal del cliente, confirmar la entrega (COM-CNF-ENT; UI-07, UX-26): muestra solo la parte que corresponde a la opción elegida —las quejas con «tengo quejas», el motivo con «no recibí»— y
// oculta la otra con `hidden` (los lectores de pantalla tampoco la leen). Es solo presentación: no hace pedidos, no valida y no toca los nombres de los campos ni el token.
// Sin JavaScript, o si este archivo no carga, las dos partes quedan a la vista como siempre.
(function () {
  "use strict";

  function actualizar() {
    var elegido = document.querySelector('input[name="respuesta"]:checked');
    var valor = elegido ? elegido.value : "";
    document.querySelectorAll("[data-parte]").forEach(function (parte) {
      parte.hidden = parte.getAttribute("data-parte") !== valor;
    });
  }

  document.addEventListener("change", function (e) {
    if (e.target && e.target.name === "respuesta") actualizar();
  });
  document.addEventListener("htmx:afterSwap", actualizar);
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", actualizar);
  else actualizar();
})();
