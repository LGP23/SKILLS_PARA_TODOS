---
name: economic-calendar-fetcher
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de referencia de la skill externa economic-calendar-fetcher (origen:
  comunidad): obtiene los eventos y publicaciones económicas próximas con la API de
  FMP — decisiones de bancos centrales, empleo, inflación, PIB y otros indicadores que
  mueven el mercado, para un rango de fechas (7 días por defecto). El script entrega
  JSON o texto y el agente filtra, evalúa el impacto y genera el informe en Markdown.
  Usar para preparar la semana de trading o saber qué noticias moverán el mercado.
  Disparadores: calendario económico, qué se publica esta semana, eventos que mueven
  el mercado.
  [EN] Reference sheet for the external economic-calendar-fetcher skill (community):
  upcoming economic events via FMP API (default next 7 days); the agent filters and
  assesses impact. Triggers: economic calendar, market-moving events.
---

# economic-calendar-fetcher — qué moverá el mercado esta semana (referencia externa)

## Cómo invocarla

- Dilo: "dame el calendario económico de esta semana", "¿qué publicaciones mueven el
  mercado los próximos 7 días?", "prepara el informe de eventos con su impacto".
- EN: "economic calendar for this week", "market-moving events".
- Instalación: máquina del agente de trabajo (`~\.agents\skills\economic-calendar-fetcher`).
  Requiere clave de FMP (se lee del entorno, nunca en el código).

## Qué resuelve

La agenda que mueve los mercados (Fed/ECB, empleo, IPC, PIB…) descargada de FMP, con
el agente filtrando los relevantes, valorando el impacto y redactando el informe —
la entrada de contexto para las decisiones del arsenal de trading.

## Cuándo usar y cuándo no

- Usar: en la rutina matinal con `trader-news` y antes de decisiones con fechas de
  publicación cerca.
- No usar: como predicción — el calendario dice CUÁNDO, no HACIA DÓNDE.

## Qué entrega

Informe Markdown de eventos con evaluación de impacto.

## Origen y licencia

- Origen: comunidad; licencia sin declarar — auditar antes de redistribuir. Ficha de
  SKILLS_PARA_TODOS. Auditoría: pendiente.
