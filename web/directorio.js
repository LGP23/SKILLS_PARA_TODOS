// Filtros y orden del directorio de herramientas: búsqueda, tipo de gratis,
// sector y orden (A-Z / recomendadas primero). Admite parámetros URL ?sector= y ?tipo=.
// [EN] Tools directory filters: search, free-type, sector, sort; URL params supported.
(function () {
  var entrada = document.getElementById("buscar-herramienta");
  var grid = document.getElementById("grid-herramientas");
  if (!entrada || !grid) return;

  var tarjetas = Array.prototype.slice.call(grid.querySelectorAll(".celda"));
  var chipsTipo = Array.prototype.slice.call(document.querySelectorAll("#chips-tipo .chip"));
  var chipsSector = Array.prototype.slice.call(document.querySelectorAll("#chips-sector .chip"));
  var chipsOrden = Array.prototype.slice.call(document.querySelectorAll("#chips-orden .chip"));
  var contador = document.getElementById("contador-herramientas");
  var vacio = document.getElementById("sin-herramientas");

  var params = new URLSearchParams((typeof location !== "undefined" && location.search) || "");
  var tipo = params.get("tipo") || "todos";
  var sector = params.get("sector") || "todos";
  var orden = "az";

  function aplicar() {
    var q = (entrada.value || "").trim().toLowerCase();
    var visibles = [];
    tarjetas.forEach(function (c) {
      var art = c.querySelector(".tarjeta");
      var texto = ((c.dataset.fav || "") + " " + ((art && art.dataset.nombre) || "")).toLowerCase();
      var okTexto = !q || q.split(/\s+/).every(function (p) { return texto.indexOf(p) !== -1; });
      var artTipo = (art && art.dataset.tipo) || "";
      var okTipo = tipo === "todos" || artTipo === tipo;
      var artSector = ((art && art.dataset.sector) || "").split(/\s+/);
      var okSector = sector === "todos" || artSector.indexOf(sector) !== -1;
      var ok = okTexto && okTipo && okSector;
      c.classList.toggle("oculta", !ok);
      if (ok) visibles.push(c);
    });
    if (orden === "rec") {
      visibles.sort(function (a, b) {
        var ra = a.querySelector(".recomendada") ? 0 : 1;
        var rb = b.querySelector(".recomendada") ? 0 : 1;
        return ra - rb || a.dataset.fav.localeCompare(b.dataset.fav);
      });
    } else {
      visibles.sort(function (a, b) {
        return (a.dataset.fav || "").localeCompare(b.dataset.fav || "");
      });
    }
    visibles.forEach(function (c) { grid.appendChild(c); });
    if (contador) contador.textContent = visibles.length + (visibles.length === 1 ? " herramienta" : " herramientas");
    if (vacio) vacio.classList.toggle("oculta", visibles.length !== 0);
  }

  entrada.addEventListener("input", aplicar);

  function grupo(chips, extraer) {
    chips.forEach(function (c) {
      c.addEventListener("click", function () {
        extraer(c);
        chips.forEach(function (o) { o.classList.toggle("activo", o === c); });
        aplicar();
      });
    });
  }
  grupo(chipsTipo, function (c) { tipo = c.dataset.filtroTipo || "todos"; });
  grupo(chipsSector, function (c) { sector = c.dataset.filtroSector || "todos"; });
  grupo(chipsOrden, function (c) { orden = c.dataset.orden || "az"; });

  // preseleccionar filtros desde los parámetros URL
  if (tipo !== "todos") {
    chipsTipo.forEach(function (c) { c.classList.toggle("activo", c.dataset.filtroTipo === tipo); });
  }
  if (sector !== "todos") {
    chipsSector.forEach(function (c) { c.classList.toggle("activo", c.dataset.filtroSector === sector); });
  }
  aplicar();
})();
