---
name: inherit-legacy-style
version: 0.1.0
estado: beta
categoria: meta
description: |
  [ES] Ficha de referencia de la skill externa inherit-legacy-style (origen: comunidad):
  evita que los agentes "deriven" el estilo en proyectos heredados — escanea el código
  en busca de convenciones implícitas, resuelve conflictos con el operador de uno en
  uno y escribe un .ai-style-rules.md exigible (reglas de nombres, NO-HACERs y ficheros
  dorados), con hook opcional para CLAUDE.md. Usar al incorporar un agente a un código
  heredado escrito a mano o al extraer las reglas no escritas de un proyecto.
  Disparadores: estilo del proyecto heredado, reglas de estilo, el agente cambia el
  estilo, ficheros dorados.
  [EN] Reference sheet for the external inherit-legacy-style skill (origin: community):
  prevent AI style drift on legacy projects — scan implicit conventions, resolve
  conflicts, write an enforceable .ai-style-rules.md. Triggers: legacy style, style
  rules, style drift, golden files.
---

# inherit-legacy-style — que el agente respete el estilo del proyecto (referencia externa)

## Cómo invocarla

- Dilo: "extrae las reglas de estilo de este código heredado", "el agente cambia el
  estilo al modificar", "crea el .ai-style-rules.md de este proyecto".
- EN: "extract the style rules from this legacy code", "prevent style drift".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\inherit-legacy-style`).

## Qué es y qué resuelve

Los proyectos escritos a mano tienen convenciones que nadie documentó (nombres,
estructura, ficheros que no se tocan). Esta skill las escanea, resuelve con el
operador los conflictos de uno en uno y las convierte en un fichero de reglas
exigible que los agentes respetan — incluida la lista de NO-HACERs y ficheros
dorados que no deben modificarse.

## Cuándo usar y cuándo no

- Usar: al incorporar agentes a proyectos heredados de cliente; antes de dejar que un
  agente toque mucho código en un repo con estilo propio.
- No usar: en proyectos nuevos donde las reglas se definen desde cero.

## Qué entrega

.ai-style-rules.md exigible + hook opcional para que se recuerde en cada sesión.

## Origen y licencia

- Origen: comunidad (colección pública de skills). Licencia: verificar la del autor
  antes de cualquier redistribución. Ficha de SKILLS_PARA_TODOS.
- Auditoría de seguridad: pendiente de revisión completa.
