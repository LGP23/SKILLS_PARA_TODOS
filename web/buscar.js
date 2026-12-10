// Buscador y filtros del catálogo. JS puro, sin librerías.
// Búsqueda por palabras sueltas (todas deben aparecer, en cualquier orden),
// filtro por balda (categoría) y por objetivo ("¿Qué quieres conseguir?").
// Admite parámetros URL: ?cat= (desde Categorías) y ?objetivo= (desde Oficios).
// [EN] Catalog search + filters. Plain JS: word-based search, category and goal
// filters; URL params supported.
(function () {
  var entrada = document.getElementById("buscar");
  var grid = document.getElementById("grid");
  var contador = document.getElementById("contador");
  var sinResultados = document.getElementById("sin-resultados");
  if (!entrada || !grid) return;

  var tarjetas = Array.prototype.slice.call(grid.querySelectorAll(".celda, .grid > .tarjeta"));
  var chipsBalda = Array.prototype.slice.call(document.querySelectorAll("#chips .chip"));
  var chipsObjetivo = Array.prototype.slice.call(document.querySelectorAll("#objetivos .objetivo"));
  var balda = "todas";
  var objetivo = "todos";

  // preselección desde parámetros URL y foco del buscador al aterrizar en #catalogo
  try {
    var params = new URLSearchParams((typeof location !== "undefined" && location.search) || "");
    var pCat = params.get("cat");
    var pObj = params.get("objetivo");
    if (pCat) { balda = pCat; }
    if (pObj) { objetivo = pObj; }
    if (typeof location !== "undefined" && location.hash === "#catalogo") {
      setTimeout(function () { entrada.focus(); }, 0);
    }
  } catch (e) { /* entornos sin location: sin parámetros */ }

  function aplicar() {
    var q = (entrada.value || "").trim().toLowerCase();
    var palabras = q.split(/\s+/).filter(Boolean);
    var visibles = 0;
    tarjetas.forEach(function (celda) {
      var card = celda.querySelector ? celda.querySelector(".tarjeta") : celda;
      var ds = (card && card.dataset) || celda.dataset || {};
      var texto = ((ds.busca || "") + " " + (ds.usos || "")).toLowerCase();
      var okTexto = !palabras.length || palabras.every(function (p) { return texto.indexOf(p) !== -1; });
      var okBalda = balda === "todas" || ds.cat === balda;
      var usos = (ds.usos || "").toLowerCase();
      var okObjetivo = objetivo === "todos" || usos.indexOf(objetivo) !== -1;
      var ok = okTexto && okBalda && okObjetivo;
      celda.classList.toggle("oculta", !ok);
      if (ok) visibles++;
    });
    if (contador) contador.textContent = visibles + (visibles === 1 ? " skill" : " skills");
    if (sinResultados) sinResultados.classList.toggle("oculta", visibles !== 0);
  }

  entrada.addEventListener("input", aplicar);

  function grupo(chips, clave) {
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

  // marcar los chips activos según la preselección de los parámetros URL
  chipsBalda.forEach(function (c) { c.classList.toggle("activo", (c.dataset.filtro || "todas") === balda); });
  chipsObjetivo.forEach(function (c) { c.classList.toggle("activo", (c.dataset.objetivo || "todos") === objetivo); });
  aplicar();
})();
