# finding-skills

Busca y lista skills de OpenCode disponibles en GitHub y en el repositorio local.

## Propósito

Ayudar a descubrir, inspeccionar y registrar skills (capacidades del agente) ya sea:
- instaladas localmente bajo `.opencode/skills/`,
- o públicas en GitHub (repositorios con `SKILL.md` o carpeta `.opencode/skills/`).

## Uso

```
opencode: finding-skills [--github <usuario/repo>] [--local] [--catalog]
```

- `--local`: inspecciona `.opencode/skills/` del repositorio actual.
- `--github <usuario/repo>`: busca un skill en un repositorio de GitHub (solo lectura, sin clonar).
- `--catalog`: genera/actualiza `references/catalogo.md` con los hallazgos.

## Reglas de seguridad

- Solo lectura: nunca se clona, se instala ni se ejecuta código remoto sin revisión humana.
- Los skill externos se tratan como no confiables hasta que un humano los revise.
- No se imprimen ni se guardan secretos (tokens, PATs, claves).

## Ejemplo

```bash
# Ver skills instalados localmente
opencode: finding-skills --local

# Inspeccionar un skill en GitHub sin instalarlo
opencode: finding-skills --github mike-org/trading-skills

# Actualizar el catálogo de referencias
opencode: finding-skills --catalog