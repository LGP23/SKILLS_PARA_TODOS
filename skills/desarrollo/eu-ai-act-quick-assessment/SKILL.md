---
name: eu-ai-act-quick-assessment
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa eu-ai-act-quick-assessment-oliver-
  schmidt-prietz (instalada en ~\.agents\skills): triaje rápido de 15-25 minutos para
  la clasificación preliminar y evaluación de cumplimiento del Reglamento Europeo de
  IA. Se activa con "haz una evaluación rápida del AI Act", "¿nos aplica el Reglamento
  de IA?", "clasificación preliminar", "Schnellprüfung". Es el PRIMER paso: si sale
  que aplica, se pasa al mapper completo. Disparadores: evaluación rápida AI Act,
  ¿aplica el reglamento de IA?, clasificación preliminar.
  [EN] Reference sheet for the external EU AI Act quick assessment skill: 15-25 minute
  triage for preliminary classification and compliance. Triggers: quick AI Act check.
---

# eu-ai-act-quick-assessment — ¿nos aplica el Reglamento de IA? (referencia externa)

## Cómo invocarla

- Dilo: "haznos una evaluación rápida del AI Act", "¿este sistema de IA nos obliga a
  algo?", "clasificación preliminar del sistema que queremos montar".
- EN: "quick AI Act assessment", "does the AI Act apply to us".
- Instalación: máquina del agente de trabajo (`~\.agents\skills\eu-ai-act-quick-
  assessment-oliver-schmidt-prietz`).

## Qué resuelve

En 15-25 minutos, la primera respuesta honesta a "¿el Reglamento Europeo de IA nos
obliga?": clasificación preliminar del sistema y evaluación inicial de
cumplimiento — suficiente para saber si el proyecto necesita el mapeo completo.

## Cuándo usar y cuándo no

- Usar: en CUALQUIER propuesta a cliente pyme que incluya IA (chatbots,
  reconocimiento, automatización) — paso estándar junto a `propuesta-pyme`.
- No usar: como asesoramiento jurídico definitivo — si aplica, sigue con el mapper
  y abogado.

## Qué entrega

Clasificación preliminar + siguiente paso recomendado (mapper o descarto razonado).

## Origen y licencia

- Origen: skills de oliver-schmidt-prietz en `~\.agents\skills`; licencia sin
  declarar — auditar antes de redistribuir. Ficha de SKILLS_PARA_TODOS. Auditoría:
  pendiente.
