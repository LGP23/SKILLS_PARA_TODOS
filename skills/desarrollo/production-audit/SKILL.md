---
name: production-audit
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa production-audit (origen: comunidad):
  auditoría de preparación para producción basada solo en evidencia local — sin enviar
  datos del repo a servicios externos. Repasa configuración, dependencias, logs, manejo
  de errores y puntos de fallo antes de un lanzamiento, una revisión post-merge o cuando
  alguien pregunta "¿qué se rompería en producción?". Disparadores: auditoría de
  producción, preparado para lanzar, qué se rompe en producción, revisión post-merge.
  [EN] Reference sheet for the external production-audit skill (origin: community):
  local-evidence production-readiness audit without sending repo data to external
  services. Triggers: production audit, launch readiness, what breaks in prod,
  post-merge review.
---

# production-audit — auditoría de producción (referencia externa)

## Cómo invocarla

- Dilo: "audita si esto está listo para producción", "¿qué se rompería en producción?",
  "revisión post-merge de preparación".
- EN: "audit production readiness", "what breaks in prod".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\production-audit`). En otro equipo: instalar desde la
  colección de origen o copiar la carpeta.

## Qué es y qué resuelve

Repaso de preparación para producción usando SOLO evidencia local (código,
configuración, logs): nada del repo sale a servicios de auditoría externos. Cubre
configuración, dependencias, gestión de errores, observabilidad y puntos de fallo
típicos del día de lanzamiento.

## Cuándo usar y cuándo no

- Usar: pre-lanzamiento, tras un merge grande, o cuando un cliente pyme pregunta con
  miedo "¿y si se rompe?".
- No usar: como sustituto de la auditoría de seguridad (`security-review` en esta
  balda, `security-audit` para TradingView) ni de pruebas reales (`browser-qa`).

## Qué entrega

Informe de preparación con hallazgos por gravedad, lo que falta y un plan mínimo de
remediación, todo redactado para explicar en llano el riesgo.

## Origen y licencia

- Origen: comunidad (colección pública de skills). Licencia: verificar la del autor
  antes de cualquier redistribución. Esta ficha es de SKILLS_PARA_TODOS.
- Auditoría de seguridad: pendiente de revisión completa.
