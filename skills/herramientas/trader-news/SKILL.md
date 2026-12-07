---
name: trader-news
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de referencia de la skill externa trader-news (pack trader, instalada en
  proyecto): el Monitor de Noticias — vigila noticias de mercado y presentaciones ante
  la SEC de los valores que posees (o vas a copiar): titulares de Yahoo Finance por
  ticker y los formularios 8-K de cada empresa en EDGAR (resultados, cambios de CEO,
  operaciones, reexpresiones, quiebra). Muestra solo lo nuevo desde la última revisión,
  de lo más nuevo a lo más viejo, marca lo que toca a tus posiciones y por qué importa,
  y nunca repite un elemento. Usar con "¿hay noticias de mis valores?", "¿qué pasa con
  Apple?", "revisa los 8-K", "informe matinal".
  [EN] Reference sheet for the external trader-news skill (trader pack): watches market
  news and SEC 8-K filings for your holdings, shows only new items since the last
  check. Triggers: any news on my stocks, morning briefing.
---

# trader-news — el periódico de tu cartera (referencia externa)

## Cómo invocarla

- Dilo: "¿hay noticias de mis valores?", "¿qué pasa con Apple?", "revisa los 8-K de mi
  cartera", "dame el informe matinal".
- EN: "any news on my stocks", "watch my portfolio", "check the 8-Ks".
- Instalación: en la carpeta de skills del proyecto (`.opencode/skills/trader-news`).

## Qué es y qué resuelve

Vigila dos fuentes para cada valor en cartera: titulares de Yahoo Finance y los
formularios 8-K ante la SEC (resultados, cambio de CEO, operaciones, reexpresiones,
quiebra). Muestra solo lo nuevo desde la última revisión, lo marca si toca una
posición tuya y explica por qué importa — sin repetir nunca lo ya visto.

## Cuándo usar y cuándo no

- Usar: en la revisión matinal de cartera y antes de cualquier decisión de compra o
  venta (los 8-K pueden mover el precio en horas).
- No usar: como única fuente de verdad — combínalo con `trader-analyst` para los
  números reales.

## Qué entrega

Resumen de novedades desde la última revisión, priorizadas por impacto en cartera.

## Origen y licencia

- Origen: pack de trader de terceros instalado localmente; **sin licencia declarada** —
  auditar antes de redistribuir o usar en clientes.
- Auditoría de seguridad: pendiente.
