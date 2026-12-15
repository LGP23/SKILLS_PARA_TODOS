# Rúbrica de estructura — Fase 0

[ES] Rúbrica adaptada de `folder-structure-protocol` (mcmespinaa, MIT) al formato
de este catálogo y a proyectos reales con `AGENTS.md`/`reglas.md` (no solo
`CLAUDE.md`/`CONTEXT.md`). [EN] Structure rubric adapted from
folder-structure-protocol (MIT) to this catalog's conventions.

## Qué mirar (10 minutos, todo lectura)

1. `git status --short --branch` + `git log --oneline -20` — estado real, no el
   declarado.
2. Documentación de agentes en la raíz: `AGENTS.md` o `CLAUDE.md` presente,
   corto, con tabla de enrutado (tarea → carpeta → qué leer) y convenciones de
   nombres.
3. Cadena de verdad: ¿existe un estado (STATUS/proyecto), un mapa de navegación
   y un registro de decisiones (ADR)? ¿Hay reglas invariables (`reglas.md`)?
4. Carpetas de trabajo separadas de material estable (`references/`, `_config/`
   separadas de `output/`, datos, logs).

## Anti-patrones (bandera roja si aparecen)

| # | Anti-patrón | Señal |
|---|---|---|
| 1 | Documento de agentes sobredimensionado | >50 líneas con reglas enterradas |
| 2 | Sin tabla de enrutado | el agente carga contexto equivocado |
| 3 | Volcado plano | 10+ archivos sueltos en un mismo nivel |
| 4 | Contexto caducado | sin actualizar >6 semanas |
| 5 | Espejos de verdad | 2+ ficheros que dicen lo mismo (duplicación de STATUS) |
| 6 | Sistema construido antes de usarse | estructura elaborada, sin producto |
| 7 | Artefactos regenerados versionados | builds, logs o caches en git |
| 8 | Sin registro de decisiones | decisiones tomadas solo en chats |

## Métricas rápidas

- **M1 profundidad**: profundidad máx / carpetas de primer nivel → 2-4.
- **M2 densidad**: media de archivos por carpeta → 3-10.
- **M3 nombres**: % que sigue el patrón declarado → >80%.
- **M4 convenciones**: % de tipos de fichero con convención declarada → 100%.
- **M5 contexto**: ficheros de contexto / ficheros de contenido → 5-15%.

## Salida de la fase

- Puntuación de estructura (0-100, misma escala que el informe final).
- **Top 3 arreglos priorizados** (nombre, esfuerzo, impacto).
- **Imprinting**: si hay `reglas.md`/`AGENTS.md` en el proyecto, proponer
  añadir ≤5 líneas de reglas de estructura derivadas de hallazgos reales
  (fechadas; nunca plantilla genérica). El auditor propone; el ejecutor aplica.

## Atribución

Rúbrica adaptada (capas Mapa/Rutas/Herramientas, anti-patrones, métricas M1-M5,
top-3, imprinting) de [folder-structure-protocol](https://github.com/mcmespinaa/folder-structure-protocol) (MIT).
