---
name: codebase-memory
version: 0.1.0
estado: beta
categoria: toolkits
description: |
  [ES] Ficha de referencia de la skill externa codebase-memory (origen: comunidad): uso
  del grafo de conocimiento del código para consultas estructurales — explorar el
  codebase, entender la arquitectura, ver quién llama a una función, trazar cadenas de
  llamadas, detectar código muerto y candidatos a refactor. La memoria se mantiene como
  grafo indexado del proyecto y se consulta con herramientas MCP (search_graph,
  trace_path, query_graph...). Usar cuando hay que navegar un proyecto grande con
  preguntas estructurales. Disparadores: grafo del código, quién llama a esta función,
  arquitectura del proyecto, código muerto, impact analysis.
  [EN] Reference sheet for the external codebase-memory skill (origin: community):
  structural code queries over a code knowledge graph — callers, call chains, dead
  code, impact analysis via MCP graph tools. Triggers: code graph, who calls this,
  project architecture, dead code.
---

# codebase-memory — el código como grafo navegable (referencia externa)

## Cómo invocarla

- Dilo: "¿quién llama a esta función?", "traza la cadena de llamadas hasta el
  endpoint", "¿hay código muerto en este módulo?", "explórame la arquitectura del
  proyecto".
- EN: "who calls this function", "trace the call chain", "find dead code".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\codebase-memory`). Requiere el servidor MCP
  `codebase-memory-mcp` configurado (ver su ficha hermana en esta misma balda).

## Qué es y qué resuelve

Convierte el código en un grafo de conocimiento (símbolos, relaciones, llamadas) que
los agentes consultan en vez de rebuscar a ciegas: búsqueda de símbolos por patrón,
trazado de llamadas en ambas direcciones, snippets exactos y análisis de impacto —
con detección de cobertura para saber si el grafo está al día.

## Cuándo usar y cuándo no

- Usar: en proyectos con mucho código donde las preguntas son estructurales ("quién
  depende de esto", "qué rompe si cambio aquello").
- No usar: para buscar textos literales o configuración — ahí valen grep/búsqueda
  directa.

## Qué entrega

Respuestas estructurales con rutas y evidencia del grafo, marcando qué está verificado
y qué es provisional.

## Origen y licencia

- Origen: comunidad (colección pública de skills). Licencia: verificar la del autor
  antes de cualquier redistribución. Ficha de SKILLS_PARA_TODOS.
- Auditoría de seguridad: pendiente de revisión completa.
