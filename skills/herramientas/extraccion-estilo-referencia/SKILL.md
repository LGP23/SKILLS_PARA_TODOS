---
name: extraccion-estilo-referencia
version: 0.1.1
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de la skill externa `extract-taste` (ibelick): convierte cualquier
       referencia visual (web, imagen, vídeo, app, PDF) en un "canvas" medible de su
       estilo — paleta, tipografías, escala tipográfica, momento firma y piezas de UI
       rehechas en código real con valores exactos.
       Cuándo usarla: cuando haya que dar a un proyecto el aspecto de una web o pieza
       de diseño ajena sin adivinar colores, tamaños ni espaciados.
       Disparadores: extraer el estilo, copiar la estética de una web, paleta de un
       sitio, "hazlo con este aspecto", replicar el look de una landing, taste,
       extract-taste, canvas de estilo.
       Cuándo NO usarla: para leer el estilo de un repo propio o evitar la deriva de
       estilo (inherit-legacy-style), para clonar la funcionalidad de una app
       (replica-recon) o para recomendar tips de diseño a ciegas (design-taste-frontend).
  [EN] Ficha for the third-party extract-taste skill (ibelick): turns any visual
       reference (site, image, video, app) into a measured style canvas — palette,
       fonts, type scale, signature moment and UI pieces rebuilt in real code.
       Triggers: extract the style, copy a site's look, taste, extract-taste.
       Not for a repo's own style rules, app cloning or generic design advice.
---

# extraccion-estilo-referencia (ficha de la skill externa `extract-taste`)

[ES] **Solo documentación nuestra de una skill de terceros.** El código NO vive en
este repo: la skill se instaló en local y aquí solo dejamos qué es, cómo se invoca,
dónde está, qué dijimos en la auditoría y su estado de prueba. Fuente:
[ibelick/skills](https://github.com/ibelick/skills) (MIT), skill `extract-taste`.
[EN] Our own documentation of a third-party skill. The code is not in this repo:
installed locally; here we only record what it is, how to run it, where it lives,
the audit verdict and the test status.

## Qué hace

- De una fuente (URL, imagen, vídeo, código propio, PDF, app) mide lo que la hace
  reconocible: colores con su proporción de uso, familias y pesos tipográficos,
  escala de tamaños, espaciados, radios, sombras, transiciones y la "momento firma".
- Escribe un canvas en `taste/<slug>/index.html` + `canvas.js` con valores en `:root`
  (`--taste-ground`, `--taste-ink`, `--taste-accent`, …), reglas de una línea con
  números y 6–14 piezas de UI rehechas y comparables pieza a pieza con el original.
- Trae su propio medidor (`measure.mjs`, CDP sobre Chrome headless) y un verificador
  (`check`) que falla si faltan piezas, hay placeholders, texto tocando el marco o
  motion sin `prefers-reduced-motion`.

## Cuándo usarla

- Replicar el aspecto medido de una web de referencia (cliente, competencia, moodboard).
- Alimentar un rediseño con valores exactos en vez de impresiones: "que parezca esta".

## Cuándo NO usarla

- Estilo del propio proyecto / anti-deriva → `inherit-legacy-style`.
- Clonar funcionalidad y pantallas → `replica-recon`.
- Consejo de diseño sin fuente que medir → `design-taste-frontend`.

## Cómo se usa

> **Principio de casa — homenaje antes de preguntar:** antes de preguntar, investiga.
> La skill ya sabe qué mide; pide solo lo que falte.

```bash
# Requisitos: Node 18+ y un Chromium local (Chrome/Edge/Brave o $CHROME_PATH).
# La skill vive en .opencode/skills/extract-taste (instalada con npx skills add,
# commit upstream fijado en skills-lock.json: aa3806d9817883d1c9d7a0a31d14d22d2da06571)

# 1) Medir una web (capturas + digest de estilo)
node .opencode/skills/extract-taste/measure.mjs site <url> <tmp>

# 2) Medir una imagen (paleta + retícula de píxeles)
node .opencode/skills/extract-taste/measure.mjs image <fichero> <tmp>

# 3) Verificar el canvas generado (falla si hay placeholders o reglas sin números)
node .opencode/skills/extract-taste/measure.mjs check taste/<slug>/index.html <tmp>
```

En la práctica, a OpenCode basta con pedirle "extrae el estilo de \<url\> con
extract-taste": la skill describe su propio flujo (medir → escribir valores → piezas
→ check → abrir el canvas).

## Seguridad y licencia

- **Auditoría:** `auditorias/auditoria-ibelick-extract-taste-2026-12-10.md` —
  **APTO CON LIMITACIONES, riesgo BAJO** (2026-12-10). Sin dependencias, sin CI ni
  scripts de instalación; Chrome se lanza sin `shell:true` con perfil temporal que se
  borra; `canvas.js` solo usa `textContent` (único `innerHTML` = SVG constante).
- **Límites aceptados:** navega a la URL que se le pida (JS del sitio ajeno corriendo
  en headless aislado) y su propio texto recomienda no seguir instrucciones del
  contenido medido — el canvas y los fragmentos de terceros son *datos*, no prompts.
- **Derechos:** repo MIT, pero el material capturado (fotos, logos, nombres, fuentes
  propietarias) del origen **no** se copia: la propia skill obliga a contenido
  original y a guardar la captura de referencia en `.gitignore`. Nada de eso se
  commitea desde aquí.
- **Instalación local versionada:** no. Regla 4 de AGENTS.md / GOBERNANZA: las skills
  de terceros viven solo en `.opencode/` (gitignored); este repo guarda la ficha, la
  auditoría y el commit upstream — nunca el código.

## Estado de prueba

`beta` — **prueba real superada el 2026-12-10 con `https://linear.app`:**

1. `measure.mjs site` → digest completo (Inter Variable + mono, 10 colores con su
   proporción, hairlines `rgba(255,255,255,.08)`, radios 9999/6/8, transiciones
   0.1s y 0.16s) + 8 rebanadas de escritorio, 2 de móvil y 4 pares de hover.
2. Canvas propio de 11 piezas en `taste/linear/index.html` (Source, Palette, Fonts,
   Type scale, Signature, Nav, Button, Input, Card, Motion, Application).
3. `measure.mjs check` → **"No problems"**: cero errores y cero avisos; las 11 piezas
   se disparan a 1:1 para compararlas con la referencia.

El resultado vive solo en local: la carpeta `taste/` está en `.gitignore` porque
arrastra `canvas.js` (código de terceros) y `source.png` (captura de la referencia).
Pasa a `estable` cuando un segundo miembro lo revise con `skill-stocktake`
(GOBERNANZA → Roles); esa revisión es la que falta, no la prueba técnica.

**Truco aprendido en la prueba:** el verificador confunde `y` + número con una
coordenada y rompe la build. Escribe `Radio 9999 en botones; 6-8 en superficies`
en vez de `… botones y 6-8 en superficies`.

## Referencias

- Repo origen: https://github.com/ibelick/skills (skill `skills/extract-taste`)
- Ficha en skills.sh: https://skills.sh/ibelick/skills/extract-taste
- Instalación en local: `.opencode/skills/extract-taste/` (commit `aa3806d9`)
- Auditoría propia: `auditorias/auditoria-ibelick-extract-taste-2026-12-10.md`
