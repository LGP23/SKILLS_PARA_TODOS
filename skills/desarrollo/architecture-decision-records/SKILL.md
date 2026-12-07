---
name: architecture-decision-records
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa architecture-decision-records (origen:
  ECC, MIT): captura las decisiones de arquitectura como fichas numeradas en
  docs/adr/ con contexto, alternativas consideradas, consecuencias y un índice README.
  Usar cuando se dice "registra esta decisión", se elige entre frameworks o bases de
  datos, o se pregunta por qué el proyecto está construido así. Disparadores: registrar
  decisión, ADR, por qué elegimos X, alternativas consideradas.
  [EN] Reference sheet for the external architecture-decision-records skill (origin:
  ECC, MIT): capture architecture decisions as numbered ADR files in docs/adr/ with
  context, alternatives, consequences and an index. Triggers: record decision, ADR,
  why we chose X.
---

# architecture-decision-records — decisiones con rastro (referencia externa)

## Cómo invocarla

- Dilo: "registra esta decisión como ADR", "¿por qué elegimos Cloudflare y no Vercel?
  déjalo por escrito", "crea el índice de decisiones del proyecto".
- EN: "record this decision as an ADR", "why did we pick X — write it down".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\architecture-decision-records`).

## Qué es y qué resuelve

Cada decisión de arquitectura importante queda como una ficha numerada (ADR) en
`docs/adr/`: contexto, opciones consideradas, qué se eligió y qué consecuencias tendrá.
Con un índice README que se lee en cinco minutos y explica por qué el proyecto es como
es.

## Cuándo usar y cuándo no

- Usar: al elegir hosting, base de datos, framework o un cambio de arquitectura en un
  proyecto de cliente — y cada vez que alguien pregunte "¿por qué así?" por segunda
  vez.
- No usar: para decisiones menores reversibles que no merecen ficha.

## Qué entrega

docs/adr/ con las fichas numeradas + índice README actualizado.

## Origen y licencia

- Origen: colección ECC (affaan-m/ECC), licencia MIT. Ficha de SKILLS_PARA_TODOS.
- Auditoría de seguridad: pendiente de revisión completa.
