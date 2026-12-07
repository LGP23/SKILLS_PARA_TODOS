// Buscador y filtros del catálogo. JS puro, sin librerías.
// Búsqueda por palabras sueltas (todas deben aparecer, en cualquier orden),
// filtro por balda (categoría) y por objetivo ("¿Qué quieres conseguir?").
// [EN] Catalog search + filters. Plain JS: word-based search, category and goal filters.
(function () {
  var entrada = document.getElementById("buscar");
  var grid = document.getElementById("grid");
  var contador = document.getElementById("contador");
  var sinResultados = document.getElementById("sin-resultados");
  if (!entrada || !grid) return;

  var tarjetas = Array.prototype.slice.call(grid.querySelectorAll(".tarjeta"));
  var chipsBalda = Array.prototype.slice.call(document.querySelectorAll("#chips .chip"));
  var chipsObjetivo = Array.prototype.slice.call(document.querySelectorAll("#objetivos .objetivo"));
  var balda = "todas";
  var objetivo = "todos";

  function aplicar() {
    var q = (entrada.value || "").trim().toLowerCase();
    var palabras = q.split(/\s+/).filter(Boolean);
    var visibles = 0;
    tarjetas.forEach(function (t) {
      var texto = (t.dataset.busca || "").toLowerCase();
      var okTexto = !palabras.length || palabras.every(function (p) { return texto.indexOf(p) !== -1; });
      var okBalda = balda === "todas" || t.dataset.cat === balda;
      var usos = (t.dataset.usos || "").toLowerCase();
      var okObjetivo = objetivo === "todos" || usos.indexOf(objetivo) !== -1;
      var ok = okTexto && okBalda && okObjetivo;
      t.classList.toggle("oculta", !ok);
      if (ok) visibles++;
    });
    if (contador) contador.textContent = visibles + (visibles === 1 ? " skill" : " skills");
    if (sinResultados) sinResultados.classList.toggle("oculta", visibles !== 0);
  }

  entrada.addEventListener("input", aplicar);

  function grupo(chips, clave, getValor) {
    chips.forEach(function (c) {
      c.addEventListener("click", function () {
        if (clave === "balda") balda = c.dataset.filtro || "todas";
        else objetivo = c.dataset.objetivo || "todos";
        chips.forEach(function (o) { o.classList.toggle("activo", o === c); });
        aplicar();
      });
    });
  }
  grupo(chipsBalda, "balda");
  grupo(chipsObjetivo, "objetivo");
})();
