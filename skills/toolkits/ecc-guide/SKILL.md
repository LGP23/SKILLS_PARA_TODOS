---
name: ecc-guide
version: 0.1.0
estado: beta
categoria: toolkits
description: |
  [ES] Ficha de referencia de la skill externa ecc-guide (origen: comunidad): responde
  preguntas sobre ECC leyendo la superficie viva del repo — agentes, skills, comandos,
  hooks, reglas, perfiles de instalación y documentación — en lugar de memoria. Usar
  cuando se pregunta qué incluye ECC, cómo instalarlo o qué skill o comando encaja con
  una tarea. Disparadores: qué es ECC, cómo se instala ECC, ¿existe una skill de ECC
  para…?, hooks de ECC.
  [EN] Reference sheet for the external ecc-guide skill (origin: community): answer
  ECC questions by reading the live repo surface — agents, skills, commands, hooks,
  rules, install profiles, docs. Triggers: what is ECC, install ECC, which skill fits.
---

# ecc-guide — el manual vivo de ECC (referencia externa)

## Cómo invocarla

- Dilo: "¿qué agentes trae ECC?", "¿cómo se instala ECC y qué perfiles hay?", "¿qué
  hook de ECC me avisa si un agente intenta forzar un push?".
- EN: "what does ECC include", "how do I install ECC", "which hook fits".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\ecc-guide`).

## Qué es y qué resuelve

El manual de ECC que no envejece: lee el estado real del repo de ECC (agentes, skills,
comandos, hooks, reglas, perfiles) para responder con lo que hay HOY, no con lo que
decía un tutorial antiguo.

## Cuándo usar y cuándo no

- Usar: antes de instalar o configurar ECC (combínala con `configure-ecc`), y cuando
  un cliente pide entender qué agente/skill resolverá su tarea.
- No usar: para otras colecciones — es específica de ECC.

## Qué entrega

Respuestas concretas sobre ECC con enlaces a la parte exacta del repo que lo documenta.

## Origen y licencia

- Origen: comunidad (colección pública de skills). Licencia: verificar la del autor
  antes de cualquier redistribución. Ficha de SKILLS_PARA_TODOS.
- Auditoría de seguridad: pendiente de revisión completa.
