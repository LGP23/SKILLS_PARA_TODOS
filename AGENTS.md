# AGENTS.md — Reglas de trabajo en este repositorio

> Léelas al empezar cada sesión. [EN] Working rules for any AI agent in this repo.

## Qué es este repo

Repositorio central de **skills reutilizables** para agentes de código
(OpenCode, Claude Code, Codex…), propiedad de una asociación de desarrollo
para pymes. Instalable en cualquier proyecto con:

```bash
npx skills add LGP23/SKILLS_PARA_TODOS        # en el proyecto
npx skills add LGP23/SKILLS_PARA_TODOS -g    # global en la máquina
```

## Reglas invariables

1. **Idioma: español primero, mini-EN después.** Todo texto que añadas o
   modifiques sigue [NORMA_IDIOMA.md](NORMA_IDIOMA.md). Nombres de carpetas
   en español sin tildes ni ñ.
2. **La forma de una skill se valida, no se promete.** Antes de terminar
   cualquier cambio: `python tests/validar_skills.py` → cero errores.
3. **Una skill, un hogar.** No dupliques skills entre categorías ni entre
   el repo y la carpeta global. Si dudas, mira [GOBERNANZA.md](GOBERNANZA.md).
4. **Skills de terceros nunca se suben.** Lo instalado con `npx skills add`
   en `.opencode/` está en `.gitignore`. Solo se versionan skills propias.
5. **Toda skill nueva pasa por la plantilla** `plantillas/SKILL_PLANTILLA.md`
   y aparece en `registry.json` (regenerar con
   `python tests/validar_skills.py --generar-registry`).
6. **Versionado semántico** en el frontmatter de cada skill. Cambio que rompe
   = MAYOR; capacidad nueva = MENOR; arreglo = PARCHE.
7. **Trabajamos con pymes:** propuestas, despliegues y auditorías usan las
   skills de `skills/desarrollo/`. El marketing de clientes usa las de
   `skills/marketing/` (decir "universo marketing" activa el pipeline completo).
   Cumplimiento legal (RGPD, LSSI, etc.) vía `propuesta-pyme` y `security-audit`.

## Eficiencia de tokens

- No invoques una skill salvo que su `description` encaje claramente con la tarea.
- No leas un `SKILL.md` entero si el frontmatter ya responde la pregunta.
- Documentación larga de una skill → `references/` dentro de su carpeta,
  se lee solo si hace falta (carga progresiva).

## Dónde está cada cosa

| Ruta | Qué es |
|---|---|
| `skills/` | Las skills, por categoría (los pipelines viven en `skills/meta/orquestador/pipelines/`) |
| `plantillas/` | Plantilla para skills nuevas |
| `tests/` | Validador de skills y pipelines |
| `registry.json` | Manifest machine-readable (generado) |
| `NORMA_IDIOMA.md` | Norma de idioma |
| `GOBERNANZA.md` | Cómo se añade/versiona/retira |
| `README.md` | Catálogo público |
