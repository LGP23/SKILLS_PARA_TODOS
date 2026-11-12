---
name: chart-analysis
version: 0.1.0
estado: beta
categoria: tradingview
description: |
  [ES] Análisis técnico de un chart TradingView: configurar símbolo/timeframe, añadir
       indicadores, navegar a fechas clave, anotar, capturar y reportar. Usar cuando
       se pida analizar un gráfico, leer indicadores o preparar un informe de chart.
       Disparadores: analizar chart, análisis técnico, indicadores, gráfico tradingview.
  [EN] Technical chart analysis on TradingView: symbol/timeframe setup, indicators,
       key dates, annotations, screenshots and reports. Triggers: chart analysis.
---

# Chart Analysis Workflow

Realizas análisis técnico en un chart de TradingView.

## Paso 1: Configurar el chart

1. `chart_set_symbol` — cambiar al símbolo solicitado
2. `chart_set_timeframe` — establecer el timeframe apropiado
3. Esperar a que el chart cargue (la herramienta lo gestiona)

## Paso 2: Añadir indicadores

Usa `chart_manage_indicator` para añadir estudios. Nombres completos (obligatorios):
- "Relative Strength Index" (no RSI)
- "Moving Average Exponential" (no EMA)
- "Moving Average" (para SMA)
- "MACD"
- "Bollinger Bands"
- "Volume"
- "VWAP"
- "Average True Range"

Después de añadir, usa `indicator_set_inputs` para personalizar configuraciones (ej. cambiar longitud EMA a 200).

## Paso 3: Navegar a zonas clave

- `chart_scroll_to_date` — saltar a una fecha específica
- `chart_set_visible_range` — hacer zoom a una ventana de fechas
- `chart_get_visible_range` — verificar qué se ve actualmente

## Paso 4: Anotar

Usa herramientas de dibujo para marcar el chart:
- `draw_shape` con `horizontal_line` para soporte/resistencia
- `draw_shape` con `trend_line` para canales de tendencia (necesita dos puntos)
- `draw_shape` con `text` para anotaciones

## Paso 5: Capturar y analizar

1. `capture_screenshot` — capturar el chart anotado
2. `data_get_ohlcv` — obtener datos de precio recientes para análisis cuantitativo
3. `quote_get` — obtener precio en tiempo real
4. `symbol_info` — obtener metadatos del símbolo (exchange, tipo, sesión)

## Paso 6: Reportar

Proporciona el análisis:
- Precio actual y rango reciente
- Niveles clave de soporte/resistencia identificados
- Lecturas de indicadores (RSI sobrecompra/sobreventa, cruce MACD, etc.)
- Sesgo general (alcista/bajista/neutral) con razonamiento

## Limpieza

Si añadiste indicadores que el usuario no pidió, elimínalos:
- `chart_manage_indicator` con acción "remove" y el entity_id
- `draw_clear` para eliminar todos los dibujos si eran temporales