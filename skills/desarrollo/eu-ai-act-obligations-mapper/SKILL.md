---
name: eu-ai-act-obligations-mapper
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa eu-ai-act-obligations-mapper-oliver-
  schmidt-prietz: mapea TODAS las obligaciones legales del Reglamento Europeo de IA
  según rol + nivel de riesgo, produciendo una matriz de cumplimiento accionable con
  asignaciones RACI y prioridades de implementación. Se activa con "mapea las
  obligaciones del AI Act", "¿qué nos pide el AI Act?", "matriz de cumplimiento".
  Disparadores: mapear obligaciones, matriz de cumplimiento AI Act, RACI del AI Act.
  [EN] Reference sheet for the external EU AI Act obligations mapper skill: full
  obligations matrix by role + risk tier with RACI assignments.
---

# eu-ai-act-obligations-mapper — la matriz completa del AI Act (referencia externa)

## Cómo invocarla

- Dilo: "mapea todas las obligaciones del AI Act para nuestro rol", "dame la matriz
  de cumplimiento con prioridades", "¿quién es responsable de qué en el AI Act?".
- EN: "map our AI Act obligations", "compliance matrix".
- Instalación: máquina del agente de trabajo (`~\.agents\skills\eu-ai-act-obligations-
  mapper-oliver-schmidt-prietz`).

## Qué resuelve

El paso completo tras saber el rol: TODAS las obligaciones aplicables, organizadas en
matriz con quién hace qué (RACI) y en qué orden — el documento que convierte "el
reglamento tiene 100 páginas" en una lista de trabajo.

## Cuándo usar y cuándo no

- Usar: cuando la evaluación rápida confirmó que aplica y el rol está determinado.
- No usar: sin los dos pasos previos — mapear sin rol es adivinar.

## Qué entrega

Matriz de cumplimiento + RACI + prioridades de implementación.

## Origen y licencia

- Origen: oliver-schmidt-prietz; licencia sin declarar — auditar antes de
  redistribuir. Ficha de SKILLS_PARA_TODOS. Auditoría: pendiente.
