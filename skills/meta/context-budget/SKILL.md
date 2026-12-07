---
name: context-budget
version: 0.1.0
estado: beta
categoria: meta
description: |
  [ES] Ficha de referencia de la skill externa context-budget (origen: ECC): audita el
  consumo de ventana de contexto en Claude Code a través de agentes, skills, servidores
  MCP y reglas. Identifica lo que más context come y produce recomendaciones de ahorro
  priorizadas. Usar cuando el contexto se llena demasiado rápido o los agentes pierden
  memoria útil. Disparadores: auditar el contexto, la ventana se llena, ahorro de
  contexto, bloat de agents y skills.
  [EN] Reference sheet for the external context-budget skill (origin: ECC): audits
  context-window consumption across agents, skills, MCP servers and rules; produces
  prioritized savings. Triggers: audit context, context filling up, savings.
---

# context-budget — que el contexto dure lo que debe (referencia externa)

## Cómo invocarla

- Dilo: "audita cuánto contexto estamos gastando", "la sesión se llena muy rápido, ¿qué
  sobra?", "dame recomendaciones de ahorro de contexto".
- EN: "audit our context budget", "why is the context filling up so fast".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\context-budget`).

## Qué es y qué resuelve

Recorre lo que cada agente, skill, servidor MCP y regla mete en la ventana de
contexto, identifica el bloat (instrucciones repetidas, skills que se cargan sin
necesidad) y da una lista priorizada de recortes — con lo que las sesiones duran más y
los agentes no se "despistan".

## Cuándo usar y cuándo no

- Usar: cuando las sesiones largas se vuelven lentas o confusas, o tras instalar
  packs grandes (como el propio ECC).
- No usar: de rutina — solo cuando hay síntoma.

## Qué entrega

Informe de consumo por componente + recortes priorizados listos para aplicar.

## Origen y licencia

- Origen: colección ECC (affaan-m/ECC). Ficha de SKILLS_PARA_TODOS; verificar licencia
  del pack antes de cualquier redistribución del original.
- Auditoría de seguridad: pendiente de revisión completa.
