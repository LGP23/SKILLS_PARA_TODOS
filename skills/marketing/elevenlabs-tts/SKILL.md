---
name: elevenlabs-tts
version: 0.1.0
estado: beta
categoria: marketing
description: |
  [ES] Ficha de referencia de la skill externa elevenlabs-tts (origen: comunidad):
  generación de voz con ElevenLabs a partir de guiones o texto — lee la clave de API
  del entorno o del .env local (NUNCA dentro de la skill), usa perfiles de voz locales
  (nombre/voice_id de la cuenta), parámetros por petición y salida a mp3. Usar para
  locuciones de reels, vídeos y presentaciones con las voces de la cuenta. Disparadores:
  genera la locución, texto a voz, TTS, ponle voz.
  [EN] Reference sheet for the external elevenlabs-tts skill (community): ElevenLabs
  text-to-speech from scripts using local voice profiles; reads the API key from env,
  never hard-coded. Triggers: generate voiceover, TTS.
---

# elevenlabs-tts — locuciones con las voces de la cuenta (referencia externa)

## Cómo invocarla

- Dilo: "genera la locución de este guion", "texto a voz con la voz de marca",
  "prueba esta frase en tres voces".
- EN: "generate the voiceover", "text-to-speech".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\elevenlabs-tts`). Requiere ELEVENLABS_API_KEY en el
  entorno (nunca en el código).

## Qué resuelve

Locuciones profesionales a partir de texto, con perfiles de voz de la cuenta (la voz
clonada de la asociación, cuando esté configurada), parámetros por petición sin
tocar los ajustes guardados, y salida mp3 lista para montar con `html-reel` o
`html-explainer-video`.

## Cuándo usar y cuándo no

- Usar: locuciones para reels y vídeos; pruebas de voz antes de grabar al dueño.
- No usar: sin clave configurada (falla limpio, sin imprimir secretos) — y la clave
  NUNCA va en chat ni en ficheros versionados (regla del repo).

## Qué entrega

Archivo de audio mp3 con la locución.

## Origen y licencia

- Origen: comunidad. Licencia: verificar antes de redistribuir. Ficha de
  SKILLS_PARA_TODOS. Auditoría: pendiente.
