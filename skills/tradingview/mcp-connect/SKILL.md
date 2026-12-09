---
name: mcp-connect
version: 0.1.0
estado: beta
categoria: tradingview
description: |
  [ES] Conectividad MCP con TradingView Desktop (Fase 1): lectura de chart, quotes,
       OHLCV, gráficos Pine (líneas, etiquetas, tablas), control del chart y capturas.
       Usar para comprobar la conexión, leer el estado del chart o sacar datos de
       TradingView. Disparadores: conectar tradingview, leer chart, quotes, ohlcv,
       pine lines, estado del chart.
  [EN] MCP connectivity with TradingView Desktop: chart reading, quotes, OHLCV,
       Pine drawings, chart control and screenshots. Triggers: connect tradingview.
---

# TradingView MCP — Conexión (Fase 1)

Operas el servidor MCP de TradingView Desktop (CDP puerto 9222). Esta es **Fase 1**: conectividad de lectura y cambios controlados en el chart. **No hay bot de trading ni ejecución de órdenes.**

## Cuándo usar

Usa esta skill cuando el usuario pregunte sobre:
- Estado actual del chart (símbolo, timeframe, indicadores)
- Precio en tiempo real / datos OHLCV
- Salida de indicadores Pine Script (líneas, etiquetas, tablas, cajas)
- Cambiar símbolo, timeframe o tipo de chart, o añadir indicadores
- Dibujar formas, alertas, modo replay, paneles de UI

## Flujo principal

1. `chart_get_state` — símbolo, timeframe, tipo de chart, IDs de entidades de indicadores. Llama una vez al inicio.
2. `tv_health_check` — verificar `cdp_connected: true` y `api_available: true`.
3. `data_get_study_values` — lecturas actuales de indicadores.
4. `data_get_ohlcv` con `summary: true` — estadísticas compactas de precio.
5. `quote_get` — instantánea del precio más reciente.
6. `data_get_pine_lines` / `data_get_pine_labels` / `data_get_pine_tables` / `data_get_pine_boxes` — gráficos Pine (usa `study_filter`).
7. `capture_screenshot` — contexto visual.
8. `chart_manage_indicator` / `indicator_set_inputs` / `chart_set_symbol` / `chart_set_timeframe` — cambios controlados (confirmar con el usuario antes de ejecutar).

## Reglas (Fase 1)

- Nunca ejecutar trades u órdenes.
- Las herramientas de cambio controlado (`chart_set_*`, `chart_manage_indicator`, `indicator_set_inputs`, `pine_*`, `alert_create`, `draw_*`, `replay_*`, `ui_*`) requieren confirmación explícita humana ("sí") antes de llamarlas.
- Siempre usar `summary: true` en `data_get_ohlcv`.
- Siempre usar `study_filter` en herramientas de Pine cuando se apunte a un indicador específico.

## Origen y referencias

- Servidor MCP en uso: coincide en herramientas y puerto (CDP 9222) con
  `tradesdontlie/tradingview-mcp` — acreditado como origen del servidor; confirmar
  versión exacta del clon local del proyecto de trading.
- Referencia externa clonada para comparación (2026-12-09): skill
  `tradingview-mcp` de `digitalleonard/tradingview-mcp` (guía de instalación
  multiplataforma) en la carpeta TRAPALLADAS del escritorio de proyectos. NO se
  añade como ficha: duplica la cobertura de las 7 skills propias de esta categoría,
  que son más granulares y de las que la asociación es autora. Sin licencia
  declarada en su SKILL.md — no redistribuir.
- Auditoría del servidor MCP: pendiente de registrar en `auditorias/` (recomendado
  tras fijar el commit del clon en uso).
- Nunca usar `verbose: true` en herramientas de Pine salvo que se solicite.
- Evitar `pine_get_source` en scripts complejos (pueden retornar 200 KB+).

## Archivos clave (en el proyecto de destino)

- `AGENTS.md` — reglas de Fase 1, lista de permitidos, requisito de confirmación humana.
- `docs/CONNECT_TRADINGVIEW.md` — guía de conexión.
- `scripts/security-audit.ps1` — auditoría de solo lectura (exit 0 requerido).