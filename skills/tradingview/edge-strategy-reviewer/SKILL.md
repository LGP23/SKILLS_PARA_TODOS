---
name: edge-strategy-reviewer
version: 0.1.0
estado: beta
categoria: tradingview
description: |
  [ES] Ficha de referencia de la skill externa edge-strategy-reviewer (origen:
  comunidad): revisa con criterio los borradores de estrategia del edge-strategy-
  designer — plausibilidad del edge, riesgo de sobreajuste, tamaño de muestra
  adecuado y realismo de ejecución — y da veredicto PASS/REVISE/REJECT con
  puntuación de confianza. Actúa como puerta de calidad antes de exportar estrategias
  al pipeline (se activa cuando existen borradores en *.yaml). Usar tras diseñar una
  estrategia y antes de backtestearla en serio. Disparadores: revisa mi estrategia,
  ¿está sobreajustada?, veredicto de estrategia.
  [EN] Reference sheet for the external edge-strategy-reviewer skill (community):
  critically review strategy drafts for edge plausibility, overfitting risk, sample
  size and execution realism; PASS/REVISE/REJECT verdicts. Triggers: review strategy,
  overfitting.
---

# edge-strategy-reviewer — el juez de las estrategias (referencia externa)

## Cómo invocarla

- Dilo: "revisa este borrador de estrategia antes del backtest", "¿está
  sobreajustada esta estrategia?", "dame el veredicto con confianza".
- EN: "review my strategy draft", "is this overfitted".
- Instalación: máquina del agente de trabajo (`~\.agents\skills\edge-strategy-reviewer`).

## Qué resuelve

El juez independiente de las estrategias propias: pregunta lo incómodo — ¿el edge
tiene explicación económica o es una curva ajustada al pasado?, ¿la muestra es
suficiente?, ¿la ejecución realista (slippage, comisiones)? — y da veredicto con
confianza. Convierte el backtest bonito en una decisión honesta.

## Cuándo usar y cuándo no

- Usar: entre el diseño de una estrategia y su backtest en los motores auditados
  (backtesting.py, vectorbt, Lean…); y antes de anotar una tesis.
- No usar: para estrategias ya validadas en vivo — solo vigila borradores.

## Qué entrega

Veredicto PASS/REVISE/REJECT con confianza y la lista de debilidades concretas.

## Origen y licencia

- Origen: comunidad; licencia sin declarar — auditar antes de redistribuir. Ficha de
  SKILLS_PARA_TODOS. Auditoría: pendiente.
