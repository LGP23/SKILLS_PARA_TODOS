---
name: replay-practice
version: 0.1.0
estado: beta
categoria: tradingview
description: |
  [ES] Modo replay de TradingView para practicar trading bar a bar: iniciar replay,
       avanzar barras, ejecutar operaciones simuladas y revisar resultados sin riesgo.
       Usar para entrenar decisiones en datos históricos.
       Disparadores: replay, practicar bar a bar, simular operaciones, entrenar trading.
  [EN] TradingView replay mode for bar-by-bar trading practice: start replay, step
       bars, place simulated trades. Triggers: replay, practice.
---

# TradingView Replay Practice

Practica trading en modo replay sin ejecutar órdenes reales.

## Flujo

1. `replay_start` con `date: "YYYY-MM-DD"` — entrar en modo replay desde una fecha
2. `replay_step` — avanzar una barra
3. `replay_autoplay` — auto-avanzar (establecer velocidad con `speed` en ms)
4. `replay_trade` con `action: "buy"/"sell"/"close"` — ejecutar operaciones simuladas
5. `replay_status` — verificar posición, P&L, fecha actual
6. `replay_stop` — volver a tiempo real

## Reglas

- Solo para práctica/simulación. No son órdenes reales.
- Confirmar con el usuario antes de iniciar replay o ejecutar trades simulados.