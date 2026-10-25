# OpenCode Skills Central

Repositorio central de habilidades (skills) de OpenCode para la Asociación Galicia Bot.
Cada skill está diseñada para activarse automáticamente en OpenCode y solicitar confirmación humana (`ask`) antes de ejecutar acciones de cambio controlado.

## Skills disponibles

| Skill | Descripción |
|-------|-------------|
| `finding-skills` | Descubrimiento y catálogo de skills disponibles localmente y en GitHub. |
| `pinescript-trading-bot` | Pine Script v6 para TradingView: indicadores, estrategias, alertas, backtesting, gestión de riesgo, detección de repintado y revisión pre-despliegue. |
| `playwright-web-testing` | Pruebas E2E y automatización de navegador con Playwright y playwright-cli. |
| `auditoria-repo-github` | Auditoría de repositorios GitHub antes de clonar/instalar/ejecutar (supply chain, scripts peligrosos, dependencias sospechosas). |
| `analisis-dependencias` | Análisis de dependencias: vulnerabilidades conocidas, licencias problemáticas y actualizaciones seguras. |
| `revision-automatizacion` | Revisión de flujos de automatización, scripts, APIs, GitHub Actions y agentes de IA. |
| `informe-seguridad-cliente` | Conversión de auditorías técnicas en informes claros y comerciales para pymes. |

## Cómo usar en otro repositorio

Desde la raíz de tu proyecto:

```bash
# Agregar como submodule
git submodule add https://github.com/asociacion-galicia-bot/opencode-skills.git .opencode/skills

# Inicializar y actualizar
git submodule update --init --recursive
```

Esto creará `.opencode/skills/` con todas las skills disponibles.

### Configurar permisos en tu proyecto

Añade o actualiza tu `opencode.json` para permitir las skills con confirmación previa (`ask`):

```json
{
  "permission": {
    "skill": {
      "*": "ask",
      "finding-skills": "ask",
      "pinescript-trading-bot": "ask",
      "playwright-web-testing": "ask",
      "auditoria-repo-github": "ask",
      "analisis-dependencias": "ask",
      "revision-automatizacion": "ask",
      "informe-seguridad-cliente": "ask"
    }
  }
}
```

El valor `"ask"` hace que OpenCode detecte y sugiera la skill automáticamente, pero **siempre solicite tu confirmación explícita** antes de ejecutar cualquier acción de cambio controlado.

## Estructura del repositorio

```
opencode-skills/
├── README.md
├── opencode.json          # Ejemplo de configuración de permisos
├── .gitignore
└── .opencode/
    └── skills/
        ├── finding-skills/
        ├── pinescript-trading-bot/
        ├── playwright-web-testing/
        ├── auditoria-repo-github/
        ├── analisis-dependencias/
        ├── revision-automatizacion/
        └── informe-seguridad-cliente/
```

## Reglas de uso

- Nunca concedas acceso a Gmail, Drive, Slack, credenciales ni datos de clientes.
- No ejecutes código sin confirmación explícita del usuario.
- Si una skill detecta riesgo CRÍTICO, detenerse y recomendar no continuar.
- Cada skill es de solo lectura y reporte; no modifica repositorios sin autorización.
