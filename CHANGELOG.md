# CHANGELOG — SKILLS_PARA_TODOS

> Una línea por cambio, la más nueva arriba.

## 2026-12-13

- `nueva(skill)`: `herramientas/observacion-continua-skills` v0.1.0 — ficha propia (beta) de la skill externa `task-observer` de rebelytics ("One Skill to Rule Them All"): meta-skill que registra correcciones y flujos repetidos de las sesiones en un log y propone mejoras de skills con aprobación del usuario. Instalada SOLO en local (`.opencode/skills/task-observer`, gitignored) con commit upstream fijado `407f624`; código de terceros no versionado (regla 4 AGENTS.md). Auditoría propia versionada: `auditorias/auditoria-rebelytics-task-observer-2026-12-13.md` — **APTO CON LIMITACIONES, riesgo MEDIO** (cero dependencias, scripts sin red ni eval, Socket/Agent Trust Hub Pass; Snyk Fail: E004 receta Windows que escapa del sandbox con `-EncodedCommand`, W011 feedback channels, W013 hooks). **Límites duros en la ficha (seguridad primero):** nunca la receta "far-side" de `environments.md`, sin canales de feedback ajenos, `skill-observations/` como zona interna si hay datos de cliente, sin hooks hasta leerlos, coste ~10K tokens/sesión y atribución CC BY 4.0 obligatoria.

## 2026-12-10

- `mejora(web)`: gráficos animados con las técnicas del propio catálogo — entrada de secciones al hacer scroll (patrón animation-on-scroll) y partículas ambientales en la portada (patrón ambient-section-particles), en canvas 2D puro con puntos tono terracota. Sobrio: respeta `prefers-reduced-motion`, se pausa fuera de vista y no añade dependencias (PR #18).

- `prueba(herramientas)`: **extraccion-estilo-referencia 0.1.1 — prueba real superada con extract-taste.** `measure.mjs site` contra `https://linear.app` (digest completo: Inter Variable + mono, 10 colores con su proporción, hairlines `rgba(255,255,255,.08)`, radios 9999/6/8, transiciones 0.1s/0.16s; 8 rebanadas de escritorio + 2 de móvil + 4 pares de hover) → lienzo propio de 11 piezas (`taste/linear/`: Source, Palette, Fonts, Type scale, Signature, Nav, Button, Input, Card, Motion, Application) → `measure.mjs check` en verde: **"No problems", 0 errores y 0 avisos** (tras dos correcciones: el verificador confunde `y` + número con la coordenada `y`, se escribe con `;`; y el titular se ajusta a `max-width: 660px`). El lienzo NO se versiona (arrastra `canvas.js` de terceros y `source.png` de la referencia): carpeta `taste/` añadida a `.gitignore`; el resultado queda documentado en la ficha. Sigue en `beta` hasta la revisión con `skill-stocktake` (GOBERNANZA → Roles).
- `seguridad`: **Plan de seguridad operativa completo** (`SEGURIDAD_OPERATIVA.md`) — tres zonas de datos (pública/interna/cliente), las 10 reglas de sesión, ciclo de vida de secretos, capas técnicas, protocolo de convivencia de sesiones paralelas, protocolo de fuga y drill mensual de 10 minutos. Origen: el hook bloqueó un secreto real de Firebase de LPE Petit Can arrastrado por `git add -A` desde `pilotos/`.
- `seguridad`: escáner con **rutas prohibidas** (`pilotos/`, zonas internas) — si se preparan para commit, error de gravedad alta, el hook lo bloquea. `pilotos/` movido físicamente a `Documents\INTERNO\` (fuera de todo árbol git). Regla 10 en AGENTS.md apuntando al playbook.
- `publica`: el trabajo de la otra sesión que quedó sin commitear — fichas `extraccion-estilo-referencia` y `thinking-orbs` (136 skills en el catálogo) + sus 2 auditorías de 2026-12-10 + `tests/pr_json.py` (creador de PRs con JSON).
- `mejora(web)`: la ficha de `thinking-orbs` incluye una **demo en vivo** de los orbes dibujada con canvas 2D (traducción de la librería React a nuestra web sin build): los dos tamaños afinados (64 avatar / 20 en línea), 5 estados semánticos seleccionables, tema automático claro/oscuro, pausa fuera de pantalla y respeto a `prefers-reduced-motion`.

- `nueva(skill)`: `herramientas/thinking-orbs` v0.1.0 — ficha de referencia del paquete npm `thinking-orbs` (Jakubantalik, MIT): nueve orbes punteados de "pensando" para UIs de IA (working/searching/solving/listening/connecting/weaving/composing/breathing/shaping), dos tamaños afinados (64 avatar / 20 línea), tema claro/oscuro automático, canvas 2D puro sin WebGL y pausa automática — para sustituir al spinner genérico en chats y pasos de agente. Auditoría propia versionada: `auditorias/auditoria-thinking-orbs-2026-12-10.md` — **APTO, riesgo BAJO** (cero dependencias de runtime; `dist/` sin red/eval/almacenamiento; sin hooks de instalación; publicación npm con provenance). Validador y escáner en verde; catálogo regenerado: 136 skills (el README marcaba 133 — la tabla no incluía `chatwoot-unificado`).
- `nueva(skill)`: `herramientas/extraccion-estilo-referencia` v0.1.0 — ficha propia (en español, estado beta, pendiente de probar) de la skill externa `extract-taste` de ibelick: mide una referencia visual (URL/imagen/vídeo) y escribe un canvas con paleta, tipografías, escala y piezas de UI en código real. Instalada SOLO en local (`.opencode/skills/extract-taste`, gitignored) con commit upstream fijado `aa3806d9`; el código de terceros no se versiona (regla 4 AGENTS.md). Auditoría propia versionada: `auditorias/auditoria-ibelick-extract-taste-2026-12-10.md` — **APTO CON LIMITACIONES, riesgo BAJO** (sin dependencias ni CI; Chrome sin `shell:true` con perfil temporal; `canvas.js` solo `textContent`; límites: navega a URLs ajenas y el texto medido es dato, no prompt).
- `docs(reglas)`: `.gitignore` ampliado con `.agents/` y `skills-lock.json` — el instalador de skills.sh los crea en el proyecto y también apuntan a skills de terceros; sin esto, un `git add -A` los subiría por error.
- `mejora(web)`: REDISEÑO Fase 1+2 — nueva página **Herramientas** (directorio propio de 25 herramientas open source/auditadas, descripciones nuestras en español, badges de tipo de gratis open-source/free/freemium, limitaciones a la vista, "reemplaza a" y ordenación A-Z/recomendadas); **favoritos sin registro** con estrella en todas las tarjetas y página propia (localStorage); páginas nuevas **Categorías**, **Índice** (columnas) y **Oficios** (navegación por profesión); **lupa y ★ en la cabecera** de todas las páginas; parámetros URL ?cat=/?objetivo=/?sector=/?tipo=; regla nueva en GOBERNANZA sobre el directorio (referenciar, nunca copiar). PR #14.
- `docs`: GOBERNANZA amplía la lista blanca con `web/directorio.json` (curada).

## 2026-12-09

- `docs(tradingview)`: revisión de la skill externa `tradingview-mcp` (digitalleonard) clonada hoy en TRAPALLADAS — VEREDICTO: no se añade como ficha (duplica la cobertura de las 7 skills propias de tradingview/, más granulares y con reglas de seguridad más estrictas). Mejora aplicada: `mcp-connect` ahora acredita el origen del servidor MCP (tradesdontlie/tradingview-mcp) y anota la referencia externa con su estado. Auditoría del servidor MCP: pendiente.

## 2026-12-08

- `mejora(web)`: página de Pipelines con PESTAÑAS — barra pegajosa con un botón por pipeline (13), se muestra solo el pipeline elegido (cero scroll de búsqueda), eslabones opcionales marcados y prueba de comportamiento en `tests/probar_pestanas.mjs` (PR #11).
- `parche(ci)`: reintento automático del paso de publicación en `publicar-web.yml` — hoy falló dos veces el deploy de forma intermitente (artefacto correcto, "Publicar" sin verlo); con este paso el fallo se recupera solo.

- `nueva(skill)`: `herramientas/chatwoot-unificado` v1.0.0 — bandeja de mensajería unificada (WhatsApp, Messenger, Instagram DM, Telegram, chat web) con el patrón propio verificado en producción (LPE Petit Can).
- `parche(pipelines)`: 10 pipelines NUEVOS y 1 mejorado — todos con eslabones existentes en el registro y verificados por el validador: `rutina-trading` (9 eslabones, del calendario al diario), `revision-cartera` (5), `instagram-semana` (3), `video-youtube` (3), `redes-semana` (4, IG + YT + legal cruzada + medición), `onboarding-marca` (4), `app-escritorio-rune` (2, con autoverificación de la app), `revision-web` (5, plan de mantenimiento), `seguridad-pyme` (5), `atencion-mensajes` (2, Chatwoot). Y `negocio-pyme` de 7 a 10 eslabones: entra `hiopos-presupuesto`, `eu-ai-act-quick-assessment` y `nis2-navigator` como pasos opcionales. Pendiente declarado: publicación unificada de Facebook/Telegram/WhatsApp espera la auditoría de Postiz — NO se creó nada que dependa de skills inexistentes.

- `nueva(skill)`: 15 fichas de las skills de `~\.agents\skills` (cierra la brecha del "216 activas" vs catálogo): 8 individuales (`agent-reach`, `reverse-api-engineer`, `brand-identity`, `design-taste-frontend`, `web-design-guidelines`, `economic-calendar-fetcher`, `edge-strategy-reviewer`, `huashu-motion`), 2 índices de suite (`suite-instagram` ≈18, `suite-youtube` ≈16) y 5 de legal/IA (`eu-ai-act-quick-assessment`, `eu-ai-act-role-determination`, `eu-ai-act-obligations-mapper`, `eu-ai-act-transparency-assessor`, `nis2-navigator`). Con esto CADA skill instalada en el PC tiene representación en el catálogo. 133 skills en el catálogo. Estado beta.

- `nueva(skill)`: 3 fichas del arsenal local — `rune-framework` (apps de escritorio nativas Rust con autoverificación --snap/--tree/--script/--video; instalación verificada: Rust 1.99.1 + MSVC, commit upstream fijado), `stirling-pdf` (PDFs de clientes en local, arranque pendiente tras reinicio) y `lemo-opuscar` (en cola de evaluación, SIN instalar — la ficha lo declara).
- `docs(reglas)`: regla nueva en GOBERNANZA (Seguridad del repo, punto 8) — toda instalación local de framework/herramienta nueva genera ficha y PR en el mismo turno: la web informa, no distribuye.

- `nueva(skill)`: 4 fichas del arsenal de trading con memoria (`tradingview/`): `macro-regime-detector`, `position-sizer`, `pre-trade-discipline-gate` y `trader-memory-core` — las skills que el README cita en "Motores de trading auditados" ya tienen ficha en el catálogo (instaladas en `~\.agents\skills` del agente de trabajo).
- `docs`: README commiteado con la sección "Motores de trading auditados — los cinco grandes" (backtesting.py, vectorbt, freqtrade, Lean, nautilus_trader + política de tres niveles) que otro agente dejó sin versionar; nota de trabajo `notas/ladybird-navegador.md` versionada; `tests/verificar_final.py` versionado; `package.json` autogenerado por npm eliminado (era basura de `npm init` sin función).

- `nueva(skill)`: `herramientas/hiopos-presupuesto` v1.0.0 — ADOPCIÓN de skill propia que solo vivía en la máquina (riesgo de pérdida): presupuestos HIOPOS con tarifa canónica del repo HIPOS_FERROL, nunca inventa precios. Sanitizada al versionar (rutas personales y datos de cliente fuera).
- `nueva(skill)`: 15 fichas de referencia externa de valor de negocio — `marketing/` (landing-page, pricing-page, product-proof-saas, logo-design, no-ai-design-slop, html-explainer-video, html-reel, elevenlabs-tts, digital-twin, create-ai-avatar, company-logos, unsplash-asset-images) y `desarrollo/` (tailwindcss, gsap, animation-systems).
- `nueva(skill)`: 5 fichas de COLECCIÓN externa (índices, no ficha por skill): `coleccion-3d-web` (≈53), `coleccion-juegos-web` (≈21), `coleccion-ilustracion-svg` (14), `coleccion-diseno-animacion-web` (≈54), `coleccion-flujo-agentes` (≈33). Con esto TODO lo instalado en la máquina tiene sitio en el catálogo: propio como nativa, externo como ficha o índice.
- `nueva(web)`: página **Proyectos** con los 6 repos públicos de la asociación (`web/proyectos.json` curada; descripciones pendientes marcadas y duplicado dseo_studio anotado).
- `docs`: 8 auditorías de terceros versionadas en `auditorias/` (twenty, freqtrade, lean, nautilus, vectorbt, backtesting — con una ruta personal corregida antes de subir —, trader-skill, cookout) + `tests/escanear_auditorias_local.py` para escanear ficheros no versionados antes de subirlos.

- `nueva(skill)`: 10 fichas del pack trader en `herramientas/` — `trader-alerts`, `trader-analyst`, `trader-screener`, `trader-copycat`, `trader-budget`, `trader-risk`, `trader-rebalance`, `trader-tax`, `trader-news`, `trader-pelosi`. Pack de terceros instalado en el proyecto (SEC EDGAR, Yahoo, Alpaca, STOCK Act), **sin licencia declarada** — cada ficha lo declara y la auditoría consta como pendiente. Flujo de uso documentado: copiat → presupuesto → riesgo → broker. 90 skills en el catálogo. Estado beta.

## 2026-12-07

- `docs`: auditoría de terceros versionada en `auditorias/auditoria-cookout-2026-12-07.md` (mattpocock/cookout, veredicto APTO CON LIMITACIONES, riesgo BAJO; hallazgo principal: sin licencia en repo ni paquete npm — no redistribuir, solo usar el binario instalado). Dos herramientas anotadas en el README (sección 📝 Anotadas, sin instalar): `rust-anything` (portado a Rust verificado con el agente, auditoría pendiente antes de aceptar) y `cookout` (tablero persona+agentes, auditoría hecha).

- `nueva(skill)`: 14 fichas de referencia externa — Lotes B y C del plan de referencias: `meta/` (`agent-self-evaluation`, `codebase-onboarding`, `context-budget`, `inherit-legacy-style`, `living-docs-governance`, `skill-stocktake`, `strategic-compact`) y `toolkits/` (`anatomy`, `codebase-memory`, `codebase-memory-mcp`, `configure-ecc`, `ecc-guide`, `vibe-wise-learn`, `vibe-wise-reset`, estas dos últimas con nota de gobernanza hacia `aprendizaje-vibewise`). 80 skills en el catálogo, validador y escáner en verde. Estado beta.

- `mejora(web)`: búsqueda del catálogo por palabras sueltas (arreglo del fallo reportado con frases de varias palabras), barra «¿Qué quieres conseguir?» con 10 objetivos, mensaje visible sin resultados y prueba de comportamiento del buscador en `tests/probar_buscador.mjs` (PR #1).
- `nueva(skill)`: 13 fichas de referencia externa en `desarrollo/` — Lote A del plan de referencias: `browser-qa`, `production-audit`, `product-lens`, `security-review`, `api-design`, `error-handling`, `git-workflow`, `tdd-workflow`, `verification-loop`, `ai-regression-testing`, `click-path-audit`, `architecture-decision-records`, `intent-driven-development`. Origen ECC (MIT) o comunidad, con crédito y licencia en cada ficha y bloque "Cómo invocarla" primero. Estado beta.
- `docs`: `tests/fusionar_pr.py` — crea y fusiona PRs por API (flujo rama → PR → fusión con main protegida).

## 2026-12-06

- `nueva(skill)`: `desarrollo/aprendizaje-vibewise` v0.1.0 — integra y gobierna VibeWise en OpenCode: modo de aprendizaje primero (checkpoints de diseño antes de que el agente escriba código) con notas de aprendizaje por proyecto; commit upstream anclado y auditoría en `references/`. Estado beta.
- `nueva(skill)`: `marketing/reelmimic` v0.1.0 — recrea el estilo de un reel o vídeo de referencia (ritmo de montaje, planos, transiciones, color) en una animación 2D o motion graphics ORIGINAL, con la app local ReelMimic guiada por agentes. Auditoría de seguridad previa en `references/seguridad.md` (telemetría desactivada por defecto en clientes). Estado beta.
- `docs`: auditoría de terceros versionada en `auditorias/auditoria-reelmimic-2026-12-06.md` (edenfunf/reelmimic, veredicto APTO CON LIMITACIONES, riesgo MEDIO gestionable), referenciada por la skill `reelmimic`.
- `nueva(web)`: web-catálogo pública generada desde `registry.json` con lista blanca de fuentes (`web/generar_web.py`, 57 páginas: portada con buscador y filtros, ficha por skill, pipelines paso a paso, gobernanza y cómo funciona por dentro) + workflow `publicar-web.yml` para GitHub Pages (activación pendiente de decisión) + refinamiento de diseño (tipografía de sistema, sin recursos externos).
- `seguridad(repo)`: escáner de información sensible con definición única en `tests/patrones_sensibles.json`, hook pre-commit en `.githooks/` (rutas personales en gravedad alta), CI `seguridad.yml` (gitleaks + escáner propio + auditoría histórica semanal), `SECURITY.md` nuevo, reglas 8–9 en `AGENTS.md` y sección "Seguridad del repo" en `GOBERNANZA.md`. Histórico auditado y rutas personales limpiadas del árbol.
- `parche(catalogo)`: README con sección de web-catálogo y `SECURITY.md` en la tabla de documentos; `.gitignore` reforzado (`web/dist/`, `__pycache__/`).
- `docs(meta)`: fuentes de NotebookLM y modelo de la infografía regenerados con los 53 skills reales (antes 46); `infografia/build.mjs` ahora lee el kit Anatomy de la variable de entorno `KIT_ANATOMY_DIR` en lugar de una ruta versionada.
- `nueva(skill)`: `herramientas/markitdown` v0.1.0 — referencia de Microsoft MarkItDown: convierte PDF, Word, Excel, PowerPoint, HTML, imágenes y audio a Markdown para que el agente lea los documentos del cliente. Eslabón opcional de entrada del pipeline `negocio-pyme` y apoyo directo a `propuesta-pyme`. Estado beta.
- `nueva(skill)`: `replica/replica-recon-datos` v0.1.0 — eslabón de datos reales del pack Replica: captura el tráfico de red real del objetivo con rae tras el mapa de `replica-recon` y verifica el modelo de datos. Estado beta.
- `nueva(skill)`: `desarrollo/limpieza-equipos-cliente` v0.1.0 — limpieza de equipos de pymes cliente (bloatware, programas tozuegos, restos de desinstalaciones) con Bulk Crap Uninstaller. Estado beta.
- `nueva(skill)`: `herramientas/apkstart` v0.1.0 — ficha de ApkStart (RoutineMiku/apkstart): ejecutor de apps Android en Windows con runtime QEMU autocontenido. Estado beta.
- `nueva(skill)`: `herramientas/apps-libres-pyme` v0.2.0 — catálogo open source de ~40 apps web que sustituyen SaaS de pago. Estado beta.
- `parche(meta)`: `orquestador` — pipeline `negocio-pyme` incorpora `markitdown` como paso 1 opcional; pipeline `clonado-app` incorpora `replica-recon-datos` como paso 2 opcional (12 pasos).
- `parche(catalogo)`: `README.md` y `registry.json` con las 5 skills nuevas (51 en total, CI verde).

## 2026-11-30

- `nueva(skill)`: `herramientas/emulador-android-pc` v0.1.0 — ficha de emuladores de Android para PC con Androidbox (open source, MIT) como recomendación principal, comparativa BlueStacks/Waydroid/emulador de Google y resumen de la auditoría de seguridad del código fuente (dominios, checksums, instalador). Estado beta, pendiente de probar.

## 2026-11-16

- `menor(skill)`: `marketing/diagnostico-marketing` v0.2.0 — Cuestionario Maestro progresivo de 3 niveles (exprés/profundo/contextual) con homenaje previo: el agente investiga lo público antes de preguntar y formula cada pregunta como confirmar/corregir. Nueva referencia `references/cuestionario-maestro.md`.
- `parche(plantillas)`: `SKILL_PLANTILLA.md` — principio de casa "homenaje antes de preguntar" en la sección Cómo se usa, heredado por toda skill nueva.

- `nueva(categoria)`: `marketing/` — Universo Marketing, la ruta completa del marketing de una pyme española con memoria viva en el proyecto (pipeline `marketing-universo` en el orquestador).
- `nueva(skill)`: `marketing/diagnostico-marketing` v0.1.0 — auditoría 360° con puntuación por ejes, competencia y hueco. Eslabón 1.
- `nueva(skill)`: `marketing/marca-pyme` v0.1.0 — kit de marca completo en un documento vivo: fundamentos, naming verificado, voz de marca, identidad visual y brief de logo. Eslabón 2.
- `nueva(skill)`: `marketing/psicologia-marketing` v0.1.0 — principios con mecanismo (Cialdini, sesgos, atención) + señales por red; transversal al universo. Eslabón 3.
- `nueva(skill)`: `marketing/plan-marketing-pyme` v0.1.0 — plan semestral medible: objetivos, personas, canales con presupuesto (tiempo y dinero), calendario. Eslabón 4.
- `nueva(skill)`: `marketing/contenido-pyme` v0.1.0 — operación de contenido: banco de ideas, delegación en ig-*/yt-* globales con voz de marca, aprobación humana. Eslabón 5.
- `nueva(skill)`: `marketing/campania-pyme` v0.1.0 — de brief a lanzamiento: oferta, creativos, UTMs, presupuesto y registro de resultados. Eslabón 6.
- `nueva(skill)`: `marketing/voz-marca-local` v0.1.0 — ficha de Voicebox (jamiepine/voicebox): locuciones 100% locales y gratis. Estado beta, pendiente de probar. Eslabón 7.
- `nueva(skill)`: `marketing/legal-marketing` v0.1.0 — control legal España (RGPD, LSSI, Ley 13/2022, OEPM, AI Act art. 50) con fuentes verificadas en vivo. Puerta obligatoria de lanzamiento. Eslabón 8.
- `nueva(skill)`: `marketing/medicion-ciclo` v0.1.0 — informe mensual y realimentación: doblar, cortar, probar. Cierra el círculo. Eslabón 9.
- `parche(meta)`: `orquestador` — añade el pipeline `marketing-universo` a sus tablas.
- `parche(tests)`: `validar_skills.py` — categoría `marketing` admitida.

## 2026-11-12

- `nueva(skill)`: `herramientas/datos-cripto` v0.1.0 — CoinGecko Demo (precios, OHLC, watchlist, trending) + DefiLlama (TVL, fees, yields), con presupuesto local y bloqueo a 9.000 llamadas/mes. Estado beta, probada en vivo.
- `parche(skill)`: `herramientas/analisis-trading-multiagente` v0.1.1 — cobertura de datos de Yahoo documentada y puente con `datos-cripto` para pares sin Yahoo.
- `nueva(skill)`: `herramientas/analisis-trading-multiagente` v0.1.0 — ficha de TradingAgents (Tauric Research): análisis de trading con agentes LLM. Estado beta, pendiente de probar.

