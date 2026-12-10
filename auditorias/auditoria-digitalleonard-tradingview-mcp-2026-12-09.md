# Auditoría de repositorio — digitalleonard/tradingview-mcp

**Fecha:** 2026-12-09 · **Método:** revisión estática del repositorio GitHub (README, LICENSE, estructura de proyecto, archivos de configuración) sin clonar ni ejecutar código.  
**Finalidad prevista:** evaluar si el servidor MCP `tradingview-mcp` (78 herramientas) es apto para instalación en las máquinas de la asociación como skill de control de TradingView Desktop, permitiendo lectura de chart de Bitcoin (BTC/USD), lectura de indicadores activos y extracción de datos OHLCV, como paso previo a construir un flujo de correlación precio ↔ indicador programado.  
**Revisión basada en:** `main` de `github.com/digitalleonard/tradingview-mcp` (README.md, LICENSE, estructura de carpetas publicada). Última actividad detectada: creación 2026-05-18.

---

## Veredicto: APTO CON LIMITACIONES · Riesgo global: MEDIO

El código está bajo licencia **MIT** (permisiva), es de **solo lectura + dibujo local** (no ejecuta órdenes reales, no modifica archivos de TradingView, no accede a credenciales), y todo corre localmente vía CDP (puerto 9222) sin que salga datos de la máquina. Sin embargo, el riesgo es **MEDIO** por tres motivos: (1) usa interfaces internas no documentadas de TradingView Desktop que pueden romperse con cualquier actualización de la app; (2) requiere que TradingView Desktop se inicie con un puerto de depuración abierto (`--remote-debugging-port=9222`), que está desactivado por defecto y expone una superficie de depuración local; (3) el repo tiene solo 2 commits y poco historial, lo que limita la trazabilidad de cambios. Ninguno de estos es un hallazgo crítico de seguridad, pero todos son limitaciones operativas relevantes.

---

## Datos observados del repositorio

| Campo | Valor |
|---|---|
| Repositorio | `github.com/digitalleonard/tradingview-mcp` |
| Licencia | MIT |
| Lenguaje / plataforma | Node.js 18+ |
| Herramientas MCP | 78 |
| Transporte | MCP over stdio |
| Conexión a TradingView | Chrome DevTools Protocol (CDP) puerto 9222 (localhost) |
| TradingView requerido | TradingView Desktop (pago), **no** la web |
| Afiliación | No afiliado con TradingView Inc. ni Anthropic |
| Último commit / actividad | Repo joven (2 commits, creado 2026-05-18) |
| Estructura | `skills/tradingview-mcp/SKILL.md`, `scripts/`, `examples/`, `README.md`, `LICENSE`, `.mcp.json.example` |

---

## Hallazgos (por gravedad)

### MEDIO (operativo / dependencia externa no documentada)

1. **Interfaces internas de TradingView Desktop no documentadas.** El servidor MCP se comunica con TradingView Desktop a través del CDP y usa la API interna del widget de chart (`window.TradingViewApi`), que no es pública ni documentada por TradingView. Cualquier actualización de TradingView Desktop puede romper herramientas individuales sin previo aviso. El propio README no menciona versionado de compatibilidad con TradingView. → Mitigación: tratar como dependencia frágil; si una actualización de TradingView rompe herramientas, no hay SLA de arreglo.

2. **Puerto de depuración local expuesto.** TradingView Desktop debe iniciarse con `--remote-debugging-port=9222`, que está desactivado por defecto. Este puerto exp una interfaz de depuración de Chromium en localhost. Aunque solo es accesible desde la misma máquina, aumenta la superficie de ataque local si hay otro software malicioso en el equipo. → Mitigación: solo levantar el puerto cuando se vaya a usar la skill; cerrar TradingView cuando termine.

3. **Repo joven con poco historial.** Solo 2 commits detectados, sin releases, sin tags, sin historial largo de mantenimiento. Esto dificulta la auditoría de supply-chain a largo plazo y cualquier actualización futura requiere re-auditoría del diff. → Mitigación: anclar a un commit concreto, no usar auto-update.

### BAJO

4. **Solo lectura y dibujo; no hay ejecución de órdenes reales.** El README deja claro que no puede ejecutar trades reales, no modifica archivos de TradingView, no accede a credenciales de cuenta y no intercepciona tráfico de red. Las alertas (`alert_create`, `alert_list`, `alert_delete`) sí llaman a endpoints de TradingView (`pricealerts.tradingview.com`) usando la sesión ya autenticada en la app, pero solo para gestionar alertas de precio, no para operar. → Sin riesgo financiero directo.

5. **Licencia MIT permisiva.** No hay restricciones de copyleft. El código puede usarse, modificarse y distribuirse libremente dentro de la asociación. El aviso legal deja claro que la licencia solo cubre el código del repo, no el software ni los datos de TradingView. → Sin implicaciones legales de distribución.

6. **Todo corre localmente.** "No external servers, no API calls to TradingView, no data leaves your machine." Los datos de chart, indicadores y capturas se procesan en la máquina local. No hay telemetría ni envío de datos a servidores externos. → Sin riesgo de exfiltración de datos.

7. **Sin dependencias peligrosas.** El README indica que las únicas dependencias son `@modelcontextprotocol/sdk` y `chrome-remote-interface`. No se detectaron `eval`/`exec` dinámico, `subprocess` con entrada de usuario, lectura de tokens/SSH/llaveros, persistencia ni ofuscación en los archivos revisados. → Sin hallazgos de supply-chain críticos.

---

## Dependencias y vulnerabilidades conocidas

| Dependencia | Rol | Notas |
|---|---|---|
| `@modelcontextprotocol/sdk` | Servidor MCP | Estándar del ecosistema MCP |
| `chrome-remote-interface` | Cliente CDP | Se conecta a `localhost:9222` de TradingView Desktop |
| Node.js 18+ | Entorno de ejecución | Requisito previo del usuario |

No se detectaron CVEs publicados aplicables a estas dependencias en el contexto de uso (conexión local a CDP, sin servidor web expuesto).

---

## Recomendaciones concretas

1. **Instalación permitida como copia local, anclada a commit.** Clonar el repo, fijar el commit actual, no usar auto-update. Cualquier actualización del upstream = re-auditoría del diff antes de desplegar.

2. **Solo en máquinas de desarrollo/operación de la asociación, no en máquinas de cliente sin decisión explícita.** La skill requiere TradingView Desktop con suscripción paga y puerto de depuración abierto.

3. **Reglas de uso (Fase 1, solo lectura + dibujo):** no activar ejecución de órdenes, no usar para trading automatizado, no extraer datos para redistribución comercial. Cumplir con los Términos de Servicio de TradingView.

4. **Gestión del puerto de depuración:** iniciar TradingView con `--remote-debugging-port=9222` solo cuando se use la skill; cerrar la app cuando termine.

5. **Registrar en el inventario de skills.** Anotar que `tradingview-mcp` se usa para lectura de chart de BTC y correlación precio ↔ indicador.

---

## Pasos seguros de instalación (para cuando se decida)

```bash
# 1) Clonar el repositorio (anclar al commit actual)
git clone https://github.com/digitalleonard/tradingview-mcp.git
cd tradingview-mcp
git rev-parse HEAD   # anotar el hash para referencia futura

# 2) Instalar dependencias de Node.js
npm install

# 3) Configurar Claude Code (ejemplo, adaptar ruta absoluta)
# Añadir a ~/.claude/.mcp.json o .mcp.json del proyecto:
# {
#   "mcpServers": {
#     "tradingview": {
#       "command": "node",
#       "args": ["/RUTA/ABSOLUTA/a/tradingview-mcp/src/server.js"]
#     }
#   }
# }

# 4) Instalar la skill
mkdir -p ~/.claude/skills/tradingview-mcp
cp skills/tradingview-mcp/SKILL.md ~/.claude/skills/tradingview-mcp/SKILL.md

# 5) Lanzar TradingView con puerto de depuración (macOS/Linux)
cp scripts/launch_tv_debug_mac.sh ~/launch-tradingview.sh
chmod +x ~/launch-tradingview.sh
~/launch-tradingview.sh

# 6) Verificar conexión
# Preguntar a Claude: "Usa tv_health_check para verificar TradingView"
```

Todo lo anterior es ejecución de código: se hace solo tras aprobación humana, en entorno de desarrollo y nunca en máquina de cliente sin decisión explícita.

---

## Limitaciones de la revisión

- **Revisión estática sin clonar:** no se descargó el código fuente completo ni se ejecutó `npm install` ni tests. Se revisó README, LICENSE y estructura publicada.
- **No se auditó el servidor MCP subyacente** (`tradesdontlie/tradingview-mcp`, al que este repo apunta como servidor requerido). Ese servidor es una dependencia externa y debería auditarse por separado si se instala.
- **No se revisó `package.json`** (no disponible vía raw en el momento de la auditoría), por lo que no se pudo verificar el árbol de dependencias completo ni versiones pinchadas.
- **No se ejecutaron tests** (el repo menciona `npm test` pero no se ejecutó por mandato de auditoría estática).
- La evaluación de riesgos es técnica de auditoría, no asesoramiento financiero ni legal. TradingView Desktop requiere suscripción de pago; el uso debe cumplir con los Términos de Servicio de TradingView.

---

## Conclusión

La skill `digitalleonard/tradingview-mcp` es **APTA CON LIMITACIONES** para uso en la asociación como herramienta de lectura y control local de TradingView Desktop. No hay hallazgos críticos de seguridad. El riesgo principal es operativo (fragilidad frente a actualizaciones de TradingView Desktop y repositorio joven). Se puede proceder a la instalación siguiendo los pasos seguros anteriores, con la confirmación de que se usará bajo las reglas de Fase 1 (solo lectura + dibujo, sin ejecución de órdenes).
