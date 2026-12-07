---
name: codebase-memory-mcp
version: 0.1.0
estado: beta
categoria: toolkits
description: |
  [ES] Ficha de referencia del conector MCP codebase-memory-mcp (origen: comunidad):
  servidor MCP con ~17 herramientas que mantiene el grafo de conocimiento del código
  (search_graph, trace_path, get_code_snippet, query_graph, get_architecture,
  check_index_coverage...). NO se invoca por disparadores: se configura en
  opencode.json bajo mcp.servers y sus herramientas las usan los agentes cuando
  pregunta por estructura del código. Es la maquinaria detrás de la skill
  codebase-memory. Disparadores: configurar el servidor MCP de memoria de código,
  conectar el grafo, indexar el proyecto.
  [EN] Reference sheet for the codebase-memory-mcp MCP connector (origin: community):
  ~17 tools maintaining the code knowledge graph. Not trigger-invoked: configured under
  mcp.servers in opencode.json. Triggers: set up the MCP code-memory server.
---

# codebase-memory-mcp — el servidor MCP del grafo (referencia externa)

## Cómo invocarla

- **No se invoca por conversación**: es un servidor MCP. Se configura una vez en
  `opencode.json`:
  ```json
  { "mcp": { "servers": { "codebase-memory-mcp": { "command": "npx", "args": ["-y", "<paquete-del-servidor>"] } } } }
  ```
  Después sus herramientas están disponibles para los agentes (verificar con
  `/mcps` que el servidor está conectado).
- Instalación: ya está en la máquina global como skill-referencia
  (`~\.config\opencode\skills\codebase-memory-mcp`, sin SKILL.md — es conector).

## Qué es y qué resuelve

El motor detrás de `codebase-memory`: mantiene el grafo del proyecto (indexado y
refrescado por sesión), y expone herramientas para buscar símbolos, trazar llamadas,
leer snippets exactos, ejecutar consultas sobre el grafo y validar la cobertura del
índice antes de afirmar nada.

## Cuándo usar y cuándo no

- Usar: cuando el trabajo habitual de un proyecto gire en torno a estructura de
  código (refactors grandes, análisis de impacto).
- No usar: en proyectos pequeños donde grep basta — el índice tiene coste de
  mantenimiento.

## Qué entrega

Servidor MCP conectado con el grafo del proyecto indexado y accesible para los
agentes.

## Origen y licencia

- Origen: comunidad (colección pública de skills). Licencia: verificar la del autor
  antes de cualquier redistribución. Ficha de SKILLS_PARA_TODOS.
- Auditoría de seguridad: pendiente de revisión completa.
