---
name: html-explainer-video
version: 0.1.0
estado: beta
categoria: marketing
description: |
  [ES] Ficha de referencia de la skill externa html-explainer-video (origen: comunidad,
  colección Fil): convierte un producto, funcionalidad o idea en un vídeo explicativo
  de un minuto terminado — guion (gancho, beneficio, tutorial rápido, prueba), voz
  cuya palabras marcan el reloj, escenas HTML dibujadas de ese reloj y renderizado
  fotograma a fotograma a 2x, montaje con subtítulos, música y capítulos. La forma
  (4:3, 16:9, 1:1, 9:16) y el estilo son entradas. Sin cámara por defecto. Usar para
  explicar cómo funciona un producto o servicio de cliente sin grabar nada. Disparadores:
  vídeo explicativo, cómo funciona, vídeo de lanzamiento, explainer.
  [EN] Reference sheet for the external html-explainer-video skill (Fil collection): a
  finished one-minute explainer video from a script and HTML scenes rendered from one
  clock. Triggers: explainer video, how it works.
---

# html-explainer-video — vídeos explicativos en HTML (referencia externa)

## Cómo invocarla

- Dilo: "hazme un vídeo de un minuto explicando cómo funciona la app del cliente",
  "vídeo de lanzamiento sin cámara", "explainer con nuestros colores y tipografía".
- EN: "make an explainer video", "launch video without filming".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\html-explainer-video`).

## Qué resuelve

Un vídeo terminado (voz + escenas + subtítulos + música) donde cada escena es HTML
dibujado desde un único reloj: redimensionable a cualquier aspecto, en cualquier
estilo de marca, y editable cambiando el guion — sin grabar vídeo ni pagar actores.

## Cuándo usar y cuándo no

- Usar: explicar un producto o servicio de cliente, publicar novedades en redes,
  onboarding de una app.
- No usar: para contenido que requiera personas reales del cliente (ahí: locución
  propia con `voz-marca-local` o `elevenlabs-tts`).

## Qué entrega

MP4 terminado con subtítulos, capítulos y escenas editables.

## Origen y licencia

- Origen: colección de Fil (comunidad). Licencia: verificar antes de redistribuir.
  Ficha de SKILLS_PARA_TODOS. Auditoría: pendiente.
