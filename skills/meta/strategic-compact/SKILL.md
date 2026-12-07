---
name: strategic-compact
version: 0.1.0
estado: beta
categoria: meta
description: |
  [ES] Ficha de referencia de la skill externa strategic-compact (origen: ECC): sugiere
  compactar el contexto manualmente en momentos lógicos del trabajo — para conservar lo
  importante a través de las fases de una tarea — en lugar de aceptar la
  auto-compactación arbitraria. Usar cuando la sesión se acerca al límite de contexto y
  hay una fase natural de cambio (fin de un plan, antes de implementar). Disparadores:
  compactar el contexto, la sesión está llena, compaction estratégica.
  [EN] Reference sheet for the external strategic-compact skill (origin: ECC): suggests
  manual context compaction at logical task-phase intervals instead of arbitrary
  auto-compaction. Triggers: compact context, session near limit.
---

# strategic-compact — compactar en el momento adecuado (referencia externa)

## Cómo invocarla

- Dilo: "compacta el contexto ahora que acabamos de cerrar esta fase", "la sesión va
  llena, ¿es buen momento para compactar?".
- EN: "compact now, this phase is done", "should we compact?".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\strategic-compact`).

## Qué es y qué resuelve

La auto-compactación llega cuando el límite lo exige — no cuando conviene al trabajo —
y puede cortar por la mitad una decisión importante. Esta skill sugiere compactar
manualmente en los cambios de fase (fin del plan, antes de implementar), conservando
lo que importa para la siguiente fase.

## Cuándo usar y cuándo no

- Usar: en sesiones largas con fases marcadas (planear → construir → verificar).
- No usar: en sesiones cortas; no compactes sin necesidad.

## Qué entrega

Recomendación de momento de compactación y qué conservar en el resumen.

## Origen y licencia

- Origen: colección ECC (affaan-m/ECC). Ficha de SKILLS_PARA_TODOS; verificar licencia
  del pack antes de cualquier redistribución del original.
- Auditoría de seguridad: pendiente de revisión completa.
