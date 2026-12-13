# SKILLS_PARA_TODOS

Repositorio central de **skills reutilizables** para agentes de código (OpenCode, Claude Code, Codex, Cursor, etc.).

Cada carpeta bajo `skills/` es una skill independiente con su propio archivo `SKILL.md`. OpenCode las detecta y las carga bajo demanda cuando son relevantes para la tarea.

## Instalación

Desde cualquier proyecto:

```bash
# Instalar todas las skills de este repo en el proyecto actual
npx skills add LGP23/SKILLS_PARA_TODOS

# Instalar globalmente (disponible en cualquier proyecto de la máquina)
npx skills add LGP23/SKILLS_PARA_TODOS -g
```

## Estructura

```
skills/
├── tradingview/
│   ├── mcp-connect/              # Conexión MCP TradingView (Fase 1)
│   ├── chart-analysis/           # Análisis técnico de chart
│   ├── replay-practice/          # Modo replay TradingView
│   ├── multi-symbol-scan/        # Escáner multi-símbolo
│   └── strategy-report/          # Informes de estrategia
├── desarrollo/                   # Negocio pyme (antes: development)
│   ├── propuesta-pyme/           # Propuestas legales y comerciales para pymes
│   ├── despliegue-web/           # Deploy, dominio, SSL y rollback
│   ├── vision-pymes/             # Visión por computador + checklist RGPD
│   ├── pine-script/              # Desarrollo Pine Script
│   └── security-audit/           # Auditoría de seguridad read-only
├── github/
│   └── url-tricks/               # Trucos de URL: gitdiagram, gitingest, gitreverse, gitmcp
├── herramientas/                 # Referencias de herramientas externas
│   ├── apkstart/                 # ApkStart: ejecutar apps Android en Windows (QEMU autocontenido)
│   ├── descarga-multi-host/      # cyberdrop-dl: descargas masivas multi-host asíncronas
│   └── descarga-redes-sociales/  # cobalt: descargar vídeo/audio/subtítulos de redes sociales
├── meta/
│   └── finding-skills/           # Buscador de skills: skills.sh + GitHub + local
├── replica/                      # Pack MIT de clonado de apps (11 skills encadenadas)
│   └── ...                       # recon → architect → … → deploy (crédito: Jake Schincariol)
├── toolkits/
│   └── ecc/                      # ECC "Everything Claude Code": 63 agentes, 249 skills
```

Junto a `skills/`, en la raíz del repo:

```
plantillas/                        # Plantilla para skills nuevas
tests/validar_skills.py            # Validador de forma, idioma, registro y pipelines
tests/generar_catalogo_readme.py   # Regenera el catálogo del README
registry.json                      # Manifiesto machine-readable (generado)
.github/workflows/validar-skills.yml  # CI: valida idioma y forma en cada push
```

Los pipelines (cadenas de skills) viven dentro de `skills/meta/orquestador/pipelines/`
para que el instalador oficial los copie junto con la skill.

## Web-catálogo pública

Este repo publica una web con todo el catálogo navegable (buscador, fichas por
skill, pipelines paso a paso y normas). La genera `web/generar_web.py` desde
`registry.json` con una lista blanca de fuentes, y se escanea contra
información sensible antes de publicarse. El HTML se genera en el CI y se
publica en GitHub Pages; nunca se versiona.
[EN] This repo publishes a browsable catalog website generated from
`registry.json` with a source whitelist, scanned for sensitive info before
release; the HTML is built in CI for GitHub Pages and never committed.

## Gobernanza y normas

Este repositorio se gobierna con tres documentos obligatorios:

| Documento | Qué garantiza |
|---|---|
| [NORMA_IDIOMA.md](NORMA_IDIOMA.md) | Español primero + mini-EN en todo el contenido |
| [GOBERNANZA.md](GOBERNANZA.md) | Cómo añadir, versionar y retirar skills |
| [AGENTS.md](AGENTS.md) | Reglas que todo agente lee en cada sesión |
| [SECURITY.md](SECURITY.md) | Política de seguridad y reporte de vulnerabilidades |

Cada skill tiene frontmatter con `name`, `version`, `estado` (beta/estable/deprecada)
y `description` con disparadores en [ES] y [EN]. El manifiesto machine-readable es
`registry.json` (generado, no editar a mano):

```bash
python tests/validar_skills.py                      # validar (CI rojo si hay errores)
python tests/validar_skills.py --generar-registry   # regenerar el manifiesto
```


















## Catálogo de skills propias (137)

| Skill | Categoría | Versión | Estado | Qué hace |
|---|---|---|---|---|
| ai-regression-testing | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa ai-regression-testing (origen: ECC, MIT): estrategias de regresión para desarrollo asistido por IA — pruebas de API en modo sandbox sin dependencias de bas |
| analisis-dependencias | desarrollo | 0.1.0 | beta | Analiza las dependencias de un proyecto: vulnerabilidades conocidas, licencias problemáticas y actualizaciones seguras |
| animation-systems | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa animation-systems (origen: comunidad): principios y guía para diseñar e implementar movimiento de nivel producto (Stripe, Linear, Apple, Vercel) — principi |
| api-design | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa api-design (origen: ECC, MIT): patrones de diseño de APIs REST — nombrado de recursos, códigos de estado, paginación, filtrado, respuestas de error, versio |
| aprendizaje-vibewise | desarrollo | 0.1.0 | beta | Instala, activa y gobierna VibeWise en OpenCode: modo de aprendizaje primero (checkpoints de diseño antes de que el agente escriba código), con notas de aprendizaje por proyecto |
| architecture-decision-records | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa architecture-decision-records (origen: ECC, MIT): captura las decisiones de arquitectura como fichas numeradas en docs/adr/ con contexto, alternativas cons |
| auditoria-red-wiretap | desarrollo | 0.1.0 | beta | Auditoría de red local para pymes con Wiretap (firewall y monitor de red open source, AGPL-3.0): instalación verificada paso a paso (hash SHA256, Npcap, UAC, modo demo), lectura de su puntuación |
| browser-qa | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa browser-qa (origen: ECC, MIT): verificación automática de una web desplegada con un navegador — errores de consola, Core Web Vitals, formularios y flujos d |
| click-path-audit | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa click-path-audit (origen: comunidad): traza el recorrido completo de cada botón o punto de contacto de una interfaz a través de su secuencia de cambios de |
| design-taste-frontend | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa design-taste-frontend ("tasteskill", origen: comunidad): construye webs de empresa al nivel de figma.com o x.ai — texto propio y con voz, un sistema, una s |
| despliegue-web | desarrollo | 0.1.0 | beta | Despliega y opera webs de clientes pymes — estático (Cloudflare Pages) o Node (Vercel/wrangler) — con dominio, DNS y SSL, verificación post-despliegue y rollback seguro |
| error-handling | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa error-handling (origen: ECC, MIT): patrones de manejo robusto de errores en TypeScript, Python y Go — errores tipados, límites de error, reintentos, cortac |
| eu-ai-act-obligations-mapper | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa eu-ai-act-obligations-mapper-oliver- schmidt-prietz: mapea TODAS las obligaciones legales del Reglamento Europeo de IA según rol + nivel de riesgo, produci |
| eu-ai-act-quick-assessment | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa eu-ai-act-quick-assessment-oliver- schmidt-prietz (instalada en ~\.agents\skills): triaje rápido de 15-25 minutos para la clasificación preliminar y evalua |
| eu-ai-act-role-determination | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa eu-ai-act-role-determination-oliver- schmidt-prietz: determina el rol de la organización según el Reglamento Europeo de IA (proveedor, desplegador, importa |
| eu-ai-act-transparency-assessor | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa eu-ai-act-transparency-assessor-oliver- schmidt-prietz: evalúa qué obligaciones de TRANSPARENCIA del Reglamento Europeo de IA (arts |
| git-workflow | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa git-workflow (origen: ECC, MIT): patrones de trabajo con Git — estrategias de ramas, convenciones de commits, historia limpia y legible, ordenar commits lo |
| gsap | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa gsap (origen: comunidad): animaciones web profesionales con GSAP — timelines, ScrollTrigger, stagger y transforms en HTML/CSS/JS/ React, con patrones de mo |
| informe-seguridad-cliente | desarrollo | 0.1.0 | beta | Convierte una auditoría técnica (repos, dependencias, automatizaciones) en un informe claro y comercial para una pyme no técnica: riesgos, recomendaciones y siguiente paso |
| intent-driven-development | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa intent-driven-development (origen: ECC, MIT): convierte cambios de producto o de ingeniería ambiguos o de alto impacto en criterios de aceptación concretos |
| limpieza-equipos-cliente | desarrollo | 0.1.0 | beta | Limpia equipos de pymes cliente (bloatware, programas tozuegos, restos de desinstalaciones) con Bulk Crap Uninstaller (BCU, open source Apache-2.0) siguiendo el procedimiento seguro de la asociac |
| nis2-navigator | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa nis2-navigator-oliver-schmidt-prietz: navegador de cumplimiento NIS2 — clasificación de ámbito, análisis de brechas del art |
| pine-script | desarrollo | 0.1.0 | beta | Desarrollo de Pine Script en TradingView: inyectar código, compilar, revisar errores, guardar y ejecutar análisis |
| playwright-web-testing | desarrollo | 0.1.0 | beta | Crear, depurar y mejorar tests end-to-end de navegador con Playwright: validar una app desplegada, reproducir un bug de interfaz, rellenar formularios, capturar pantallas y grabar sesiones de nav |
| product-lens | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa product-lens (origen: ECC, MIT): valida el "por qué" de un producto antes de construirlo con cuatro diagnósticos — un diagnóstico de producto estilo YC que |
| production-audit | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa production-audit (origen: comunidad): auditoría de preparación para producción basada solo en evidencia local — sin enviar datos del repo a servicios exter |
| propuesta-pyme | desarrollo | 0.1.0 | beta | Prepara propuestas profesionales para pymes españolas — de la primera reunión al documento firmable — con el mapa de obligaciones legales verificadas en vivo (LSSI, RGPD/LOPDGDD, AI Act, NIS2, EN |
| security-audit | desarrollo | 0.1.0 | beta | Auditoría de seguridad de solo lectura para proyectos TradingView MCP: ejecuta security-audit.ps1 y verifica el código de salida |
| security-review | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa security-review (origen: ECC, MIT): checklist y patrones de seguridad para usar al añadir autenticación, manejar datos de usuario, secretos, endpoints de A |
| tailwindcss | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa tailwindcss (origen: comunidad): diseño e implementación de interfaz con Tailwind CSS — maquetación, tipografía, responsive, theming y patrones de componen |
| tdd-workflow | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa tdd-workflow (origen: ECC, MIT): flujo de desarrollo dirigido por pruebas — escribir primero una prueba que falle, verla fallar, implementar el cambio míni |
| verification-loop | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa verification-loop (origen: ECC, MIT): verificación en seis fases del trabajo de una sesión — build, comprobación de tipos, lint, pruebas con cobertura, ras |
| vision-pymes | desarrollo | 0.1.0 | beta | Diseña servicios de visión por computador para pymes con el stack abierto (supervision + YOLO) — contador de clientes, ocupación por zonas, tiempo de cola, aparcamiento — con receta mínima, requi |
| web-design-guidelines | desarrollo | 0.1.0 | beta | Ficha de referencia de la skill externa web-design-guidelines (origen: comunidad): revisa el código de interfaz contra las Web Interface Guidelines — accesibilidad, UX, foco de teclado, estados, |
| url-tricks | github | 0.1.0 | beta | Trucos de URL de GitHub — transforma cualquier repo público cambiando el dominio: gitdiagram.com (diagrama de arquitectura), gitingest.com (repo entero en texto para LLMs), gitreverse.com (prompt |
| agent-reach | herramientas | 0.1.0 | beta | Ficha de referencia de la skill externa agent-reach (instalada en ~\.agents\skills): lectura SOLO-LECTURA de contenido de plataformas — buscar y leer posts, comentarios, subtítulos, cotizaciones |
| analisis-trading-multiagente | herramientas | 0.1.1 | beta | Ficha para instalar y usar TradingAgents (Tauric Research): framework open source en Python con agentes LLM que simula una mesa de trading (analistas fundamental, técnico y de sentimiento, debate |
| apkstart | herramientas | 0.1.0 | beta | Referencia de ApkStart (RoutineMiku/apkstart): ejecutor de apps Android en Windows con runtime QEMU autocontenido — doble clic en un APK y la app corre en ventana independiente con icono de escri |
| apps-libres-pyme | herramientas | 0.2.0 | beta | Referencia de HeyPuter/everything: catálogo open source (MIT) de ~40 apps web que sustituyen SaaS de pago — hoja de cálculo (Excel), documentos (Word), presentaciones (PowerPoint), CRM (Salesforc |
| chatwoot-unificado | herramientas | 1.0.0 | beta | Bandeja de mensajería UNIFICADA de clientes con Chatwoot, autoalojada: reúne WhatsApp, Messenger, Instagram DM, Telegram y chat web en una sola bandeja con asignación a personas, notas internas y |
| coleccion-3d-web | herramientas | 0.1.0 | beta | Ficha de referencia de una COLECCIÓN externa de ~53 skills de 3D y efectos para la web (Three.js/WebGL): materiales hiperrealistas (madera, metal, tela, papel, agua), entornos (cielo, niebla, esc |
| coleccion-diseno-animacion-web | herramientas | 0.1.0 | beta | Ficha de referencia de una COLECCIÓN externa de ≈54 skills de diseño y animación web: sistemas de diseño completos (temas light/dark, agencia, editorial, técnico, skeuomórfico...), micro-interacc |
| coleccion-flujo-agentes | herramientas | 0.1.0 | beta | Ficha de referencia de una COLECCIÓN externa de ≈33 skills de flujo de trabajo y calidad para agentes: verificación y entrega (workflow-verify/ship/threads/score, iterate-until-verified, publish- |
| coleccion-ilustracion-svg | herramientas | 0.1.0 | beta | Ficha de referencia de una COLECCIÓN externa de 14 skills de ilustración vectorial SVG dibujada a mano por código: estilos flat, bold-pop, halftone, gouache, tinta, emblema vintage, isométrico, u |
| coleccion-juegos-web | herramientas | 0.1.0 | beta | Ficha de referencia de una COLECCIÓN externa de ≈21 skills de desarrollo de juegos para web (Three.js): combate y enemigos (design-action-combat, tune-enemy-ai, game-dev-combat-animation...), niv |
| datos-cripto | herramientas | 0.1.0 | beta | Consultas de datos cripto de calidad con presupuesto controlado: precios, OHLC, mercado y trending de CoinGecko (plan Demo, 10k llamadas/mes con bloqueo local a 9.000) y TVL, fees e yields on-cha |
| descarga-multi-host | herramientas | 0.1.0 | beta | Referencia de cyberdrop-dl: descargador masivo asíncrono para múltiples sitios de hospedaje de archivos con TUI |
| descarga-redes-sociales | herramientas | 0.1.0 | beta | Referencia de cobalt (cobalt.tools): descargador open source de vídeo, audio, fotos y GIFs desde redes sociales y plataformas de vídeo (YouTube, TikTok, X/Twitter, Instagram, Reddit, SoundCloud…) |
| economic-calendar-fetcher | herramientas | 0.1.0 | beta | Ficha de referencia de la skill externa economic-calendar-fetcher (origen: comunidad): obtiene los eventos y publicaciones económicas próximas con la API de FMP — decisiones de bancos centrales, |
| emulador-android-pc | herramientas | 0.1.0 | beta | Ficha de emuladores de Android para PC: Androidbox (open source, sin anuncios) como recomendación principal, con BlueStacks, Waydroid y el emulador de Google comparados |
| extraccion-estilo-referencia | herramientas | 0.1.1 | beta | Ficha de la skill externa `extract-taste` (ibelick): convierte cualquier referencia visual (web, imagen, vídeo, app, PDF) en un "canvas" medible de su estilo — paleta, tipografías, escala tipográ |
| hiopos-presupuesto | herramientas | 1.0.0 | beta | Genera presupuestos profesionales HIOPOS (Excel con fórmulas + PDF con diseño moderno) usando la tarifa canónica del repo HIPOS_FERROL de la asociación |
| lemo-opuscar | herramientas | 0.1.0 | beta | Ficha de referencia de lemo-opuscar: herramienta candidata del arsenal — REGISTRADA EN COLA, SIN INSTALAR |
| markitdown | herramientas | 0.1.0 | beta | Referencia de Microsoft MarkItDown: conversor de archivos y documentos de oficina a Markdown para que el agente pueda leerlos |
| observacion-continua-skills | herramientas | 0.1.0 | beta | Ficha de la skill externa `task-observer` (rebelytics, "One Skill to Rule Them All"): meta-skill que observa las sesiones de trabajo, registra correcciones, decisiones y flujos repetidos en un lo |
| reverse-api-engineer | herramientas | 0.1.0 | beta | Ficha de referencia de la skill externa reverse-api-engineer (instalada en ~\.agents\skills): ingeniería inversa de la API HTTP privada de una web para construir un cliente tipado y ejecutable (P |
| rune-framework | herramientas | 0.1.0 | beta | Ficha de referencia del framework Rune (anomalyco/rune, clon local auditado): apps de escritorio NATIVAS en Rust con GPU — sin Electron — donde la app se verifica a sí misma: captura de pantalla |
| stirling-pdf | herramientas | 0.1.0 | beta | Ficha de referencia de Stirling-PDF (suite PDF de código abierto, autoalojada): manipulación completa de PDF en local — dividir, fusionar, convertir, comprimir, OCR, firmar, proteger y editar — s |
| thinking-orbs | herramientas | 0.1.0 | beta | Ficha de referencia del paquete npm thinking-orbs (Jakubantalik, MIT, auditado APTO/riesgo BAJO): nueve orbes punteados de "pensando" para interfaces de IA y agentes — estados animados working, s |
| trader-alerts | herramientas | 0.1.0 | beta | Ficha de referencia de la skill externa trader-alerts (pack trader, instalada en proyecto): avisos de precio que suenan una sola vez — objetivo de precio, stop o campanada de apertura del NYSE — |
| trader-analyst | herramientas | 0.1.0 | beta | Ficha de referencia de la skill externa trader-analyst (pack trader, instalada en proyecto): el Analista de Resultados — lee los números reportados de una empresa directamente de SEC EDGAR (hecho |
| trader-budget | herramientas | 0.1.0 | beta | Ficha de referencia de la skill externa trader-budget (pack trader, instalada en proyecto): el Gestor de Presupuesto — dimensiona cada posición a tu presupuesto antes de comprar nada: guarda un c |
| trader-copycat | herramientas | 0.1.0 | beta | Ficha de referencia de la skill externa trader-copycat (pack trader, instalada en proyecto): el Ingeniero Inverso — lee las presentaciones públicas de SEC de un inversor famoso (13F-HR trimestral |
| trader-news | herramientas | 0.1.0 | beta | Ficha de referencia de la skill externa trader-news (pack trader, instalada en proyecto): el Monitor de Noticias — vigila noticias de mercado y presentaciones ante la SEC de los valores que posee |
| trader-pelosi | herramientas | 0.1.0 | beta | Ficha de referencia de la skill externa trader-pelosi (pack trader, instalada en proyecto): el Seguidor del Congreso — vigila las operaciones bursátiles que los miembros del Congreso de EE |
| trader-rebalance | herramientas | 0.1.0 | beta | Ficha de referencia de la skill externa trader-rebalance (pack trader, instalada en proyecto): el Reequilibrador — devuelve la cartera a sus pesos objetivo cuando se desvía: valora cada posición |
| trader-risk | herramientas | 0.1.0 | beta | Ficha de referencia de la skill externa trader-risk (pack trader, instalada en proyecto): el Gestor de Riesgo — comprueba cada orden propuesta contra tus límites antes de que llegue al broker y b |
| trader-screener | herramientas | 0.1.0 | beta | Ficha de referencia de la skill externa trader-screener (pack trader, instalada en proyecto): el Rastreador de Valores — comprueba una lista de empresas contra las reglas propias del usuario (cre |
| trader-tax | herramientas | 0.1.0 | beta | Ficha de referencia de la skill externa trader-tax (pack trader, instalada en proyecto): el Optimizador Fiscal — lleva el coste base por lotes de cada posición (FIFO, coste más alto primero o lot |
| brand-identity | marketing | 0.1.0 | beta | Ficha de referencia de la skill externa brand-identity (instalada en ~\.agents\skills): crea un brief de identidad visual de marca — dirección de logo, paleta de color, tipografía, estilo de imag |
| campania-pyme | marketing | 0.1.0 | beta | Lleva una campaña de marketing de una pyme desde el brief hasta el lanzamiento y el seguimiento: objetivo único, oferta, audiencia, creativos, presupuesto de ads, control legal previo (RGPD, LSSI |
| company-logos | marketing | 0.1.0 | beta | Ficha de referencia de la skill externa company-logos (origen: comunidad): logos de empresas con Iconify Simple Icons (64x64) en lugar de logos en texto — para secciones "trabajamos con", integra |
| contenido-pyme | marketing | 0.1.0 | beta | Operación de contenido de una pyme: banco de ideas, producción aplicando la voz de marca, ritmo del calendario y flujo de aprobación humana antes de publicar |
| create-ai-avatar | marketing | 0.1.0 | beta | Ficha de referencia de la skill externa create-ai-avatar (origen: comunidad): avatar de IA del propio usuario — gemelo digital en HeyGen entrenado con minutos de vídeo propio que dice líneas nunc |
| diagnostico-marketing | marketing | 0.2.0 | beta | Auditoría 360° del marketing de una pyme: negocio, competencia, presencia digital y posicionamiento, con puntuación por ejes y prioridades |
| digital-twin | marketing | 0.1.0 | beta | Ficha de referencia de la skill externa digital-twin (origen: comunidad): construye un gemelo digital de UNO MISMO — fotonrealismo en el propio espacio, clips hablados y voz clonada propia que la |
| elevenlabs-tts | marketing | 0.1.0 | beta | Ficha de referencia de la skill externa elevenlabs-tts (origen: comunidad): generación de voz con ElevenLabs a partir de guiones o texto — lee la clave de API del entorno o del .env local (NUNCA |
| html-explainer-video | marketing | 0.1.0 | beta | Ficha de referencia de la skill externa html-explainer-video (origen: comunidad, colección Fil): convierte un producto, funcionalidad o idea en un vídeo explicativo de un minuto terminado — guion |
| html-reel | marketing | 0.1.0 | beta | Ficha de referencia de la skill externa html-reel (origen: comunidad, colección Fil): convierte un post, vídeo o landing en un reel vertical 9:16 (Instagram Reels, TikTok, Shorts) que dice lo mis |
| huashu-motion | marketing | 0.1.0 | beta | Ficha de referencia de la skill externa huashu-motion (origen: comunidad): motion graphics, vídeos de lanzamiento y explicativos como código editable — un director elige el lenguaje de movimiento |
| landing-page | marketing | 0.1.0 | beta | Ficha de referencia de la skill externa landing-page (origen: comunidad): diseño y redacción de páginas de aterrizaje de alta conversión para una oferta única (SaaS/apps/servicios) — estructura, |
| legal-marketing | marketing | 0.1.0 | beta | Control legal del marketing en España: RGPD/LOPDGDD (datos, imágenes, consentimientos), LSSI (email comercial, opt-out), Ley 13/2022 (etiquetado de publicidad y patrocinios en redes), marca regis |
| logo-design | marketing | 0.1.0 | beta | Ficha de referencia de la skill externa logo-design (origen: comunidad): diseño profesional de logotipos y marcas, del brief a los ficheros de producción — discovery y brief, generación de concep |
| marca-pyme | marketing | 0.1.0 | beta | Crea el kit de marca completo de una pyme en un documento vivo: fundamentos, naming verificado, voz de marca, identidad visual y brief de logo |
| medicion-ciclo | marketing | 0.1.0 | beta | Cierra el ciclo del universo marketing: mide los KPIs del plan contra la realidad (objetivos, canales, campañas, redes), produce el informe mensual con qué funcionó y qué no, y realimenta el plan |
| no-ai-design-slop | marketing | 0.1.0 | beta | Ficha de referencia de la skill externa no-ai-design-slop (origen: comunidad): previene y elimina los defectos típicos del diseño generado por IA — defaults genéricos, elecciones visuales incoher |
| plan-marketing-pyme | marketing | 0.1.0 | beta | Plan estratégico de marketing semestral para una pyme: objetivos medibles, buyer persona, canales elegidos por donde están los clientes, presupuesto realista y calendario |
| pricing-page | marketing | 0.1.0 | beta | Ficha de referencia de la skill externa pricing-page (origen: comunidad): diseño y redacción de páginas de precios de alta conversión para SaaS — estructura, diseño de planes, copywriting, SEO/AE |
| product-proof-saas | marketing | 0.1.0 | beta | Ficha de referencia de la skill externa product-proof-saas (origen: comunidad): páginas de aterrizaje de SaaS/AI donde la PRUEBA es el producto — un flujo real, interfaz o demo determinista en el |
| psicologia-marketing | marketing | 0.1.0 | beta | Aplica psicología del marketing a cualquier pieza del universo: por qué la gente presta atención (ciencia de ganchos, sesgos, principios de Cialdini), y por qué los algoritmos la muestran (señale |
| reelmimic | marketing | 0.1.0 | beta | Recrea el estilo de un reel o video de referencia (ritmo de montaje, planos, transiciones, color) en una animación 2D o motion graphics ORIGINAL, con la app local ReelMimic guiada por agentes de |
| suite-instagram | marketing | 0.1.0 | beta | Ficha de referencia de una SUITE externa de 18 skills de Instagram (instalada en ~\.agents\skills): auditoría de lo publicado (ig-audit), plan de semana (ig-plan), escritura de reel (ig-reel), ca |
| suite-youtube | marketing | 0.1.0 | beta | Ficha de referencia de una SUITE externa de 16 skills de YouTube (instalada en ~\.agents\skills): guion (yt-script), gancho y primeros 15 segundos, título y miniatura (yt-package), SEO (yt-seo), |
| unsplash-asset-images | marketing | 0.1.0 | beta | Ficha de referencia de la skill externa unsplash-asset-images (origen: comunidad): selección de imágenes de alta calidad de Unsplash para recursos de producto/diseño (avatares, retratos, fondos g |
| voz-marca-local | marketing | 0.1.0 | beta | Ficha de Voicebox (jamiepine/voicebox): estudio de voz open source que corre 100% local en el PC del cliente — clona la voz propia, genera TTS con varios motores y produce locuciones para reels, |
| agent-self-evaluation | meta | 0.1.0 | beta | Ficha de referencia de la skill externa agent-self-evaluation (origen: ECC): el agente se autoevalúa tras una tarea no trivial en 5 ejes — precisión, exhaustividad, claridad, capacidad de actuaci |
| auditoria-repo-github | meta | 0.1.0 | beta | Audita un repositorio de GitHub antes de clonarlo, instalarlo o ejecutarlo: detecta riesgos de supply chain, scripts peligrosos y dependencias sospechosas |
| codebase-onboarding | meta | 0.1.0 | beta | Ficha de referencia de la skill externa codebase-onboarding (origen: ECC): analiza un código desconocido y genera una guía de incorporación estructurada — mapa de arquitectura, puntos de entrada |
| context-budget | meta | 0.1.0 | beta | Ficha de referencia de la skill externa context-budget (origen: ECC): audita el consumo de ventana de contexto en Claude Code a través de agentes, skills, servidores MCP y reglas |
| finding-skills | meta | 0.1.0 | beta | Encuentra la mejor skill para cualquier tarea buscando en skills.sh (directorio de Vercel, ~700K skills con contadores de instalación), GitHub y el catálogo local |
| inherit-legacy-style | meta | 0.1.0 | beta | Ficha de referencia de la skill externa inherit-legacy-style (origen: comunidad): evita que los agentes "deriven" el estilo en proyectos heredados — escanea el código en busca de convenciones imp |
| living-docs-governance | meta | 0.1.0 | beta | Ficha de referencia de la skill externa living-docs-governance (origen: ECC): impide que la documentación de un proyecto longevo se pudra — asigna a cada documento existente un rol claro (constit |
| orquestador | meta | 0.1.0 | beta | Puerta de entrada del repositorio: lee la intención del usuario, consulta registry.json y elige el pipeline (cadena de skills) que corresponde |
| revision-automatizacion | meta | 0.1.0 | beta | Revisa flujos de automatización, scripts, APIs, GitHub Actions y agentes de IA antes de conectarlos a sistemas o datos de clientes: seguridad, trazabilidad, reversibilidad |
| skill-stocktake | meta | 0.1.0 | beta | Ficha de referencia de la skill externa skill-stocktake (origen: ECC): audita la calidad de las skills y comandos de Claude — modos de escaneo rápido (solo lo cambiado) y recuento completo, con e |
| strategic-compact | meta | 0.1.0 | beta | Ficha de referencia de la skill externa strategic-compact (origen: ECC): sugiere compactar el contexto manualmente en momentos lógicos del trabajo — para conservar lo importante a través de las f |
| replica-architect | replica | 0.1.0 | beta | Planifica el stack, el esquema de base de datos y la API del clon a partir del mapa de reconocimiento: elige tecnología aburrida y gestionada, convierte el modelo de datos en SQL real con índices |
| replica-backend | replica | 0.1.0 | beta | Construye el backend del clon: auth, migraciones de base de datos y reglas de acceso, pagos con Stripe, correo, trabajos en segundo plano e integraciones de terceros solo a través de APIs oficial |
| replica-brand | replica | 0.1.0 | beta | Nombra y rebrandea el clon para que sea del usuario: candidatos de nombre con comprobación de marca, dominio, store y handles que hay que ejecutar; nueva paleta con control de contraste; brief de |
| replica-build | replica | 0.1.0 | beta | Reconstruye la app pantalla a pantalla desde el mapa de reconocimiento: primero el esqueleto, después el flujo principal como corte vertical, luego cada pantalla con todos sus estados, marcando l |
| replica-deploy | replica | 0.1.0 | beta | Publica el clon en vivo en tu propio dominio: puerta de preflight (tests en verde, paridad mínima completada, barrido de rebranding limpio, listado revisado, páginas legales arriba), base de dato |
| replica-design | replica | 0.1.0 | beta | Reconstruye el sistema de diseño del clon: roles de color, escala tipográfica, espaciado, radios, sombras y cada componente con sus estados, como tokens de diseño más especificaciones, con activo |
| replica-diff | replica | 0.1.0 | beta | Compara el clon contra el original: puntuación de paridad de funcionalidades ponderada (imprescindible / debería / podría) con la lista de faltantes en orden de construcción, más un diff de captu |
| replica-entrepreneur | replica | 0.1.0 | beta | Investiga la app que se clona y lee lo que sus usuarios reales dicen en reseñas públicas (App Store, Google Play, G2, Capterra, Trustpilot, Reddit, Hacker News, su propio tablero de peticiones); |
| replica-launch | replica | 0.1.0 | beta | Escribe el lanzamiento del clon: la landing construida sobre el ángulo de posicionamiento, el precio fijado contra el precio público del original y las quejas de sus usuarios, y los listados de A |
| replica-recon | replica | 0.1.0 | beta | Ingeniería inversa de cualquier app para producir un mapa de reconocimiento: inventario de pantallas, flujos de usuario, lista de componentes, modelo de datos inferido y matriz de funcionalidades |
| replica-recon-datos | replica | 0.1.0 | beta | Eslabón de datos reales del pack Replica: tras el mapa de reconocimiento de replica-recon, captura el tráfico de red real del objetivo con rae (reverse-api-engineer) y verifica el modelo de datos |
| replica-test | replica | 0.1.0 | beta | Hace clic en cada flujo del clon y lo prueba buscando bugs: plan de pruebas generado desde los flujos con caminos felices y casos límite, tests Playwright end-to-end donde se pueda, recorrido man |
| anatomy | toolkits | 0.1.0 | beta | Ficha de referencia de la skill externa anatomy (licencia MIT): construye figuras SVG isométricas interactivas y muy detalladas que explican una idea técnica como un objeto físico real (un banco |
| codebase-memory | toolkits | 0.1.0 | beta | Ficha de referencia de la skill externa codebase-memory (origen: comunidad): uso del grafo de conocimiento del código para consultas estructurales — explorar el codebase, entender la arquitectura |
| codebase-memory-mcp | toolkits | 0.1.0 | beta | Ficha de referencia del conector MCP codebase-memory-mcp (origen: comunidad): servidor MCP con ~17 herramientas que mantiene el grafo de conocimiento del código (search_graph, trace_path, get_cod |
| configure-ecc | toolkits | 0.1.0 | beta | Ficha de referencia de la skill externa configure-ecc (origen: ECC): asistente conversacional de configuración de ECC (Everything Claude Code) — inventaría la instalación, recoge alcance (proyect |
| ecc | toolkits | 0.1.0 | beta | ECC "Everything Claude Code" (affaan-m/ECC) — kit MIT con 63 agentes y 249 skills para Claude Code (12 agentes / ~37 skills en OpenCode) más AgentShield para red team de tu propia configuración |
| ecc-guide | toolkits | 0.1.0 | beta | Ficha de referencia de la skill externa ecc-guide (origen: comunidad): responde preguntas sobre ECC leyendo la superficie viva del repo — agentes, skills, comandos, hooks, reglas, perfiles de ins |
| vibe-wise-learn | toolkits | 0.1.0 | beta | Ficha de referencia de la skill externa vibe-wise-learn (VibeWise): desarrollo de software orientado a aprendizaje con puntos de control de Build, Diseño e Implementación |
| vibe-wise-reset | toolkits | 0.1.0 | beta | Ficha de referencia de la skill externa vibe-wise-reset (VibeWise): reinicia con seguridad las notas de aprendizaje de VibeWise, con previsualización, confirmación explícita y copia de respaldo |
| chart-analysis | tradingview | 0.1.0 | beta | Análisis técnico de un chart TradingView: configurar símbolo/timeframe, añadir indicadores, navegar a fechas clave, anotar, capturar y reportar |
| edge-strategy-reviewer | tradingview | 0.1.0 | beta | Ficha de referencia de la skill externa edge-strategy-reviewer (origen: comunidad): revisa con criterio los borradores de estrategia del edge-strategy- designer — plausibilidad del edge, riesgo d |
| macro-regime-detector | tradingview | 0.1.0 | beta | Ficha de referencia de la skill externa macro-regime-detector (instalada en ~\.agents\skills): detector de transiciones estructurales de régimen macro (horizonte 1-2 años) mediante análisis de ra |
| mcp-connect | tradingview | 0.1.0 | beta | Conectividad MCP con TradingView Desktop (Fase 1): lectura de chart, quotes, OHLCV, gráficos Pine (líneas, etiquetas, tablas), control del chart y capturas |
| multi-symbol-scan | tradingview | 0.1.0 | beta | Escanea varios símbolos buscando configuraciones, patrones o rendimiento de estrategias |
| pinescript-trading-bot | tradingview | 0.1.0 | beta | Especialista en Pine Script v6 para TradingView: indicadores, estrategias, alertas, backtesting, gestión de riesgo y detección de repintado |
| position-sizer | tradingview | 0.1.0 | beta | Ficha de referencia de la skill externa position-sizer (instalada en ~\.agents\skills): calcula tamaños de posición basados en riesgo para operaciones largas en acciones — cuántas acciones compra |
| pre-trade-discipline-gate | tradingview | 0.1.0 | beta | Ficha de referencia de la skill externa pre-trade-discipline-gate (instalada en ~\.agents\skills): evalúa una lista de verificación previa a la entrada manual de órdenes, BLOQUEANDO entradas sin |
| replay-practice | tradingview | 0.1.0 | beta | Modo replay de TradingView para practicar trading bar a bar: iniciar replay, avanzar barras, ejecutar operaciones simuladas y revisar resultados sin riesgo |
| strategy-report | tradingview | 0.1.0 | beta | Genera un informe completo de rendimiento de estrategia: métricas, análisis de operaciones, curva de equidad y recomendaciones accionables a partir del Strategy Tester |
| trader-memory-core | tradingview | 0.1.0 | beta | Ficha de referencia de la skill externa trader-memory-core (instalada en ~\.agents\skills): sigue las tesis de inversión a lo largo de su ciclo de vida — de idea en el rastreo a posición cerrada |

> Catálogo derivado de `registry.json` (generado por el validador). Para regenerar: `python tests/generar_catalogo_readme.py`.

## Replica Skill — clona cualquier app con IA (MIT)

Incluimos las 11 skills de [Jakeschincariol/replica-skill](https://github.com/Jakeschincariol/replica-skill) — crédito a su autor, Jake Schincariol ([opusjake.ai](https://opusjake.ai)), licencia MIT.

Se ejecutan en orden; cada una escribe en `replica/` dentro del proyecto y la siguiente lee de ahí:

```
recon → architect → design → build → backend → test → diff → entrepreneur → brand → launch → deploy
```

Las herramientas Python (solo librería estándar, Python ≥ 3.8) van junto a cada skill:

```bash
python3 skills/replica/replica-diff/parity.py replica/features.csv           # parity score del clon
python3 skills/replica/replica-entrepreneur/reviews.py replica/reviews.csv   # qué odian los usuarios
python3 skills/replica/replica-brand/sweep.py . --avoid "App Original"       # sweep anti-restos
python3 -m unittest discover -s skills/replica/tests -v                      # tests de las herramientas
```

> Clean-room: reconstruyen funcionalidad y flujos, nunca el código, marcas ni contenido del original. Revisa licencias y marcas antes de vender.

## ECC — Everything Claude Code (toolkit)

63 agentes, 249 skills, 79 comandos y **AgentShield** (red team que encuentra agujeros de seguridad en tu propia configuración antes que un hacker) — MIT, de Affaan Mustafa ([affaan-m/ECC](https://github.com/affaan-m/ECC)). En OpenCode la paridad es menor: 12 agentes y ~37 skills con hooks.

```bash
# Claude Code
/plugin marketplace add https://github.com/affaan-m/ECC
/plugin install ecc@ecc

# OpenCode / multiplataforma
npx ecc-universal install --profile minimal --target opencode
```

> Usa solo UN método de instalación (apilarlos duplica componentes). Detalles completos en `skills/toolkits/ecc/SKILL.md`.

## Skills de diseño recomendadas (instalación global)

Las dos que pasan el filtro de criterio para que las webs no parezcan "hechas con IA":

| Skill | Qué hace | Instalar |
|---|---|---|
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) | Criterio estético "anti-slop": copia con voz propia, fotografía real, micro-interacciones y gate de acabado | `npx skills add Leonxlnx/taste-skill -g` |
| [Web Interface Guidelines](https://github.com/vercel-labs/agent-skills) (Vercel) | Audita la UI construida contra 100+ reglas de accesibilidad, UX y rendimiento | `npx skills add vercel-labs/agent-skills --skill web-design-guidelines -g` |

Combinadas con las propias (`replica-design` para reconstruir sistemas de diseño y `browser-qa`/`playwright-web-testing` para verificar en navegador): criterio → construir → auditar → mirar.

## Visión por computador para pymes (stack abierto)

[`supervision`](https://github.com/roboflow/supervision) (MIT, Roboflow) permite construir con pocas líneas: contador de clientes por línea/zona, mapas de calor, tiempo de cola, aparcamiento — con modelos abiertos y procesado local. La skill `vision-pymes` captura el catálogo de servicios vendibles, la receta mínima, el hardware honesto y el **checklist RGPD/AEPD** (cartel, anonimato por diseño, sin biometría) que toda instalación de cámaras en comercio exige en España. Regla de oro: la librería se instala por proyecto, no aquí.

## Trading con proceso (no con señales)

Las 6 skills de [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) que pasan el filtro — son de **proceso**, no de señales mágicas: `position-sizer` (riesgo y tamaño por operación), `pre-trade-discipline-gate` (puerta de disciplina: bloquea entradas sin plan, excesivas o de venganza), `trader-memory-core` (diario/memoria del trader: tesis, postmortems, errores repetidos), `edge-strategy-reviewer` (revisión crítica de estrategias: sobreajuste, muestra, ejecutabilidad), `macro-regime-detector` (régimen macro 1-2 años), `economic-calendar-fetcher` (calendario macro, API FMP con tier gratis).

**Política:** ninguna de estas skills promete rentabilidad — obligan al proceso que la evidencia asocia a la consistencia (riesgo fijo, diario, disciplina, validación de edge). Las de análisis están sesgadas a bolsa USA; las de proceso son universales. Combinadas con el TradingView MCP local y `pinescript-trading-bot`.

## Auditoría de seguridad adversarial (Cloudflare, oficial)

[`cloudflare/security-audit-skill`](https://github.com/cloudflare/security-audit-skill) (MIT) — la skill que Cloudflare usó para auditar **su propio código** antes de abrirlo. Convierte el agente en auditor de seguridad en 6 fases: reconocimiento → caza guiada por cobertura (12 guías de clases de ataque: web/auth, client-side, supply chain, memoria, cloud, IPC…) → y ningún hallazgo entra al reporte si **un agente independiente no ha intentado refutarlo y ha fallado**. Reporte con severidades + esquema JSON + validadores con tests.

**Política de uso:** solo proyectos propios o autorizados. Modo "guidance" por defecto — el workflow completo solo bajo petición explícita de auditoría. Y el consejo de Cloudflare: **nunca una sola pasada** — una pasada encuentra ~la mitad; se itera hasta que los hallazgos nuevos se agoten.

Circuit con el arsenal: `security-reviewer` (PR) → `security-audit` (auditoría profunda pre-entrega) → `npx ecc-agentshield scan` (configuración del agente) → `verification-loop` (gate).

## Universo Marketing — el sistema operativo de marketing para pymes (LA PIEZA PROPIA II)

**9 skills propias + 1 pipeline encadenado**, en español y con normativa española de fábrica — lo que ningún repo del mundo tiene. Cada eslabón deja su salida escrita en el proyecto del cliente (`marketing/*.md`) y el siguiente la lee: **memoria viva, no herramientas sueltas**.

```
diagnóstico → marca → psicología → plan → contenido → campaña → voz → legal → medición
     ↓                                                                                            ↑
     └────────────────────────── el círculo se cierra: medir → ajustar → repetir ────────────────┘
```

| Eslabón | Skill | Qué deja en el proyecto |
|---|---|---|
| 1 | `diagnostico-marketing` | `marketing/diagnostico.md` — puntuación por ejes, competencia, hueco |
| 2 | `marca-pyme` | `marketing/marca.md` — naming verificado, voz de marca, visual |
| 3 | `psicologia-marketing` | principios con mecanismo + señales de algoritmo por red |
| 4 | `plan-marketing-pyme` | `marketing/plan.md` + `calendario.md` — presupuesto de tiempo y dinero |
| 5 | `contenido-pyme` | banco de ideas; delega en `ig-*`/`yt-*` con la voz de marca |
| 6 | `campania-pyme` | `marketing/campanias/<nombre>/` — brief, creativos, resultados |
| 7 | `voz-marca-local` | locuciones 100% locales (Voicebox) — gratis, pendiente de probar |
| 8 | `legal-marketing` | checklist RGPD/LSSI/Ley 13/2022/AI Act — **puerta de lanzamiento** |
| 9 | `medicion-ciclo` | informe mensual → doblar, cortar, probar |

Para ejecutarlo entero, solo decir **"universo marketing"** al agente: el orquestador activa el primer eslabón pendiente y reanuda donde lo dejaste. Reglas del sistema: nada se publica sin aprobación humana; sin checklist legal firmado no se lanza una campaña; la medición se devuelve al plan (el marketing de pyme se muere por abandono, no por estrategia).

## Propuesta y cumplimiento para pymes (LA PIEZA PROPIA del catálogo)

**`propuesta-pyme`** — la primera skill del ecosistema para propuestas a pymes **españolas** con normativa verificada en vivo: descubrimiento (10 preguntas) → **mapa de obligaciones** (LSSI aviso legal/cookies, RGPD art. 28 encargo, TRLGDCU si vende, AI Act art. 50 etiquetado, NIS2/ENS según cliente, accesibilidad, Kit Digital) con doble fuente + fecha y caducidad de 90 días → integración con el arsenal (`product-lens`, `brand-identity`, Spec Kit, `security-audit`, `informe-seguridad-cliente`) → propuesta de 8 secciones con presupuesto por supuestos y disclaimers de plantilla.

Skills legales instaladas localmente (de [lawve-ai/awesome-legal-skills](https://github.com/lawve-ai/awesome-legal-skills), ⚠️ CC BY-NC-ND: uso interno, sin redistribución, sin modificación): `eu-ai-act-quick-assessment`, `eu-ai-act-role-determination`, `eu-ai-act-transparency-assessor`, `eu-ai-act-obligations-mapper`, `nis2-navigator` (perfil España), `privacy-notice-generator` (cubre ES, genera .docx).

## Vibe-Trading — agente personal de análisis y backtesting (HKUDS)

[`HKUDS/Vibe-Trading`](https://github.com/HKUDS/Vibe-Trading) (MIT, 37K+ ⭐, #1 en backtesting de GitHub) instalado como **servidor MCP global**: 81 herramientas — datos de mercado con 28 fuentes gratuitas y provenance (ccxt, yfinance, akshare…), indicadores técnicos, backtesting con validación fuera de muestra, factorías de alfa (Fama-French, Kakushadze 101…), análisis de opciones, sentimiento, paper trading y diarios. **No ejecuta órdenes reales** — análisis y simulación, con cada dato trazado a su origen.

```bash
pip install vibe-trading-ai          # Python 3.11+
opencode mcp add vibe-trading        # o la entrada "mcp" de la config global
```

El circuito completo: `macro-regime-detector` → análisis con TradingView MCP (chart en vivo) + Vibe-Trading (datos/backtest) → `pre-trade-discipline-gate` → `position-sizer` → `trader-memory-core`.

## Motores de trading auditados — los cinco grandes

Cinco motores open source de backtesting/trading, **clonados solo después de pasar auditoría estática** con `auditoria-repo-github` (informes en [`auditorias/auditoria-*-2026-12-08.md`](auditorias/), clones con commit fijado en `../REPOS_TRADING_AUDITADOS/` + índice en su README). Cada uno juega un papel distinto: no compiten, se apoyan.

| Motor | Rol | Licencia | Veredicto de auditoría |
|---|---|---|---|
| [backtesting.py](https://github.com/kernc/backtesting.py) (9K+ ⭐) | Backtest rápido y visual de estrategias simples (API minimalista) | AGPL-3.0 | APTO · BAJO |
| [vectorbt](https://github.com/polakowo/vectorbt) (10K+ ⭐) | Investigación masiva: miles de combinaciones vectorizadas | Apache-2.0 + Commons Clause | APTO CON LIMITACIONES · BAJO |
| [freqtrade](https://github.com/freqtrade/freqtrade) (57K+ ⭐) | Bot completo de **cripto**: backtest, hyperopt, dry-run | GPL-3.0 | APTO CON LIMITACIONES · MEDIO |
| [QuantConnect/Lean](https://github.com/QuantConnect/Lean) (23K+ ⭐) | Motor institucional multi-activo (acciones, opciones, futuros, forex, cripto) | Apache-2.0 | APTO · BAJO |
| [nautilus_trader](https://github.com/nautechsystems/nautilus_trader) (32K+ ⭐) | Motor production-grade event-driven (núcleo Rust) — aún en rc 2.0 | LGPL-3.0 | APTO · BAJO |

**Política de uso (tres niveles):** nivel 1 = backtesting/investigación (los cinco, con datos gratuitos); nivel 2 = dry-run/paper (freqtrade dry-run, testnet/paper de Lean y nautilus); nivel 3 = **live con claves reales — prohibido en máquinas de clientes**, solo decisión del socio con re-auditoría del diff y aprobación humana por orden, igual que con trader-broker. Reglas comunes: clon shallow fijado al commit auditado; cualquier actualización = re-auditoría; nada se instala ni ejecuta sin pasar por la auditoría.

**Encaje con el arsenal:** las estrategias validadas con `pinescript-trading-bot` en Pine Script v6 se portan una vez a Python y se testean en varios motores; Vibe-Trading MCP sirve los datos con provenance; los informes salen por `strategy-report`; `trader-risk` y `trader-budget` siguen siendo la capa de control antes de cualquier orden.

## Capa de acceso a datos (AgentReach + Reverse API Engineer)

Dos skills que llenan el último hueco del arsenal: leer la web que no tiene API.

- **[AgentReach](https://github.com/Panniantong/Agent-Reach)** (MIT, 1.6.1, instalado) — capa de capacidad para plataformas curadas: GitHub, YouTube (subtítulos/transcripción), Bilibili, V2EX y web activos por defecto; Twitter, Reddit, Instagram, LinkedIn y demás **opt-in con login del propio usuario**. Solo lectura: nunca publica, nunca pide contraseñas, lo público primero con las herramientas del agente y Reach solo cubre el déficit. ⚠️ No instalar nunca el paquete `agent-reach` de PyPI — no es este proyecto (aviso del propio mantenedor).
- **[Reverse API Engineer](https://github.com/nottelabs/reverse-api-engineer)** (MIT, instalado) — captura el tráfico de red real de cualquier web (tú o un agente navegáis) y genera un **cliente API tipado en 10 lenguajes** de los endpoints que el sitio usa de verdad. Cuatro modos: manual, agente, engineer (regenerar desde captura) y collector (JSON/CSV estructurado). Criterio integrado: si ya hay API oficial, no se usa.

**Política compartida:** solo datos públicos; sesiones de Chrome solo con cuentas propias, nunca de clientes; revisar el código generado antes de ejecutarlo; límites de tasa razonables; sitios con anti-bot agresivo, fuera.

## YouTube con criterio (pack de Jake Schincariol)

Las 11 skills de [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) (MIT, mismo autor que Replica e Instagram): `yt-viral` (qué funciona en tu nicho, rankeado por outlier), `yt-script` (21 fórmulas de gancho puntuadas), `yt-package` (título + miniatura como pareja, con linting), `yt-retention` (lee el export de retención de YouTube Studio y localiza dónde se van los espectadores), `yt-shorts` (corta Shorts de vídeos largos por transcripción), `yt-edit` (lista de decisiones de edición), `yt-seo`, `yt-chapters`, `yt-plan`, `yt-audit`, `yt-comment`.

Con el pack de Instagram completa la trilogía: **Instagram ×13 + TikTok (finales de becario-reels) + YouTube ×11** — un mismo estándar: borrador siempre, nada se publica sin aprobación humana.

## Instagram con criterio (pack de Jake Schincariol)

Las 13 skills de [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) (MIT, mismo autor que Replica), instaladas globalmente: `ig-viral` (investiga qué funciona en tu nicho), `ig-reel` (26 fórmulas de gancho puntuadas), `ig-caption`, `ig-carousel`, `ig-story`, `ig-plan`, `ig-profile` (rubrica de 100 puntos), `ig-audit` (post-mortem de tus posts), `ig-repurpose` (1 vídeo → semana de contenido), `ig-human` (quitador de "pinta de IA"), `ig-comment`, `ig-reply`, `ig-dm`.

**Política de uso (obligatoria):**
- **Nada se publica sin aprobación humana** — todo sale como borrador. Publicar a mano o vía servicio oficial de programación; **jamás con cookies**.
- Nunca iniciar sesión en cuentas de clientes ni pedir contraseñas: lectura solo de páginas públicas, con el usuario presente.
- Hashtags: máximo **5 por post** (límite real de Instagram desde diciembre 2025).
- Fallback cuando Instagram bloquea la lectura: YouTube Shorts (público, sin login).

## Ecosistema skills.sh — el banco de skills de Vercel

[skills.sh](https://skills.sh) es el directorio oficial de skills para agentes (~700K, con contadores de instalación). Este repo se instala igual que cualquier skill de allí:

```bash
npx skills add LGP23/SKILLS_PARA_TODOS
```

Cada instalación ayuda a indexar y rankear el repo en el buscador de Vercel (`find-skills`). Para encontrar la skill correcta para cualquier tarea, usad la skill `finding-skills`: busca en skills.sh + GitHub + local, y solo instala tras auditoría del repo (`auditoria-repo-github`) y aprobación humana.

## Metodología — Spec-Driven Development (Spec Kit, oficial de GitHub)

[`github/spec-kit`](https://github.com/github/spec-kit) (MIT, 148K+ ⭐) — instalado como CLI (`specify` v1.3.2, vía `uv tool install specify-cli`). Con **integración nativa de OpenCode** entre sus ~45 agentes.

Definir el QUÉ antes del código: `constitution → specify → plan → tasks → implement → converge` (bucle hasta convergencia). Las skills se ejecutan en el chat del agente, una a la vez, revisando cada resultado.

```bash
specify init mi-proyecto --integration opencode   # por proyecto de cliente
```

**Cuándo usarlo:** proyectos de cliente de verdad (la constitution y los specs son archivos que la pyme puede leer y aprobar en español antes de escribir código). Para decisiones rápidas y ajustes: la skill `intent-driven-development` es la versión mini — se complementan.

## 📝 Anotadas — herramientas reales, sin caso de uso todavía

El aparcamiento con fecha de caducidad: buenas herramientas anotadas para no olvidarlas, con el criterio de por qué no entran hoy.

**SolidCraft** (Tangency Labs) — [github.com/tangency-labs/solidcraft](https://github.com/tangency-labs/solidcraft) · 14,9K ⭐ · Rust · Apache-2.0
CAD paramétrico 3D (desktop, web y automatización por **MCP nativo**). Diseño de piezas con asistente de IA. Para clientes industriales/manufactura: se activa cuando aparezca ese caso de uso.

**MoneyPrinterTurbo** (harry0703) — [github.com/harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) · 133K ⭐ · Python · MIT
Pipeline de vídeo corto con LLM + stock + TTS (9:16/16:9/1:1). Como render de **volumen** complementando a `becario-reels` — nunca auto-publicar (política del catálogo), siempre revisión editorial y verificación de licencias de los clips. Despliegue: Docker, media hora cuando haya caso real.

**VibeVoice-ASR-BitNet** (Microsoft) — [github.com/microsoft/VibeVoice](https://github.com/microsoft/VibeVoice) · Python · pesos marcados "research"
Transcripción local en **CPU** (1,58 GB, sin GPU) — los audios de clientes nunca salen del ordenador. Única pieza viable de la familia VibeVoice: el TTS queda fuera (licencia research + requisito de GPU). Para alimentar `ig-repurpose` con privacidad total.

**Stickman Video Director** (kaomei) — [github.com/kaomei/stickman-video-director](https://github.com/kaomei/stickman-video-director) · 5K ⭐ · MIT
Guion → vídeos animados estilo stickman multi-estilo para canales YouTube "faceless": visuales, voz, subtítulos y SFX automatizados. El render que falta para YouTube largo/horizontal (el vertical lo cubre `becario-reels`). Para un cliente con canal faceless: `yt-viral` → `yt-script` → esto → `yt-package`. Ojo: nicho saturado — solo con guiones con criterio.

**CLI-Anything** (HKUDS, el lab de Vibe-Trading) — [github.com/HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) · 58K+ ⭐ · Apache-2.0
Generador de CLIs para software de escritorio: le das cualquier programa (`/cli-anything ./gimp`) y fabrica una interfaz de comandos completa para que el agente lo opere. Con **CLI-Hub**, registro comunitario de CLIs listas (`cli-hub install <nombre>`). Hermano filosófico de Agent Desktop (árbol de accesibilidad vs CLI generada — la CLI es más determinista). Para clientes que usen software nativo concreto; si dudáis, buscar primero en CLI-Hub. Requiere Git for Windows (bash) en Windows.

**Sellbird / Harvey** (ethanplusai) — [github.com/ethanplusai/harvey](https://github.com/ethanplusai/harvey) · MIT
Agente comercial que corre sobre vuestro plan Claude/Codex: encuentra empresas y decisores, verifica emails, redacta cold emails personalizados y gestiona respuestas con panel de embudo. Por defecto **nada se envía sin aprobación**. Para captación de clientes de GaliciaBot — ANTES de activar: base legal LSSI art. 21.2 (B2B análogo, origen lícito, opt-out visible) + RGPD (interés legítimo documentado, nada de listas compradas), límite diario bajo con calentamiento y **dominio de envío separado** de galiciabot.org para proteger su reputación.

**Monid** (monid-ai) — [monid.ai](https://monid.ai) · servicio de pago (micropagos, key de API) · [github.com/monid-ai/monid](https://github.com/monid-ai/monid)
Colector que conecta el agente a 2.800 APIs (TikHub, Apify, Ploid…) con precios por llamada: búsqueda de creadores TikTok/Instagram/LinkedIn, ranking de vídeos por **outlier vs. la mediana propia del creador**, emails de negocio, "remake" del vídeo ganador con actores IA. La idea del outlier ya la cubrimos gratis con `ig-viral`/`yt-viral` (público, sin login); el hueco real es el **influencer marketing para clientes pyme** (buscar creadores del nicho para una campaña). Para activarlo: presupuesto del cliente aprobado + política de scraping/TOS revisada + etiquetado AI Act si se remezclan vídeos con IA — integración con `campania-pyme`/`legal-marketing` cuando haya caso real.

**Astryx** (Meta, oficial) — [astryx.atmeta.com](https://astryx.atmeta.com) · [github.com/meta/astryx](https://github.com/meta/astryx) · MIT · beta
Sistema de diseño open source de Meta (abierta jun 2026, 8 años de uso interno): 180+ componentes React accesibles, temas de marca, plantillas productivas y **docs agent-ready con CLI y MCP**. La alternativa seria a shadcn/ui para React. Para webs-app y dashboards de clientes (reservas, inventario, pedidos): encaja de fábrica con nuestro flujo (design + `playwright-web-testing`). Condiciones para activar: proyecto React 19 real (NO para landings estáticas de Cloudflare Pages), estado estable o caso de uso concreto, y pasar `auditoria-repo-github` antes de instalar. Combinar con `taste-skill` (criterio) y `web-design-guidelines` (auditoría) para que no parezca "tema de plantilla".

**Rust Anything** (erkamyaman) — [github.com/erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything) · 15K+ ⭐ · MIT · creado nov 2026, muy activo
Porta apps a Rust pieza a pieza con el agente y **verifica que el puerto se comporta igual**: graba qué devuelve/lanza/imprime el original y `gate` solo pasa con todos los casos idénticos byte a byte. Soporta TS/JS, Python, Go, Ruby, Java, C, PHP, C#, Kotlin, PowerShell, Swift. Instalable con `npx skills add erkamyaman/rust-anything` y `rust-anything setup` (OpenCode incluido). Casos: Prettier (17.224/17.224 casos, CLI 18×), ESLint, ffmpeg libavutil. **Advertencia honesta (su propio README):** "Rust no es automáticamente más rápido" — gana en cómputo pesado; una función puenteada suelta puede quedar más lenta que el JIT, y el `bench` existe para comprobarlo antes de portar. **Sin instalar.** Se activa solo si un cliente tiene un CLI/servicio/script lento cuyo cuello de botella es computacional — para webs de pyme, optimizar query/caché casi siempre cuesta menos. Antes de aceptar: `auditoria-repo-github` (regla 9), pendiente de hacer.

**Cookout** (mattpocock, oficial) — [github.com/mattpocock/cookout](https://github.com/mattpocock/cookout) · 439 ⭐ · ⚠️ SIN LICENCIA (all rights reserved) · v0.20.2, creado nov 2026
Tablero auto-hospedado estilo Slack donde personas y agentes de código comparten canales y threads como identidades propias: el agente entra como sí mismo, le mencionas como a cualquiera, tiene bandeja de entrada con lo que le espera y responde en el hilo. Resuelve el problema real de coordinar agentes que se quedan parados esperando una revisión/aprobación en una ventana que nadie mira — encaja con nuestra regla de "nada sin aprobación humana" y con `workflow-threads-manager`. Muy bien hecho (publicación npm con provenance SLSA, Docker non-root, gate de release). Auditoría propia: **APTO CON LIMITACIONES, riesgo BAJO** en [`auditorias/auditoria-cookout-2026-12-07.md`](auditorias/auditoria-cookout-2026-12-07.md) — la limitación es legal: sin LICENSE en repo ni npm, no se redistribuye ni bifurca el código (usar el binario instalado de npm). Condiciones para activar: caso de uso real de coordinación de varios agentes/tareas, tablero propio en Docker/Fly, versión fijada, y resolver la licencia con el autor si algún día hiciera falta redistribuir.

## Cómo agregar una nueva skill

1. Crear carpeta: `skills/<categoria>/<nombre-skill>/`
2. Agregar archivo `SKILL.md` con frontmatter:

```md
---
name: nombre-skill
description: Descripción corta de qué hace la skill.
---

# Nombre

Contenido de la skill...
```

3. Subir cambios al repo. Cualquier proyecto puede instalarlas con `npx skills add LGP23/SKILLS_PARA_TODOS`.
