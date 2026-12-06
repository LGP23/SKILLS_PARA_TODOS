// Buscador y filtro de categoría del catálogo. JS puro, sin librerías.
// [EN] Catalog search + category filter. Plain JS, no dependencies.
(function () {
  var entrada = document.getElementById("buscar");
  var grid = document.getElementById("grid");
  var contador = document.getElementById("contador");
  if (!entrada || !grid) return;

  var tarjetas = Array.prototype.slice.call(grid.querySelectorAll(".tarjeta"));
  var chips = Array.prototype.slice.call(document.querySelectorAll("#chips .chip"));
  var categoria = "todas";

  function aplicar() {
    var q = entrada.value.trim().toLowerCase();
    var visibles = 0;
    tarjetas.forEach(function (t) {
      var okTexto = !q || (t.dataset.busca || "").indexOf(q) !== -1;
      var okCat = categoria === "todas" || t.dataset.cat === categoria;
      var ok = okTexto && okCat;
      t.classList.toggle("oculta", !ok);
      if (ok) visibles++;
    });
    if (contador) {
      contador.textContent = visibles + (visibles === 1 ? " skill" : " skills");
    }
  }

  entrada.addEventListener("input", aplicar);

  chips.forEach(function (c) {
    c.addEventListener("click", function () {
      categoria = c.dataset.filtro || "todas";
      chips.forEach(function (o) { o.classList.toggle("activo", o === c); });
      aplicar();
    });
  });
})();
