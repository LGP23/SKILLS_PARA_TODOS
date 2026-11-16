# GOBERNANZA DEL REPOSITORIO

> Cómo añadimos, versionamos y retiramos skills — para que varios trabajando
> nunca diverjamos. [EN] Governance: how to add, version and retire skills.

## Principios

1. **El repo es la única fuente de verdad.** La carpeta global de la máquina
   (`~\.config\opencode\skills`) solo contiene lo instalado desde este repo
   con `npx skills add LGP23/SKILLS_PARA_TODOS`. Nunca se edita a mano.
2. **Una skill, un hogar.** Cada skill vive en una sola categoría. Prohibido duplicar.
3. **La norma de idioma se obliga con CI**, no con memoria ([NORMA_IDIOMA.md](NORMA_IDIOMA.md)).
4. **Lo que no está en el registro, no existe.** Toda skill aparece en `registry.json`.

## Categorías (carpetas bajo `skills/`)

| Carpeta | Contenido | Público |
|---|---|---|
| `tradingview/` | Análisis y automatización TradingView | Interno |
| `desarrollo/` | Negocio pyme: propuestas, despliegues, visión, seguridad | Clientes |
| `marketing/` | Universo Marketing: diagnóstico, marca, psicología, plan, contenido, campañas, voz local, legal, medición | Clientes |
| `github/` | Utilidades de GitHub | Interno |
| `herramientas/` | Referencias de herramientas externas guardadas "por si acaso" | Interno |
| `meta/` | Gobernanza: buscar skills, auditar calidad, normas | Interno |
| `replica/` | Pack MIT de clonado de apps (11 skills encadenadas) | Interno |
| `toolkits/` | Metapaquetes grandes (ECC) | Interno |
| `plantillas/` | Plantillas para crear skills nuevas (fuera de `skills/`) | Interno |
| `skills/meta/orquestador/pipelines/` | Cadenas de skills para procesos completos — viajan con la skill orquestador al instalarse | Interno |

## Estados de madurez

| Estado | Significado | Se puede usar |
|---|---|---|
| `beta` | En pruebas, puede cambiar | Sí, con cautela |
| `estable` | Probada, versión congelada salvo parches | Sí, confianza |
| `deprecada` | Retirada en camino; se indica el sustituto | Evitar |

## Cómo añadir una skill nueva (checklist)

1. Copiar `plantillas/SKILL_PLANTILLA.md` a `skills/<categoría>/<nombre>/SKILL.md`.
2. Rellenar frontmatter completo (name, version 0.1.0, estado beta, description ES+EN).
3. Cuerpo en español, con disparadores en la description.
4. Ejecutar `python tests/validar_skills.py` → debe pasar sin errores.
5. Añadir entrada al `CHANGELOG.md` de la categoría (o el global si aún no existe).
6. Commit: `nueva(skill): <nombre> v0.1.0`.

## Versionado semántico de skills

- **MAYOR** (1.x.x → 2.0.0): cambia cómo se usa, rompe compatibilidad.
- **MENOR** (x.1.x → x.2.x): añade capacidades, no rompe.
- **PARCHE** (x.x.1 → x.x.2): correcciones.

## Cómo añadir una herramienta externa (como cyberdrop-dl)

1. Crear `skills/herramientas/<nombre-funcional>/SKILL.md` con la ficha:
   qué es, cuándo usarlo, cuándo NO, comandos, enlaces, estado de prueba.
2. El `name` describe la **función** (descarga-multi-host), no la marca (cyberdrop-dl).
3. Estado inicial siempre `beta` y marcada "pendiente de probar" hasta que se use.

## Retirar una skill

1. Cambiar `estado: deprecada` + indicar sustituto en la description.
2. Una versión después, moverla a `skills/_archivo/` (no borrar: historial útil).
3. Actualizar `registry.json` y README.

## Automatización

| Mecanismo | Qué garantiza |
|---|---|
| `python tests/validar_skills.py` | Forma, idioma y registro de skills |
| `python tests/validar_skills.py --generar-registry` | Regenera `registry.json` desde los SKILL.md |
| `.github/workflows/validar-skills.yml` | CI bloqueante en cada push/PR |

## Roles (equipo actual)

- **Propuesta**: cualquiera puede proponer una skill nueva (issue o PR).
- **Revisión**: otro miembro del equipo la valida con `skill-stocktake` antes
  de `estado: estable`.
- **Responsable de repo**: acepta el PR y hace la publicación.
