---
name: auditoria-proyecto
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Skill propia de auditoría de proyectos de principio a fin, en cinco fases:
  estructura y contexto, verificación mecánica, lentes de riesgo, bugs por causa
  raíz y informe puntuado para el cliente. Opera también como el LLM-Auditor de un
  bucle de tres agentes (ejecutor · auditor · implementador) que se comunican por
  ficheros (auditoria/informes/ + auditoria/propuestas/), no por chat. Dos
  perfiles: web-pyme (producción estándar) y trading (drift vs golden set,
  sobreajuste, memoria de tesis). Cuándo se usa: auditoría de un proyecto propio
  antes de entregarlo, o ciclo programado del auditor de un bucle de agentes.
  Disparadores: audita este proyecto, auditoría completa, ciclo de auditoría,
  auditoría trading, ¿qué se rompería?, auditoría de estructura, informe de
  auditoría, revisión post-merge. NO usarla para
  auditar repos de terceros antes de instalar (auditoria-repo-github), para
  especificar criterios de aceptación (intent-driven-development) ni como
  sustituto del CI del proyecto.
  [EN] Own full-project audit skill in five phases: structure, mechanical
  verification, risk lenses, root-cause bugs and a scored client report. Also
  runs as the auditor agent in a 3-agent file-based loop. Profiles: web-pyme
  and trading. Not for third-party repo vetting or acceptance-criteria work.
---

# auditoria-proyecto

[ES] Skill **propia** de SKILLS_PARA_TODOS (no es ficha de un tercero): fusiona los
mecanismos más eficientes de cinco fuentes auditadas en una sola auditoría de
proyecto. Produce un informe puntuado y, en modo bucle, propuestas de mejora
numeradas (CHANGE-NNN) que otro agente ejecuta y el ciclo siguiente valida.
[EN] Own SKILLS_PARA_TODOS skill: merges the most efficient mechanisms of five
audited sources into one project audit with a scored report and CHANGE-NNN
proposals.

## ⚠️ Límites duros (primero, siempre)

1. **El auditor nunca modifica código.** Solo escribe informes y propuestas.
   En un bucle de agentes, aplicar cambios es del ejecutor, y solo propuestas
   `aceptadas` (por el operador o por regla).
2. **"Validado con datos" ≠ opinión.** Toda propuesta cita `fichero:línea`,
   medida o métrica comparada. Sin evidencia citable, se queda como observación,
   nunca como propuesta.
3. **Cero datos sensibles en informes versionados.** Informes con datos de
   cliente van a la zona interna, no al repo público (regla 8 del repo).
4. **Cambio sin CHANGE-NNN = bloqueado.** Ni el auditor ni el ejecutor tocan
   nada sin propuesta previa (evidencia, reglas afectadas, test, rollback).
5. **Trabajo programado con candados.** Todo ciclo por cron/automation nace con
   lock + ámbito (símbolos/carpetas) + presupuesto de tokens. Nunca un sweep
   abierto en segundo plano.

## Qué hace — las cinco fases

| Fase | Qué revisa | Fuente del mecanismo |
|---|---|---|
| 0 · Estructura | Árbol, docs de agentes, anti-patrones, métricas M1-M5 | rubrica-estructura (adaptada de folder-structure-protocol, MIT) |
| 1 · Verificación | Build, tipos, lint, tests+cobertura, secretos, diff | verification-loop (ECC, MIT) |
| 2 · Riesgo | Lentes por perfil (web-pyme o trading) | production-audit (comunidad) + perfil trading propio |
| 3 · Bugs | Causa raíz en 4 pasos + tests primero + patrones de IA | systematic-debugging (superpowers, MIT) + ai-regression-testing (ECC, MIT) |
| 4 · Informe | Puntuación 0-100 con bandas y topes + siguiente acción | production-audit + formato cliente propio |

## El bucle de tres agentes (se habla por ficheros)

El chat no es registro de decisiones. Cada proyecto de cliente define su carpeta
de contrato (por defecto `auditoria/` en la raíz):

| Agente | Escribe | No puede |
|---|---|---|
| **LLM-Auditor** (esta skill) | `auditoria/informes/`, `auditoria/propuestas/` | Cambiar código, ejecutar, aplicar cambios |
| **LLM-Ejecutor** | Registro de aplicación en la propuesta; PR o ADR al cerrar | Aplicar cambios sin CHANGE-NNN |
| **Runtime determinista** (trading: motor+alertas; web: CI) | Logs de ejecución | — |
| **Operador humano** | Aprobaciones, reglas invariables del proyecto | — |

Cierre del ciclo: auditor publica `informes/ciclo-NN.md` + propuestas →
ejecutor aplica solo las `aceptadas` → **el ciclo siguiente** valida cada mejora
según su horizonte → `validada` o `rechazada` con datos. Un CHANGE que modifica
reglas se cierra como ADR; uno que modifica código, como PR. El CHANGE nunca es
fuente de verdad.

## Cuándo usarla

- "Audita este proyecto", "auditoría completa antes de entregar al cliente".
- Ciclo programado del auditor en un proyecto con bucle de agentes.
- "¿Qué se rompería?", "¿está listo para lanzar?", revisión post-merge.
- Mejora continua de una estrategia o producto: cada ciclo produce propuestas
  con evidencia y el siguiente valida.

## Cuándo NO usarla

- Auditar un repo de terceros antes de instalarlo → `auditoria-repo-github`.
- Definir criterios de aceptación de una funcionalidad → `intent-driven-development`.
- Bugs ya reproducidos y aislados → depuración directa (esta skill es el método
  cuando la depuración directa no encuentra nada).
- Sustituir el CI del proyecto: es la pasada previa, no la última palabra.

## Cómo se usa

> **Principio de casa — homenaje antes de preguntar:** el auditor investiga
> primero (repo, docs, logs, memoria de tesis) y pregunta solo lo que no puede
> inferirse. Cada pregunta es confirmar/corregir desde lo investigado.

```powershell
# Fase 0 — evidencia barata y local, SIEMPRE primero
git status --short --branch; git log --oneline -20
# árbol de carpetas + presencia de AGENTS.md/CLAUDE.md + docs de navegación
# → rúbrica completa en references/rubrica-estructura.md

# Fase 1 — verificación mecánica (si el proyecto tiene tooling)
npm run build 2>&1 | Select-Object -Last 20          # o python -m build, etc.
npx --no-install tsc --noEmit 2>&1 | Select-Object -First 30
git diff --stat origin/main...HEAD
# → checklist completa en SKILL del bucle y references/plantilla-informe.md
```

1. **Fase 0** — estructura y contexto (rúbrica de references/).
2. **Fase 1** — verificación mecánica; si falla algo, parar y reportar.
3. **Fase 2** — lentes del perfil elegido (references/perfil-web-pyme.md o
   references/perfil-trading.md).
4. **Fase 3** — bugs: reproducir → trazar hacia atrás → arreglar en el origen;
   por cada bug hallado, propuesta de test de regresión. Tests antes que
   revisión IA (los tests no tienen puntos ciegos; la IA sí).
5. **Fase 4** — informe puntuado (references/plantilla-informe.md) y, si el
   ciclo lo pide, propuestas CHANGE-NNN nuevas.

## Informe (resumen del formato)

Una frase con el veredicto, luego: Bloqueadores · Arreglos de alto valor ·
Evidencia revisada · Evidencia que falta · Siguiente acción. Puntuación 0-100
con bandas (0-49 bloqueado · 50-69 arriesgado · 70-84 con reservas · 85-100
fuerte) y **topes obligatorios** (sin rollback, sin auth en datos sensibles o
sin tests del camino crítico → tope 84). Formato completo en
`references/plantilla-informe.md`.

## Origen y licencia

Skill propia, bajo la licencia del repo. Mecanismos adaptados con atribución:
- `verification-loop`, `ai-regression-testing`, `intent-driven-development` — ECC (affaan-m/ECC), MIT.
- `production-audit` — comunidad, reescritura maintainer-safe.
- `systematic-debugging`, `verification-before-completion` — obra/superpowers, MIT.
- rúbrica de estructura — mcmespinaa/folder-structure-protocol, MIT.
- Contrato del bucle de tres agentes — diseño propio con las correcciones C1-C4
  de la auditoría externa (operador determinista, alcance cerrado, candados de
  jobs, horizontes de evaluación). Primer proyecto que lo usa: trading
  algorítmico (`reglas.md` + `auditoria/README.md` de ese repo).

## Referencias

- `references/rubrica-estructura.md` — rúbrica de la Fase 0.
- `references/perfil-web-pyme.md` — lentes de la Fase 2 para webs/SaaS de cliente.
- `references/perfil-trading.md` — lentes de la Fase 2 para trading algorítmico.
- `references/plantilla-informe.md` — informe puntuado + informe de ciclo + plantilla CHANGE-NNN.
- Contrato real de referencia: `reglas.md` y `auditoria/README.md` del proyecto de trading.
- Skills hermanas: `verification-loop`, `ai-regression-testing`, `production-audit`, `edge-strategy-reviewer`, `trader-memory-core`, `position-sizer`.
