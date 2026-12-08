---
name: suite-instagram
version: 0.1.0
estado: beta
categoria: marketing
description: |
  [ES] Ficha de referencia de una SUITE externa de 18 skills de Instagram (instalada
  en ~\.agents\skills): auditoría de lo publicado (ig-audit), plan de semana
  (ig-plan), escritura de reel (ig-reel), carrusel (ig-carousel), caption (ig-caption),
  gestión de comentarios (ig-reply, ig-comment), mensajes (ig-dm), stories (ig-story),
  viralidad (ig-viral), perfil (ig-profile), reutilización de contenido largo
  (ig-repurpose) y humanización de textos (ig-human). Origen: colección de terceros.
  Usar para operar el Instagram de un cliente pyme con método — auditando, planificando
  y escribiendo. Disparadores: instagram del cliente, reel para instagram, auditoría
  de instagram, caption.
  [EN] Reference sheet for an external 18-skill Instagram suite (~\.agents\skills):
  audit, plan, reel, carousel, captions, replies, DMs, stories, viral research,
  profile, repurpose, humanize. Triggers: instagram client, reel, caption.
---

# suite-instagram — Instagram con método completo (índice de suite externa)

## Cómo invocarla

- Dilo: "audita lo publicado de este cliente", "planifica mi semana de Instagram",
  "escribe el reel de la promoción", "redacta el caption y los hashtags",
  "gestiona los comentarios del post de ayer". El agente elige la skill de la suite
  según la tarea; el flujo completo empieza por `ig-audit`.
- EN: "audit my instagram", "plan my week", "write the caption".
- Instalación: suite en la máquina del agente de trabajo (`~\.agents\skills\ig-*`).

## Qué incluye (18 skills)

ig-audit (postmortem de lo publicado), ig-viral (encontrar lo que funciona en el
nicho), ig-plan (calendario y engagement), ig-reel (guion del reel con gancho),
ig-carousel (portada + diapositivas 1080x1350), ig-caption (la línea que sobrevive al
corte), ig-human (humanizar y des-slop), ig-story (secuencia de stories), ig-dm
(mensajes que consiguen respuesta), ig-comment / ig-reply (comentarios propios y ajenos),
ig-profile (rúbrica de perfil 0-100), ig-repurpose (de contenido largo a semana de
reels y carruseles).

## Cuándo usar y cuándo no

- Usar: operación completa de Instagram de un cliente pyme — junto a `plan-marketing-pyme`
  y `contenido-pyme` (que dan estrategia y calendario del conjunto).
- No usar: como autopublicador — el flujo humano (aprobación antes de publicar) no
  se negocia.

## Origen y licencia

- Colección de terceros; licencia sin declarar — auditar antes de redistribuir.
  Índice de SKILLS_PARA_TODOS. Auditoría global: pendiente.
