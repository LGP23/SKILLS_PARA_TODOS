# Auditoría de repositorio — Jakubantalik/thinking-orbs

**Fecha:** 2026-12-10 · **Método:** `auditoria-repo-github` (revisión estática: clon shallow en carpeta temporal + tarball npm descargado y extraído, sin ejecutar código)
**Finalidad prevista:** ficha de referencia en el catálogo para usar el indicador de "pensando" en webs y apps de clientes (React ≥18).
**Destino previsto (si se activa):** `npm install` dentro del proyecto cliente; nunca como dependencia global del agente. Nada en máquinas de clientes sin decisión posterior.
**Revisión basada en:** `main` clonada el 2026-12-10 (último push del repo homónimo: 2026-08-16) + paquete npm `thinking-orbs@0.3.2` (tarball 38.9 kB, 26 ficheros, 130.7 kB descomprimido).

## Veredicto: APTO · Riesgo global: BAJO

Sin hallazgos críticos ni medios. Componente de UI puro: animación en canvas 2D
para React, sin dependencias de runtime, sin red, sin almacenamiento, sin ofuscación
ni scripts de instalación. Publicación npm con attestación de provenance.

## Hallazgos (por gravedad)

### MEDIO — ninguno

### BAJO

1. **Proyecto 0.x y muy joven.** Creado el 2026-07-21; `thinking-orbs@0.3.2` en npm
   (el repo homónimo declara 0.3.1: va una versión por detrás del monorepo). Romper
   APIs entre 0.x es esperable. → Fijar versión exacta al instalar en un proyecto
   cliente; revisar el changelog antes de subir de versión.
2. **Superficie supply-chain estándar.** Los dos workflows de GitHub anclan las
   acciones por tag mayor (`actions/checkout@v4`, `setup-node@v4`,
   `deploy-pages@v4`…), no por SHA. Es la práctica habitual (no la más dura).
   → No es bloqueante: el paquete se consume de npm con provenance, no construyendo
   desde Actions.
3. **Publicación con token npm.** `publish.yml` usa `--provenance` (OIDC,
   `id-token: write`) pero con `NODE_AUTH_TOKEN: ${{ secrets.ORBS }}` (token
   "Automation" del mantenedor), no trusted publishing sin secreto. Permisos del job
   mínimos (`contents: read`, `id-token: write`). → Riesgo residual bajo: un robo del
   secreto permitiría publicar; la attestación sigue vinculando cada tarball a su
   run.

### INFORMACIÓN

4. **Paquete sin dependencias de runtime.** Única dependencia: `peerDependencies:
   react >=18`. `sideEffects: false`. Dev-dependencias de build (vite, tailwind 4,
   typescript, tsx) — no viajan al cliente.
5. **`dist/` inspeccionado, muy limpio.** Búsqueda en el tarball extraído: cero
   coincidencias de `fetch(`, `XMLHttpRequest`, `document.cookie`, `localStorage`,
   `sessionStorage`, `eval(`, `new Function`, `child_process`, `WebSocket`,
   `sendBeacon` o URLs externas en el código compilado. Los únicos enlaces del
   paquete son el README y el `package.json` (GitHub/libraries.dev).
6. **Sin hooks de instalación.** No hay `postinstall`/`preinstall`; el único script
   de ciclo de vida es `prepublishOnly: npm run build`.
7. **Repositorio fuente igual de limpio.** Mismos patrones ausentes en `src/`,
   `demo/` y `scripts/`. Los únicos "hits" del grep son el flag de Vite
   `import.meta.env.DEV` (solo en demo) y dependencias de lockfile del puerto
   React Native (`base64-js`, `cross-spawn`). Workflows revisados línea a línea:
   permisos mínimos y estándar.
8. **Licencia MIT** (`LICENSE` presente, campo `license` en el paquete) © Jakub
   Antalik — apto para usar en proyectos de clientes; esta ficha documenta, no
   redistribuye código.

## Dependencias y vulnerabilidades conocidas

- **Runtime:** ninguna (solo peer `react >=18`, que aporta el proyecto cliente).
- **Dev:** vite ^5, tailwindcss ^4.3, typescript ^5.3, tsx ^4.23, vite-plugin-dts —
  tooling convencional; no se ejecuta en producción.
- **Limitación:** no se ejecutó `npm audit` (revisión estática sin instalar);
  hacerlo en la instalación real. Con cero dependencias de runtime el riesgo es
  prácticamente nulo.

## Instalación segura recomendada (si se activa el caso de uso)

1. No hace falta clonar el repo: `npm install thinking-orbs@0.3.2` en el proyecto
   cliente, con la versión fijada (0.x).
2. Verificar la attestación de provenance en el registry al instalar (paso
   pendiente, ver limitaciones).
3. Next.js App Router: el paquete no trae directiva `"use client"` — importarlo
   desde un fichero marcado con `"use client"`.
4. Antes de subir de versión: re-auditar el diff (política de
   REPOS_TRADING_AUDITADOS aplicada a frameworks UI).

## Limitaciones de la revisión

- Revisión estática: no se ejecutaron tests, build ni `npm audit`.
- No se verificó la attestación de provenance en el registry (queda como paso de
  instalación).
- Se revisaron `main` y el tarball `0.3.2` del día; el proyecto evoluciona en 0.x —
  re-auditar deltas antes de actualizar de versión.
- El puerto React Native (`ports/react-native/`, no publicado en npm) no se auditó
  en profundidad; si algún día se usa, auditar aparte (arrastra
  `@shopify/react-native-skia` y `react-native-reanimated`).
