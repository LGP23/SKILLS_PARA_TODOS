# -*- coding: utf-8 -*-
"""Generador de la web-catálogo pública de SKILLS_PARA_TODOS.

Lee SOLO la lista blanca aprobada (ver GOBERNANZA.md):
  - registry.json (manifiesto generado)
  - skills/<categoría>/<nombre>/SKILL.md (frontmatter + cuerpo)
  - skills/meta/orquestador/pipelines/*.json
  - NORMA_IDIOMA.md, GOBERNANZA.md, AGENTS.md, SECURITY.md, README.md

Todo lo demás queda prohibido por defecto: si aparece una carpeta nueva en el
repo, no se publica sin añadirse aquí a mano. La salida se escribe en
web/dist/ y se escanea con tests/escanear_sensibles.py --dist antes de dar
el código 0: si hay un hallazgo de gravedad alta, la web NO se publica.

Uso:  python web/generar_web.py          # genera y escanea
      python web/generar_web.py --sin-escanear   # solo genera (desarrollo)
[EN] Catalog web generator. Whitelist-only sources; output to web/dist;
scanned for sensitive info before success exit.
"""

import argparse
import html
import json
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
WEB = RAIZ / "web"
DIST = WEB / "dist"
REGISTRY = RAIZ / "registry.json"
PIPELINES = RAIZ / "skills" / "meta" / "orquestador" / "pipelines"
OBJETIVOS = json.loads((WEB / "objetivos.json").read_text(encoding="utf-8"))
DIRECTORIO = json.loads((WEB / "directorio.json").read_text(encoding="utf-8"))
DOCS = ["NORMA_IDIOMA.md", "GOBERNANZA.md", "AGENTS.md", "SECURITY.md", "SEGURIDAD_OPERATIVA.md", "README.md"]
GITHUB = "https://github.com/LGP23/SKILLS_PARA_TODOS"

# Rutas relativas de los docs para la navegación de gobernanza.html
DOC_ANCLA = {
    "NORMA_IDIOMA.md": "norma-idioma",
    "GOBERNANZA.md": "gobernanza",
    "AGENTS.md": "agents",
    "SECURITY.md": "seguridad",
    "SEGURIDAD_OPERATIVA.md": "seguridad-operativa",
    "README.md": "readme",
}

CATEGORIAS = {
    "desarrollo": "Negocio pyme",
    "marketing": "Universo Marketing",
    "herramientas": "Herramientas externas",
    "meta": "Gobernanza y meta",
    "tradingview": "TradingView",
    "github": "Utilidades de GitHub",
    "replica": "Clonado de apps",
    "toolkits": "Metapaquetes",
}

# ------------------------------------------------------------------ utilidades

def escapar(texto: str) -> str:
    return html.escape(str(texto), quote=True)


def leer(ruta: Path) -> str:
    for cod in ("utf-8", "cp1252", "latin-1"):
        try:
            return ruta.read_text(encoding=cod)
        except UnicodeDecodeError:
            continue
    return ruta.read_text(encoding="utf-8", errors="replace")


def limpiar_descripcion(desc: str) -> tuple[str, str]:
    """Saca la parte [ES] y la [EN] de una description; deja disparadores aparte."""
    disparadores = ""
    m = re.search(r"(?i)(disparadores?|triggers?)\s*:\s*(.+)", desc, re.S)
    if m:
        disparadores = m.group(2)
        desc = desc[: m.start()]
    es = re.search(r"\[ES\]\s*(.*?)(?=\[EN\]|\Z)", desc, re.S)
    en = re.search(r"\[EN\]\s*(.*?)(?=\[ES\]|\Z)", desc, re.S)
    return (es.group(1).strip() if es else desc.strip(), en.group(1).strip() if en else "")


def resumen(texto: str, maximo: int = 170) -> str:
    texto = re.sub(r"\s+", " ", texto).strip()
    if len(texto) <= maximo:
        return texto
    corte = texto[:maximo].rsplit(" ", 1)[0]
    return corte + "…"


# --------------------------------------------------------------- markdown mínimo

_ENLACE_DOCS = {
    "NORMA_IDIOMA.md", "GOBERNANZA.md", "AGENTS.md", "SECURITY.md", "README.md",
}


def _inline(texto: str, docs_map: dict, github_blob: str | None) -> str:
    t = escapar(texto)

    def sust_link(m):
        texto_l, href = m.group(1), m.group(2)
        base = href.replace("\\", "/")
        if base in _ENLACE_DOCS and docs_map:
            ancla = docs_map.get(base)
            return f'<a href="{ancla}">{texto_l}</a>'
        if re.match(r"^https?://", base):
            return f'<a href="{escapar(base)}" rel="noopener">{texto_l}</a>'
        if base.endswith((".md", ".py", ".json", ".ts", ".yml", ".txt")) and github_blob:
            return f'<a href="{escapar(github_blob + base)}" rel="noopener">{texto_l}</a>'
        return texto_l

    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", sust_link, t)
    t = re.sub(r"<(https?://[^>]+)>", r'<a href="\1" rel="noopener">\1</a>', t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", t)
    return t


def md_render(md: str, docs_map: dict | None = None, github_blob: str | None = None) -> str:
    """Markdown mínimo: títulos, párrafos, listas (con líneas de continuación),
    tablas, código, citas, hr."""
    lineas = md.replace("\r\n", "\n").split("\n")
    salida, i, para = [], 0, []
    estado = {"lista": None, "items": []}

    def cerrar_lista():
        if estado["lista"]:
            salida.append(
                f"<{estado['lista']}>" + "".join(
                    f"<li>{_inline(x, docs_map or {}, github_blob)}</li>" for x in estado["items"]
                ) + f"</{estado['lista']}>"
            )
            estado["lista"], estado["items"] = None, []

    def cerrar_bloques():
        if para:
            salida.append(f"<p>{' '.join(para)}</p>")
            para.clear()
        cerrar_lista()

    def cerrar_para():
        if para:
            salida.append(f"<p>{' '.join(para)}</p>")
            para.clear()

    while i < len(lineas):
        linea = lineas[i]
        s = linea.strip()
        if s.startswith("```"):
            cerrar_bloques()
            i += 1
            bloque = []
            while i < len(lineas) and not lineas[i].strip().startswith("```"):
                bloque.append(lineas[i])
                i += 1
            salida.append("<pre><code>" + escapar("\n".join(bloque)) + "</code></pre>")
            i += 1
            continue
        if re.match(r"^#{1,4}\s", s):
            cerrar_bloques()
            nivel = len(s) - len(s.lstrip("#"))
            salida.append(f"<h{nivel}>{_inline(s.lstrip('#').strip(), docs_map or {}, github_blob)}</h{nivel}>")
            i += 1
            continue
        if re.match(r"^(-{3,}|\*{3,})$", s):
            cerrar_bloques()
            salida.append("<hr>")
            i += 1
            continue
        if s.startswith(">"):
            cerrar_bloques()
            cita = []
            while i < len(lineas) and lineas[i].strip().startswith(">"):
                cita.append(lineas[i].strip().lstrip(">").strip())
                i += 1
            salida.append("<blockquote>" + "".join(
                f"<p>{_inline(c, docs_map or {}, github_blob)}</p>" for c in cita if c) + "</blockquote>")
            continue
        # tabla
        if s.startswith("|") and i + 1 < len(lineas) and re.match(r"^\|[\s:|-]+\|$", lineas[i + 1].strip()):
            cerrar_bloques()
            cab = [c.strip() for c in s.strip("|").split("|")]
            i += 2
            filas = []
            while i < len(lineas) and lineas[i].strip().startswith("|"):
                filas.append([c.strip() for c in lineas[i].strip().strip("|").split("|")])
                i += 1
            th = "".join(f"<th>{_inline(c, docs_map or {}, github_blob)}</th>" for c in cab)
            cuerpo = "".join("<tr>" + "".join(
                f"<td>{_inline(c, docs_map or {}, github_blob)}</td>" for c in fila) + "</tr>" for fila in filas)
            salida.append(f"<table><thead><tr>{th}</tr></thead><tbody>{cuerpo}</tbody></table>")
            continue
        # listas: ítems consecutivos en una sola <ol>/<ul>, con sangrado de continuación
        m_li = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)", linea)
        if m_li:
            cerrar_para()
            ordenada = bool(re.match(r"\d+\.", m_li.group(2)))
            etiqueta = "ol" if ordenada else "ul"
            if estado["lista"] != etiqueta:
                cerrar_lista()
            if not estado["lista"]:
                estado["lista"] = etiqueta
            estado["items"].append(m_li.group(3).strip())
            i += 1
            continue
        if estado["lista"] and linea[:1] in (" ", "\t") and s:
            estado["items"][-1] += " " + s
            i += 1
            continue
        cerrar_bloques()
        if not s:
            i += 1
            continue
        para.append(_inline(s, docs_map or {}, github_blob))
        i += 1
    cerrar_bloques()
    return "\n".join(salida)


# ------------------------------------------------------------------- frontmatter

def parsear_frontmatter(texto: str) -> tuple[dict, str]:
    if texto.startswith("---"):
        fin = texto.find("\n---", 3)
        if fin != -1:
            bloque = texto[3:fin]
            cuerpo = texto[fin + 4:].lstrip("\n")
            meta, clave = {}, None
            for linea in bloque.split("\n"):
                m = re.match(r"^([A-Za-z_-]+):\s*(.*)", linea)
                if m and not linea.startswith((" ", "\t")):
                    clave = m.group(1)
                    valor = m.group(2).strip()
                    meta[clave] = "" if valor in ("|", ">") else valor
                elif clave and linea.startswith(" "):
                    meta[clave] = (meta.get(clave, "") + "\n" + linea.strip()).strip()
            return meta, cuerpo
    return {}, texto


# --------------------------------------------------------------------- plantilla

def plantilla(titulo: str, cuerpo: str, profundo: bool = False, descripcion: str = "") -> str:
    p = "../" if profundo else ""
    activo = {n: "" for n in ("inicio", "pipelines", "gobernanza", "como")}
    pagina = "index" if titulo == "Catálogo de skills" else titulo
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{escapar(descripcion or 'Catálogo público de skills de la asociación — SKILLS_PARA_TODOS')}">
<title>{escapar(titulo)} · SKILLS_PARA_TODOS</title>
<link rel="stylesheet" href="{p}estilos.css">
</head>
<body>
<a class="saltar" href="#contenido">Saltar al contenido</a>
<header class="cabecera">
  <div class="marco">
    <a class="logo" href="{p}index.html">SKILLS<span class="logo-sep">/</span>PARA<span class="logo-sep">/</span>TODOS</a>
    <nav class="nav">
      <a href="{p}index.html#catalogo">Catálogo</a>
      <a href="{p}herramientas.html">Herramientas</a>
      <a href="{p}pipelines.html">Pipelines</a>
      <a href="{p}proyectos.html">Proyectos</a>
      <a href="{p}indice.html">Índice</a>
      <a href="{p}oficios.html">Oficios</a>
      <a href="{p}gobernanza.html">Gobernanza</a>
      <a href="{p}como-funciona.html">Cómo funciona</a>
      <a href="{p}favoritos.html" class="nav-favoritos" title="Tus favoritos">★</a>
      <a href="{p}index.html#catalogo" class="lupa" title="Buscar">🔍</a>
      <a class="nav-ext" href="{GITHUB}" rel="noopener">GitHub ↗</a>
    </nav>
  </div>
</header>
<main id="contenido" class="marco">
{cuerpo}
</main>
<footer class="pie">
  <div class="marco">
    <p><strong>SKILLS_PARA_TODOS</strong> — catálogo de skills de la asociación.</p>
    <p class="mono">[EN] Central reusable-skills catalog for AI coding agents. Generated from <code>registry.json</code> on {date.today().isoformat()}.</p>
    <p><a href="{GITHUB}" rel="noopener">Repositorio en GitHub</a> · <a href="{p}gobernanza.html#seguridad">Política de seguridad</a></p>
  </div>
</footer>
<script src="{p}buscar.js" defer></script>
<script src="{p}pestanas.js" defer></script>
<script src="{p}favoritos.js" defer></script>
<script src="{p}directorio.js" defer></script>
<script src="{p}animar.js" defer></script>
</body>
</html>"""


def badge_estado(estado: str) -> str:
    return f'<span class="badge estado-{escapar(estado)}">{escapar(estado)}</span>'


def usos_de(nombre: str) -> list[str]:
    return OBJETIVOS.get("mapa", {}).get(nombre, [])


def etiquetas_uso(nombre: str) -> str:
    usos = set(usos_de(nombre))
    return " · ".join(o["etiqueta"] for o in OBJETIVOS.get("objetivos", []) if o["id"] in usos)


def _card_skill(s: dict) -> str:
    return f"""<a class="tarjeta" href="skills/{escapar(s['name'])}/index.html"
     data-cat="{escapar(s['categoria'])}"
     data-usos="{escapar(' '.join(usos_de(s['name'])))}"
     data-busca="{escapar((s['name'] + ' ' + s['categoria'] + ' ' + s.get('resumen', '')).lower())}">
  <p class="tarjeta-cat mono">{escapar(CATEGORIAS.get(s['categoria'], s['categoria']))}</p>
  <h3>{escapar(s['name'])}</h3>
  <p class="tarjeta-desc">{escapar(s['resumen'])}</p>
  <p class="tarjeta-meta mono">v{escapar(s['version'])} {badge_estado(s['estado'])}</p>
</a>"""


def tarjeta_skill(s: dict) -> str:
    """Tarjeta de skill con estrella de favoritos (para el catálogo)."""
    fid = "skill:" + escapar(s['name'])
    return f"""<div class="celda" data-fav="{fid}">
  <button class="estrella" data-fav="{fid}" title="Añadir a favoritos" aria-label="Favorito">★</button>
  {_card_skill(s)}
</div>"""


# --------------------------------------------------------------------- catálogo

def cargar_catalogo() -> list[dict]:
    registro = json.loads(leer(REGISTRY))
    catalogo = []
    for entrada in registro["skills"]:
        ruta_md = RAIZ / entrada["ruta"] / "SKILL.md"
        if not ruta_md.exists():
            raise SystemExit(f"ERROR: la skill {entrada['name']} del registro no tiene SKILL.md en {entrada['ruta']}")
        meta, cuerpo = parsear_frontmatter(leer(ruta_md))
        es, en = limpiar_descripcion(meta.get("description", "") or entrada.get("description", ""))
        catalogo.append({
            "name": entrada["name"],
            "ruta": entrada["ruta"],
            "categoria": meta.get("categoria", entrada["categoria"]),
            "version": meta.get("version", entrada["version"]),
            "estado": meta.get("estado", entrada["estado"]),
            "desc_es": es,
            "desc_en": en,
            "cuerpo": cuerpo,
            "resumen": resumen(es),
        })
    return catalogo


# ------------------------------------------------------------------------ páginas

def pagina_index(cat: list[dict]) -> str:
    total = len(cat)
    por_cat: dict[str, list] = {}
    for s in cat:
        por_cat.setdefault(s["categoria"], []).append(s)
    chips = "".join(
        f'<button class="chip mono" data-filtro="{escapar(c)}">{escapar(CATEGORIAS.get(c, c))} <span>{len(v)}</span></button>'
        for c, v in sorted(por_cat.items(), key=lambda kv: -len(kv[1]))
    )
    tarjetas = "".join(tarjeta_skill(s) for s in cat)
    cuerpo = f"""
<section class="hero">
  <p class="mono etiqueta-seccion">01 · Qué es esto / What this is</p>
  <h1>El catálogo de skills de la asociación</h1>
  <p class="hero-sub">Rutas completas de trabajo para agentes de código — propuestas,
  despliegues, marketing, clonado de apps y más. Este catálogo se genera
  automáticamente desde <code>registry.json</code>: lo que ves es exactamente
  lo que hay en el repositorio.</p>
  <p class="hero-en">[EN] The association's reusable-skills catalog for AI coding agents — auto-generated from the repository manifest.</p>
  <div class="instalacion">
    <p class="mono etiqueta-seccion">Instalación en un proyecto</p>
    <pre><code>npx skills add LGP23/SKILLS_PARA_TODOS        # en el proyecto
npx skills add LGP23/SKILLS_PARA_TODOS -g    # global en la máquina</code></pre>
  </div>
  <div class="cifras">
    <div class="cifra"><span class="cifra-num">{total}</span><span class="mono">skills</span></div>
    <div class="cifra"><span class="cifra-num">{len(por_cat)}</span><span class="mono">categorías</span></div>
    <div class="cifra"><span class="cifra-num">3</span><span class="mono">pipelines</span></div>
  </div>
</section>

<section id="catalogo">
  <p class="mono etiqueta-seccion">02 · Catálogo / Catalog</p>
  <h2>Todas las skills</h2>
  <p>Busca por nombre o contenido, o filtra por categoría. Cada tarjeta lleva a
  su ficha completa: qué hace, versión, estado y cómo invocarla.</p>
  <div class="objetivos" id="objetivos" role="group" aria-label="¿Qué quieres conseguir?">
    <p class="mono etiqueta-seccion">¿Qué quieres conseguir?</p>
    <button class="objetivo activo" data-objetivo="todos">Todas</button>
    {"".join(f'<button class="objetivo" data-objetivo="{escapar(o["id"])}">{escapar(o["etiqueta"])}</button>' for o in OBJETIVOS.get("objetivos", []))}
  </div>
  <div class="controles">
    <input id="buscar" type="search" placeholder="Buscar skill… (una o varias palabras)" autocomplete="off" aria-label="Buscar skill">
    <div class="chips" id="chips" role="group" aria-label="Filtrar por categoría">
      <button class="chip mono activo" data-filtro="todas">Todas</button>
      {chips}
    </div>
  </div>
  <p class="mono" id="contador" aria-live="polite">{total} skills</p>
  <div class="grid" id="grid">{tarjetas}</div>
  <p id="sin-resultados" class="sin-resultados oculta">No hay coincidencias — prueba con menos palabras, cambia el objetivo o la categoría.</p>
</section>

<section>
  <p class="mono etiqueta-seccion">03 · Pipelines</p>
  <h2>Rutas completas, no skills sueltas</h2>
  <p>El <strong>orquestador</strong> encadena skills en procesos de principio a fin:
  <a href="pipelines.html">negocio-pyme</a> (de la primera reunión a la entrega),
  <a href="pipelines.html">marketing-universo</a> (diagnóstico → marca → plan →
  contenido → medición) y <a href="pipelines.html">clonado-app</a> (reconstruir
  una app existente).</p>
  <p><a class="boton" href="pipelines.html">Ver los pipelines paso a paso →</a></p>
</section>

<section>
  <p class="mono etiqueta-seccion">04 · Normas</p>
  <h2>Gobernanza y seguridad</h2>
  <p>Este catálogo tiene normas obligatorias: idioma (español primero + mini-EN),
  una skill un hogar, versionado semántico y un protocolo estricto contra
  información sensible — escaneado en el hook, el CI y esta misma web.</p>
  <p><a class="boton" href="gobernanza.html">Ver las normas →</a> <a class="boton secundario" href="como-funciona.html">Cómo funciona por dentro →</a></p>
</section>
"""
    return plantilla("Catálogo de skills", cuerpo, descripcion="Catálogo completo de skills de SKILLS_PARA_TODOS: buscar, filtrar por categoría y ver cada ficha.")


def pagina_skill(s: dict) -> str:
    disparadores_m = re.search(r"(?i)disparadores?\s*:\s*(.+)", s["cuerpo"], re.S)
    disparadores_html = ""
    disparadores_desc = ""
    m = re.search(r"(?i)(disparadores?|triggers?)\s*:\s*(.+)", s["desc_es"])
    if m:
        disparadores_desc = m.group(2)
    cuerpo = f"""
<p class="migas mono"><a href="../../index.html#catalogo">Catálogo</a> / {escapar(CATEGORIAS.get(s['categoria'], s['categoria']))} / {escapar(s['name'])}</p>
<section class="ficha-cabecera">
  <p class="mono etiqueta-seccion">{escapar(CATEGORIAS.get(s['categoria'], s['categoria']))}</p>
  <h1>{escapar(s['name'])}</h1>
  <p class="ficha-meta mono">versión v{escapar(s['version'])} · estado {badge_estado(s['estado'])} · <code>{escapar(s['ruta'] + '/SKILL.md')}</code></p>
  <p class="ficha-desc">{escapar(s['desc_es'])}</p>
  {f'<p class="hero-en">[EN] {escapar(s["desc_en"])}</p>' if s['desc_en'] else ''}
  {f'<p class="mono sirve-para">Sirve para: {escapar(etiquetas_uso(s["name"]))}</p>' if etiquetas_uso(s['name']) else ''}
  {f'<div class="disparadores"><p class="mono etiqueta-seccion">Cómo invocarla</p><p>{escapar(disparadores_desc or disparadores_m.group(1) if disparadores_m else "")}</p></div>' if (disparadores_desc or disparadores_m) else ''}
</section>
{DEMO_ORBES if s['name'] == 'thinking-orbs' else ''}
<section class="ficha-cuerpo">
  <p class="mono etiqueta-seccion">Ficha completa / Full spec</p>
  {md_render(s['cuerpo'], docs_map={k: f'../../gobernanza.html#{v}' for k, v in DOC_ANCLA.items()}, github_blob=GITHUB + "/blob/main/" + s["ruta"] + "/")}
</section>
<p class="volver mono"><a href="../../index.html#catalogo">← Volver al catálogo</a></p>
"""
    return plantilla(s["name"], cuerpo, profundo=True, descripcion=s["desc_es"][:150])


DEMO_ORBES = """
<section class="ficha-demo">
  <p class="mono etiqueta-seccion">Demo en vivo · los orbes funcionando</p>
  <p>La web misma lo demuestra: los orbes de la librería, dibujados aquí con
  canvas 2D — mismos dos tamaños afinados, tema automático y pausa cuando no
  se ven o se prefiere menos movimiento.</p>
  <div class="orbes-demo">
    <div class="orbe-caja">
      <canvas class="orbe" data-orbe="64" width="64" height="64" aria-hidden="true"></canvas>
      <p class="mono">64 · avatar</p>
    </div>
    <div class="orbe-caja">
      <canvas class="orbe" data-orbe="20" width="20" height="20" aria-hidden="true"></canvas>
      <p class="mono">20 · en línea</p>
    </div>
    <div class="orbe-estados" role="group" aria-label="Estado del agente">
      <button class="pestana activo" data-estado="working">working</button>
      <button class="pestana" data-estado="searching">searching</button>
      <button class="pestana" data-estado="composing">composing</button>
      <button class="pestana" data-estado="solving">solving</button>
      <button class="pestana" data-estado="shaping">shaping</button>
    </div>
    <p class="orbe-estado mono" aria-live="polite">working — el agente está trabajando</p>
  </div>
</section>
<script>
(function () {
  var lienzos = Array.prototype.slice.call(document.querySelectorAll("canvas.orbe"));
  if (!lienzos.length) return;
  var estados = { working: { v: 1.0, anillos: 2 }, searching: { v: 1.8, anillos: 3 },
    composing: { v: 0.7, anillos: 1 }, solving: { v: 1.3, anillos: 2 },
    shaping: { v: 1.1, anillos: 4 } };
  var estado = "working";
  var reducido = false;
  try { reducido = window.matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) {}
  var lienzo_visible = true;

  function Orbe(canvas) {
    var ctx = canvas.getContext("2d");
    var lado = parseInt(canvas.dataset.orbe, 10);
    var dpr = window.devicePixelRatio || 1;
    canvas.width = lado * dpr; canvas.height = lado * dpr;
    canvas.style.width = lado + "px"; canvas.style.height = lado + "px";
    ctx.scale(dpr, dpr);
    var t = 0;
    return {
      dibujar: function (color) {
        ctx.clearRect(0, 0, lado, lado);
        var conf = estados[estado] || estados.working;
        var centro = lado / 2;
        var anillos = conf.anillos;
        for (var a = 0; a < anillos; a++) {
          var radio = lado * (0.16 + 0.13 * a);
          var puntos = 9 - a * 2;
          var velocidad = conf.v * (a % 2 === 0 ? 1 : -0.6);
          var tam = Math.max(1, lado * (0.035 - a * 0.008));
          for (var i = 0; i < puntos; i++) {
            var angulo = t * velocidad + (i * Math.PI * 2) / puntos + a;
            var brillo = 0.35 + 0.65 * (0.5 + 0.5 * Math.sin(t * conf.v * 2 + i * 1.7 + a * 2.1));
            ctx.beginPath();
            ctx.arc(centro + Math.cos(angulo) * radio, centro + Math.sin(angulo) * radio,
                    tam * (0.6 + 0.4 * brillo), 0, Math.PI * 2);
            ctx.fillStyle = color;
            ctx.globalAlpha = brillo;
            ctx.fill();
          }
        }
        ctx.globalAlpha = 1;
      },
      tick: function () { t += 0.016; },
      lienzo: canvas,
    };
  }
  var orbes = lienzos.map(Orbe);
  var visibles = lienzos.map(function () { return true; });
  if ("IntersectionObserver" in window) {
    var obs = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (e) {
        var i = lienzos.indexOf(e.target);
        if (i !== -1) visibles[i] = e.isIntersecting;
      });
    }, { threshold: 0.01 });
    lienzos.forEach(function (c) { obs.observe(c); });
  }
  function color() {
    var oscuro = false;
    try { oscuro = window.matchMedia("(prefers-color-scheme: dark)").matches; } catch (e) {}
    return oscuro ? "#F7F3EA" : "#1C1A15";
  }
  var cuadro = 0;
  function animar() {
    cuadro++;
    var alguien = visibles.some(function (v) { return v; });
    if (alguien) orbes.forEach(function (o) { o.dibujar(color()); });
    orbes.forEach(function (o) { o.tick(); });
    requestAnimationFrame(animar);
  }
  if (reducido) {
    orbes.forEach(function (o) { o.dibujar(color()); }); // un solo cuadro estático
  } else {
    animar();
  }
  var botones = document.querySelectorAll("[data-estado]");
  var etiqueta = document.querySelector(".orbe-estado");
  var textos = { working: "el agente está trabajando", searching: "buscando en el catálogo",
    composing: "redactando la respuesta", solving: "resolviendo el problema",
    shaping: "dando forma al resultado" };
  botones.forEach(function (b) {
    b.addEventListener("click", function () {
      estado = b.dataset.estado;
      botones.forEach(function (o) { o.classList.toggle("activo", o === b); });
      if (etiqueta) etiqueta.textContent = estado + " — " + (textos[estado] || "");
      if (reducido) orbes.forEach(function (o) { o.dibujar(color()); });
    });
  });
})();
</script>
"""


def pagina_pipelines() -> str:
    bloques = []
    fichas_nav = []
    for idx, ruta in enumerate(sorted(PIPELINES.glob("*.json"))):
        p = json.loads(leer(ruta))
        nombre = p.get("nombre", ruta.stem)
        identificador = "pipeline-" + escapar(nombre)
        activo = " activo" if idx == 0 else ""
        fichas_nav.append(f'<button class="pestana{activo}" data-panel="{identificador}">{escapar(nombre)}</button>')
        desc = p.get("descripcion", {})
        eslabones = p.get("eslabones", p.get("pasos", []))
        disparadores = "".join(f'<span class="chip mono">{escapar(d)}</span>' for d in p.get("disparadores", []))
        pasos = []
        for e in eslabones:
            skill = escapar(e.get("skill", ""))
            opcional = " · opcional" if e.get("opcional") else ""
            pasos.append(f"""<li class="eslabon">
  <span class="paso-num mono">{escapar(f"{e.get('paso', '?'):02d}")}</span>
  <div>
    <p class="paso-skill"><a href="skills/{skill}/index.html">{skill}</a><span class="mono paso-opcional">{escapar(opcional)}</span></p>
    <p class="paso-io"><span class="mono">entrada</span> {escapar(e.get('entrada', '—'))}</p>
    <p class="paso-io"><span class="mono">salida</span> {escapar(e.get('salida', '—'))}</p>
  </div>
</li>""")
        visible = "" if idx == 0 else " oculto"
        bloques.append(f"""
<article class="pipeline panel{visible}" id="{identificador}" data-panel="{identificador}">
  <h2>{escapar(nombre)}</h2>
  <p>{escapar(desc.get('ES', ''))}</p>
  <p class="hero-en">[EN] {escapar(desc.get('EN', ''))}</p>
  <div class="chips">{disparadores}</div>
  <p class="mono etiqueta-seccion">Eslabones de la cadena</p>
  <ol class="cadena">{''.join(pasos)}</ol>
</article>""")
    cuerpo = f"""
<section class="sin-margen">
  <p class="mono etiqueta-seccion">01 · Pipelines</p>
  <h1>Rutas completas de trabajo</h1>
  <p>Un pipeline es una cadena de skills donde cada eslabón deja su salida escrita
  en el proyecto y el siguiente la lee. El <a href="skills/orquestador/index.html">orquestador</a>
  lee la petición, consulta <code>registry.json</code> y activa el primer eslabón
  no completado. Nunca salta pasos ni repite pasos ya hechos.</p>
  <p class="hero-en">[EN] A pipeline is a chain of skills where each link writes its output and the next one reads it. The router picks the right chain and resumes where it left off.</p>
  <nav class="pestanas" id="pestanas-pipelines" aria-label="Pipelines">{''.join(fichas_nav)}</nav>
</section>
{''.join(bloques)}
"""
    return plantilla("Pipelines", cuerpo, descripcion="Pipelines del orquestador: negocio-pyme, marketing-universo, clonado-app y las rutinas de redes, trading y mantenimiento — una pestaña por pipeline.")


def pagina_gobernanza() -> str:
    secciones = []
    pills = "".join(
        f'<a class="chip mono" href="#{DOC_ANCLA[d]}">{escapar(d)}</a>' for d in DOCS
    )
    for doc in DOCS:
        texto = leer(RAIZ / doc)
        cuerpo_md = texto
        if texto.startswith("---"):  # quitar frontmatter si lo hay
            fin = texto.find("\n---", 3)
            if fin != -1:
                cuerpo_md = texto[fin + 4:]
        secciones.append(f"""
<article class="doc" id="{DOC_ANCLA[doc]}">
  <h2>{escapar(doc)}</h2>
  {md_render(cuerpo_md, docs_map={k: f'#{v}' for k, v in DOC_ANCLA.items()}, github_blob=GITHUB + "/blob/main/")}
</article>""")
    cuerpo = f"""
<section>
  <p class="mono etiqueta-seccion">01 · Gobernanza</p>
  <h1>Las normas del repositorio</h1>
  <p>Los documentos obligatorios que gobiernan este catálogo, tal como están
  en el repo. Incluyen el protocolo anti-fugas y la política de seguridad.</p>
  <div class="chips">{pills}</div>
</section>
{''.join(secciones)}
"""
    return plantilla("Gobernanza", cuerpo, descripcion="Normas obligatorias del repositorio: idioma, gobernanza, reglas para agentes y política de seguridad.")


def pagina_proyectos() -> str:
    proyectos = json.loads(leer(WEB / "proyectos.json"))["proyectos"]
    tarjetas = "".join(f"""<a class="tarjeta tarjeta-repo" href="{escapar(p['url'])}" rel="noopener">
  <p class="tarjeta-cat mono">{escapar(p['tipo'])}</p>
  <h3>{escapar(p['nombre'])}</h3>
  <p class="tarjeta-desc">{escapar(p['descripcion'])}</p>
  <p class="tarjeta-meta mono">Ver en GitHub ↗</p>
</a>""" for p in proyectos)
    cuerpo = f"""
<section>
  <p class="mono etiqueta-seccion">01 · Proyectos</p>
  <h1>Los proyectos de la asociación en GitHub</h1>
  <p>Todos los repositorios públicos de la asociación: el catálogo de skills y los
  proyectos de cliente e integraciones. Esta página se genera desde una lista curada
  (<code>web/proyectos.json</code>) — nada aparece aquí sin pasar por revisión.</p>
  <p class="hero-en">[EN] All public GitHub repos of the association, generated from a curated list.</p>
</section>
<section>
  <div class="grid">{tarjetas}</div>
</section>
"""
    return plantilla("Proyectos", cuerpo, descripcion="Repositorios públicos de la asociación en GitHub.")


def _card_tool(h: dict) -> str:
    """Artículo de herramienta del directorio (sin envoltorio ni estrella)."""
    tipos = {t["id"]: t for t in DIRECTORIO.get("tipos_gratis", [])}
    tipo = tipos.get(h.get("tipo_gratis", ""), {})
    icono = h.get("icono", "")
    inicial = escapar(h["nombre"][0].upper())
    img = (f'<img class="tool-icono" alt="" loading="lazy" '
           f'src="https://cdn.jsdelivr.net/npm/simple-icons@v13/icons/{escapar(icono)}.svg" '
           f'onerror="this.style.display=\'none\';this.nextElementSibling.style.display=\'flex\'">'
           if icono else '<span class="tool-icono tool-icono-vacio"></span>')
    fallback = f'<span class="tool-fallback" style="display:none">{inicial}</span>'
    badges = f'<span class="badge tipo {tipo.get("clase", "")}">{escapar(tipo.get("etiqueta", ""))}</span>'
    if h.get("recomendada"):
        badges += '<span class="badge recomendada">Recomendada</span>'
    sectores = " ".join(h.get("sectores", []))
    plat = " · ".join(h.get("plataforma", []))
    sustituye = f'<p class="tarjeta-sustituye mono">Reemplaza a: {escapar(h["sustituye_a"])}</p>' if h.get("sustituye_a") else ""
    limitaciones = f'<p class="tarjeta-limitaciones">{escapar(h["limitaciones"])}</p>' if h.get("limitaciones") else ""
    auditoria = (f'<a class="tarjeta-auditoria mono" href="{escapar(h["auditada"])}">Informe de auditoría ↗</a>'
                 if h.get("auditada") else "")
    return f"""<article class="tarjeta tarjeta-tool" data-tipo="{escapar(h.get('tipo_gratis', ''))}"
     data-sector="{escapar(sectores)}"
     data-nombre="{escapar(h['nombre'].lower())}">
    <div class="tool-cabecera">{img}{fallback}{badges}</div>
    <h3>{escapar(h['nombre'])}</h3>
    <p class="tarjeta-desc">{escapar(h['descripcion'])}</p>
    {sustituye}
    {limitaciones}
    {f'<p class="tarjeta-meta mono">{escapar(plat)}</p>' if plat else ''}
    <p class="tarjeta-pie">
      <a class="visitar mono" href="{escapar(h['url'])}" rel="noopener" target="_blank">Visitar sitio ↗</a>
      {auditoria}
    </p>
</article>"""


def tarjeta_herramienta(h: dict, favorito: bool = False) -> str:
    """Tarjeta de herramienta con estrella de favoritos."""
    fid = "tool:" + escapar(h['nombre'])
    activa = " activo" if favorito else ""
    return f"""<div class="celda" data-fav="{fid}">
  <button class="estrella{activa}" data-fav="{fid}" title="Añadir a favoritos" aria-label="Favorito">★</button>
  {_card_tool(h)}
</div>"""


def pagina_herramientas() -> str:
    herramientas = DIRECTORIO.get("herramientas", [])
    tipos = DIRECTORIO.get("tipos_gratis", [])
    sectores = DIRECTORIO.get("sectores", [])
    chips_tipo = '<button class="chip mono activo" data-filtro-tipo="todos">Todas</button>' + "".join(
        f'<button class="chip mono" data-filtro-tipo="{escapar(t["id"])}">{escapar(t["etiqueta"])}</button>'
        for t in tipos)
    chips_sector = '<button class="chip mono activo" data-filtro-sector="todas">Todos</button>' + "".join(
        f'<button class="chip mono" data-filtro-sector="{escapar(s["id"])}">{escapar(s["etiqueta"])}</button>'
        for s in sectores)
    tarjetas = "".join(tarjeta_herramienta(h) for h in herramientas)
    cuerpo = f"""
<section>
  <p class="mono etiqueta-seccion">01 · Herramientas</p>
  <h1>Herramientas gratuitas para pymes</h1>
  <p>Curadas y redactadas por la asociación: cada entrada está auditada o lleva su
  estado honesto, con las <strong>limitaciones a la vista</strong> y a qué software de
  pago sustituye. Empieza por las de código abierto si quieres control total.</p>
  <p class="hero-en">[EN] Free tools for SMEs, curated and audited by the association.</p>
  <p class="mono">Fuentes de descubrimiento citadas por entrada. Las herramientas de pago se auditan antes de entrar.</p>
</section>
<section>
  <p class="mono etiqueta-seccion">02 · {len(herramientas)} herramientas</p>
  <div class="controles">
    <input id="buscar-herramienta" type="search" placeholder="Buscar herramienta…" autocomplete="off" aria-label="Buscar herramienta">
    <p class="mono etiqueta-seccion" style="border:none;padding:0;margin:10px 0 4px">Tipo de gratis</p>
    <div class="chips" id="chips-tipo" role="group" aria-label="Filtrar por tipo">{chips_tipo}</div>
    <p class="mono etiqueta-seccion" style="border:none;padding:0;margin:10px 0 4px">Sector</p>
    <div class="chips" id="chips-sector" role="group" aria-label="Filtrar por sector">{chips_sector}</div>
    <p class="mono etiqueta-seccion" style="border:none;padding:0;margin:10px 0 4px">Ordenar</p>
    <div class="chips" id="chips-orden" role="group" aria-label="Ordenar">
      <button class="chip mono activo" data-orden="az">A-Z</button>
      <button class="chip mono" data-orden="rec">Recomendadas primero</button>
    </div>
  </div>
  <p class="mono" id="contador-herramientas" aria-live="polite">{len(herramientas)} herramientas</p>
  <p id="sin-herramientas" class="sin-resultados oculta">No hay coincidencias — prueba con menos filtros.</p>
  <div class="grid" id="grid-herramientas">{tarjetas}</div>
</section>
"""
    return plantilla("Herramientas", cuerpo, descripcion="Directorio propio de herramientas gratuitas para pymes, auditadas y con sus limitaciones a la vista.")


def pagina_categorias() -> str:
    por_balda: dict[str, list] = {}
    for s in cargar_catalogo():
        por_balda.setdefault(s["categoria"], []).append(s)
    tarjetas_balda = "".join(
        f'<a class="tarjeta" href="index.html?cat={escapar(c)}">'
        f'<p class="tarjeta-cat mono">Skills</p><h3>{escapar(CATEGORIAS.get(c, c))}</h3>'
        f'<p class="tarjeta-desc">{len(v)} procedimientos y referencias de esta balda.</p></a>'
        for c, v in sorted(por_balda.items(), key=lambda kv: -len(kv[1])))
    tarjetas_sector = "".join(
        f'<a class="tarjeta" href="herramientas.html?sector={escapar(s["id"])}">'
        f'<p class="tarjeta-cat mono">Herramientas</p><h3>{escapar(s["etiqueta"])}</h3>'
        f'<p class="tarjeta-desc">Herramientas gratuitas para este tipo de negocio.</p></a>'
        for s in DIRECTORIO.get("sectores", []))
    cuerpo = f"""
<section>
  <p class="mono etiqueta-seccion">01 · Categorías</p>
  <h1>Categorías</h1>
  <p>Todo el pañol organizado: las baldas de skills y los sectores de herramientas.</p>
</section>
<section>
  <p class="mono etiqueta-seccion">Baldas de skills</p>
  <div class="grid">{tarjetas_balda}</div>
</section>
<section>
  <p class="mono etiqueta-seccion">Sectores de herramientas</p>
  <div class="grid">{tarjetas_sector}</div>
</section>
"""
    return plantilla("Categorías", cuerpo, descripcion="Categorías del catálogo y del directorio de herramientas.")


def pagina_indice() -> str:
    por_balda: dict[str, list] = {}
    for s in cargar_catalogo():
        por_balda.setdefault(s["categoria"], []).append(s)
    columnas_skills = "".join(
        f"""<div class="col-indice">
  <p class="mono etiqueta-seccion">{escapar(CATEGORIAS.get(c, c))}</p>
  <ul>{''.join(f'<li><a href="skills/{escapar(s["name"])}/index.html">{escapar(s["name"])}</a></li>' for s in sorted(v, key=lambda x: x['name']))}</ul>
</div>""" for c, v in sorted(por_balda.items()))
    herramientas = sorted(DIRECTORIO.get("herramientas", []), key=lambda h: h["nombre"].lower())
    col_herramientas = f"""<div class="col-indice">
  <p class="mono etiqueta-seccion">Herramientas</p>
  <ul>{''.join(f'<li><a href="herramientas.html">{escapar(h["nombre"])}</a></li>' for h in herramientas)}</ul>
</div>"""
    cuerpo = f"""
<section>
  <p class="mono etiqueta-seccion">01 · Índice</p>
  <h1>Índice completo</h1>
  <p>Todo el catálogo y el directorio en una página, en columnas.</p>
</section>
<div class="grid-indice">{columnas_skills}{col_herramientas}</div>
"""
    return plantilla("Índice", cuerpo, descripcion="Índice completo de skills y herramientas.")


def pagina_oficios() -> str:
    oficios = [
        ("Emprendedor / Gestor", "gestion", "preparar-propuestas", "Del plan de negocio a las herramientas de gestión: CRM, facturación, tareas y nube propia."),
        ("Hostelería y comercio", "hosteleria", "hacer-marketing", "TPV, mensajería unificada, redes y lo que vende el día a día del local."),
        ("Diseño y marketing", "creativo", "hacer-marketing", "Imágenes, vídeo, audio y las herramientas de publicación del contenido."),
        ("Inversor / Trading", "tecnico", "analizar-mercados", "El arsenal completo: datos, backtesting, disciplina y diario de tesis."),
        ("Técnico IT", "tecnico", "proteger-el-proyecto", "Backups, escritorio remoto, contraseñas y la seguridad del equipo."),
        ("Buscando empleo", "gestion", "publicar-una-web", "Currículums, ofimática y organización para dar el salto profesional."),
    ]
    tarjetas = "".join(f"""<a class="tarjeta" href="index.html?objetivo={escapar(objetivo)}">
  <p class="tarjeta-cat mono">Oficio</p>
  <h3>{escapar(nombre)}</h3>
  <p class="tarjeta-desc">{escapar(desc)}</p>
  <p class="tarjeta-meta mono">→ ver skills y herramientas</p>
</a>
<a class="tarjeta" href="herramientas.html?sector={escapar(sector)}">
  <p class="tarjeta-cat mono">Herramientas del oficio</p>
  <h3>{escapar(nombre)}</h3>
  <p class="tarjeta-desc">Herramientas gratuitas de este oficio.</p>
</a>""" for nombre, sector, objetivo, desc in oficios)
    cuerpo = f"""
<section>
  <p class="mono etiqueta-seccion">01 · Oficios</p>
  <h1>¿Cuál es tu oficio?</h1>
  <p>Elige quién eres y te llevamos a las skills y herramientas de tu día a día.</p>
  <p class="hero-en">[EN] Pick your trade and we take you to your skills and tools.</p>
</section>
<section>
  <div class="grid">{tarjetas}</div>
</section>
"""
    return plantilla("Oficios", cuerpo, descripcion="Navegación por oficio: las skills y herramientas de cada profesión.")


def pagina_favoritos(cat: list[dict]) -> str:
    tarjetas_skills = "".join(f"""<div class="celda oculto" data-fav="skill:{escapar(s['name'])}">
  <button class="estrella activo" data-fav="skill:{escapar(s['name'])}" title="Quitar de favoritos" aria-label="Quitar favorito">★</button>
  {_card_skill(s)}
</div>""" for s in cat)
    tarjetas_tools = "".join(f"""<div class="celda oculto" data-fav="tool:{escapar(h['nombre'])}">
  <button class="estrella activo" data-fav="tool:{escapar(h['nombre'])}" title="Quitar de favoritos" aria-label="Quitar favorito">★</button>
  {_card_tool(h)}
</div>""" for h in DIRECTORIO.get("herramientas", []))
    cuerpo = f"""
<section>
  <p class="mono etiqueta-seccion">01 · Favoritos</p>
  <h1>Tus favoritos</h1>
  <p>Se guardan en este navegador, sin cuentas ni registro. Pulsa la estrella de
  cualquier tarjeta del catálogo o del directorio para añadirla aquí.</p>
  <p class="hero-en">[EN] Your favorites, stored in this browser — no accounts.</p>
</section>
<section>
  <p id="vacio-favoritos" class="sin-resultados">Aún no has marcado favoritos —
  pulsa la ★ en cualquier tarjeta del <a href="index.html#catalogo">catálogo</a> o
  del <a href="herramientas.html">directorio</a>.</p>
  <div class="grid" id="grid-favoritos">
  <p class="mono etiqueta-seccion">Skills favoritas</p>
  {tarjetas_skills}
  <p class="mono etiqueta-seccion">Herramientas favoritas</p>
  {tarjetas_tools}
  </div>
</section>
"""
    return plantilla("Favoritos", cuerpo, descripcion="Tus favoritos guardados en este navegador.")


def pagina_como_funciona(cat: list[dict]) -> str:
    por_cat: dict[str, list] = {}
    for s in cat:
        por_cat.setdefault(s["categoria"], []).append(s)
    arbol = "\n".join(
        f"│  ├── {c}/  ({len(v)} skills)" for c, v in sorted(por_cat.items())
    )
    cuerpo = f"""
<section>
  <p class="mono etiqueta-seccion">01 · Cómo funciona</p>
  <h1>El repo por dentro</h1>
  <p>Este catálogo no se edita a mano: se construye con tres piezas que se
  validan entre sí. Si una falla, el CI se pone rojo y nada se publica.</p>
</section>

<section>
  <h2>El ciclo completo</h2>
  <ol class="ciclo">
    <li><strong>Se edita</strong> un <code>SKILL.md</code> (o se añade uno nuevo desde la plantilla).</li>
    <li><strong>El validador</strong> (<code>tests/validar_skills.py</code>) comprueba forma, idioma y registro → regenera <code>registry.json</code>.</li>
    <li><strong>El escáner</strong> (<code>tests/escanear_sensibles.py</code>) busca información sensible en el árbol; el hook de pre-commit lo hace antes de cada commit.</li>
    <li><strong>El CI</strong> repite validación + escáner + gitleaks en cada push. Si algo falla, la web no se publica.</li>
    <li><strong>El generador</strong> (<code>web/generar_web.py</code>) lee la lista blanca y produce las páginas de esta web, que vuelve a escanear antes de publicarse.</li>
  </ol>
  <pre><code>skills/
{escapar(arbol)}
│
├── registry.json     ← manifiesto generado (la fuente que lees aquí)
├── tests/            ← validador + escáner de sensibles
└── web/generar_web.py ← genera esta web desde la lista blanca</code></pre>
</section>

<section>
  <h2>Las tres garantías de la web</h2>
  <ol class="ciclo">
    <li><strong>Lista blanca:</strong> el generador solo puede leer <code>registry.json</code>,
    los <code>SKILL.md</code>, los <code>pipelines/*.json</code> y los documentos de gobernanza.
    Cualquier otra carpeta del repo queda fuera por defecto.</li>
    <li><strong>Escáner anti-fuga:</strong> antes de escribir cada página, el mismo
    escáner del repo revisa el HTML. Un hallazgo de gravedad alta = error, no se publica.</li>
    <li><strong>Sin copia congelada:</strong> el HTML se genera en el CI y se publica;
    nunca se versiona. Lo que ves en la web es siempre el estado actual del repo.</li>
  </ol>
</section>

<section>
  <h2>Defensas contra envenenamiento</h2>
  <p>Como este catálogo se instala y se ejecuta en otras máquinas, está protegido
  como una cadena de suministro: <code>main</code> protegida (sin push directo ni
  force-push), ninguna PR externa se fusiona sin revisión humana (con la skill
  <code>auditoria-repo-github</code> como filtro), 2FA obligatoria y gitleaks
  escaneando cada push y el histórico completo.</p>
</section>

<section>
  <h2>Cómo instalar las skills</h2>
  <pre><code>npx skills add LGP23/SKILLS_PARA_TODOS        # en el proyecto
npx skills add LGP23/SKILLS_PARA_TODOS -g    # global en la máquina</code></pre>
  <p>Los agentes (OpenCode, Claude Code, Codex…) detectan las skills por el
  frontmatter de cada <code>SKILL.md</code> y las cargan solo cuando encajan con la tarea.</p>
</section>
"""
    return plantilla("Cómo funciona", cuerpo, descripcion="Cómo está construido el repositorio: validador, registro, escáner de seguridad y generador de la web.")


# -------------------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description="Genera la web-catálogo en web/dist/")
    ap.add_argument("--sin-escanear", action="store_true", help="no ejecutar el escáner al final (solo desarrollo)")
    args = ap.parse_args()

    cat = cargar_catalogo()
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)

    paginas = {
        "index.html": pagina_index(cat),
        "herramientas.html": pagina_herramientas(),
        "categorias.html": pagina_categorias(),
        "indice.html": pagina_indice(),
        "oficios.html": pagina_oficios(),
        "favoritos.html": pagina_favoritos(cat),
        "pipelines.html": pagina_pipelines(),
        "proyectos.html": pagina_proyectos(),
        "gobernanza.html": pagina_gobernanza(),
        "como-funciona.html": pagina_como_funciona(cat),
    }
    for s in cat:
        carpeta = DIST / "skills" / s["name"]
        carpeta.mkdir(parents=True)
        paginas[str(carpeta / "index.html")] = pagina_skill(s)

    for ruta_rel, contenido in paginas.items():
        ruta = DIST / ruta_rel if isinstance(ruta_rel, str) and not ruta_rel.startswith(str(DIST)) else Path(ruta_rel)
        ruta.write_text(contenido, encoding="utf-8")

    shutil.copy(WEB / "estilos.css", DIST / "estilos.css")
    shutil.copy(WEB / "buscar.js", DIST / "buscar.js")
    shutil.copy(WEB / "pestanas.js", DIST / "pestanas.js")
    shutil.copy(WEB / "favoritos.js", DIST / "favoritos.js")
    shutil.copy(WEB / "directorio.js", DIST / "directorio.js")
    shutil.copy(WEB / "animar.js", DIST / "animar.js")

    print(f"OK: {len(paginas)} páginas escritas en web/dist/")
    if args.sin_escanear:
        print("Aviso: --sin-escanear activo, no se ha revisado la salida.")
        return
    resultado = subprocess.run(
        [sys.executable, str(RAIZ / "tests" / "escanear_sensibles.py"), "--dist", str(DIST)]
    )
    if resultado.returncode != 0:
        raise SystemExit("ERROR: la web generada lleva información sensible. No se publica.")
    print("OK: escáner de la web en verde.")


if __name__ == "__main__":
    main()
