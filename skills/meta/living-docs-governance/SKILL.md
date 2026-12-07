---
name: living-docs-governance
version: 0.1.0
estado: beta
categoria: meta
description: |
  [ES] Ficha de referencia de la skill externa living-docs-governance (origen: ECC):
  impide que la documentación de un proyecto longevo se pudra — asigna a cada documento
  existente un rol claro (constitución, mapa, estado, historia) y conecta el harness
  del agente a esas fuentes canónicas. Usar en fase de mantenimiento cuando los docs
  divergen del código, los agentes pierden contexto entre sesiones o las cosas
  borradas a propósito reaparecen. Disparadores: gobernanza de documentación, docs
  desactualizados, documentación viva, anti-drift de docs.
  [EN] Reference sheet for the external living-docs-governance skill (origin: ECC): keep
  long-lived project docs from rotting by assigning constitution/map/status/history
  roles and wiring the agent harness to canonical sources. Triggers: docs governance,
  stale docs, living docs.
---

# living-docs-governance — documentación que no se pudre (referencia externa)

## Cómo invocarla

- Dilo: "gobernemos la documentación del proyecto", "los docs no cuadran con el
  código", "los borrados vuelven a aparecer — arréglalo".
- EN: "govern the project docs", "docs drift from code".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\living-docs-governance`).

## Qué es y qué resuelve

En proyectos longevos, la documentación diverge del código y los agentes — que la leen
— toman decisiones con información vieja. Esta skill asigna roles canónicos
(constitución, mapa, estado, historia) a los docs existentes, conecta el agente a esas
fuentes y evita recrear lo que se borró a propósito.

## Cuándo usar y cuándo no

- Usar: cuando los docs desinforman, cuando el equipo crece o cuando los agentes
  repiten errores ya corregidos.
- No usar: en proyectos jóvenes sin documentación que gobernar (primero escríbela).

## Qué entrega

Roles de documentos definidos, harness conectado a las fuentes canónicas y zona de
borrado establecida.

## Origen y licencia

- Origen: colección ECC (affaan-m/ECC). Ficha de SKILLS_PARA_TODOS; verificar licencia
  del pack antes de cualquier redistribución del original.
- Auditoría de seguridad: pendiente de revisión completa.
