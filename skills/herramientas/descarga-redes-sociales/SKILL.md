---
name: descarga-redes-sociales
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Referencia de cobalt (cobalt.tools): descargador open source de vídeo, audio,
       fotos y GIFs desde redes sociales y plataformas de vídeo (YouTube, TikTok,
       X/Twitter, Instagram, Reddit, SoundCloud…) vía web o API JSON. Cuándo usarla:
       pedirle al agente bajar un vídeo o reel de una red social, extraer solo el audio,
       descargar subtítulos, reutilizar material propio de un cliente. Cuándo NO usarla:
       descargas masivas desde hospedajes de archivos (mejor descarga-multi-host) ni
       contenido de pago o con DRM.
  [EN] Reference for cobalt (cobalt.tools): open-source downloader for video, audio,
       photos and GIFs from social platforms (YouTube, TikTok, X, Instagram, Reddit…)
       via web or JSON API. Triggers: download video, save reel, tiktok/youtube/instagram
       downloader, extract audio, download subtitles. Not for bulk file-host downloads
       (use descarga-multi-host) or DRM/paid content.
---

# Descarga de redes sociales con cobalt

[ES] Herramienta open source (AGPL-3.0) del colectivo **imput**, con web minimalista
y API JSON: pegas un enlace y te devuelve el vídeo, audio, foto o GIF, sin anuncios,
registro ni pop-ups. Funciona con decenas de plataformas; el formato de la API es
idéntico en cualquier instancia.

## Cuándo usarla

- Bajar un vídeo, reel, foto o GIF concreto de YouTube, TikTok, X/Twitter, Instagram,
  Reddit, SoundCloud u otra plataforma soportada.
- Extraer solo el audio (mp3, opus, wav…) de un vídeo o canción publicada.
- Descargar subtítulos (YouTube, TikTok, X…) como base para transcripciones,
  traducciones o accesibilidad.
- Reutilizar material propio o con permiso del cliente: reelaborar campañas,
  republicar en otra plataforma, archivar.

## Cuándo NO usarla

- Descargas masivas desde hospedajes de archivos (gofile, mega, pixeldrain…) →
  usar `descarga-multi-host` (cyberdrop-dl).
- Descarga genérica de cualquier URL → `wget`/`aria2`/`curl` directos.
- Contenido de pago, privado o con DRM: cobalt no lo sortea, solo accede a
  contenido público y gratuito.

## Uso web (la vía rápida)

1. Abrir https://cobalt.tools y pegar el enlace.
2. Ajustar opciones (solo audio, calidad, subtítulos) y descargar.

Ojo: existen muchos clones que imitan el nombre para meter anuncios o malware.
La web oficial es **cobalt.tools** y el repo es `imputnet/cobalt`.

## Uso de la API

La API es la misma en toda instancia de cobalt. **Aviso importante**: la instancia
oficial (`api.cobalt.tools`) lleva protección anti-bot (Turnstile / claves API) y
no está pensada para proyectos de terceros sin permiso explícito. Para automatizar
desde el agente, apuntar `COBALT_API` a una instancia con clave API concedida
(variables de entorno: `COBALT_API` = URL de la instancia, `COBALT_KEY` = clave).

Petición principal: `POST /` con cabeceras obligatorias `Accept` y `Content-Type`:

```bash
# Pedir un vídeo a máxima calidad
curl -s "$COBALT_API/" \
  -H "Accept: application/json" \
  -H "Content-Type: application/json" \
  -H "Authorization: Api-Key $COBALT_KEY" \
  -d '{"url": "<ENLACE>", "videoQuality": "max"}'

# Solo audio en mp3 a 320 kbps
curl -s "$COBALT_API/" \
  -H "Accept: application/json" \
  -H "Content-Type: application/json" \
  -H "Authorization: Api-Key $COBALT_KEY" \
  -d '{"url": "<ENLACE>", "downloadMode": "audio", "audioFormat": "mp3", "audioBitrate": "320"}'

# Vídeo con subtítulos en español
curl -s "$COBALT_API/" \
  -H "Accept: application/json" \
  -H "Content-Type: application/json" \
  -H "Authorization: Api-Key $COBALT_KEY" \
  -d '{"url": "<ENLACE>", "subtitleLang": "es"}'
```

Opciones más útiles del cuerpo JSON (todas menos `url` son opcionales):

| Clave | Valores | Por defecto |
|---|---|---|
| `url` | enlace de origen | *obligatoria* |
| `videoQuality` | `max / 4320 / 2160 / 1440 / 1080 / 720 / … / 144` | `1080` |
| `downloadMode` | `auto / audio / mute` | `auto` |
| `audioFormat` | `best / mp3 / ogg / wav / opus` | `mp3` |
| `audioBitrate` | `320 / 256 / 128 / 96 / 64 / 8` | `128` |
| `subtitleLang` | código ISO 639-1 (`es`, `en`…) | ninguna |
| `filenameStyle` | `classic / pretty / basic / nerdy` | `basic` |
| `disableMetadata` | `true / false` (no grabar título, autor…) | `false` |

La respuesta SIEMPRE trae `status`, que indica qué hacer:

- `tunnel` o `redirect`: viene `url` (y `filename`); descargarla con `curl -L`.
- `picker`: hay varios elementos (carrusel de TikTok/Instagram); elegir uno.
- `local-processing`: cobalt da los ficheros por partes para unirlos en local.
- `error`: código legible del fallo (`content.too_long`, `rate_limit`, …).

Descarga completa en dos pasos:

```bash
# 1) pedir el enlace del archivo | 2) bajarlo
link=$(curl -s "$COBALT_API/" \
  -H "Accept: application/json" -H "Content-Type: application/json" \
  -H "Authorization: Api-Key $COBALT_KEY" \
  -d '{"url": "<ENLACE>", "videoQuality": "max"}' \
  | python -c "import sys, json; print(json.load(sys.stdin).get('url', ''))")

curl -L -o video.mp4 "$link"
```

## Notas de uso

- `GET $COBALT_API/` devuelve la versión de la instancia y la lista de servicios
  soportados (`services`); útil para comprobar cobertura antes de prometer nada.
- El límite de peticiones llega en las cabeceras `RateLimit-*`; un `429` significa
  esperar la ventana que indiquen.
- Para audios de TikTok usa `tiktokFullAudio: true` (sonido original, no el de la web).
- Si un servicio cambia su interfaz, puede fallar hasta que cobalt publique arreglo:
  probar primero un enlace pequeño antes de una tanda larga.

## Notas legales (trabajo con pymes)

- Solo contenido público. Lo razonable: material propio del cliente o con permiso
  por escrito; mejor pedir el archivo original al cliente cuando exista.
- Las condiciones de plataformas como YouTube prohíben descargar; el uso interno
  (revisión, archivo, reedición de material propio) es lo de menor riesgo. No
  redistribuir contenido de terceros en webs de clientes sin licencia.
- Cobalt no rompe DRM ni accede a contenido de pago: no es una herramienta pirata.

## Referencias

- Web oficial: https://cobalt.tools
- Repositorio: https://github.com/imputnet/cobalt
- Documentación de la API: https://github.com/imputnet/cobalt/blob/main/docs/api.md
- Licencia AGPL-3.0 · ~46.000 estrellas · mantenimiento activo

## Estado

- Fecha guardado: 2026-11-16 · Pendiente de probar la API contra una instancia con clave
- Al probarla con éxito: `estado: estable`, versión 1.0.0
