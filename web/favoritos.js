// Favoritos sin registro: estrella en las tarjetas + página de favoritos.
// Se guardan en localStorage del navegador (clave skp-favoritos).
// [EN] No-signup favorites: star buttons on cards + favorites page, localStorage.
(function () {
  var CLAVE = "skp-favoritos";

  function leer() {
    try { return JSON.parse(localStorage.getItem(CLAVE) || "[]"); }
    catch (e) { return []; }
  }
  function guardar(lista) {
    try { localStorage.setItem(CLAVE, JSON.stringify(lista)); } catch (e) { /* modo privado */ }
  }
  function esFavorito(id) { return leer().indexOf(id) !== -1; }

  // 1) Cablear todas las estrellas de la página
  var estrellas = Array.prototype.slice.call(document.querySelectorAll(".estrella"));
  var enFavoritos = !!document.getElementById("grid-favoritos");

  function pintar() {
    var lista = leer();
    estrellas.forEach(function (e) {
      e.classList.toggle("activo", lista.indexOf(e.dataset.fav) !== -1);
    });
    var celdas = Array.prototype.slice.call(document.querySelectorAll(".celda[data-fav]"));
    celdas.forEach(function (c) {
      if (!enFavoritos) return;
      var visible = lista.indexOf(c.dataset.fav) !== -1;
      c.classList.toggle("oculto", !visible);
    });
    var vacio = document.getElementById("vacio-favoritos");
    if (vacio && enFavoritos) {
      vacio.classList.toggle("oculta", lista.length > 0);
    }
  }

  estrellas.forEach(function (e) {
    e.addEventListener("click", function (ev) {
      ev.preventDefault();
      ev.stopPropagation();
      var id = e.dataset.fav;
      var lista = leer();
      var pos = lista.indexOf(id);
      if (pos === -1) lista.push(id); else lista.splice(pos, 1);
      guardar(lista);
      pintar();
    });
  });

  pintar();
})();
