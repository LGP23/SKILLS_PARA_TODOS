// Animación de la web con las técnicas del propio catálogo:
// - entrada de secciones al hacer scroll (patrón animation-on-scroll)
// - partículas ambientales en la portada (patrón ambient-section-particles)
// Todo en JS/CSS puro, respeta prefers-reduced-motion y se pausa fuera de vista.
// [EN] Web animations using the catalog's own techniques, plain JS, accessible.
(function () {
  var reducido = false;
  try { reducido = window.matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) {}

  // 1) Entrada de secciones al hacer scroll
  var secciones = Array.prototype.slice.call(document.querySelectorAll("main > section, .ficha-demo"));
  secciones.forEach(function (s, i) {
    s.classList.add("animar-entrada");
    s.style.transitionDelay = Math.min(i % 3, 2) * 60 + "ms";
  });
  if (!reducido && "IntersectionObserver" in window && secciones.length) {
    var obs = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (e) {
        if (e.isIntersecting) {
          e.target.classList.add("animar-visible");
          obs.unobserve(e.target);
        }
      });
    }, { threshold: 0.06 });
    secciones.forEach(function (s) { obs.observe(s); });
  } else {
    secciones.forEach(function (s) { s.classList.add("animar-visible"); });
  }

  // 2) Partículas ambientales en la portada (solo si hay hero y sin movimiento reducido)
  var hero = document.querySelector(".hero");
  if (!hero || reducido) return;
  var canvas = document.createElement("canvas");
  canvas.className = "particulas-hero";
  canvas.setAttribute("aria-hidden", "true");
  hero.insertBefore(canvas, hero.firstChild);

  var ctx = canvas.getContext("2d");
  var puntos = [];
  var visible = true;

  function medir() {
    canvas.width = hero.clientWidth;
    canvas.height = hero.clientHeight;
    puntos = [];
    var n = Math.min(26, Math.round(canvas.width / 42));
    for (var i = 0; i < n; i++) {
      puntos.push({
        x: Math.random() * canvas.width,
        y: Math.random() * canvas.height,
        r: 1.2 + Math.random() * 2.4,
        vx: (Math.random() - 0.5) * 0.22,
        vy: (Math.random() - 0.5) * 0.16,
        fase: Math.random() * Math.PI * 2,
      });
    }
  }
  medir();
  window.addEventListener("resize", medir);

  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (e) { visible = e[0].isIntersecting; }, { threshold: 0.01 })
      .observe(hero);
  }

  function cuadro(t) {
    if (visible) {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      puntos.forEach(function (p) {
        p.x += p.vx; p.y += p.vy;
        if (p.x < -10) p.x = canvas.width + 10;
        if (p.x > canvas.width + 10) p.x = -10;
        if (p.y < -10) p.y = canvas.height + 10;
        if (p.y > canvas.height + 10) p.y = -10;
        var alpha = 0.10 + 0.08 * (0.5 + 0.5 * Math.sin(t / 1600 + p.fase));
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        ctx.fillStyle = "#B4462B";
        ctx.globalAlpha = alpha;
        ctx.fill();
      });
      ctx.globalAlpha = 1;
    }
    requestAnimationFrame(cuadro);
  }
  requestAnimationFrame(cuadro);
  // 3) los números de la portada cuentan al entrar en vista (patrón scroll-scrubbed)
  var cifras = Array.prototype.slice.call(document.querySelectorAll(".cifra-num"));
  function contar(el) {
    var destino = parseInt((el.textContent || "").replace(/\D/g, ""), 10) || 0;
    if (!destino || reducido) return;
    var paso = 0;
    var pasos = 28;
    var reloj = setInterval(function () {
      paso++;
      el.textContent = String(Math.round(destino * (paso / pasos)));
      if (paso >= pasos) { el.textContent = String(destino); clearInterval(reloj); }
    }, 26);
    el.dataset.contado = "1";
  }
  if (cifras.length && "IntersectionObserver" in window && !reducido) {
    var obsCifra = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (e) {
        if (e.isIntersecting && !e.target.dataset.contado) {
          contar(e.target);
          obsCifra.unobserve(e.target);
        }
      });
    }, { threshold: 0.4 });
    cifras.forEach(function (c) { obsCifra.observe(c); });
  }

  // 4) el título del hero entra palabra a palabra (patrón staggered-word-reveal)
  var titulo = document.querySelector(".hero h1");
  if (titulo && !reducido) {
    var palabras = titulo.textContent.split(/\s+/);
    titulo.innerHTML = palabras.map(function (p, i) {
      return '<span class="palabra-revelada" style="transition-delay:' + i * 55 + 'ms">' + p + '</span>';
    }).join(" ");
    setTimeout(function () {
      titulo.querySelectorAll(".palabra-revelada").forEach(function (s) { s.classList.add("visible"); });
    }, 120);
  }
})();
