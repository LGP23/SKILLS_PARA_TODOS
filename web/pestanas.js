// Navegación por pestañas genérica: contenedores .panel con data-panel,
// botones .pestana con data-panel igual al del panel que muestran.
// [EN] Generic tab navigation: .panel containers and .pestana buttons matched by data-panel.
(function () {
  var nav = document.getElementById("pestanas-pipelines");
  if (!nav) return;
  var botones = Array.prototype.slice.call(nav.querySelectorAll(".pestana"));
  if (!botones.length) return;
  var paneles = botones.map(function (b) { return document.getElementById(b.dataset.panel); }).filter(Boolean);

  function mostrar(boton) {
    botones.forEach(function (b) { b.classList.toggle("activo", b === boton); });
    paneles.forEach(function (p) {
      p.classList.toggle("oculto", p.dataset.panel !== boton.dataset.panel);
    });
  }
  botones.forEach(function (b) { b.addEventListener("click", function () { mostrar(b); }); });
  if (botones.length) mostrar(botones[0]);
})();
