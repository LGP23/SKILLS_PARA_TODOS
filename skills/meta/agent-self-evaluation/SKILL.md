---
name: agent-self-evaluation
version: 0.1.0
estado: beta
categoria: meta
description: |
  [ES] Ficha de referencia de la skill externa agent-self-evaluation (origen: ECC): el
  agente se autoevalúa tras una tarea no trivial en 5 ejes — precisión, exhaustividad,
  claridad, capacidad de actuación y concisión — con puntuación estructurada de 1 a 5,
  evidencia concreta por criterio y mejoras propuestas. Usar tras completar cualquier
  trabajo importante para pedirle al agente que critique su propia entrega. Disparadores:
  autoevalúa tu trabajo, puntúa tu entrega, crítica tu propio resultado.
  [EN] Reference sheet for the external agent-self-evaluation skill (origin: ECC): the
  agent self-rates its output on 5 axes — accuracy, completeness, clarity, actionability,
  conciseness — with a 1-5 scorecard and concrete improvements. Triggers: self-evaluate,
  score your output.
---

# agent-self-evaluation — que el agente se critique a sí mismo (referencia externa)

## Cómo invocarla

- Dilo: "autoevalúa tu trabajo", "puntúa tu entrega de 1 a 5 con evidencia", "crítica
  tu propio resultado antes de dármelo".
- EN: "self-evaluate your output", "score your work 1-5 with evidence".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\agent-self-evaluation`).

## Qué es y qué resuelve

El punto ciego clásico del trabajo con agentes: entrega entusiasta y sin autocrítica.
Esta skill obliga a una pasada estructurada en 5 ejes (precisión, exhaustividad,
claridad, capacidad de actuación, concisión), cada uno con evidencia concreta y una
mejora propuesta por criterio.

## Cuándo usar y cuándo no

- Usar: tras cualquier entrega importante a un cliente o un merge grande; encaja con
  `verification-loop` (la técnica) y con la autoevaluación previa al PR.
- No usar: en trabajos triviales — gastaría tiempo sin valor.

## Qué entrega

Tarjeta de puntuación 1-5 por eje con evidencia y lista de mejoras priorizadas.

## Origen y licencia

- Origen: colección ECC (affaan-m/ECC). Ficha de SKILLS_PARA_TODOS; verificar la
  licencia del pack antes de cualquier redistribución del original.
- Auditoría de seguridad: pendiente de revisión completa.
