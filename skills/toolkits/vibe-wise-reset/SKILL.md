---
name: vibe-wise-reset
version: 0.1.0
estado: beta
categoria: toolkits
description: |
  [ES] Ficha de referencia de la skill externa vibe-wise-reset (VibeWise): reinicia con
  seguridad las notas de aprendizaje de VibeWise, con previsualización, confirmación
  explícita y copia de respaldo. Solo cuando el usuario lo pide de forma explícita
  (/vibe-wise-reset). Nota de gobernanza: en este catálogo la vía gobernada es la skill
  nativa `aprendizaje-vibewise` (desarrollo/), que gestiona el modo completo. Disparadores:
  /vibe-wise-reset, reiniciar notas de aprendizaje de VibeWise.
  [EN] Reference sheet for the external vibe-wise-reset skill (VibeWise): safely reset
  VibeWise learning notes with preview, explicit confirmation and backup. Only on
  explicit request. Governed path: native skill `aprendizaje-vibewise`. Triggers:
  /vibe-wise-reset.
---

# vibe-wise-reset — reinicio seguro de las notas de aprendizaje (referencia externa)

## Cómo invocarla

- **Vía gobernada (recomendada)**: usa la skill nativa `aprendizaje-vibewise` —
  "reinicia las notas de aprendizaje del proyecto" y pide explícitamente el reset.
- Vía directa (original): `/vibe-wise-reset`. La skill externa vive en la máquina
  global (`~\.config\opencode\skills\vibe-wise-reset`).

## Qué es y qué resuelve

El reset de las notas de aprendizaje de VibeWise con las tres garantías del original:
previsualización de lo que se borrará, confirmación explícita del usuario y copia de
respaldo antes de tocar nada. Nunca borra código fuente, historial de git,
dependencias ni otros proyectos.

## Cuándo usar y cuándo no

- Usar: cuando las notas de aprendizaje de un proyecto están corrompidas o
  contaminadas con decisiones obsoletas, SIEMPRE con petición explícita del usuario.
- No usar: jamás por iniciativa del agente — un reset borra el aprendizaje acumulado.

## Qué entrega

Notas de aprendizaje reiniciadas con respaldo previo, y el proyecto listo para
empezar a aprender de nuevo.

## Origen y licencia

- Origen: VibeWise (skill externa oficial). Integración gobernada: skill nativa
  `aprendizaje-vibewise`. Ficha de SKILLS_PARA_TODOS.
- Auditoría de seguridad: hecha por la integración gobernada (references/).
