---
name: security-audit
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Auditoría de seguridad de solo lectura para proyectos TradingView MCP:
       ejecuta security-audit.ps1 y verifica el código de salida. Usar antes de
       conectar automatizaciones a sistemas de clientes.
       Disparadores: auditoría de seguridad, revisar vulnerabilidades, proyecto mcp.
  [EN] Read-only security audit for TradingView MCP projects: run security-audit.ps1
       and verify exit code. Triggers: security audit, vulnerabilities.
---

# Security Audit

Auditoría de seguridad de solo lectura para proyectos con conectividad MCP TradingView.

## Flujo

1. Ejecutar `scripts/security-audit.ps1` en el proyecto
2. Verificar que retorne exit 0
3. Verificar `tv_health_check` → `cdp_connected: true`, `api_available: true`

## Reglas

- Solo lectura. No modificar configuraciones de seguridad sin confirmación humana.
- Resultado esperado: exit 0 del script de auditoría.