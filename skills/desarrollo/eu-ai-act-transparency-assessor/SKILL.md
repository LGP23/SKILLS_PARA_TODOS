---
name: eu-ai-act-transparency-assessor
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa eu-ai-act-transparency-assessor-oliver-
  schmidt-prietz: evalúa qué obligaciones de TRANSPARENCIA del Reglamento Europeo de
  IA (arts. 50(1)-(5)) aplican a un sistema — revelación de chatbot, marcado de
  contenido sintético (deepfakes), avisos de reconocimiento de emociones y
  biometría, y el deber de marcado legible por máquina — según el Código de Prácticas
  de Transparencia de Contenido Generado por IA y las guías del art. 50. Produce un
  mini-informe formal y una lista de cumplimiento con vacíos señalados. Disparadores:
  transparencia del AI Act, marcar contenido de IA, chatbot y obligación de avisar.
  [EN] Reference sheet for the external EU AI Act transparency assessor skill:
  art. 50(1)-(5) transparency obligations — chatbot disclosure, synthetic content
  marking, emotion/biometrics notices.
---

# eu-ai-act-transparency-assessor — ¿hay que avisar de que es IA? (referencia externa)

## Cómo invocarla

- Dilo: "¿qué obligaciones de transparencia nos aplican?", "¿hay que marcar los
  contenidos generados por IA del cliente?", "el chatbot, ¿debe avisar de que no es
  humano?".
- EN: "AI Act transparency obligations", "do we need to mark AI content".
- Instalación: máquina del agente de trabajo (`~\.agents\skills\eu-ai-act-transparency-
  assessor-oliver-schmidt-prietz`).

## Qué resuelve

La parte MÁS VISIBLE del reglamento para pymes: cuando hay que avisar de que
interactúan con IA, marcar imágenes/textos generados, y cómo hacerlo de forma legible
por máquina — con el código de prácticas de 2026 como referencia.

## Cuándo usar y cuándo no

- Usar: cuando la propuesta incluye chatbots, generación de imágenes o textos para
  clientes — junto a `legal-marketing`.
- No usar: como opinión jurídica formal — documento de trabajo para el abogado.

## Qué entrega

Mini-informe de transparencia + checklist por obligación con vacíos señalados.

## Origen y licencia

- Origen: oliver-schmidt-prietz; licencia sin declarar — auditar antes de
  redistribuir. Ficha de SKILLS_PARA_TODOS. Auditoría: pendiente.
