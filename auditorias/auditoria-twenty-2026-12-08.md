# 📋 Informe de auditoría — `twentyhq/twenty`

> **Guardado:** 08-dic-2026 · **Válido hasta:** recomendaría re-auditar antes de instalar (su cadencia de CVEs ~mensual)
> **Método:** skill `auditoria-repo-github` · revisión estática de clon shallow de `main`, sin ejecutar código.
> **Acción pendiente:** instalar solo si un cliente lo pide; usar la configuración endurecida del paso 5.

## Datos del repo

| Aspecto | Dato |
|---|---|
| URL | https://github.com/twentyhq/twenty |
| Descripción | "The open alternative to Salesforce, designed for AI" (CRM open-source) |
| Autor | Organización `twentyhq` (no un particular) |
| Popularidad | 62.000 estrellas · 10.300 forks · 248 watchers |
| Actividad | Último push 07-dic-2026 · release `twenty/v2.70.0` (07-dic-2026) |
| Issues abiertas | 169 |
| Licencia | Mixta: **AGPLv3 + "Twenty Application Exception"**, paquetes SDK/CLI/UI en **MIT**, ficheros marcados `/* @license Enterprise */` **comerciales** |
| Stack | React + NestJS 12 + PostgreSQL 16 + Redis 8 + BullMQ · monorepo Nx · Yarn 4 |
| APIs | REST, GraphQL, webhooks, SDKs |

## Veredicto: ✅ APTO CON LIMITACIONES

**Riesgo global: MEDIO** (bajo-medio instalando la última versión taggeada con la configuración endurecida)

## Hallazgos (por gravedad)

### 🔴 Alto — CVEs históricas graves (críticas en versiones antiguas)
Nueve CVEs públicas, varias críticas:
- **CVE-2026-46624** — RCE 9.9: SQLi vía parámetro `timeZone` (groupBy) + PostgreSQL `COPY TO PROGRAM`; requiere que el usuario de Postgres sea superuser. Afecta 1.7.7–1.16.7.
- **CVE-2026-105763** — Fuga 9.6: contraseñas IMAP/SMTP/CalDAV en texto plano vía `/metadata` GraphQL a cualquier miembro del workspace. Afecta 1.20.10–2.6.x. Fix en 2.7.0 (cambio *breaking* en el almacenamiento de cuentas conectadas).
- **CVE-2026-26720** — RCE 9.8 vía `local.driver.ts`. Afecta ≤1.15.0.
- **CVE-2026-85055** — Bypass de permisos de lectura a nivel de campo en predicados de filtros GraphQL/REST. Afecta ≤2.22.0 (CVSS 7.1).
- **CVE-2026-55583** — Exfiltración de historiales de IA entre workspaces de la misma instancia. Afecta ≤2.9.0 (GHSA-v39r-w5vg-j9pp).
- **CVE-2026-44729** — XSS/secuestro de sesión por endpoints de ficheros. Afecta ≤1.18.0 (GHSA-f5h2-3qw5-3qp7).
- **CVE-2026-33975** — Bypass SSRF con IPv4-mapeado-IPv6 en `SecureHttpClientService`. Afecta ≤1.18.0 (CVSS 8.3).
- **CVE-2026-35451** — XSS almacenado en editor BlockNote. Afecta ≤1.20.6 (CVSS 5.7).

**Contexto:** todas afectan versiones antiguas; el código actual (v2.70.0) está por encima de todos los fixes. Riesgo real = instalar versión vieja o no actualizar. Obligatorio plan de parcheo mensual.

### 🟡 Medio — Script de instalación con descarga de código remota
`packages/twenty-docker/scripts/install.sh` y `1-click.sh` descargan `install.sh` desde `raw.githubusercontent.com` (rama de la versión fijada, con reintentos) y lo ejecutan — patrón *curl | bash*. Punto de supply-chain teórico.

### 🟡 Medio — Defaults inseguros en Docker (`docker-compose.yml`)
- Imagen `twentycrm/twenty:${TAG:-latest}` → **no reproducible**.
- Postgres con usuario **`postgres` (superuser) y contraseña `postgres`** — la CVE de RCE requería justamente superuser.
- Puerto 3000 expuesto sin TLS integrado.

### 🟡 Medio — Licencia mixta (legal)
- Self-host para clientes: OK.
- No redistribuir un fork modificado del core sin cumplir AGPL §13.
- Ficheros `@license Enterprise` no usables en producción comercial sin licencia.
- Las apps construidas *sobre* la plataforma (vía Application Interfaces) están exentas de AGPL — explícito en la licencia.

### 🟢 Menor — `.mcp.json`
Ejecuta `npx -y` de paquetes externos (`@modelcontextprotocol/server-postgres`, `@playwright/mcp`, `@upstash/context7-mcp`). Solo afecta al entorno de desarrollo, no al despliegue productivo.

## ✅ Señales positivas verificadas

- **Ningún script `postinstall`/`preinstall`** en los 19 paquetes del monorepo.
- Los `curl` de los ~50 GitHub Actions son health-checks a `localhost` + una consulta a registry.npmjs.org en `publish-npm-packages` — nada de exfiltración.
- `yarn.lock` con resolutions que parchean CVEs transitivas documentadas y comentadas una a una (`tmp` → CVE-2026-49982 y CVE-2026-44705; `yeoman-environment` → CVE-2026-42089; `ajv` → CVE-2025-69873).
- Healthchecks, migraciones y worker separado bien configurados en compose.
- Cadencia de releases semanal y muy activa.

## Pasos de instalación seguro (cuando haga falta)

1. **Nunca `latest`:** fijar `TAG=v2.70.0` o superior en el `.env`.
2. **Postgres endurecido:** usuario no-superuser, contraseña fuerte, red interna sin acceso externo.
3. Generar `APP_SECRET` y `ENCRYPTION_KEY` con `openssl rand -base64 32` por cliente.
4. **Evitar el script 1-click:** clonar el repo en el tag concreto y ejecutar `docker compose up -d` desde `packages/twenty-docker` (código auditado, no descarga remota).
5. Reverse proxy con HTTPS delante del puerto 3000; acceso restringido a la red del cliente.
6. **Plan de actualización mensual** comprometido con el cliente.
7. Integraciones Gmail/Google/Microsoft solo bajo petición, con OAuth propio del cliente.
8. Alternativa sin operación: twenty.com cloud.

## Limitaciones de la revisión

- Revisión estática de clon shallow de `main` (07-dic-2026); no se ejecutó código, scripts, tests ni workflows.
- No se corrió `npm audit` real (requeriría instalar dependencias); dependencias revisadas por muestreo.
- CVEs de fuentes públicas hasta hoy; puede haber vulnerabilidades no publicadas.
- 49.185 ficheros: no revisión exhaustiva línea a línea de `twenty-server`.
- Al reactivar: re-clonar y re-auditar (puede haber CVEs nuevas desde esta fecha).
