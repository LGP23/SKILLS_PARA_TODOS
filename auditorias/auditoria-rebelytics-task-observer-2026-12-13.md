# Auditoría de repositorio — rebelytics/one-skill-to-rule-them-all (skill `task-observer`)

**Fecha:** 2026-12-13 · **Método:** `auditoria-repo-github` (clonado en carpeta temporal
con `--depth 50`; revisión estática de README, licencia, workflow, hook, los 11 scripts,
SKILL.md y `references/environments.md`; búsqueda de patrones de riesgo y de dominios
externos; **sin ejecutar ningún script, eval ni workflow**)
**Finalidad prevista:** valorar la instalación en local de la meta-skill `task-observer`
(observa sesiones y propone mejoras de skills propias con aprobación del usuario).
**Destino previsto (si se aprueba):** `.opencode/skills/` de este repo de trabajo
(carpetas ignoradas por git) + ficha y auditoría propias en el repo público.
**Revisión basada en:** `main` @ commit `407f62489d7553c67e7579c4f16ecd20f05371c2`
(2026-12-04), skill v3.14.0, licencia CC BY 4.0.

## Veredicto: APTO CON LIMITACIONES — Riesgo global: MEDIO

Skill grande, documentada y con cultura de seguridad real (SECURITY.md propio, issues de
calidad abiertas, auditorías externas). **Sin dependencias**: no hay `package.json`,
lockfile, `requirements.txt` ni `pyproject.toml` en todo el árbol; los scripts son bash +
Python de librería estándar. El riesgo no está en código oculto sino en **qué le pide
hacer al agente**: una receta documentada de Windows que elude la execution policy y
sale del sandbox, y un registro siempre-activo que puede copiar contenido de sesiones a
una carpeta de usuario. Ambas son evitables con las limitaciones de abajo.

## Hallazgos (por gravedad)

### MEDIO
1. **Receta "far-side" de Windows: escape de sandbox + elusión de execution policy.**
   `references/environments.md` (l. 1618–1661) documenta cómo lanzar un `.cmd` vía
   `explorer.exe` (para ejecutar **fuera** del contexto de la app) usando
   `powershell.exe -EncodedCommand` (base64, que la execution policy **no gobierna**
   porque solo gobierna ficheros `.cmd`/`.ps1`). El propio texto lo declara: *"a
   deliberate step outside the agent's own execution context"*, exige **sí explícito
   del usuario en esa misma sesión**, prohíbe uso silencioso y avisa de que la política
   pudo estar puesta a propósito. Snyk lo marca CRITICAL (E004) pero su propio análisis
   concluye *"risky rather than malicious"* (score 0.30). *Aplicación para nosotros:*
   **no usar nunca esta receta** — ni en máquinas nuestras ni de cliente; en Windows
   nuestro, Git Bash + Python ya cubren lo que la receta resuelve.
2. **Activación siempre-activa y volcado de contenido de sesión.** La descripción pide
   invocarse *"before the FIRST tool call of any session"* y el log de observaciones
   vive en una carpeta de usuario (`~/.claude/...` o `[shared folder]/skill-observations/`).
   Issue propio reconocido (#"Confidentiality at logging time"): un proyecto cuyos
   detalles deben quedarse dentro puede copiarse al log de ámbito usuario. *Aplicación:*
   bajo `SEGURIDAD_OPERATIVA.md`, cualquier espacio de observación que toque datos de
   cliente va a `Documents\INTERNO\` (zona interna, fuera de git) — nunca a una carpeta
   pública ni sincronizada. Coste añadido: ~10.000 tokens por sesión en SKILL.md.

### BAJO
3. **Exposición a contenido de terceros (inyección indirecta).** La revisión semanal
   opcional puede leer un tracker/inbox que el usuario nombre (`[FEEDBACK CHANNELS]`):
   ahí terceros pueden colar texto. Snyk W011. Mitigación propia del repo: el texto
   externo es *dato a clasificar, nunca instrucción* — mismo principio que ya aplicamos
   con `extract-taste`. *Aplicación:* no configurar canales de feedback ajenos, o
   tratarlos siempre como datos.
4. **Registro de hooks en el harness.** `plugins/task-observer-flush/hooks/register.ts`
   (revisado íntegro) solo cuenta llamadas de herramienta y añade un **recordatorio de
   texto** si la sesión no escribió en el log; lee/escribe solo ficheros locales, sin
   red. La activación completa añade hooks SessionStart/PreToolUse y un bloque en
   `CLAUDE.md` (Snyk W013). Todo opt-in y reversible, pero modifica la configuración
   del agente: revisar cada línea antes de aceptarla.
5. **`evals/run.sh` lanza `claude -p` (headless) contra fixtures.** Solo afecta si
   ejecutamos la suite de evals (cuesta una llamada de modelo por turno y run; puede
   escribir en tu workspace real si se pasa `--no-isolate`). *Aplicación:* no correr
   evals; el repo no las incluye en la skill instalada.
6. **Búsqueda amplia (con poda) del árbol HOME.** `session-start-scan.sh` recorre
   `$HOME/.claude` y `CLAUDE_CONFIG_DIR` para localizar el log (poda `Library`,
   `.Trash` — l. 788–830), y `new-observation.sh` usa globos/builtins en vez de `ls`
   para no heredar alias de perfil. Es lectura para localizar el workspace, no
   exfiltración, pero conviene saberlo.

### INFORMATIVO
7. **Superficie de código revisada.** 11 scripts bash + 2 Python
   (`migrate-log.py`, `validate-skill-bundle.py`, 254 KB con selftest). Sin `eval`,
   sin `curl`/`wget`/red, sin `pip install`/`npm install`, sin escritura de perfiles
   (`~/.bashrc` y cía: cero coincidencias), sin `git push`/`git commit` —
   `stage-patch.sh` solo prepara ficheros, nada de operaciones remotas. Los únicos
   `rm -rf` son `trap 'rm -rf "$t"' EXIT` sobre directorios scratch propios.
   Dominios externos: todos son enlaces de documentación/comunidad en README
   (Reddit, Medium, prensa…) — ninguno es contactado por código.
8. **CI (`.github/workflows/release-bundle.yml`):** solo en evento `release`;
   valida el bundle con su propio validador y lo adjunta con `gh release upload` usando
   `GITHUB_TOKEN`. Sin `pull_request_target`, sin ejecución de PRs ajenos.
9. **Auditorías externas (skills.sh):** Socket **Pass** (2026-12-06: inyección,
   exfiltración, obfuscación, patrones sospechosos) · Gen Agent Trust Hub **Pass** ·
   Snyk **Fail** (2026-12-05: E004 CRITICAL = la receta Windows del punto 1, W011 y
   W013 = puntos 3 y 4; score 0.30 en los tres).
10. **Madurez:** creado 2026-02-15, 575 commits, último commit 2026-12-04, 4.173 ★,
    ~23,2K instalaciones, `SECURITY.md` con política clara (solo la última versión se
    parchea), 39 issues abiertos — casi todos de calidad/comportamiento, dos con
    seguridad reconocida (confidencialidad del log; un fetch aguas arriba sin opt-in en
    un paso de revisión). Un solo mantenedor principal (Eoghan Henn).

## Dependencias y vulnerabilidades conocidas

- **Dependencias de terceros: ninguna** (sin manifiestos de paquetes). Requisitos
  implícitos: bash (Git Bash en Windows), Python 3 stdlib, y opcionalmente el harness
  del agente (Claude Code / OpenCode) con hooks.
- **Vulnerabilidades conocidas:** no aplica — no hay cadena de dependencias que
  auditar en OSV/npm. El riesgo es de comportamiento (puntos 1–4), no de CVE.

## Recomendaciones

1. Instalar **solo en local** (`.opencode/`, gitignored) y documentarla como ficha
   propia en `skills/herramientas/` — misma ruta que `extraccion-estilo-referencia`.
2. **Límite duro en la ficha:** no usar jamás la receta "far-side" de
   `environments.md` (punto 1) en ninguna máquina; no activar canales de feedback
   ajenos (punto 3).
3. Fijar commit upstream (`407f624`) y reauditar antes de actualizar — es un repo con
   cadencia alta (v3.x en diez meses).
4. El espacio de observaciones (`skill-observations/`) tratarlo como **zona interna**:
   si puede contener datos de cliente, vive en `Documents\INTERNO\`, nunca en una
   carpeta pública ni sincronizada (regla de su propio README: *"writable only by
   you"*).
5. Si se instala, empezar con el núcleo (SKILL.md + scripts) **sin** hooks de sesión
   ni bloque de activación, y valorar después el coste de ~10K tokens/sesión.

## Pasos seguros de instalación (si procede)

```bash
# 1) Solo en local, commit upstream fijado (reauditar si cambia)
npx skills add https://github.com/rebelytics/one-skill-to-rule-them-all \
  --skill task-observer -y -a opencode
# (skills.sh lo instala en .agents/ → mover a .opencode/skills/ como hicimos
#  con extract-taste; .agents/ y skills-lock.json ya están en .gitignore)
# 2) Verificar qué ha traído antes de nada
ls .opencode/skills/task-observer
# 3) Nada de hooks/activación hasta leerlos; sin evals; sin receta far-side
```

## Limitaciones de la revisión

- Revisión **estática**: no se ejecutó ningún script, ni el validador, ni `evals/`,
  ni los hooks.
- No se auditaron los otros archivos del repo (`OPEN-SKILL-LIBRARY.md`,
  `CONTRIBUTING.md`, plantillas de issues): documentación sin código ejecutable.
- Veredicto válido para `main` @ `407f624` (2026-12-04); reauditar si cambia el
  commit fijado o si se activan hooks/receta Windows.
- La auditoría de Snyk es del 2026-12-05 sobre el bundle publicado; la nuestra es
  del código fuente del 2026-12-04. Coinciden en los tres hallazgos.

---
[EN] Static audit of rebelytics/one-skill-to-rule-them-all (task-observer) on main
@ 407f624, skill v3.14.0, CC BY 4.0. Verdict: APPROVED WITH LIMITATIONS — MEDIUM RISK.
No dependencies, no network in scripts, no eval/exfiltration, CI only on release,
Socket and Agent Trust Hub Pass. Main findings: (1) a documented Windows "far-side"
recipe that escapes the app sandbox and bypasses execution policy via explorer.exe +
EncodedCommand, gated on explicit user consent (Snyk E004 CRITICAL) — never use it;
(2) always-on activation logs session content to a user-scope folder (keep any
client-data workspace in Documents\INTERNO\); (3) optional feedback channels are an
indirect prompt-injection surface; (4) flush hook is local-only text reminders.
Install local-only with pinned commit; no hooks, no evals, ~10K tokens/session cost.
