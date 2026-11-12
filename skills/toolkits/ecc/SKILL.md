---
name: ecc
version: 0.1.0
estado: beta
categoria: toolkits
description: |
  [ES] ECC "Everything Claude Code" (affaan-m/ECC) — kit MIT con 63 agentes y 249
       skills para Claude Code (12 agentes / ~37 skills en OpenCode) más AgentShield
       para red team de tu propia configuración. Usar cuando el usuario quiera
       instalar o configurar ECC, pida "un equipo de ingeniería de IA", use
       revisiones con agentes especializados o escaneo de seguridad AgentShield.
       Disparadores: ECC, equipo de ingeniería de IA, instalar ECC, AgentShield.
  [EN] ECC "Everything Claude Code" kit (MIT): 63 agents and 249 skills for Claude
       Code plus AgentShield red team. Triggers: ECC, AI engineering team.
---

# ECC — Everything Claude Code

Sistema de rendimiento de harness de agentes (MIT, OSS gratis; Pro de pago solo para repos privados vía GitHub App). En Claude Code: 63 agentes, 249 skills y 79 comandos legacy. En OpenCode: 12 agentes, 24 comandos y ~16-37 skills con hooks. Repo: https://github.com/affaan-m/ECC — web: https://ecc.tools

## Cuándo usar

- "Instala ECC", "quiero un equipo de agentes de IA"
- Flujos ECC activos: planificar features (`/ecc:plan`), revisar código (`/code-review`), corregir builds (`/build-fix`), escanear seguridad (`/security-scan`), cobertura 80% (`/test-coverage`)

## Instalación por harness (elegir UNO solo)

- **Claude Code (recomendado)**:
  ```
  /plugin marketplace add https://github.com/affaan-m/ECC
  /plugin install ecc@ecc
  ```
  Las `rules` NO se distribuyen con el plugin: copiarlas a mano (solo `rules/common` + tu lenguaje) a `~/.claude/rules/ecc/`. Requiere Claude Code CLI ≥ v2.1.0.
- **OpenCode (instalado en esta máquina)**: `npx ecc-universal install --profile opencode --target opencode --no-hooks` instala en `~/.config/opencode/`: 26 agentes, ~100 comandos y skills curadas a mano (22 de las ~47; el instalador arrastra módulos enteros — recortar borrando carpetas no deseadas en `~/.config/opencode/skills/`).
- **PowerShell/Windows**: `.\install.ps1 --profile minimal --target <harness>`.

## Flujos clave

- `/ecc:plan "..."` → agente planner (+ architect para arquitectura)
- skill `tdd-workflow` → pruebas primero (ROJO/VERDE/MEJORAR)
- `/code-review` → code-reviewer; revisores por lenguaje (go, python, rust, kotlin…)
- `/security-scan` → AgentShield: análisis estático de la configuración; `npx ecc-agentshield scan --opus` añade pipeline rojo/azul/auditor con tres agentes
- `/test-coverage` → objetivo 80%+

## Reglas

- **Nunca apilar métodos de instalación** (plugin + `install.sh`/`npx --profile full` = componentes duplicados). Si ya hay plugin, solo añadir rules a mano.
- No vendor los 249 skills en este repo: ECC se instala desde upstream; aquí solo se documenta.
- Hooks en Claude Code v2.1+: se autocargan del plugin; no declarar campo `hooks` en `plugin.json` (error "Duplicate hooks file").
- Si queda roto: `node scripts/ecc.js doctor` y `repair` antes de reinstalar.