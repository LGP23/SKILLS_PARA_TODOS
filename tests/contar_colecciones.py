# -*- coding: utf-8 -*-
"""Cuenta las skills sin ficha del proyecto agrupadas por colección."""
from pathlib import Path

repo = {p.parent.name for p in Path("skills").glob("*/*/SKILL.md")}
todo = {p.parent.name for p in Path(".opencode/skills").glob("*/SKILL.md")}
fuera = sorted(todo - repo)

grupos = {
    "coleccion-3d-web": ["3d-", "webgl", "threejs", "-vfx", "water-crystal", "falling-leaves",
                          "gooey", "globe-", "matterjs", "cobejs", "vantajs", "unicorn-studio",
                          "shaders-", "pointer-trail", "ambient-section", "dither-", "atmosphere-",
                          "background-grid", "corner-lasers", "paper-cinder", "fire-paper",
                          "mesh-gradient", "orbital", "lens"],
    "coleccion-juegos-web": ["build-game", "design-game", "game-dev", "ship-web-games",
                              "test-playable", "tune-enemy", "implement-fog", "create-game-vfx",
                              "author-game", "optimize-threejs-games", "build-isometric",
                              "build-mobile-threejs", "build-rigged", "build-hybrid",
                              "build-threejs", "build-wireframe", "build-vesperfall", "build-awwwards"],
    "coleccion-ilustracion-svg": ["illustration-"],
    "coleccion-sistemas-diseno-web": ["-minimal", "-layout", "design-systems", "agency-grid",
                                       "editorial-", "light-mode", "dark-glass", "dark-blue",
                                       "blue-cloudy", "blue-laser", "bright-green", "funky-purple",
                                       "tech-green", "high-contrast", "skeuomorphic", "framed-",
                                       "nested-container", "book-serif", "documentary-brutalist",
                                       "operational-enterprise", "orange-clean", "glass-dark",
                                       "clean-minimal", "dither-laser", "mesh-gradient-dark",
                                       "split-layout", "image-first", "technical-wireframe",
                                       "corner-diagonals", "container-lines", "number-details",
                                       "beautiful-shadows", "beam-glow", "marquee-loop",
                                       "progressive-blur", "css-", "masked-reveal", "staggered",
                                       "scroll-", "reveal-hover", "liquid-metal", "thinking-orbs"],
    "coleccion-flujo-agentes": ["workflow-", "iterate-until", "audit-", "socratic-tutor",
                                 "performance", "agent-", "browser-video", "stitched-full-page",
                                 "publish-project", "article-prompts", "html-to-interaction",
                                 "daily-ui", "url-to-motion", "video-to-superprompt",
                                 "codex-gpt-image", "web-technique", "design-first-ui",
                                 "solar-duotone", "aura-asset", "x-bookmark", "write-like",
                                 "watch"],
}
contados = set()
resumen = {}
for nombre, prefijos in grupos.items():
    miembros = [n for n in fuera if any(n.startswith(p) or p in n for p in prefijos) and n not in contados]
    contados.update(miembros)
    resumen[nombre] = miembros
resto = [n for n in fuera if n not in contados]
for k, v in resumen.items():
    print(f"{k}: {len(v)}")
print("sin clasificar:", len(resto))
print(", ".join(resto))
