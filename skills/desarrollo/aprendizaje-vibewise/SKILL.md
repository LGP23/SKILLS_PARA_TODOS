---
name: aprendizaje-vibewise
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Instala, activa y gobierna VibeWise en OpenCode: modo de aprendizaje
       primero (checkpoints de diseño antes de que el agente escriba código),
       con notas de aprendizaje por proyecto. Úsala cuando alguien pida
       instalar VibeWise, activar el modo aprendizaje en un proyecto,
       actualizarlo o re-auditar el repo upstream.
       Disparadores: instalar vibewise, modo aprendizaje, vibe-wise-learn,
       aprender mientras codifico, re-auditar vibewise.
       Cuándo NO usarla: si el pedido es una skill propia del catálogo o una
       auditoría genérica de otro repo (usa auditoria-repo-github).
  [EN] Installs, activates and governs VibeWise on OpenCode: a
       learning-first mode (design checkpoints before the agent writes code)
       with per-project learning notes. Triggers: install vibewise,
       learning mode, vibe-wise-learn, learn while coding, re-audit vibewise.
---

# Aprendizaje VibeWise (OpenCode)

[ES] Esta skill gobierna el uso del plugin de terceros **VibeWise**
(`simonaden/vibe-wise-opencode`, adaptación de `nykooi1/vibe-wise`) en las
máquinas de la asociación. El código del plugin **nunca se versiona aquí**
(regla 4 de GOBERNANZA): vive en `~/.config/opencode/` y esta skill solo
documenta su instalación segura, su uso y su actualización.

## Qué es VibeWise

Plugin "learning-first": antes de escribir código, el agente pregunta cómo
abordarías el problema, repasa trade-offs y solo implementa lo que apruebas
(checkpoints de construcción, diseño e implementación). Guarda notas de
aprendizaje en `.vibe-wise/` dentro del proyecto, sin backend ni telemetría.

## Cuándo usarla

- Instalar el plugin en una máquina nueva del equipo.
- Activar el modo aprendizaje en un proyecto (`/vibe-wise-learn`).
- Actualizar el plugin upstream (exige re-auditoría primero).
- Re-auditar el repo cuando cambie el commit de referencia.

## Cuándo NO usarla

- En proyectos de clientes pymes: solo equipos internos de la asociación.
- Si el repo upstream cambia de commit: primero `auditoria-repo-github`.

## Instalación segura

Ancla siempre al commit auditado; nunca instales "última versión de main"
a ciegas.

```bash
git clone https://github.com/simonaden/vibe-wise-opencode
cd vibe-wise-opencode
git checkout f6bdff04707f84eedb8a3d679f3fe5685928d9fc   # commit auditado
python tests/test_install.py                            # 4 pruebas, 0 fallos
python install.py                                       # copia 6 archivos a ~/.config/opencode/
```

Tras instalar, reinicia OpenCode. Comandos disponibles:

- `/vibe-wise-learn` — inicia o reanuda el modo aprendizaje del proyecto.
- `/vibe-wise-reset` — reinicia las notas con previsualización, confirmación
  explícita y copia de seguridad.

## Estado de la auditoría (2026-12-06)

- Veredicto: **APTO CON LIMITACIONES**, riesgo BAJO–MEDIO.
- Código auditado: `install.py`, plugin `vibe-wise.ts`, skills y `reset.py`.
  Sin red, sin exec, sin dependencias de terceros, sin GitHub Actions.
- El detalle completo está en
  [references/auditoria-2026-12-06.md](references/auditoria-2026-12-06.md).
- Limitación vigente: 1 solo commit, 0 estrellas, autor sin historial
  verificable. Por eso el commit está anclado.

## Actualización

Si el repo upstream tiene cambios nuevos:

1. Ejecuta `auditoria-repo-github` sobre el commit nuevo.
2. Solo con veredicto APTO: repite la instalación anclando al commit nuevo.
3. Registra la fecha y el commit en `references/`.

## Higiene en cada proyecto donde se active

- Añade `.vibe-wise/` al `.gitignore` del proyecto (pregunta antes de
  modificarlo si no lo está).
- Nunca guardes secretos ni transcripciones en las notas: lo impone el
  propio plugin, verifícalo en revisiones.
