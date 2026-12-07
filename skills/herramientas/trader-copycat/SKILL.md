---
name: trader-copycat
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de referencia de la skill externa trader-copycat (pack trader, instalada en
  proyecto): el Ingeniero Inverso — lee las presentaciones públicas de SEC de un
  inversor famoso (13F-HR trimestral, más Form 4 para operaciones de insiders) y
  reconstruye su cartera como pesos copiables: cada posición, su peso en el fondo, qué
  compró, añadió, recortó y vendió desde el último trimestre, con tickers emparejados a
  cada CUSIP. Escribe trader/targets.json para que trader-budget lo dimensione a tu
  dinero. Usar con "copia a Buffett", "¿qué posee Ackman?", "ingeniería inversa de este
  inversor".
  [EN] Reference sheet for the external trader-copycat skill (trader pack): rebuilds a
  famous investor's portfolio from SEC 13F-HR filings as copyable weights, writes
  trader/targets.json. Triggers: copy Buffett, what does Ackman own.
---

# trader-copycat — copiar a los grandes con datos reales (referencia externa)

## Cómo invocarla

- Dilo: "copia la cartera de Berkshire", "¿qué compró Ackman el último trimestre?",
  "ingeniería inversa de este fondo", "copia solo las cinco primeras posiciones".
- EN: "copy Buffett", "reverse engineer this investor", "show me their 13F".
- Instalación: en la carpeta de skills del proyecto (`.opencode/skills/trader-copycat`).

## Qué es y qué resuelve

Lee los 13F-HR públicos de la SEC (y Form 4 para insiders) y reconstruye la cartera
del inversor como pesos reales: cada posición, su peso, y los movimientos del
trimestre (compras, altas, recortes, ventas) con tickers emparejados por CUSIP.
Deja los objetivos en `trader/targets.json` para dimensionarlos con tu presupuesto.

## Cuándo usar y cuándo no

- Usar: como PUNTO DE PARTIDA de estudio — qué de verdad tienen los grandes, no
  titularismos.
- No usar: como recomendación de inversión; los 13F llegan con retraso y son
  posiciones de un fondo, no del inversor personal.

## Qué entrega

Cartera reconstruida con pesos y movimientos + `trader/targets.json`.

## Origen y licencia

- Origen: pack de trader de terceros instalado localmente; **sin licencia declarada** —
  auditar antes de redistribuir o usar en clientes.
- Auditoría de seguridad: pendiente.
