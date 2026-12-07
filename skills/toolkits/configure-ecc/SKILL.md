---
name: configure-ecc
version: 0.1.0
estado: beta
categoria: toolkits
description: |
  [ES] Ficha de referencia de la skill externa configure-ecc (origen: ECC): asistente
  conversacional de configuración de ECC (Everything Claude Code) — inventaría la
  instalación, recoge alcance (proyecto/local) y modo de hooks (off/minimal/estándar/
  estricto), y aplica, verifica y previsualiza la configuración. Usar al instalar,
  actualizar o reparar una instalación de ECC, o al cambiar su perfil de hooks.
  Disparadores: configurar ECC, instalar ECC, cambiar hooks de ECC, reparar ECC.
  [EN] Reference sheet for the external configure-ecc skill (origin: ECC): conversational
  ECC setup wizard — inventory, scope and hook mode collection, preview, apply and
  verify. Triggers: configure ECC, install ECC, change hooks.
---

# configure-ecc — instalación de ECC guiada (referencia externa)

## Cómo invocarla

- Dilo: "configura ECC en este proyecto", "cambia el modo de hooks de ECC a estricto",
  "repara la instalación de ECC".
- EN: "set up ECC here", "switch ECC hooks to strict".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\configure-ecc`).

## Qué es y qué resuelve

ECC es un kit grande (decenas de agentes y skills). Esta skill es su asistente de
configuración: inventaría qué hay instalado, pregunta alcance y modo de hooks, y
aplica la configuración con previsualización y verificación — evitando instalaciones a
medias.

## Cuándo usar y cuándo no

- Usar: al instalar/actualizar ECC en un proyecto de cliente o al ajustar su perfil
  de hooks.
- No usar: en proyectos donde ECC no aporta (su coste de contexto es real — combina
  con `context-budget`).

## Qué entrega

Configuración aplicada y verificada, con inventario del estado resultante.

## Origen y licencia

- Origen: colección ECC (affaan-m/ECC). Ficha de SKILLS_PARA_TODOS; verificar licencia
  del pack antes de cualquier redistribución del original.
- Auditoría de seguridad: pendiente de revisión completa.
