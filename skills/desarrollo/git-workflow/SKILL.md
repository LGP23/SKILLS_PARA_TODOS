---
name: git-workflow
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa git-workflow (origen: ECC, MIT): patrones
  de trabajo con Git — estrategias de ramas, convenciones de commits, historia limpia y
  legible, ordenar commits locales antes de fusionar, merge vs rebase, resolución de
  conflictos y colaboración en equipos de cualquier tamaño. Usar al elegir estrategia de
  ramas, escribir convenciones de commits o limpiar historia antes de un pull request.
  Disparadores: git workflow, estrategia de ramas, convención de commits, merge o
  rebase, conflictos.
  [EN] Reference sheet for the external git-workflow skill (origin: ECC, MIT): Git
  workflow patterns — branching strategies, commit conventions, clean history, tidying
  local commits, merge vs rebase, conflict resolution. Triggers: branching strategy,
  commit conventions, merge or rebase, conflicts.
---

# git-workflow — Git sin sustos en equipo (referencia externa)

## Cómo invocarla

- Dilo: "¿usamos merge o rebase aquí?", "ordéname estos commits antes del PR",
  "resuelve este conflicto", "define la convención de commits del proyecto".
- EN: "merge or rebase?", "tidy my commits before the PR", "resolve this conflict".
- Instalación: ya está en la máquina global (`~\.config\opencode\skills\git-workflow`).

## Qué es y qué resuelve

Decisiones de Git tomadas con criterio: qué estrategia de ramas encaja con el tamaño
del equipo, cómo escribir commits legibles, cómo ordenar la historia local antes de
fusionar, cuándo merge y cuándo rebase, y cómo salir de un conflicto sin romper nada.

## Cuándo usar y cuándo no

- Usar: en el flujo que ahora mismo exige este repo (rama → PR → fusión) y en los
  proyectos de cliente con más de una persona tocando código.
- No usar: para forzar rebase en ramas compartidas (peligro conocido) — la propia
  skill lo prohíbe.

## Qué entrega

Convención escrita del proyecto, commits ordenados y un PR limpio listo para revisión.

## Origen y licencia

- Origen: colección ECC (affaan-m/ECC), licencia MIT. Ficha de SKILLS_PARA_TODOS.
- Auditoría de seguridad: pendiente de revisión completa.
