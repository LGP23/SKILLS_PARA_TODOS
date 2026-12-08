---
name: pre-trade-discipline-gate
version: 0.1.0
estado: beta
categoria: tradingview
description: |
  [ES] Ficha de referencia de la skill externa pre-trade-discipline-gate (instalada en
  ~\.agents\skills): evalúa una lista de verificación previa a la entrada manual de
  órdenes, BLOQUEANDO entradas sin plan, sobredimensionadas, de venganza, bloqueadas
  por régimen de mercado o por cortacircuito, mientras registra la decisión para la
  revisión de trader-memory-core. Usar antes de CUALQUIER orden manual. Disparadores:
  ¿puedo entrar?, revisa mi entrada antes de comprar, control de disciplina.
  [EN] Reference sheet for the external pre-trade-discipline-gate skill
  (~\.agents\skills): evaluates a pre-trade checklist before manual order entry and
  blocks planless, oversized, revenge, regime-blocked or circuit-breaker-blocked
  entries. Triggers: can I enter?, discipline check.
---

# pre-trade-discipline-gate — el filtro de disciplina (referencia externa)

## Cómo invocarla

- Dilo: "¿puedo entrar ahora en esta?", "revisa mi lista previa antes de comprar",
  "bloquéame si esto es una entrada de venganza".
- EN: "can I enter this?", "pre-trade check", "discipline gate".
- Instalación: máquina global del agente de trabajo (`~\.agents\skills`).

## Qué resuelve

El enemigo del inversor no es el análisis: es actuar sin él. Este gate evalúa la
entrada contra la checklist ANTES de la orden y bloquea las categorías peligrosas:
sin plan, tamaño fuera de norma, operación de venganza tras una pérdida, entrada
contraria al régimen detectado, o mercado en cortacircuito. Y registra la decisión —
ganes o pierdas — para el postmortem.

## Cuándo usar y cuándo no

- Usar: SIEMPRE antes de cualquier orden manual (cada vez, sin excepciones — así es
  el hábito).
- No usar: para órdenes automatizadas ya controladas por `trader-risk`.

## Qué entrega

Veredicto PASA/BLOQUEA con motivo + registro en el diario para `trader-memory-core`.

## Origen y licencia

- Origen: skill externa de la carpeta del agente de trabajo; licencia sin declarar —
  auditar antes de redistribuir. Ficha de SKILLS_PARA_TODOS. Auditoría: pendiente.
