---
name: pine-script
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Desarrollo de Pine Script en TradingView: inyectar código, compilar, revisar
       errores, guardar y ejecutar análisis. Usar para crear o depurar indicadores y
       estrategias desde el agente. Disparadores: pine script, inyectar código pine,
       compilar pine, errores de compilación, indicador tradingview.
  [EN] Develops Pine Script in TradingView: inject code, compile, fix errors, save
       and run analyses. Triggers: pine script, compile, tradingview indicator.
---

# Pine Script Development

Trabaja con scripts de Pine Script en el editor de TradingView.

## Flujo

1. `pine_set_source` — inyectar código en el editor
2. `pine_smart_compile` — compilar con auto-detección + verificación de errores
3. `pine_get_errors` — leer errores de compilación
4. `pine_get_console` — leer salida de log.info()
5. `pine_get_source` — leer código actual (cuidado: puede ser muy grande en scripts complejos)
6. `pine_save` — guardar en la nube de TradingView
7. `pine_new` — crear script en blanco (indicator/strategy/library)
8. `pine_open` — cargar un script guardado por nombre

## Análisis estático

Usa `tradingview_pine_analyze` para revisar código sin compilar: detecta índices fuera de rango, array.first()/last() sin protección, límites de bucle incorrectos y casts implícitos de booleanos.

## Reglas

- Evitar `pine_get_source` en scripts complejos (pueden retornar 200 KB+).
- Confirmar con el usuario antes de `pine_save` o `pine_new`.