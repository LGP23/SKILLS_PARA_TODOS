---
name: tradingview-replay-practice
description: Modo replay de TradingView para practicar trading bar a bar: iniciar replay, avanzar barras, ejecutar operaciones simuladas y revisar estado.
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
