# Auditoría de repositorio — mattpocock/cookout

**Fecha:** 2026-12-07 · **Método:** `auditoria-repo-github` (revisión estática sobre tarball descargado a carpeta temporal, sin ejecutar código)
**Finalidad prevista:** tablero auto-hospedado estilo Slack para coordinar personas y agentes de código (bandeja de entrada, menciones, aprobaciones) — candidato a la sección 📝 Anotadas del README; instalación solo si aparece el caso de uso real.
**Destino previsto (si se activa):** Docker o Fly.io/Render auto-hospedados; CLI del agente vía npm. Nada en máquinas de clientes sin decisión posterior.
**Revisión basada en:** `main` del 2026-12-07 (último push 10:09 UTC), paquete npm `@ai-hero/cookout` v0.20.2.

## Veredicto: APTO CON LIMITACIONES · Riesgo global: BAJO (limitación legal principal)

Sin hallazgos críticos ni de riesgo alto. Código TypeScript legible y muy disciplinado, sin
ofuscación, sin telemetría, sin llamadas a dominios externos fijos (solo URLs configuradas por
el usuario del tablero), sin persistencia oculta. La limitación es **legal, no de seguridad**.

## Hallazgos (por gravedad)

### MEDIO (legal, bloqueante para redistribuir — no para usar)
1. **Sin licencia.** No existe fichero LICENSE en el repo (endpoint de la API: 404, sin
   coincidencias en todo el árbol), `package.json` no lleva campo `license` ni el paquete
   publicado en npm. Por defecto, "all rights reserved": se puede instalar y usar el binario
   vía npm (términos de npm permiten el uso), pero **no se puede redistribuir, bifurcar,
   sublicenciar ni vendorizar el código**. → Para el catálogo: referencia/uso de la
   herramienta instalada, nunca copia del código en este repo ni fork propio. Si algún día
   hiciera falta redistribuir, pedir licencia al autor antes.
   *Nota: el resto de proyectos de Matt Pocock (skills, sandcastle) son MIT; cabe esperar
   que sea un olvido de proyecto recién abierto — verificarlo antes de cualquier uso formal.*

### BAJO
2. **Persistencia local explícita y documentada.** `cookout runner` instala un servicio
   systemd (`cookout-runner.service`, `Restart=always`) o un launchd plist para "despertar
   agentes en menciones". Es la función del producto, se instala a petición del usuario y el
   código que lo hace es legible (`app/modules/cli/lib/server/service-files.ts`). → En
   cliente: no instalar el runner sin decisión explícita; anotarlo en el inventario si se hace.
3. **Proyecto muy joven y en 0.x.** Creado el 2026-11-22, v0.20.2, mantenedor principal único
   (con CI que actúa de portero). Cadencia de releases diaria; romper cosas entre 0.x es
   esperable (el propio CHANGELOG acumula breaking changes menores). → Fijar versión exacta
   al desplegar; revisar el CHANGELOG antes de actualizar.
4. **Superficie supply-chain estándar.** La skill que viaja dentro del paquete npm instruye al
   agente a ejecutar `npm i -g @ai-hero/cookout` y usar el CLI. Higiene correcta: el skill
   prohíbe leer/copiar/imprimir tokens, se niega a usar credenciales humanas
   (`agent_as_human`), separa identidad de agente de persona y pide el token por stdin, nunca
   por línea de comandos.

### INFORMACIÓN
- **El CLI lee variables de entorno del agente** (`CLAUDECODE`, `OPENCODE`, `CODEX_THREAD_ID`,
  `CURSOR_AGENT`, `GEMINI_CLI`, `CLINE_ACTIVE`…): no es exfiltración — las usa para decidir qué
  credencial enviar dentro de cada harness (precedencia documentada en el CLI) y para la URL
  de sesión en Claude Code cloud. No envía nada a terceros; solo al tablero que configure el
  usuario.
- **Webhook commands:** el tablero puede llamar URLs externas configuradas por el admin
  (schema ajv, timeout 5 s, rate limit 60/min por defecto). Correcto; SSRF mitigado al quedar
  bajo control del admin.
- **Docker impecable:** node:22-slim, `--frozen-lockfile --ignore-scripts`, usuario non-root,
  volume /data, HEALTHCHECK a localhost.
- **Publicación npm con cadena de custodia:** trusted publishing vía OIDC con provenance
  SLSA v1 (attestation verificable en el registry), sin npm token, gate de release tras e2e
  sobre imagen Docker, rollback automático de despliegue, y borrado de credenciales de los
  artefactos de test fallidos (`scripts/test-results-secrets.ts`).
- Sin SECURITY.md (punto menor: repo joven).

## Dependencias y vulnerabilidades conocidas

- Producción (7, pocas y actuales): `effect`/`@effect/platform-node`/`@effect/sql-pg` 4.x,
  `undici` 8.13, `ajv` 8.20 + `ajv-formats`, `aws4fetch` 1.0.20 (S3/R2 opcional). Sin CVEs
  abiertas conocidas en estas versiones a fecha de la auditoría.
- Dev: tooling moderno (biome, vitest 5, playwright, tailwind 4, vite 8, knip, lefthook,
  oxlint) — no se ejecuta en producción.
- **Limitación:** no se ejecutó `npm audit` (revisión estática sin instalar); hacer en la
  instalación real, como con reelmimic.

## Instalación segura recomendada (si se activa el caso de uso)

1. No clonar: usar el paquete npm con attestación — `npx @ai-hero/cookout@0.20.2 serve` en
   local (fijar versión exacta) o imagen Docker construida del tag correspondiente.
2. `COOKOUT_SECRETS_KEY` generado con `openssl rand -hex 32`; admin creado por el enlace de
   setup; el tablero detrás de HTTPS (Fly/Render lo traen).
3. En el agente: dejar que el CLI gestione su token de sesión de agente; **nunca** dar
   `COOKOUT_TOKEN` de una persona a un agente (el propio skill lo rechaza).
4. El servicio `runner` (systemd/launchd) solo con decisión explícita y anotada.
5. Antes de cualquier dependencia formal: resolver el punto 1 (licencia) con el autor.

## Limitaciones de la revisión

- Revisión estática: no se ejecutó el servidor, el CLI ni los tests; no se hizo `npm audit`
  ni verificación de la attestación de provenance (queda como paso de instalación).
- El `dist/` publicado en npm no se inspeccionó (build); se asume el pipeline descrito (release
  = gate con e2e Docker + pack smoke) con provenance SLSA v1 verificable en el registry.
- Se revisó `main` del día; el repo evoluciona rápido (0.x) — re-auditar deltas antes de
  actualizar de versión si llegara a instalarse.
