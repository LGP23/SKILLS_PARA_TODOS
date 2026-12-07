---
name: trader-tax
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de referencia de la skill externa trader-tax (pack trader, instalada en
  proyecto): el Optimizador Fiscal — lleva el coste base por lotes de cada posición
  (FIFO, coste más alto primero o lotes concretos), muestra las plusvalías y pérdidas
  latentes por lote con su corto o largo plazo, calcula qué realizaría una venta ANTES
  de vender, encuentra candidatos a recolección de pérdidas por encima de un umbral,
  comprueba la regla de wash sale (30 días antes y después, GOOG y GOOGL como una
  familia) y escribe ventas de recolección solo como propuestas. NO es asesoramiento
  fiscal. Disparadores: "¿qué ganancias tengo?", "coste base", "recolectar pérdidas",
  "¿corto o largo plazo?", "antes de vender cualquier cosa".
  [EN] Reference sheet for the external trader-tax skill (trader pack): tracks cost-basis
  lots, unrealized gains/losses, pre-sale tax impact, loss harvesting and the wash sale
  rule; proposals only, not tax advice.
---

# trader-tax — el impuesto antes de la venta (referencia externa)

## Cómo invocarla

- Dilo: "¿qué ganancias latentes tengo?", "dame el coste base por lotes", "¿cuánto
  pagaré de impuesto si vendo esto?", "busca pérdidas para recolectar", "¿me meto en
  wash sale?".
- EN: "what are my gains", "cost basis", "tax-loss harvest", "wash sale".
- Instalación: en la carpeta de skills del proyecto (`.opencode/skills/trader-tax`).

## Qué es y qué resuelve

Lleva los lotes de coste de cada posición y muestra lo que CADA venta realizaría en
impuestos antes de hacerla: corto o largo plazo, recolección de pérdidas sobre un
umbral, y la regla de wash sale comprobada (30 días antes y después, con GOOG/GOOGL
como familia). Las ventas que propone son propuestas, no ejecuciones.

## Cuándo usar y cuándo no

- Usar: antes de CUALQUIER venta, en la planificación de fin de año y al comparar
  qué posición liquidar primero.
- No usar: como asesoramiento fiscal — el pack lo dice en su propia ficha; las
  reglas fiscales concretas de España las debe valorar un asesor.

## Qué entrega

Estado de lotes, impacto fiscal por venta simulada y propuestas de recolección.

## Origen y licencia

- Origen: pack de trader de terceros instalado localmente; **sin licencia declarada** —
  auditar antes de redistribuir o usar en clientes.
- Auditoría de seguridad: pendiente.
