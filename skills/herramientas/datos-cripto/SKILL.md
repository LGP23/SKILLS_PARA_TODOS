---
name: datos-cripto
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Consultas de datos cripto de calidad con presupuesto controlado: precios,
       OHLC, mercado y trending de CoinGecko (plan Demo, 10k llamadas/mes con
       bloqueo local a 9.000) y TVL, fees e yields on-chain de DefiLlama
       (gratis e ilimitado). Usar para radiografiar la watchlist, resolver el
       ID de un token antes de analizarlo, obtener velas OHLC o fees de un DEX.
       Disparadores: datos-cripto, precio de un token, ohlc, tvl, fees de un dex,
       yields, watchlist cripto, trending cripto, defillama, coingecko.
       Cuándo NO usarla: automatización de TradingView (categoría tradingview),
       análisis multiagente de TradingAgents (ver analisis-trading-multiagente),
       datos de metales (oro/plata via Yahoo en TradingAgents).
  [EN] Quality crypto data with budget control: CoinGecko (Demo plan, 10k
       calls/mo, hard local cap at 9.000) for prices/OHLC/market/trending and
       DefiLlama (free, unlimited) for on-chain TVL/fees/yields.
       Triggers: crypto data, token price, ohlc, tvl, dex fees, yields,
       crypto watchlist, defillama, coingecko. Not for TradingView automation
       or TradingAgents multi-agent runs.
---

# Datos cripto (CoinGecko Demo + DefiLlama gratis)

[ES] Un script, dos fuentes, cero dependencias (solo Python estándar):

- **CoinGecko** (con tu key Demo) → precios, OHLC, market data, trending, onchain
- **DefiLlama** (gratis, sin key) → TVL de protocolos, fees de DEXs, yields de pools

Reglas de calidad que el script aplica por diseño (docs CoinGecko "AI agents"):

1. **Resolver antes de analizar**: `/search` convierte nombre → ID con caché
   local (`~\.cripto_datos\resueltos.json`). Nunca consultar por nombre directo.
   *Evidencia: el token TON fue renombrado a "Gram"; Yahoo devolvía el precio de
   otro token. Resolver evita analizar datos falsos.*
2. **Unidades siempre**: salidas con moneda explícita (`71.630 USD`).
3. **Nulos controlados**: campos ausentes → `N/D`, sin excepciones.
4. **Batch por defecto**: toda la watchlist en 1 llamada (cada llamada = 1 crédito).
5. **Atribución**: cada salida incluye "Datos: CoinGecko / DefiLlama" (obligatoria
   en el plan Demo si los datos acaban en algo público).

## Presupuesto (bloqueo duro)

- Contador local en `~\.cripto_datos\uso_coingecko.json`, reinicio automático mensual.
- Presupuesto por defecto: **9.000/mes** (techo Demo 10.000 → reserva de 1.000
  para usos externos al script, como el MCP).
- Al agotarse, el script se niega a llamar y sugiere DefiLlama como alternativa.
- Freno de ritmo: mínimo 0,65 s entre llamadas (Demo admite 100/min).

## Cómo se usa

```powershell
# La key Demo va en una variable de entorno persistente (hazlo UNA vez):
setx COINGECKO_API_KEY "CG-tu-key-demo"

# Ejemplos (el script vive en skills/herramientas/datos-cripto/scripts/)
python cripto_consulta.py precio BTC,ETH,SOL
python cripto_consulta.py watchlist          # radiografia de 24 pares en 1 llamada
python cripto_consulta.py ohlc BTC --dias 90 # velas diarias (Demo: hasta 1 ano)
python cripto_consulta.py resolver myx       # -> id: myx-finance
python cripto_consulta.py trending
python cripto_consulta.py tvl                # top 10 protocolos por TVL
python cripto_consulta.py fees aave-v3       # fees de un DEX/protocolo
python cripto_consulta.py yields             # pools con mejor APY (TVL>1M$)
python cripto_consulta.py presupuesto        # consumo del mes
```

Con la watchlist la salida incluye los pares de la asociación (BTC, ETH, SOL,
XRP, memes, etc.). Los metales NO están aquí: se analizan vía TradingAgents
con Yahoo (`GC=F` oro, `SI=F` plata).

## Referencias

- Script: `scripts/cripto_consulta.py` (mismo directorio de la skill)
- Docs CoinGecko: https://docs.coingecko.com/docs/ai-agents-llm-apps
- Docs DefiLlama: https://api-docs.defillama.com/
- Consumo estimado del uso previsto: ~2.500 llamadas/mes (25% del plan Demo)
- Estado: beta — pendiente de una semana de uso real antes de `estable`
