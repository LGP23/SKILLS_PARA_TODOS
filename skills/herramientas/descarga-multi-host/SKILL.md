---
name: descarga-multi-host
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Referencia de cyberdrop-dl: descargador masivo asíncrono para múltiples
       sitios de hospedaje de archivos con TUI. Cuándo usarla: pedirle al agente
       bajar muchos enlaces a la vez, descarga masiva desde hospedajes de archivos,
       descargar carpetas completas de gofile/mediafire/mega/pixeldrain en una sola
       tanda. Cuándo NO usarla: descarga genérica de cualquier URL (mejor wget/aria2)
       o un solo host con reglas raras.
  [EN] Reference for cyberdrop-dl: async bulk downloader for multiple file hosts
       with a TUI. Triggers: bulk download, file hosts, download many links at once,
       gofile/mediafire/mega/pixeldrain, TUI downloader. Not for generic URLs.
---

# Descarga multi-host con cyberdrop-dl

[ES] Herramienta open source (Python/asyncio, GPL-3.0) que baja archivos desde
**múltiples sitios de hospedaje a la vez, en una sola ejecución**, con interfaz
de terminal (TUI). Tú le entregas la lista de enlaces; ella reconoce el host de
cada uno, descarga en paralelo y reintenta lo fallido.

## Cuándo usarla

- Tienes una lista de enlaces repartidos entre varios hosts
  (gofile, mediafire, mega, pixeldrain, bunkr, dropbox, Google Drive, OneDrive,
  Patreon, Reddit, Twitter/X, TikTok, Twitch, VK, filester, transfer-it…)
  y quieres bajarla entera en paralelo.
- Quieres supervisar la descarga desde la terminal con vista estructurada (TUI),
  no un log interminable.

## Cuándo NO usarla

- No es un descargador genérico tipo `wget`/`aria2`: solo funciona con hosts
  de su lista. Verificar antes en la lista oficial de sitios soportados.
- Algunos hosts privados exigen cookies/credenciales configuradas aparte.

## Comandos

```bash
# Instalar (con uv o pipx)
uv tool install cyberdrop-dl-patched

# Descarga rápida de una URL
cyberdrop-dl download <URL>

# Sin argumentos → arranca la TUI interactiva
cyberdrop-dl

# Lista de enlaces en archivo
cyberdrop-dl download --links-file enlaces.txt
```

## Notas de uso

- Si algo falla, el archivo de enlaces guarda los pendientes; relanzar el comando
  reintenta solo lo que falta (no repite lo ya descargado).
- Organiza la salida en carpetas por origen de enlaces, evita duplicados.

## Referencias

- Repositorio: https://github.com/cyberdrop-dl/cyberdrop-dl
- Guía de inicio: https://script-ware.gitbook.io/cyberdrop-dl/getting-started
- Sitios soportados: https://script-ware.gitbook.io/cyberdrop-dl/reference/supported-websites
- Licencia GPL-3.0 · ~940 estrellas · 6.100+ commits · mantenimiento activo

## Estado

- Fecha guardado: 2026-11-12 · Pendiente de probar en Windows
- Al probarla con éxito: `estado: estable`, versión 1.0.0
