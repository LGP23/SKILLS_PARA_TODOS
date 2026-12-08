---
name: position-sizer
version: 0.1.0
estado: beta
categoria: tradingview
description: |
  [ES] Ficha de referencia de la skill externa position-sizer (instalada en
  ~\.agents\skills): calcula tamaños de posición basados en riesgo para operaciones
  largas en acciones — cuántas acciones comprar según riesgo por operación, criterio de
  Kelly, dimensionado por ATR, fracciones de acción y reparto de riesgo de cartera,
  con cálculo de distancia de stop, escalado por volatilidad y comprobaciones de
  concentración sectorial. Usar antes de cualquier orden real. Disparadores: cuántas
  acciones compro, tamaño de posición, riesgo por operación, Kelly, stop.
  [EN] Reference sheet for the external position-sizer skill (~\.agents\skills):
  risk-based position sizing for long stock trades — Kelly, ATR-based, stop distance,
  volatility scaling, sector concentration checks. Triggers: how many shares, position
  sizing.
---

# position-sizer — el tamaño antes de la orden (referencia externa)

## Cómo invocarla

- Dilo: "¿cuántas acciones compro con un riesgo del 1%?", "dimensiona la posición de
  AAPL con stop en 210", "aplica Kelly a esta idea", "reparte el riesgo de la cartera".
- EN: "how many shares", "size the position", "Kelly criterion".
- Instalación: máquina global del agente de trabajo (`~\.agents\skills`).

## Qué resuelve

Convierte una idea en un tamaño concreto y defendible: riesgo por operación, distancia
de stop, escalado por volatilidad (ATR), Kelly con sus advertencias, fracciones de
acción y comprobación de que la posición no concentra el sector.

## Cuándo usar y cuándo no

- Usar: SIEMPRE antes de una orden real (junto al gate de disciplina); y al repartir
  una cartera por objetivos.
- No usar: sin definir antes el stop y el riesgo por operación — sin stop no hay
  tamaño.

## Qué entrega

Tamaño de posición calculado con el razonamiento (riesgo, stop, volatilidad,
concentración) listo para el diario de `trader-memory-core`.

## Origen y licencia

- Origen: skill externa de la carpeta del agente de trabajo; licencia sin declarar —
  auditar antes de redistribuir. Ficha de SKILLS_PARA_TODOS. Auditoría: pendiente.
