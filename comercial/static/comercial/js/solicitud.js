// Ficha de una solicitud de revisión, panel del Gerente (UI-04, UX-31): la advertencia de que la aceptación resolvería el contrato y aplicaría la multa se ve solo cuando está elegido
// «aceptar» (lleva `data-mostrar-si-decision="aceptar"`); con «rechazar», o sin elegir, se oculta con `hidden`. Es solo presentación: no hace pedidos, no valida y no toca los nombres de los campos.
// Sin JavaScript, o si este archivo no carga, la advertencia queda visible como siempre.
(function () {
  "use strict";

  function actualizar() {
    var elegido = document.querySelector('input[name="decision"]:checked');
    var valor = elegido ? elegido.value : "";
    document.querySelectorAll("[data-mostrar-si-decision]").forEach(function (aviso) {
      aviso.hidden = aviso.getAttribute("data-mostrar-si-decision") !== valor;
    });
  }

  document.addEventListener("change", function (e) {
    if (e.target && e.target.name === "decision") actualizar();
  });
  document.addEventListener("htmx:afterSwap", actualizar);
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", actualizar);
  else actualizar();
})();
