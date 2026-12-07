---
name: coleccion-juegos-web
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de referencia de una COLECCIÓN externa de ≈21 skills de desarrollo de
  juegos para web (Three.js): combate y enemigos (design-action-combat,
  tune-enemy-ai, game-dev-combat-animation...), niveles y encuentros, audio, cámaras,
  VFX, inventarios, changelogs, testeo y despliegue (ship-web-games,
  test-playable-web-games). Origen: colecciones públicas de terceros. Usar cuando un
  proyecto pida un juego o demo jugable en el navegador. Disparadores: juego web,
  demo jugable, combate, enemigos, nivel.
  [EN] Reference sheet for an external collection of ≈21 web game dev skills
  (Three.js): combat, enemies, levels, audio, cameras, testing, shipping. Triggers:
  web game, playable demo.
---

# coleccion-juegos-web — juegos en el navegador (índice de colección externa)

## Cómo invocarla

- Dilo: "monta una demo jugable de la marca", "juego web para la campaña", "combate
  contra enemigos en el navegador". El agente encadena las skills de la colección
  (cámara → niveles → combate → test → publicación).
- EN: "build a playable web demo", "browser game".
- Instalación: colección instalada en el proyecto (`.opencode/skills/build-game-*`,
  `design-game-*`, `ship-web-games`, `test-playable-web-games`...).

## Qué incluye (≈21 skills)

Sistemas de juego (build-game-audio/camera/changelog/inventory/map-editor/monster,
build-threejs-enemy-systems, build-interactive-particle-trail, implement-fog-of-war,
create-game-vfx, author-game-levels, design-action-combat, design-game-encounters,
game-dev-combat-animation, game-dev-combat-skill-polish, tune-enemy-ai), producción
(build-isometric-arpg, build-mobile-threejs-games, build-rigged-game-assets,
build-hybrid-game-assets, build-vesperfall-review-assets, build-wireframe-scan-reveal,
optimize-threejs-games) y ciclo final (ship-web-games, test-playable-web-games).

## Cuándo usar y cuándo no

- Usar: demos jugables de marca, gamificación de campañas, juegos educativos de
  cliente.
- No usar: como primer proyecto con un cliente sin presupuesto de mantenimiento — un
  juego vivo exige iteration constante.

## Origen y licencia

- Colecciones públicas de terceros; sin licencia declarada por skill — auditar antes
  de redistribuir. Índice de SKILLS_PARA_TODOS. Auditoría global: pendiente.
