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
8. **El repo público nunca lleva información sensible.** Prohibido versionar
   credenciales, tokens, datos de clientes, capturas de entornos reales o rutas
   con nombre de usuario. El escáner (`tests/escanear_sensibles.py`) y el hook
   de pre-commit bloquean lo que se cuele; detalles en GOBERNANZA.md.
   [EN] The public repo never carries sensitive information: no credentials,
   client data, real-environment screenshots or personal user paths. The
   scanner and the pre-commit hook block leaks.
9. **Ningún PR externo se fusiona sin revisión humana.** Ante un repo, PR o
   skill de terceros se usa `auditoria-repo-github` antes de aceptar nada:
   este catálogo se instala en las máquinas de los clientes y un PR malicioso
   es un ataque de supply chain. [EN] No external PR merges without human
   review; run `auditoria-repo-github` on any third-party repo/PR first.
10. **Lee y sigue `SEGURIDAD_OPERATIVA.md`**: las 10 reglas de sesión (nada de
   `git add -A`, datos de cliente solo en la zona interna
   `Documents\INTERNO\`, versiona en el mismo turno, solo tus rutas). El hook
   de pre-commit y el escáner bloquean lo que se cuele — el 2026-12-10
   bloquearon un secreto real de cliente. [EN] Follow
   `SEGURIDAD_OPERATIVA.md`: the 10 session rules. The pre-commit hook
   already blocked a real client secret once.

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
| `tests/` | Validador de skills y pipelines, escáner de información sensible |
| `registry.json` | Manifest machine-readable (generado) |
| `NORMA_IDIOMA.md` | Norma de idioma |
| `GOBERNANZA.md` | Cómo se añade/versiona/retira |
| `README.md` | Catálogo público |
| `web/` | Generador de la web-catalogo pública (salida en CI, nunca versionada) |
