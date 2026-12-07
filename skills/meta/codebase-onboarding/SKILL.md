---
name: codebase-onboarding
version: 0.1.0
estado: beta
categoria: meta
description: |
  [ES] Ficha de referencia de la skill externa codebase-onboarding (origen: ECC): analiza
  un código desconocido y genera una guía de incorporación estructurada — mapa de
  arquitectura, puntos de entrada clave, convenciones y un CLAUDE.md inicial. Usar al
  entrar en un proyecto nuevo o al preparar la configuración del agente en un repo de
  cliente por primera vez. Disparadores: onboarding de código, mapa de arquitectura,
  guía del proyecto, empiezo en un repo nuevo.
  [EN] Reference sheet for the external codebase-onboarding skill (origin: ECC): analyze
  an unfamiliar codebase and generate an onboarding guide — architecture map, entry
  points, conventions, starter CLAUDE.md. Triggers: codebase onboarding, architecture
  map, new repo.
---

# codebase-onboarding — entrar en un código desconocido (referencia externa)

## Cómo invocarla

- Dilo: "analiza este proyecto y hazme la guía de incorporación", "genera el mapa de
  arquitectura y los puntos de entrada", "prepara el CLAUDE.md de este repo de cliente".
- EN: "generate an onboarding guide for this codebase", "map the architecture".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\codebase-onboarding`).

## Qué es y qué resuelve

Primera visita a un código que no conoces: analiza el repo y produce una guía
estructurada — mapa de arquitectura, puntos de entrada, convenciones del proyecto y un
fichero CLAUDE.md inicial para que los agentes futuros lleguen con contexto.

## Cuándo usar y cuándo no

- Usar: al heredar un proyecto de cliente, al retomar uno antiguo o al preparar el
  repo para que trabajen agentes con reglas claras.
- No usar: en repos que ya tienen su guía (mejor actualizarla que regenerarla).

## Qué entrega

Guía de onboarding + CLAUDE.md inicial revisable.

## Origen y licencia

- Origen: colección ECC (affaan-m/ECC). Ficha de SKILLS_PARA_TODOS; verificar licencia
  del pack antes de cualquier redistribución del original.
- Auditoría de seguridad: pendiente de revisión completa.
