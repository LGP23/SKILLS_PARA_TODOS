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
| `python tests/escanear_sensibles.py` | Sin información sensible en el árbol |
| `python tests/escanear_sensibles.py --historico` | Auditoría integral del histórico |
| `python tests/escanear_sensibles.py --dist web/dist` | La web publicada no filtra nada |
| `.github/workflows/seguridad.yml` | Gitleaks + escáner propio en cada push/PR |
| `.githooks/pre-commit` | Bloquea el commit antes de que salga de tu máquina |

## Seguridad del repo (obligatorio)

Este repo es público y su contenido se instala y **se ejecuta** en las máquinas
de clientes y compañeros. Las reglas siguientes no son consejos: son el
protocolo. [EN] This repo is public and its content runs on client machines.
These rules are protocol, not advice.

1. **Nunca en el repo:** credenciales, tokens, claves API, datos de clientes,
   capturas de entornos reales, rutas con nombre de usuario (`C:\Users\…`,
   `/home/…`), o contenido de terceros instalado localmente (`.opencode/`).
2. **Definición única de "sensible":** `tests/patrones_sensibles.json`.
   Amplíala ahí, no en cada sitio.
3. **Tres capas que bloquean:** hook pre-commit local → CI (`gitleaks` +
   escáner propio) → escáner de la web antes de publicar. Si una capa
   encuentra algo, todo se detiene.
4. **Commit con email noreply de GitHub** (`usuario@users.noreply.github.com`):
   nunca con un Gmail o email personal en `git config`.
5. **Ningún PR externo se fusiona sin revisión humana.** Todo repo/PR de
   terceros pasa por `auditoria-repo-github` antes de aceptarse.
6. **Protección de rama en `main`:** push directo prohibido, force-push
   prohibido; solo PR revisados.
7. **2FA obligatoria** en las cuentas con acceso de escritura.
8. **Nueva regla del arsenal (2026-12-08): toda instalación local de un framework
   o herramienta nueva genera su ficha y su PR EN EL MISMO TURNO.** La web informa,
   no distribuye: la ficha documenta qué es, cómo se invoca, dónde vive (clon local
   con commit fijado) y su estado de auditoría, enlazando al repo original — nunca
   sube el código. Si una sesión instala algo y no lo versiona, la web miente por
   omisión y eso es un bug de proceso. [EN] Rule: every local install of a new
   framework/tool produces its ficha and a PR in the same turn; the web informs, it
   does not distribute.
9. **Regla del directorio de herramientas (2026-12-10):** las herramientas de
   `web/directorio.json` entran SOLO auditadas (o con estado honesto si están en
   cola), redactadas por nosotros en español y citando la fuente de
   descubrimiento cuando aplique (Mr. Free Tools, skills.sh, GitHub). Los
   servicios de descubrimiento se REFERENCIAN (enlaces), nunca se copia su
   contenido: atribuir no es permiso. [EN] Rule: directory tools enter only
   audited (or with honest queued status), written by us in Spanish, citing the
   discovery source; discovery services are referenced, never copied —
   attribution is not permission.

### Protocolo de fuga (si pese a todo se publica algo sensible)

1. **Rotar inmediatamente** la credencial expuesta (borrar el dato no basta).
2. Quitar el dato del árbol y regenerar lo que dependa de él.
3. Evaluar reescritura del histórico (`git filter-repo` + force-push coordinado).
4. Registrar el incidente en el log de la asociación con fecha y alcance.

## Roles (equipo actual)

- **Propuesta**: cualquiera puede proponer una skill nueva (issue o PR).
- **Revisión**: otro miembro del equipo la valida con `skill-stocktake` antes
  de `estado: estable`.
- **Responsable de repo**: acepta el PR y hace la publicación.
