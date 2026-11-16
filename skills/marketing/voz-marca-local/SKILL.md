---
name: voz-marca-local
version: 0.1.0
estado: beta
categoria: marketing
description: |
  [ES] Ficha de Voicebox (jamiepine/voicebox): estudio de voz open source que
       corre 100% local en el PC del cliente — clona la voz propia, genera TTS
       con varios motores y produce locuciones para reels, spots y IVR sin
       créditos ni nube. Estado: pendiente de probar. Usar cuando una pyme
       necesite locuciones para contenido o campañas y no quiera pagar
       ElevenLabs, o pida privacidad de audio. Cuándo NO usarla: voces de
       terceros sin permiso (jamás), ni TTS en nube con cuenta del cliente
       (elevenlabs-tts global) si el cliente lo prefiere.
       Disparadores: voicebox, locución gratis, clonar mi voz, voz para reels,
       TTS local, locución sin pagar.
  [EN] Reference card for Voicebox (jamiepine/voicebox): open-source local voice
      studio — clone your own voice, TTS with several engines, free voiceovers
      for reels and ads. Status: untested. Triggers: voicebox, local TTS, voice clone.
---

# Voz de Marca Local (Voicebox)

Locuciones gratis y 100% locales: el audio del cliente **nunca sale de su ordenador**.
[Voicebox](https://github.com/jamiepine/voicebox) (open source) agrupa varios motores
TTS y de clonado de voz detrás de una interfaz, con dictado en cualquier app. Es la
alternativa local a ElevenLabs para el universo marketing.

## Cuándo usarla

- Locución para reels/stories (`contenido-pyme`) o anuncios de campaña (`campania-pyme`).
- IVR o telefonía del negocio: mensaje de espera, centralita.
- Cliente sensible a privacidad: audio que no viaja a la nube.

## Cuándo NO usarla

- Clonar la voz de **otra persona** sin consentimiento documentado — jamás, sin excepciones.
- El cliente ya paga ElevenLabs y prefiere su calidad → usar `elevenlabs-tts` (global).
- Equipo sin GPU y sin margen: algunos motores de clonado exigen hardware; la ficha
  `references/guia-voicebox.md` anota requisitos honestos — no instalar "a ver si va".

## Estado y reglas de esta ficha (herramienta externa)

- **Estado: pendiente de probar** — no se garantiza comportamiento hasta la primera
  instalación en un cliente real; tras probar, actualizar esta ficha con la versión
  verificada (regla de gobernanza para herramientas externas).
- Fuente: `jamiepine/voicebox` en GitHub. Auditar el repo antes de instalar
  (`auditoria-repo-github`) y preferir instalador/binario oficial del propio repo.
- El nombre de la skill describe la función (voz local de marca), no la marca.

## Cómo se usa (flujo previsto — verificar en la primera instalación real)

```bash
# 1. Auditar e instalar (Windows): seguir el repo oficial; anotar versión y requisitos
#    https://github.com/jamiepine/voicebox
# 2. Auditar repo primero:
npx skills run auditoria-repo-github   # o manual: revisar README/instaladores/scripts
# 3. Clonar la voz PROPIA (del cliente) con grabaciones suyas, consentimiento documentado
# 4. Generar la locución del guion aprobado y entregarla en marketing/campanias/ o contenido
```

1. **Guion primero, voz después:** el texto se aprueba con la voz de `marketing/marca.md` — la locución no reescribe el guion.
2. **Consentimiento documentado:** solo la voz del titular del negocio (o de quien firme permiso). Anotar en el proyecto: fecha, quién, texto de consentimiento.
3. **Generar, revisar, entregar:** se escucha antes de montar; se entrega el archivo en la carpeta de la campaña o pieza.

## Complementos de la marca

- La voz generada se añade al kit (`marketing/marca.md`, sección voz): "nuestra voz
  para anuncios es X" — coherencia entre piezas.
- Con `becario-reels` / pack IG: la locución entra como audio del reel antes del montaje.

## Referencias

- Guía de instalación y motores: `references/guia-voicebox.md`.
- Repo oficial: https://github.com/jamiepine/voicebox · Web: https://voicebox.sh
- Eslabones: `contenido-pyme` / `campania-pyme` ← aquí · control legal: `legal-marketing`.
