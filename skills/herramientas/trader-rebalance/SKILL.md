---
name: trader-rebalance
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de referencia de la skill externa trader-rebalance (pack trader, instalada
  en proyecto): el Reequilibrador — devuelve la cartera a sus pesos objetivo cuando se
  desvía: valora cada posición a precios actuales, calcula la desviación de cada valor
  desde su objetivo en puntos porcentuales, opera solo los valores fuera de la banda
  (5 puntos por defecto), respeta el colchón de efectivo y el tope por valor, salta
  operaciones ínfimas, lista ventas antes de compras y escribe las operaciones en
  trader/orders.json como propuestas. Usar con "reequilíbrame", "mi cartera se
  desvió", "he añadido dinero".
  [EN] Reference sheet for the external trader-rebalance skill (trader pack): brings the
  portfolio back to target weights, trades only outside the band, writes proposals to
  trader/orders.json. Triggers: rebalance, my portfolio drifted.
---

# trader-rebalance — volver a los objetivos (referencia externa)

## Cómo invocarla

- Dilo: "reequilibra la cartera", "se ha desviado, vuelve a los objetivos", "he
  aportado dinero, redimensiona", "¿estoy sobreponderado en algo?".
- EN: "rebalance", "bring it back to the targets", "I added money".
- Instalación: en la carpeta de skills del proyecto
  (`.opencode/skills/trader-rebalance`).

## Qué es y qué resuelve

Cuando el mercado mueve los pesos de la cartera, calcula la desviación real de cada
valor frente a su objetivo y propone SOLO las operaciones de los valores fuera de la
banda (5 puntos por defecto), respetando colchón de efectivo y tope por valor, sin
operaciones ínfimas y con las ventas listadas antes que las compras.

## Cuándo usar y cuándo no

- Usar: periódicamente (mensual/trimestral) o tras un aporte de dinero; después de
  que `trader-copycat` actualice objetivos.
- No usar: con carteras de pocas posiciones que apenas se desvían — generar
  operaciones sin sentido solo paga comisiones.

## Qué entrega

trader/orders.json con las operaciones propuestas de reequilibrio, listas para el
control de riesgo.

## Origen y licencia

- Origen: pack de trader de terceros instalado localmente; **sin licencia declarada** —
  auditar antes de redistribuir o usar en clientes.
- Auditoría de seguridad: pendiente.
