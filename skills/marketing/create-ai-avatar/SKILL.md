---
name: create-ai-avatar
version: 0.1.0
estado: beta
categoria: marketing
description: |
  [ES] Ficha de referencia de la skill externa create-ai-avatar (origen: comunidad):
  avatar de IA del propio usuario — gemelo digital en HeyGen entrenado con minutos de
  vídeo propio que dice líneas nunca grabadas, con la propia voz de ElevenLabs,
  sincronizada al motor que mejor mueve la boca. Cubre elegir y unir tomas, entrenar,
  consentimiento, creación de la voz, render en tres motores y comparación boca a boca
  contra el metraje real. Solo rostro y voz propios o de quien dé consentimiento
  documentado. Usar como alternativa a digital-twin cuando el cliente quiere la
  plataforma HeyGen. Disparadores: avatar de IA, gemelo en HeyGen, vídeo hablado sin
  grabar.
  [EN] Reference sheet for the external create-ai-avatar skill (community): HeyGen
  digital twin trained on your own footage, with your ElevenLabs voice; consent
  required. Triggers: AI avatar, HeyGen twin.
---

# create-ai-avatar — el gemelo en plataforma (referencia externa)

## Cómo invocarla

- Dilo: "monta mi avatar de IA en HeyGen", "quiero decir en vídeo cosas que no he
  grabado", "compara los tres motores de lipsync y elige el mejor".
- EN: "build my HeyGen avatar", "compare the lipsync engines".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\create-ai-avatar`).

## Qué resuelve

El flujo HeyGen completo con juicio técnico: selección de tomas propias, entrenamiento,
voz de ElevenLabs con etiqueta, render en Avatar V/IV/III y comparación boca a boca
contra el metraje real para elegir el motor que mejor imita al dueño.

## Cuándo usar y cuándo no

- Usar: cuando el cliente decide pagar la plataforma HeyGen y quiere su doble en
  vídeo recurrente.
- No usar: sin grabaciones propias suficientes, ni con rostros de terceros sin
  consentimiento documentado — jamás.

## Qué entrega

Avatar entrenado + voz acoplada + render comparado con el elegido documentado.

## Origen y licencia

- Origen: comunidad. Licencia: verificar antes de redistribuir. Ficha de
  SKILLS_PARA_TODOS. Auditoría: pendiente.
