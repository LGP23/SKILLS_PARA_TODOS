# Metodología de replica-recon-datos

[ES] Referencia detallada de las seis fases del eslabón de datos reales. La
leerá el agente solo cuando esté ejecutando la skill (carga progresiva).

## Fase 1 — Base del recon

- Leer `replica/recon.md` y `replica/features.csv` escritos por
  `replica-recon`. Si no existen, parar y pedir ejecutar primero el recon.
- Listar los **flujos clave** (p. ej. "listar catálogo", "buscar", "añadir al
  carrito", "ver ficha") y para cada uno anotar qué datos necesita y de dónde
  salen aparentemente.
- Priorizar: capturar primero los flujos que alimentan el modelo de datos
  (listados, búsquedas, fichas) y dejar para el final los que solo envían
  datos (formularios) — su contracto se deduce de las respuestas que provoca.

## Fase 2 — Preparar rae

```bash
# CLI (una vez por máquina)
uv tool install reverse-api-engineer        # o: pip install reverse-api-engineer

# Skill para el agente (una vez por máquina, con -g si global)
npx skills add kalil0321/reverse-api-engineer

# Verificar
reverse-api-engineer --help
```

- Requisitos: Python 3.11+, Node.js 22+ (modo agent), FFmpeg no necesario aquí.
- Config por defecto para la asociación: `~/.reverse-api/config.json` con
  `sdk: "opencode"` (cerebro de OpenCode, rae arranca el servidor solo vía npx)
  y `agent_provider: "auto"` (Playwright MCP, graba HAR sin configurar Chrome):

```json
{ "agent_provider": "auto", "sdk": "opencode" }
```

  rae valida la config con `agent --dry-run` antes de cada captura. El modelo
  opencode por defecto es gratuito; cambiarlo con `/settings` si hace falta.
  Usar el SDK de Claude solo si el usuario lo pide (requiere sesión `claude`).
- Si el usuario ya tiene una captura previa (`~/.reverse-api/runs/`), se puede
  re-ingeniar con `reverse-api-engineer engineer <run_id>` sin recapturar.

## Fase 3 — Compuerta de consentimiento

- Preguntar SIEMPRE antes de la primera captura de cada objetivo (ver texto
  exacto en SKILL.md). Esperar respuesta explícita; nunca asumir.
- Registrar en la cabecera de `replica/recon-datos.md`:

```
> Consentimiento: <fecha> · objetivo: <url o app> · opción: <sesión|proyecto>
> Decidido por: <quien responde> · notas: <si las hay>
```

- Si se cancela: continuar en modo degradado (solo recon), añadir la nota
  `captura denegada por el usuario` y no volver a preguntar en esta sesión.

## Fase 4 — Captura

- Modo recomendado por objetivo:
  - **Web propia o con permiso, con sesión del usuario:** modo `manual` —
    el usuario navega, rae graba. Máxima fidelidad, cero bloqueos.
  - **Objetivo público sin sesión:** modo `agent` (chrome-mcp, auto o
    agent-browser). Empezar sin `--headless` para ver qué hace el agente.
- Por cada flujo del recon: abrir el flujo, realizar la acción completa
  (listar, paginar 2-3 páginas, filtrar, abrir ficha), cerrar la tanda.
- Guardar el HAR de cada tanda (`~/.reverse-api/runs/`); anotar en una tabla
  qué flujo corresponde a qué `run_id`.
- **Reglas duras durante la captura:**
  - No pasar logins, paywalls ni protecciones técnicas por ningún truco.
  - No iniciar sesión con cuentas que no sean del usuario.
  - Si hay anti-bot agresivo: parar, degradar a solo recon, anotarlo. No
    insistir con rotaciones de IP ni fingerprints falsos.
  - Volumen humano: pocas peticiones a mano, nunca bucles de scraping masivo.

## Fase 5 — Síntesis

- De cada HAR extraer y normalizar en `replica/endpoints.md`, una sección por
  endpoint:

```
### GET /api/v1/products?limit=24&page=2
- Auth: cookie de sesión / Bearer <token> / ninguna
- Entrada: parámetros observados (limit, page, filtros...)
- Salida: forma del JSON (campos, tipos, nulos frecuentes)
- Paginación: cursor / página / enlaces
- Errores vistos: 4xx con su forma
- Confianza: observado N veces en M tandas
```

- Construir `replica/fixtures.json`: 2-3 ejemplos reales por endpoint con
  **cualquier dato personal anonimizado** (nombres, correos, teléfonos,
  direcciones → valores de ejemplo). Los fixtures deben cargar sin conexión.
- Comparar con el modelo de datos inferido del recon y anotar las diferencias:
  campos que no existían, campos reales con otro nombre, relaciones que el
  recon no vio. Esta comparación es el valor del eslabón: entra en
  `recon-datos.md` como sección "Correcciones al modelo inferido".

## Fase 6 — Entrega y handoff

- Escribir `replica/recon-datos.md` con: consentimiento, objetivo, flujos
  capturados, correcciones al modelo inferido, endpoints clave, limitaciones
  (qué no se pudo capturar y por qué) y decisiones tomadas.
- Actualizar `replica/features.csv`: nueva columna o nota por funcionalidad
  indicando `respaldada-por-datos` cuando exista evidencia de captura.
- Dejar preparado el handoff: `replica-architect` (schema), `replica-backend`
  (contratos), `replica-test` (fixtures). Los tres leen `replica/` directamente.
- Cierre: actualizar la sección `## Estado` de esta skill si la ejecución
  enseñó algo que convenga fijar en la metodología.

## Plantilla de recon-datos.md

```markdown
# Recon con datos reales — <objetivo>

> Consentimiento: <fecha> · objetivo: <url> · opción: <sesión|proyecto>

## Flujos capturados
| Flujo del recon | run_id | Resultado |
|---|---|---|
| listar catálogo | run-123 | 3 endpoints verificados |
| ficha de producto | run-124 | capturado con sesión propia |

## Correcciones al modelo inferido
- <campo/relación que cambia y por qué>

## Endpoints clave
(remite a endpoints.md)

## Limitaciones
- <qué no se pudo capturar y por qué>

## Handoff
- architect: <notas para el schema>
- backend: <contratos listos>
- test: fixtures.json con <N> ejemplos
```
