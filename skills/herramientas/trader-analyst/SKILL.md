---
name: trader-analyst
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de referencia de la skill externa trader-analyst (pack trader, instalada en
  proyecto): el Analista de Resultados — lee los números reportados de una empresa
  directamente de SEC EDGAR (hechos XBRL de sus 10-Q y 10-K, más el 8-K de resultados
  y su nota de prensa) y resume qué cambió: ingresos, márgenes bruto, operativo y neto,
  beneficio neto y EPS diluido, trimestre a trimestre contra el mismo trimestre del año
  anterior, con los últimos doce meses. Escribe el fichero de métricas que lee el
  screener. Usar con "cómo le fueron los resultados a Apple", "compara márgenes",
  "revisa el 10-Q".
  [EN] Reference sheet for the external trader-analyst skill (trader pack): reads a
  company's numbers from SEC EDGAR XBRL and summarizes revenue, margins, net income and
  diluted EPS quarter over quarter. Triggers: analyze the earnings, compare margins.
---

# trader-analyst — los resultados contados desde la fuente (referencia externa)

## Cómo invocarla

- Dilo: "analiza los resultados de Apple", "¿están creciendo los ingresos?",
  "compara los márgenes con el año pasado", "revisa el 10-Q de mi cartera".
- EN: "how did the earnings look", "is revenue growing", "run the analyst".
- Instalación: en la carpeta de skills del proyecto (`.opencode/skills/trader-analyst`).

## Qué es y qué resuelve

Lee los datos de SEC EDGAR directamente (XBRL de 10-Q/10-K + 8-K de resultados) y
resume qué cambió: ingresos, márgenes por niveles, beneficio neto y EPS diluido,
cuarto contra cuarto del año anterior y últimos doce meses. Los datos de la SEC, no
titulares de terceros.

## Cuándo usar y cuándo no

- Usar: antes de decidir comprar/mantener, y para alimentar al `trader-screener` con
  métricas verificadas.
- No usar: como consejo de inversión — da datos, no recomendaciones.

## Qué entrega

Resumen de resultados + fichero de métricas listo para el screener.

## Origen y licencia

- Origen: pack de trader de terceros instalado localmente; **sin licencia declarada** —
  auditar antes de redistribuir o usar en clientes.
- Auditoría de seguridad: pendiente.
