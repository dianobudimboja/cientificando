/* Contador de caracteres para campos com limite (admin de gestão). */
(function () {
  function ligar(campo) {
    if (campo.dataset.contador) return;
    var max = parseInt(campo.getAttribute("maxlength"), 10);
    if (!max || max > 6000) return;
    campo.dataset.contador = "1";
    var info = document.createElement("div");
    info.className = "text-xs mt-1 text-base-500";
    info.setAttribute("aria-live", "polite");
    var actualizar = function () {
      var n = campo.value.length;
      info.textContent = n + " / " + max + " caracteres";
      info.style.color = n > max * 0.9 ? "#B42318" : "";
    };
    campo.addEventListener("input", actualizar);
    actualizar();
    campo.insertAdjacentElement("afterend", info);
  }
  function iniciar() {
    document
      .querySelectorAll("form input[type=text][maxlength], form textarea[maxlength]")
      .forEach(ligar);
  }
  document.addEventListener("DOMContentLoaded", iniciar);
  document.addEventListener("formset:added", iniciar);
})();
