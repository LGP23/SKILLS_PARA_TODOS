---
name: trader-budget
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de referencia de la skill externa trader-budget (pack trader, instalada en
  proyecto): el Gestor de Presupuesto — dimensiona cada posición a tu presupuesto antes
  de comprar nada: guarda un colchón de efectivo, limita cada valor (el exceso se
  reparte entre los demás), descarta fracciones por debajo del mínimo de orden, redondea
  para usar cada dólar, admite acciones fraccionadas o enteras, y escribe las órdenes
  propuestas en trader/orders.json con la forma exacta de place_stock_order de Alpaca
  (notional como texto). NADA se ejecuta. Usar con "tengo 5.000 euros", "dimensiona mis
  operaciones", "deja el 10% en efectivo", "ningún valor por encima del 25%".
  [EN] Reference sheet for the external trader-budget skill (trader pack): sizes every
  position to your budget with cash buffer and per-stock caps; writes PROPOSED orders
  only. Triggers: I have $5,000, size my trades.
---

# trader-budget — el presupuesto manda (referencia externa)

## Cómo invocarla

- Dilo: "tengo 5.000 y quiero copiar esa cartera", "dimensiona las operaciones",
  "deja un 10% en efectivo y ningún valor por encima del 25%".
- EN: "I have $5,000", "size my trades", "keep 10% in cash".
- Instalación: en la carpeta de skills del proyecto (`.opencode/skills/trader-budget`).

## Qué es y qué resuelve

Convierte objetivos de cartera en órdenes propuestas dimensionadas a TU dinero, con
tus reglas: colchón de efectivo, tope por valor, reparto del exceso, descarte de
fracciones mínimas y redondeo que aprovecha cada dólar. Escribe propuestas en
`trader/orders.json` — **nunca ejecuta nada** (el broker es otro paso, tras el
control de riesgo).

## Cuándo usar y cuándo no

- Usar: tras `trader-copycat` (objetivos) y antes de `trader-risk` → broker.
- No usar: sin reglas definidas — primero dita tus límites.

## Qué entrega

trader/orders.json con las órdenes propuestas en el formato del broker, listas para
el check de riesgo.

## Origen y licencia

- Origen: pack de trader de terceros instalado localmente; **sin licencia declarada** —
  auditar antes de redistribuir o usar en clientes.
- Auditoría de seguridad: pendiente.
