# SKILLS_PARA_TODOS

Repositorio central de **skills reutilizables** para agentes de código (OpenCode, Claude Code, Codex, Cursor, etc.).

Cada carpeta bajo `skills/` es una skill independiente con su propio archivo `SKILL.md`. OpenCode las detecta y las carga bajo demanda cuando son relevantes para la tarea.

## Instalación

Desde cualquier proyecto:

```bash
# Instalar todas las skills de este repo en el proyecto actual
npx skills add LGP23/SKILLS_PARA_TODOS

# Instalar globalmente (disponible en cualquier proyecto de la máquina)
npx skills add LGP23/SKILLS_PARA_TODOS -g
```

## Estructura

```
skills/
├── tradingview/
│   ├── mcp-connect/              # Conexión MCP TradingView (Fase 1)
│   ├── chart-analysis/           # Análisis técnico de chart
│   ├── replay-practice/          # Modo replay TradingView
│   ├── multi-symbol-scan/        # Escáner multi-símbolo
│   └── replica-skill/            # Skill réplica con subskills
│       ├── SKILL.md
│       └── subskills/
│           ├── replica-architect/
│           ├── replica-backend/
│           ├── replica-design/
│           ├── replica-build/
│           ├── replica-deploy/
│           ├── replica-recon/
│           ├── replica-brand/
│           ├── replica-entrepreneur/
│           ├── replica-test/
│           └── replica-diff/
├── github/
│   └── url-tricks/               # Trucos de URL: gitdiagram, gitingest, gitreverse, gitmcp
└── development/
    ├── pine-script/              # Desarrollo Pine Script
    └── security-audit/           # Auditoría de seguridad read-only
```

## Cómo agregar una nueva skill

1. Crear carpeta: `skills/<categoria>/<nombre-skill>/`
2. Agregar archivo `SKILL.md` con frontmatter:

```md
---
name: nombre-skill
description: Descripción corta de qué hace la skill.
---

# Nombre

Contenido de la skill...
```

3. Subir cambios al repo. Cualquier proyecto puede instalarlas con `npx skills add LGP23/SKILLS_PARA_TODOS`.
