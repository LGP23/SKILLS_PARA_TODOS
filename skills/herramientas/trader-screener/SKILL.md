---
name: trader-screener
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de referencia de la skill externa trader-screener (pack trader, instalada
  en proyecto): el Rastreador de Valores — comprueba una lista de empresas contra las
  reglas propias del usuario (crecimiento de ingresos, márgenes, EPS, P/E, rentabilidad
  por beneficios, sector, cualquier cosa del fichero de métricas), dice exactamente qué
  regla cumple o falla cada una y por cuánto, y ordena las que pasan en una lista
  corta. Lee las métricas que escribe trader-analyst desde la SEC, o cualquier CSV.
  Disparadores: "rastrea valores", "fíltrame mi lista", "encuéntrame empresas que",
  "ordena estos valores".
  [EN] Reference sheet for the external trader-screener skill (trader pack): screen
  companies against the user's own rules, say which rule each passes or fails, rank the
  shortlist. Reads SEC metrics or any CSV.
---

# trader-screener — filtros con reglas propias (referencia externa)

## Cómo invocarla

- Dilo: "rastrea valores con ingresos crecientes y menos de 30 veces beneficios",
  "fíltrame mi lista de seguimiento", "¿cuáles de estas cumplen mis reglas?",
  "ordéname los candidatos".
- EN: "screen for stocks", "filter my watchlist", "rank these stocks".
- Instalación: en la carpeta de skills del proyecto (`.opencode/skills/trader-screener`).

## Qué es y qué resuelve

Comprueba una lista de empresas contra las reglas QUE EL USUARIO DEFINE (no un
ranking ajeno): crecimiento, márgenes, EPS, multiplicadores, sector… Dice qué regla
cumple o falla cada empresa y por cuánto, y deja la lista corta ordenada de las que
pasan.

## Cuándo usar y cuándo no

- Usar: para cribar candidatas antes de analizar a fondo, con las métricas que
  escribe `trader-analyst`.
- No usar: como criterio de compra automático — el filtro solo es tan bueno como sus
  reglas.

## Qué entrega

Lista corta ordenada + motivo de pase/fallo regla a regla.

## Origen y licencia

- Origen: pack de trader de terceros instalado localmente; **sin licencia declarada** —
  auditar antes de redistribuir o usar en clientes.
- Auditoría de seguridad: pendiente.
