---
name: vibe-wise-learn
version: 0.1.0
estado: beta
categoria: toolkits
description: |
  [ES] Ficha de referencia de la skill externa vibe-wise-learn (VibeWise): desarrollo
  de software orientado a aprendizaje con puntos de control de Build, Diseño e
  Implementación. Nota de gobernanza: en este catálogo la integración gobernada de
  VibeWise para OpenCode es la skill nativa `aprendizaje-vibewise` (desarrollo/), que
  instala, activa y gobierna este modo con commit upstream anclado — usa esa primero.
  Disparadores: iniciar el modo aprendizaje de VibeWise, reanudar notas de aprendizaje,
  /vibe-wise-learn.
  [EN] Reference sheet for the external vibe-wise-learn skill (VibeWise): learning-first
  development with Build, Design and Implementation checkpoints. Governed integration
  lives in the native skill `aprendizaje-vibewise` — use that first. Triggers:
  /vibe-wise-learn, learning mode.
---

# vibe-wise-learn — modo aprendizaje de VibeWise (referencia externa)

## Cómo invocarla

- **Vía gobernada (recomendada)**: usa la skill nativa `aprendizaje-vibewise` — dilo
  así: "activa el modo aprendizaje de VibeWise", "empieza el aprendizaje de este
  proyecto".
- Vía directa (original): `/vibe-wise-learn`, o "inicia/resume VibeWise learning
  mode". La skill externa vive en la máquina global
  (`~\.config\opencode\skills\vibe-wise-learn`).

## Qué es y qué resuelve

El motor original de VibeWise: desarrollo con aprendizaje primero — el agente presenta
puntos de control de diseño antes de escribir código y guarda notas de aprendizaje por
proyecto (perfil, progreso y mapa del proyecto).

## Cuándo usar y cuándo no

- Usar la GOBERNADA (`aprendizaje-vibewise`): en cualquier proyecto de la asociación —
  ancla el commit upstream y pasa la auditoría del repo.
- La externa directa: solo para leer su comportamiento o depurar la integración.

## Qué entrega

Proyecto con modo aprendizaje activo, checkpoints de diseño y notas que persisten
entre sesiones.

## Origen y licencia

- Origen: VibeWise (skill externa oficial). Integración gobernada: skill nativa
  `aprendizaje-vibewise` con commit upstream anclado. Ficha de SKILLS_PARA_TODOS.
- Auditoría de seguridad: hecha por la integración gobernada (references/).
