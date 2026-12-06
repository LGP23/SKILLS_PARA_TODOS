# Auditoría de repositorio — edenfunf/reelmimic

**Fecha:** 2026-12-06 · **Método:** `auditoria-repo-github` (revisión estática, sin ejecutar código)
**Finalidad prevista:** recreación de reels/motion graphics para clientes de marketing de la asociación.
**Destino:** instalación local en Windows (nada en servidor de producción).
**Revisión basada en:** commit `main` del 2026-12-03 (clon superficial en carpeta temporal).

## Veredicto: APTO CON LIMITACIONES · Riesgo global: MEDIO (gestionable)

Sin hallazgos críticos ni de riesgo alto. Código legible, sin ofuscación, sin descargas de
binarios externos, sin persistencia (cron, servicios, registro) y sin señales de exfiltración.

## Hallazgos (por gravedad)

### MEDIO
1. **Telemetría PostHog activa por defecto** (skill `media-use`, heredada de HyperFrames/HeyGen,
   Apache-2.0). Envía eventos de uso a `us.i.posthog.com` con ID anónimo por máquina; si existe
   credencial de HeyGen (`~/.heygen/credentials`), envía email/usuario como identificador.
   Dice no enviar intención, rutas ni nombres de fichero. Opt-out: `HYPERFRAMES_NO_TELEMETRY=1`
   o `DO_NOT_TRACK=1`. → **Acción obligatoria en clientes:** forzar ambas variables de entorno.
2. **Modelo de confianza de agentes.** ReelMimic lanza Claude Code/Codex con permisos amplios
   (por defecto `CODEX_SANDBOX=danger-full-access`; con `workspace-write` el renderer de Chrome
   se bloquea) y ejecuta ffmpeg, yt-dlp y Chrome. Mitigado por hooks PreToolUse con políticas,
   gates de revisión y kill-tree de procesos. → En cliente: cuenta/perfil de usuario dedicado,
   nunca derechos de administrador.

### BAJO-MEDIO
3. **Dependencias Python sin versiones fijadas** (`requirements.txt`: numpy, opencv-python,
   librosa, yt-dlp, faster-whisper… sin pinning). El lado npm sí trae `package-lock.json` (bien,
   CI usa `npm ci`). → Instalar en venv dedicado y fijar versiones tras la primera instalación.

### BAJO
4. **yt-dlp descarga desde YouTube** (análisis de la referencia): puede infringir los ToS de
   YouTube. → Preferir archivos propios o fuentes con licencia para material de clientes.
5. **APIs externas opcionales:** Yating TTS, ElevenLabs, Pixabay, Freesound, Openverse, Gemini
   (grounding de media-use), HeyGen, Upload-Post (publicación: dry-run por defecto, nunca
   publica sola; exige revisión final aprobada). Ninguna clave es necesaria para lo básico.
6. **CDN jsdelivr para GSAP** en los HTML generados, con hashes SRI correctos. Requiere
   internet al renderizar.

### INFORMACIÓN
- Servidor Express escuchando **solo en 127.0.0.1:4318**, sin autenticación — correcto para uso
  local; no exponer en red.
- Licencias impecables: MIT (código propio) + Apache-2.0 (skills de HeyGen) + OFL (fuentes);
  `THIRD_PARTY_NOTICES.md` exhaustivo; Remotion no redistribuido por licencia (señal de higiene).
- Secretos en `~/.reelmimic/secrets.json`, fuera del repo, y las reglas internas prohíben
  imprimirlos o versionarlos (`projects/` excluido de git).
- `start.sh`/`install.bat` limpios: pip + npm + doctor; los únicos `curl` son health-checks a
  localhost. `restart.sh` mata procesos por puerto local (esperable).
- Proyecto joven (sep 2026), ~2.1k estrellas, 128 forks, activo (push 2026-11-21). Contador de
  estrellas se reinició en octubre 2026 por privacidad accidental (issue #115, documentado).
- CI seria: typecheck, lint, tests, ruff y comprobación de consistencia de reglas del harness.
- Lanza los agentes con árbol de procesos controlado y cancelación real (`runner.ts`).

## Dependencias y vulnerabilidades conocidas

- **npm (con lockfile):** express ^4.21.2, multer ^2.0.2, opencc-js — versiones que ya incluyen
  las correcciones de las CVEs de 2024-2025 conocidas en express/send/multer. Sin CVEs abiertas
  conocidas en las versiones fijadas.
- **pip (sin lockfile):** no se pudieron contrastar CVEs por falta de pinning (hallazgo 3).
- **ACTUALIZACIÓN 2026-12-06 (instalación de prueba):** el `npm install` real resolvió 16
  advisories (1 crítica: `cross-spawn` — inyección de comandos en Windows; 5 altas:
  `vite`, `body-parser` DoS, `multer` DoS, `source-map-js`; 10 moderadas vía `minimatch`).
  Impacto limitado: la mayoría llegan por cadenas de **devDependencies** (eslint, vite) y las
  vulnerabilidades de producción son de **Denegación de Servicio** (body-parser, multer, qs,
  zod, source-map-js) en un servidor que solo escucha en 127.0.0.1. **Todas** con fix
  compatible dentro del rango existente; corregidas con `npm audit fix` en la instalación
  local antes del primer arranque. → **Añadir `npm audit` (y `npm audit fix` si los fixes son
  compatibles) al paso 2 de instalación en cada máquina y en cada actualización.**

## Instalación segura recomendada

1. Fijar el commit/tag que auditarás y clonar en carpeta de usuario (no `C:\`, no rutas de red).
2. Ejecutar `install.bat` (Python 3.10+, Node 22.18+, FFmpeg, Chrome por delante) y revisar la
   salida del doctor. Después: `npm audit` en `app/` (y `npm audit fix` cuando todos los fixes
   sean compatibles con el rango existente; veredicto del día de la auditoría: 16 advisories,
   todos corregibles sin saltos de versión).
3. **Forzar en el sistema:** `HYPERFRAMES_NO_TELEMETRY=1` y `DO_NOT_TRACK=1`.
4. Venv dedicado de Python; tras la primera instalación, fijar versiones en requirements.
5. Ejecutar con perfil de usuario dedicado, sin admin. Codex: valorar sandbox más restrictivo
   aceptando perder el renderer de Chrome.
6. Actualizar por releases y re-auditar el diff antes de cada actualización en clientes.

## Limitaciones de la revisión

- Revisión estática: no se ejecutó ningún script, instalador ni workflow del repo.
- Las ~40 skills de `.claude/skills/` se revisaron por muestreo y barrido de patrones, no
  línea a línea.
- Sin lockfile de Python, no se contrastaron CVEs de las dependencias pip.
- No se revisó a fondo el issue #115 ni los 20 issues/15 PR abiertos.
- El contenido del repo puede cambiar: **toda actualización exige re-auditoría del diff.**
