# NORMA DE IDIOMA — Español primero, mini-EN después

> Esta norma es **obligatoria** para todo el contenido del repo.
> La aplica automáticamente `tests/validar_skills.py` (ver [GOBERNANZA.md](GOBERNANZA.md)).

## 1. Regla de oro

**Todo texto nuevo se escribe en español. Debajo, un mini-resumen en inglés (1–2 líneas).**

- **[ES]** = cuerpo principal. Es lo que leemos el 95% del tiempo.
- **[EN]** = resumen del significado, **no** traducción palabra por palabra.
  Si un día solo hay tiempo para español, se escribe `[ES]` y se deja
  `[EN] pendiente` marcado. El validador lo señala como aviso, no como error.
  Mejor español solo que nada.

**¿Por qué español primero?** Los LLM modernos activan skills por *significado*
en cualquier idioma: "descarga masiva" dispara igual que "bulk downloader".
El inglés va después como anexo didáctico: poco a poco aprendemos la definición
de todo en ambos idiomas, sin renunciar a nuestra lengua de trabajo.

## 2. Frontmatter obligatorio de toda skill

```yaml
---
name: descarga-multi-host              # en español, sin tildes ni ñ
version: 1.0.0                          # semántica: MAYOR.MENOR.PARCHE
estado: beta                            # beta | estable | deprecada
categoria: herramientas                 # categoría = carpeta contenedora
description: |
  [ES] Para qué sirve y cuándo usarla, en español claro.
       Disparadores: descargar en masa, bajar muchos enlaces,
       hospedaje de archivos, bulk downloader, TUI.
  [EN] English version: same meaning in 1–2 lines. Triggers: bulk
       download, file hosts, TUI downloader.
---
```

Campos obligatorios: `name`, `version`, `estado`, `description` con `[ES]`.
El campo `description` **siempre** lleva disparadores (frases que el usuario
diría en la vida real) en las dos secciones.

## 3. Nombres de carpetas y archivos

- En español, sin tildes ni ñ (compatibilidad Windows/git/CLI):
  `despliegue-web`, `propuesta-pyme`, `descarga-multi-host`.
- Términos técnicos del sector que NO se traducen, permitidos dentro del
  texto español: *skill, commit, deploy, repo, TUI, bulk, prompt, agent*.
  En la parte [EN] se explican.

## 4. Se aplica a

| Contenido | Regla |
|---|---|
| `SKILL.md` (frontmatter + cuerpo) | ES primero + mini-EN en description |
| README, GOBERNANZA, AGENTS, plantillas | ES primero |
| Comentarios de código | ES primero |
| Propuestas y documentos para clientes | Siempre ES (cliente español) |
| Enlaces/URLs, identificadores, variables de código | Sin cambios (técnicos) |

## 5. Cómo se garantiza (no se promete, se obliga)

1. `tests/validar_skills.py` — valida cada skill nueva/actualizada:
   frontmatter completo, sección `[ES]`, sección `[EN]` (aviso si falta),
   disparadores presentes (aviso si faltan).
2. `.github/workflows/validar-skills.yml` — CI bloqueante en cada push/PR.
3. `AGENTS.md` — el agente lee estas reglas en cada sesión de trabajo.

## 6. Glosario didáctico (crece con el tiempo)

| Español | English | Nota |
|---|---|---|
| disparador | trigger | frase que activa una skill |
| repositorio | repository / repo | |
| despliegue | deploy | poner en producción |
| confirmar cambios | commit | |
| fusión | merge | |
| rama | branch | |
| cadena de habilidades | skill pipeline | ruta encadenada de skills |
