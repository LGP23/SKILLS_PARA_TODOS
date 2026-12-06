# MAPA_ESTRUCTURA.md — Mapa del repositorio (generado con codebase-memory)

> Generado el 2026-11-15 indexando el repo con el grafo de conocimiento de código
> (codebase-memory-mcp). Datos: **933 nodos, 1.803 relaciones, 81 archivos, 54 carpetas**.
> Regenerar: indexar de nuevo el repo con `get_architecture` y refrescar este documento.

## 1. Visión general

Repositorio de **skills reutilizables** para agentes de código, organizadas en
**7 categorías con 36 skills** (ver `registry.json`). El contenido es mayoritariamente
documentación de skills (349 secciones de Markdown indexadas) más **17 archivos Python**
(validador, tests y scripts auxiliares).

| Categoría | Skills | Contenido notable |
|---|---|---|
| `skills/desarrollo/` | 9 | Skills para pymes (despliegue, legal, seguridad, visión por computador) |
| `skills/meta/` | 4 | Orquestador (puerta de entrada), finding-skills, auditoría de repos |
| `skills/replica/` | 11 | Pipeline completo de clonado de apps + sus tests |
| `skills/herramientas/` | 4 | Catálogo de apps libres, datos cripto (con script Python) |
| `skills/tradingview/` | 6 | Análisis técnico y trading con TradingView |
| `skills/github/` | 1 | Trucos de URL de GitHub |
| `skills/toolkits/` | 1 | ECC (kit de agentes/skills de terceros) |

## 2. Árbol de estructura

```
CONFIGURACION_OPEN_CODE_SKILLS_/
├── .github/workflows/validar-skills.yml   # CI: valida skills en cada push
├── AGENTS.md                              # Reglas de trabajo del agente
├── CHANGELOG.md · GOBERNANZA.md · NORMA_IDIOMA.md · README.md
├── opencode.json                          # Config de OpenCode
├── registry.json                          # Manifest de 36 skills (generado)
├── plantillas/SKILL_PLANTILLA.md          # Plantilla para skills nuevas
├── tests/                                 # ★ Validador raíz
│   ├── validar_skills.py                  # Puerta de calidad: 0 errores exigidos
│   └── generar_catalogo_readme.py         # Genera el catálogo del README
└── skills/
    ├── desarrollo/        9 skills  (+references/ en limpieza-equipos, playwright, propuesta-pyme)
    ├── github/            url-tricks
    ├── herramientas/      4 skills  (datos-cripto lleva scripts/cripto_consulta.py)
    ├── meta/              4 skills  (orquestador lleva pipelines/)
    ├── replica/           11 skills
    │   ├── replica-brand/      + sweep.py
    │   ├── replica-design/     + contrast.py, tokens.json
    │   ├── replica-diff/       + imgdiff.py, parity.py
    │   ├── replica-entrepreneur/ + reviews.py, themes.json
    │   ├── replica-launch/     + listing.py, listing.example.json
    │   ├── replica-recon/      + recon-map.md, features.csv
    │   ├── replica-test/       + test-plan.md, bug-report.md, e2e.example.spec.ts
    │   └── tests/              7 tests Python + _load.py (ayudante)
    ├── toolkits/          ecc
    └── tradingview/       6 skills
```

## 3. Código vivo (lo que ejecuta Python)

**7 puntos de entrada** (scripts con `main()`):

| Script | Skill |
|---|---|
| `skills/replica/replica-diff/parity.py` | Paridad de funcionalidades del clon |
| `skills/replica/replica-diff/imgdiff.py` | Diff visual de capturas (PNG) |
| `skills/replica/replica-design/contrast.py` | Comprobador de contraste WCAG |
| `skills/replica/replica-brand/sweep.py` | Barrido de restos de la app original |
| `skills/replica/replica-entrepreneur/reviews.py` | Reseñas públicas de usuarios |
| `skills/replica/replica-launch/listing.py` | Lint de listados de App Store/Play |
| `skills/herramientas/datos-cripto/scripts/cripto_consulta.py` | Consultas CoinGecko con presupuesto |

**Punto caliente (hotspot):** `parity.load` es la función con más llamadas entrantes
del proyecto (10 llamadores) — es el núcleo del calculador de paridad.

**Lenguajes:** Python 17 · TypeScript 1 (spec E2E de ejemplo) · YAML 1 (CI).

## 4. Qué permite el grafo a partir de ahora

- `get_architecture` → este mapa, actualizable cuando el repo cambie.
- `search_graph` / `search_code` → localizar funciones y secciones de skills sin grep.
- `trace_path` → saber quién llama a una función (p. ej. `validar_skill`).
- `detect_changes` → impacto de un commit sobre skills y tests.
- `compare_graphs` → comparar dos instantáneas del repo (evolución entre versiones).
- `manage_adr` → registrar decisiones de arquitectura (ADR) del repositorio.
