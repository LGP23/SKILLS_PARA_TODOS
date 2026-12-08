---
name: macro-regime-detector
version: 0.1.0
estado: beta
categoria: tradingview
description: |
  [ES] Ficha de referencia de la skill externa macro-regime-detector (instalada en
  ~\.agents\skills): detector de transiciones estructurales de régimen macro
  (horizonte 1-2 años) mediante análisis de ratios cross-asset — concentración RSP/SPY,
  curva de tipos, condiciones de crédito, factor tamaño, relación acciones-bonos y
  rotación sectorial, para identificar cambios entre regímenes Concentración,
  Ampliación, Contracción, Inflacionario y Transición. Usar cuando se pregunta por
  régimen de mercado, cambio de régimen estructural o posicionamiento a largo plazo.
  Disparadores: régimen macro, cambio de régimen, rotación estructural, dónde está el
  mercado a largo plazo.
  [EN] Reference sheet for the external macro-regime-detector skill (~\.agents\skills):
  structural macro regime transitions via cross-asset ratios. Triggers: macro regime,
  structural rotation, long-term positioning.
---

# macro-regime-detector — ¿en qué régimen está el mercado? (referencia externa)

## Cómo invocarla

- Dilo: "¿en qué régimen macro estamos?", "¿ha cambiado el régimen del mercado?",
  "analiza la rotación estructural para el posicionamiento del año que viene".
- EN: "what macro regime are we in", "has the regime shifted".
- Instalación: máquina global del agente de trabajo (`~\.agents\skills`) — disponible
  en las sesiones que usan esa carpeta.

## Qué resuelve

Análisis de ratios cross-asset (concentración RSP/SPY, curva de tipos, crédito, factor
tamaño, acciones-bonos, rotación sectorial) que clasifica el momento entre cinco
regímenes — Concentración, Ampliación, Contracción, Inflacionario, Transición — y
dice qué estilo de cartera encaja con cada uno.

## Cuándo usar y cuándo no

- Usar: revisión trimestral de contexto, y antes de definir objetivos a 12+ meses en
  el plan de inversión.
- No usar: para timing de corto plazo — mira estructura, no ruido semanal.

## Qué entrega

Clasificación de régimen con la evidencia de cada ratio y las implicaciones de
asignación.

## Origen y licencia

- Origen: skill externa de la carpeta del agente de trabajo; licencia sin declarar —
  auditar antes de redistribuir. Ficha de SKILLS_PARA_TODOS. Auditoría: pendiente.
