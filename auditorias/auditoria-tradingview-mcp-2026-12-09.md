# Auditoría de conexión MCP — TradingView Desktop

**Fecha:** 2026-12-09 · **Método:** lectura en tiempo real vía MCP (CDP puerto 9222), sin ejecución de código del repositorio, sin instalación de dependencias, solo lectura de estado del chart.  
**Finalidad prevista:** validar que la conexión MCP a TradingView Desktop está operativa para lectura de chart de Bitcoin (BTC/USD), lectura de indicadores activos y extracción de datos OHLCV, como paso previo a construir un flujo de correlación precio ↔ indicador programado por el usuario.  
**Revisión basada en:** sesión MCP activa, objetivo `A124201DF87EB5200ED5968F2FF6BAE8`, URL `https://es.tradingview.com/chart/JPlQB7Dc/`.

---

## Veredicto: APTO · Riesgo global: BAJO

La conexión MCP a TradingView Desktop está **operativa y de solo lectura**. Se confirma `cdp_connected: true` y `api_available: true`. El chart apunta a `BITSTAMP:BTCUSD` en temporalidad `1D` (gráfico de velas, tipo 1). No se detectaron intentos de ejecución de órdenes, descarga de binarios, lectura de credenciales ni superficie de supply-chain. Todo es de solo lectura.

---

## Datos observados en la sesión de auditoría

| Campo | Valor |
|---|---|
| Símbolo | `BITSTAMP:BTCUSD` (Bitcoin / U.S. dollar, spot, exchange Bitstamp) |
| Resolución / timeframe | `1D` (diario) |
| Tipo de chart | 1 (velas) |
| CDP conectado | `true` |
| API disponible | `true` |
| Precio último (last) | 47.373,74 USD |
| Volumen último | 2.115,19 BTC |
| Rango 100 barras | abierto 77.659,15 → cerrado 47.373,74 (máx 87.373,64 / mín 40.782,16) |
| Cambio 100 barras | −39,0 % |

### Indicadores (estudios) activos en el chart

| ID de entidad | Nombre |
|---|---|
| `WnBCO1` | `IT_TRADING_IA GLM - 5.3- V3` |
| `3RPsyR` | `Liquidation Levels - By Leviathan` |
| `SXT7LU` | `CCI&BB v8 - Umbral Exhaustion [LT]` |
| `AbGARj` | `CCI and Bollinger Bands v7` |

### Lectura de valores de indicadores (`data_get_study_values`)

- **CCI&BB v8 - Umbral Exhaustion [LT]** (`SXT7LU`): CCI = −222, Señal SHORT = 0
- **CCI and Bollinger Bands v7** (`AbGARj`): CCI = −210,60, L4 = 450,00, L-4 = −450,00

---

## Hallazgos (por gravedad)

### BAJO

1. **Cuatro estudios activos, dos de ellos con nombre similar (CCI/BB).** `CCI&BB v8 - Umbral Exhaustion [LT]` y `CCI and Bollinger Bands v7` son indicadores distintos pero con solapamiento temático (CCI + Bandas de Bollinger). No es un riesgo de seguridad, pero conviene confirmar con el usuario cuál es el indicador "propio" que quiere correlacionar con el precio, para no leer valores del equivocado. → Mitigación: usar `study_filter` apuntando al `id` o `name` exacto del indicador objetivo en cada llamada `data_get_study_values`.

2. **Temporalidad fija en 1D.** El chart está en diario. Si el usuario quiere analizar correlación en otra temporalidad (1m, 15m, 1H, etc.), debe cambiarla con `chart_set_timeframe` (requiere confirmación humana explícita por reglas de Fase 1 de la skill `mcp-connect`).

3. **Los dos estudios CCI&BB no devuelven datos de "otro indicador programado por el usuario".** Si el usuario va a programar su propio indicador en Pine Script y añadirlo al chart, deberá hacerlo con `chart_manage_indicator` o `pine_set_source` y luego leerlo con `data_get_study_values` + `study_filter`. Ese flujo está fuera del alcance de esta auditoría de solo lectura.

---

## Recomendaciones concretas

1. **Mantener la conexión como solo lectura (Fase 1).** No activar ejecución de órdenes, alertas de trading ni replay automático sin decisión explícita del usuario. La skill `mcp-connect` ya establece esta regla.

2. **Para el flujo de correlación precio ↔ indicador:**
   - `chart_set_symbol` → `BITSTAMP:BTCUSD` (ya está)
   - `chart_set_timeframe` → la temporalidad deseada (confirmar con usuario)
   - Añadir el indicador propio del usuario si no está ya en el chart
   - `chart_get_state` → obtener `entityId` del indicador propio
   - `data_get_ohlcv` con `summary: true` → serie de precios
   - `data_get_study_values` con `study_filter` → serie de valores del indicador
   - Calcular correlación (Pearson/Spearman) en código propio con ambas series alineadas en tiempo
   - `capture_screenshot` → evidencia visual del momento

3. **Registrar el uso.** Anotar en el inventario de skills que `tradingview/mcp-connect` se usa en esta máquina para lectura de chart de BTC. Si alguna vez se instala en máquina de cliente, repetir la verificación de conexión sobre la versión exacta desplegada.

---

## Limitaciones de la revisión

- Auditoría de **estado en tiempo real**, no de código fuente de un repositorio. Cubre únicamente la sesión MCP observada en esta fecha.
- No se ejecutó código de terceros ni se instaló ninguna dependencia.
- Los valores de indicadores y precios son una instantánea (últimas 100 barras diarias); no constituyen serie histórica completa para backtesting.
- La evaluación de riesgos es técnica de auditoría, no asesoramiento financiero. Bitcoin es un activo volátil; ningún dato de esta auditoría implica recomendación de compra o venta.

---

## Conclusión

La conexión MCP a TradingView Desktop está **ok para lectura**. No hay hallazgos críticos ni de riesgo alto. Se puede proceder a construir el flujo de correlación precio ↔ indicador sobre la base ya verificada.
