---
name: url-tricks
version: 0.1.0
estado: beta
categoria: github
description: |
  [ES] Trucos de URL de GitHub — transforma cualquier repo público cambiando el
       dominio: gitdiagram.com (diagrama de arquitectura), gitingest.com (repo entero
       en texto para LLMs), gitreverse.com (prompt para reconstruir el proyecto) y
       gitmcp.io (conector MCP). Usar cuando se comparta un repo de GitHub y se
       quiera analizarlo, diagramarlo o convertirlo en prompt. Disparadores: gitdiagram,
       gitingest, gitmcp, diagramar repo, repo a prompt.
  [EN] GitHub URL tricks — transform any public repo by swapping the domain:
       gitdiagram, gitingest, gitreverse, gitmcp.
---

# GitHub URL Tricks

Cambiar una palabra del dominio de un repo público de GitHub convierte el mismo repo en otra herramienta. Sin login, sin instalar nada.

## Transformaciones

URL base: `https://github.com/{owner}/{repo}`

| Truco | URL transformada | Qué obtienes |
|---|---|---|
| GitDiagram | `https://gitdiagram.com/{owner}/{repo}` | Diagrama interactivo de arquitectura (10-30 s). Cada caja enlaza a su archivo en GitHub |
| GitIngest | `https://gitingest.com/{owner}/{repo}` | Repo entero aplanado en un texto con árbol de archivos y contador de tokens, listo para pegar a un LLM |
| GitReverse | `https://gitreverse.com/{owner}/{repo}` | Prompt/blueprint para pedir a un agente (Claude, etc.) que reconstruya el proyecto desde cero |
| GitMCP | `https://gitmcp.io/{owner}/{repo}` | Servidor MCP remoto del repo: documentación (README, llms.txt) en vivo para Claude, Cursor, OpenCode… |

Extras del mismo mundillo: `github.com → github.dev` (VS Code en el navegador) y `deepwiki.com` (wiki explicativa del repo).

## Flujo

1. Detectar una URL de repo público en el mensaje (`github.com/{owner}/{repo}`) y extraer `{owner}` y `{repo}`.
2. Elegir la transformación según la intención (preguntar si hay duda):
   - entender arquitectura → GitDiagram
   - pegar el repo a un LLM → GitIngest
   - recrear el proyecto desde cero → GitReverse
   - conectar documentación a un agente → GitMCP
3. Entregar siempre la URL transformada lista para abrir.

### Ingest dinámico (API de gitingest)

Para obtener el texto del repo sin abrir el navegador:

```
POST https://gitingest.com/api/ingest
Content-Type: application/json

{ "input_text": "https://github.com/{owner}/{repo}", "token": null, "max_file_size": 102400, "pattern_type": "include", "pattern": "" }
```

Respuesta JSON: `summary` (nº de archivos y tokens estimados), `tree` (estructura), `digest_url` (.txt completo descargable) y `content`. Guardar el digest en un archivo (p. ej. `.ai/{repo}-ingest.txt`) e informar del conteo de tokens. Límite: `max_file_size` ≤ 102400.

### Conector MCP dinámico

Con confirmación explícita del usuario:

```
opencode mcp add {repo}-docs --url https://gitmcp.io/{owner}/{repo}
```

Si queda pendiente de autenticar, usar `/mcps` y conectar. GitMCP sirve documentación, no el código completo.

### Diagrama y prompt (GitDiagram / GitReverse)

Son páginas interactivas (JavaScript en cliente): abrirlas con las browser tools del entorno si se quiere extraer el resultado, o entregar solo la URL para que el usuario la abra. El análisis tarda 10-30 s.

## Reglas

- Solo repos **públicos**: si el repo es privado o no existe, avisar y no intentar las transformaciones.
- No volcar digests completos en el chat: guardar en archivo y resumir.
- Confirmar antes de ejecutar `opencode mcp add` y antes de crear archivos fuera de `.ai/`.
- Informar siempre de los tokens estimados del digest para que el usuario decida si cabe en su LLM.