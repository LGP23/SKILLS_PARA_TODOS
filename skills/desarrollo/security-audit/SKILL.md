---
name: development-security-audit
description: Auditoría de seguridad read-only para proyectos TradingView MCP. Ejecutar security-audit.ps1 y verificar exit 0.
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
