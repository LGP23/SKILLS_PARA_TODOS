---
name: suite-youtube
version: 0.1.0
estado: beta
categoria: marketing
description: |
  [ES] Ficha de referencia de una SUITE externa de 16 skills de YouTube (instalada en
  ~\.agents\skills): guion (yt-script), gancho y primeros 15 segundos, título y
  miniatura (yt-package), SEO (yt-seo), descripción y tags, capítulos (yt-chapters),
  edición por transcripción (yt-edit), retención (yt-retention), repurposing a Shorts
  (yt-shorts), plan de subidas (yt-plan), gestión de comentarios (yt-comment),
  auditoría de canal (yt-audit) y viralidad (yt-viral). Origen: colección de terceros.
  Usar para llevar el canal de YouTube de un cliente con método. Disparadores: youtube
  del cliente, guion de vídeo, título y miniatura, qué está fallando mi canal.
  [EN] Reference sheet for an external 16-skill YouTube suite (~\.agents\skills):
  script, packaging, SEO, chapters, editing, retention, shorts, plan, comments,
  channel audit. Triggers: youtube client, video script.
---

# suite-youtube — YouTube con método completo (índice de suite externa)

## Cómo invocarla

- Dilo: "escribe el guion de este vídeo", "¿qué title y thumbnail le pongo?",
  "arregla la retención de los últimos vídeos", "corta esto en Shorts",
  "audita mi canal". El flujo típico: `yt-plan` → `yt-script` → `yt-package` →
  grabación → `yt-edit` → `yt-seo`/`yt-chapters` → publicación → `yt-retention`.
- EN: "write the script", "title and thumbnail", "audit my channel".
- Instalación: suite en la máquina del agente de trabajo (`~\.agents\skills\yt-*`).

## Qué incluye (16 skills)

yt-script (21 fórmulas de gancho), yt-package (título + miniatura lintados contra
truncamiento y reglas de YouTube), yt-seo (descripción, tags y búsqueda), yt-chapters
(capítulos validados contra las reglas propias de YouTube), yt-edit (lista de
decisiones de edición desde la transcripción), yt-retention (leer la curva y decir
qué cambiar), yt-shorts (encontrar los Shorts dentro del vídeo largo), yt-plan
(plan de subidas dimensionado a tu capacidad), yt-comment (respuestas con la voz del
creador), yt-audit (auditoría de canal de principio a fin), yt-viral (lo que funciona
en tu nicho), yt-viral.

## Cuándo usar y cuándo no

- Usar: canal de YouTube de un cliente pyme o de la asociación — con la estrategia
  de `plan-marketing-pyme` detrás.
- No usar: como sustituto de la grabación y del criterio del dueño.

## Origen y licencia

- Colección de terceros; licencia sin declarar — auditar antes de redistribuir.
  Índice de SKILLS_PARA_TODOS. Auditoría global: pendiente.
