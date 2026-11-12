---
name: analisis-trading-multiagente
version: 0.1.1
estado: beta
categoria: herramientas
description: |
  [ES] Ficha para instalar y usar TradingAgents (Tauric Research): framework open
       source en Python con agentes LLM que simula una mesa de trading (analistas
       fundamental, técnico y de sentimiento, debate bull/bear y equipo de riesgo)
       para generar análisis y señales de compra/venta justificadas.
       Usar cuando el usuario quiera instalar, configurar o ejecutar TradingAgents,
       o pida un análisis de un activo con agentes de IA. Estado: pendiente de probar.
       Disparadores: tradingagents, tauric research, agentes de trading, análisis
       multiagente, mesa de trading con ia, firma de trading simulada.
       Cuándo NO usarla: automatización de TradingView (categoría tradingview),
       backtesting clásico con indicadores, ejecución real de órdenes en un broker.
  [EN] Reference card for TradingAgents (Tauric Research): open-source Python
       framework with LLM agents simulating a trading firm (analysts, bull/bear
       debate, risk team) to produce justified trading analysis and signals.
       Triggers: tradingagents, tauric, trading agents, multi-agent analysis.
       Not for TradingView automation or real order execution.
---

# Análisis de trading multiagente (TradingAgents)

[ES] TradingAgents, de Tauric Research (`github.com/TauricResearch/TradingAgents`),
es un framework de investigación open source donde varios agentes LLM con roles
especializados (analistas, traders, equipo de riesgo, gestores) investigan un
activo, debaten y generan una decisión de compra/venta con justificación. No es
un bot de dinero real: es análisis y simulación.

## Cuándo usarla

- El usuario pide "instala TradingAgents", "prueba TradingAgents" o similar.
- El usuario quiere un análisis con IA de una acción o cripto que incluya
  fundamentales, sentimiento de noticias y técnica, con agentes que debaten.
- Se investiga sobre sistemas multiagente LLM aplicados a finanzas (paper
  arXiv 2412.20138).

## Cuándo NO usarla

- Para leer el chart, quotes u OHLCV de TradingView: usar la categoría
  `tradingview/`.
- Para ejecutar órdenes reales: la skill no cubre ejecución. Conectarla a un
  broker es responsabilidad del usuario y de su propio código.
- Si no hay API key de un LLM: los agentes no pueden funcionar sin una.

## Instalación local (equipo actual)

Carpeta propia, separada de otros proyectos (sin tocar KRONOS):

```powershell
# Carpeta del proyecto
cd C:\Users\M_IA_\Desktop\PROYECTOS_GITHUB_GALICIABOT
git clone https://github.com/TauricResearch/TradingAgents.git TRADINGAGENTS_
cd TRADINGAGENTS_

# Entorno virtual propio
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
```

Configuración de claves API (PowerShell, sesión actual):

```powershell
$env:OPENAI_API_KEY   = "sk-..."    # modelo por defecto (ver README del repo)
$env:GOOGLE_API_KEY   = "..."       # opcional: modelo de Google como backend
$env:FINNHUB_API_KEY  = "..."       # opcional: datos de mercado y noticias
```

## Cómo se usa

```powershell
# Ejemplo mínimo (ajustar ticker y fecha al README del repo)
.\.venv\Scripts\python examples\example.py
```

Flujo típico:

1. Elegir ticker y fecha de análisis.
2. Los agentes investigan (noticias, fundamentales, redes, técnica) y debaten.
3. El equipo de riesgo veta o aprueba; sale una decisión final justificada.
4. Coste: cada análisis hace muchas llamadas LLM; empieza con modelos baratos
   y un solo activo.

## Referencias

- Repo: https://github.com/TauricResearch/TradingAgents
- Organización: https://github.com/TauricResearch · Web: https://tauric.ai
- Paper: https://arxiv.org/abs/2412.20138
- Instalación local actual: `C:\Users\M_IA_\Desktop\PROYECTOS_GITHUB_GALICIABOT\TRADINGAGENTS_`

## Cobertura de datos y puente con datos-cripto

- TradingAgents saca precios de **Yahoo Finance**: cubre los mayores de la
  watchlist cripto (`BTC-USD`, `ETH-BTC`, `SOL-ETH`… pares cruzados incluidos)
  y los metales (`GC=F` oro, `SI=F` plata). No cubre: PEPE, SUI, MYX, WLFI,
  IO, POPCAT, TON-BTC, MATIC/POL ni tokens DEX-only.
- Para esos pares y para verificar datos sospechosos, usar la skill
  `datos-cripto` (CoinGecko + DefiLlama) y pasar los números al análisis.
- Regla de calidad: si un precio parece absurdo (ej.: `TON-USD` en Yahoo
  devolvía el precio de otro token tras el renombrado a "Gram"), verificar
  antes con `datos-cripto resolver`.
