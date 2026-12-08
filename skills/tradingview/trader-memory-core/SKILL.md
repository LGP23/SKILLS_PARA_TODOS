---
name: trader-memory-core
version: 0.1.0
estado: beta
categoria: tradingview
description: |
  [ES] Ficha de referencia de la skill externa trader-memory-core (instalada en
  ~\.agents\skills): sigue las tesis de inversión a lo largo de su ciclo de vida — de
  idea en el rastreo a posición cerrada con postmortem. Registra tesis desde las
  salidas del screener, gestiona transiciones de estado, adjunta el dimensionado de
  posición, revisa fechas de vencimiento y genera informes de postmortem con P&L y
  análisis MAE/MFE. Usar como el diario de trading estructurado del proyecto.
  Disparadores: registra la tesis, sigue esta idea, estado de la tesis, revisar
  vencimientos, cerrar posición, postmortem, diario de trading.
  [EN] Reference sheet for the external trader-memory-core skill (~\.agents\skills):
  tracks investment theses across their lifecycle — register, transitions, sizing,
  due dates, postmortem with P&L and MAE/MFE. Triggers: register thesis, trading
  journal.
---

# trader-memory-core — el diario de tesis con postmortem (referencia externa)

## Cómo invocarla

- Dilo: "registra esta tesis de inversión", "¿en qué estado está la tesis de AAPL?",
  "cierra la posición y haz el postmortem", "¿qué tesis vencen esta semana?".
- EN: "register thesis", "thesis status", "close position", "postmortem".
- Instalación: máquina global del agente de trabajo (`~\.agents\skills`).

## Qué resuelve

Cada idea pasa por su ciclo completo: registrada desde el screener → dimensionada
(con `position-sizer`) → entrada filtrada (con `pre-trade-discipline-gate`) → en
seguimiento con fechas de revisión → cerrada con postmortem que analiza P&L y
MAE/MFE (cuánto se dejó correr o se aguantó de mal). El aprendizaje queda por
escrito, no en la memoria del chat.

## Cuándo usar y cuándo no

- Usar: en cada decisión de inversión de la asociación — es la memoria que evita
  repetir errores.
- No usar: como recomendador — registra lo que TÚ decides.

## Qué entrega

Tesis registradas con estados y fechas + postmortem con P&L y MAE/MFE al cerrar.

## Origen y licencia

- Origen: skill externa de la carpeta del agente de trabajo; licencia sin declarar —
  auditar antes de redistribuir. Ficha de SKILLS_PARA_TODOS. Auditoría: pendiente.
