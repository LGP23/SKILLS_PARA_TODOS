# Perfil web-pyme — lentes de la Fase 2

[ES] Lentes de riesgo para webs y SaaS de cliente pyme, adaptadas de
`production-audit` (comunidad). Solo aplicar las que existen en el proyecto.
[EN] Risk lenses for client web/SaaS projects, adapted from production-audit.

## Las cinco lentes

### 1. Seguridad y acceso
- Rutas públicas / API / admin separadas; auth y permisos en el servidor, no en
  el cliente.
- Secretos fuera de bundles, logs y ficheros commiteados (`grep -rn "sk-",
  "api_key"`).
- Rate limits, CSRF, CORS y validación de subidas donde hagan falta.

### 2. Integridad de datos
- Migraciones corren hacia delante con plan de reversa.
- Escrituras reintentables de forma idempotente (webhooks, jobs).

### 3. Pagos y webhooks (si hay)
- Firma del webhook verificada ANTES de procesar el payload.
- Cada webhook idempotente; entregas duplicadas/fuera de orden cubiertas.
- Credenciales de test y live separadas.

### 4. Operaciones
- El proyecto arranca desde un checkout limpio con comandos documentados.
- Variables de entorno nombradas, validadas y fail-fast.
- Health check que pruebe dependencias; ruta de deploy/rollback documentada.

### 5. Experiencia de usuario
- Caminos críticos probados en escritorio y móvil.
- Estados de carga, vacío, error y permiso-denegado con mensaje útil.
- Ruta de soporte cuando falla una operación crítica.

## Evidencia típica

```powershell
git diff --stat origin/main...HEAD          # qué entra en el lanzamiento
Get-ChildItem -Recurse -Filter "*.env*"     # dónde viven los secretos
npm run test -- --coverage 2>&1 | Select-Object -Last 20
```

## Tope de puntuación (banda máx 84)

CI no verde, o camino crítico sin probar de extremo a extremo, o sin rollback
documentado. Topes más duros (banda máx 69) con: auth ausente en datos
sensibles, webhooks no idempotentes, secretos expuestos o migración sin
reversa.
