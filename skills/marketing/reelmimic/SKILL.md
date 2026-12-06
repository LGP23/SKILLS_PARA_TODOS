---
name: reelmimic
version: 0.1.0
estado: beta
categoria: marketing
description: |
  [ES] Recrea el estilo de un reel o video de referencia (ritmo de montaje,
  planos, transiciones, color) en una animación 2D o motion graphics ORIGINAL,
  con la app local ReelMimic guiada por agentes de Claude Code o Codex.
  Usar cuando el cliente dice "quiero un video como ese pero con mi marca":
  se analiza la referencia, se aprueba un plan y la app produce el video.
  Cuándo NO usarla: reels grabados a mano (becario-reels), video real/live-action,
  o si el video de referencia no tiene derechos claros de uso.
  Disparadores: reelmimic, recrear reel, "en el estilo de ese reel", video estilo,
  motion graphics para cliente, clonar estilo de video.
  [EN] Recreates the style of a reference reel (pacing, shots, transitions,
  color) as an ORIGINAL 2D animation or motion graphics video using the local
  ReelMimic app driven by Claude Code or Codex agents. Triggers: reelmimic,
  recreate reel, video in the style of, style cloning.
---

# ReelMimic — recrear el estilo de un reel

[ES] ReelMimic es una **aplicación externa** (MIT, repo
`edenfunf/reelmimic`) que no vive en este catálogo: se instala una vez por
máquina y esta skill indica al agente cómo usarla con un cliente, con las
salvaguardas de la auditoría del 2026-12-06 ya aplicadas. La app aprende la
**técnica** del video de referencia (número de planos, duraciones, BPM,
transiciones, encuadres, color) y un equipo de hasta 6 agentes construye una
animación 2D nueva con personajes y contenido propios. Nunca reutiliza el
metraje, personajes ni logos del original.

## Cuándo usarla

- El cliente señala un reel/video y quiere "uno así pero con mi marca".
- Motion graphics o animación 2D para campañas: producto, oferta, evento.
- Vídeos de 30–60 s para Instagram/TikTok con estilo visual cuidado.

## Cuándo NO usarla

- Reel grabado con móvil por el propio negocio → `becario-reels`.
- Video live-action o con personas reales: ReelMimic solo hace 2D.
- El video de referencia no es del cliente ni tiene licencia clara → pedir
  permiso o elegir otra referencia. La técnica se aprende; el material no,
  pero la decisión es del cliente.
- Cliente sin presupuesto de cuota IA: cada video consume la sesión de
  Claude Code o Codex durante 1–3,5 h.

## Requisitos (instalación única por máquina)

1. Node 22.18+, Python 3.10+, FFmpeg y Chrome (el `doctor` lo verifica).
2. `git clone https://github.com/edenfunf/reelmimic.git` en carpeta de
   usuario (no en `C:\`, ni rutas de red, ni dentro del catálogo de skills).
3. `install.bat` (Windows) y verificar con `cd app && npm run doctor`.
4. Cuenta de Claude Code o Codex con sesión iniciada.
5. Claves opcionales en `~/.reelmimic/secrets.json` ( ElevenLabs, Pixabay… );
   nada es obligatorio para el flujo básico.

## Salvaguardas obligatorias (de la auditoría — no negociables)

Ver detalle en `references/seguridad.md`:

- **Telemetría OFF** a nivel de usuario: `HYPERFRAMES_NO_TELEMETRY=1` y
  `DO_NOT_TRACK=1`.
- **Sin derechos de administrador** en la máquina donde corre.
- **Venv de Python dedicado**; tras la primera instalación, fijar versiones.
- **No usar enlaces de YouTube** para material de cliente: pasar archivos
  propios o fuentes con licencia.
- **Re-auditoría del diff** antes de actualizar la instalación.

## Flujo de uso

1. **Referencia + brief:** archivo local del video y una frase de lo que
   quiere el cliente (estilo, mensaje, CTA). Nada de material sin derechos.
2. **Plan:** la app muestra storyboard, personajes y fotogramas de estilo;
   se discute con el cliente en el chat lateral hasta aprobar.
3. **Producción:** 1–3,5 h para 30–60 s; el trabajo consume la cuota IA de
   la sesión. Si se corta por límite, retoma donde paró.
4. **Revisión:** pestaña "Production line" con capturas por agente; notas
   por segundo en el video final. Entregar solo tras aprobar la revisión.
5. **Publicación:** nunca automática. `npm run post-video` es opcional, con
   dry-run por defecto y `--send` explícito. Reglas de `legal-marketing`
   (etiquetado AI Act art. 50 si el video es 100 % IA) aplican.

## Referencias

- Repo: https://github.com/edenfunf/reelmimic (MIT)
- Auditoría: `auditorias/auditoria-reelmimic-2026-12-06.md` en el catálogo
- Salvaguardas resumidas: `references/seguridad.md` en esta carpeta
- Etiquetado y legal del resultado: skill `legal-marketing`
