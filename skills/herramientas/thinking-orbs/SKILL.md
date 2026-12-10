---
name: thinking-orbs
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de referencia del paquete npm thinking-orbs (Jakubantalik, MIT,
  auditado APTO/riesgo BAJO): nueve orbes punteados de "pensando" para interfaces
  de IA y agentes — estados animados working, searching, solving, listening,
  connecting, weaving, composing, breathing y shaping; dos tamaños afinados por
  separado (64 para avatar de chat, 20 para texto en línea); tema claro/oscuro
  automático; canvas 2D puro sin WebGL, accesible y que se pausa solo. Usar cuando
  una web o app deba mostrar que un agente está trabajando: sustituye al spinner
  genérico, al Loader2 o a los tres puntos de "escribiendo". Cuándo NO usarla:
  progreso determinado (barra), esqueletos de página y heroes a gran tamaño.
  Disparadores: orbe que piensa, indicador de carga IA, thinking orb, spinner de
  agente, estado pensando en el chat, loading de un LLM.
  [EN] Reference sheet for the npm package thinking-orbs (Jakubantalik, MIT,
  audited APTO/LOW): nine dotted thought-orb loading indicators for AI/agent UIs,
  two tuned sizes (64 avatar / 20 inline), auto dark/light, plain 2D canvas,
  accessible and self-pausing. Use when an app must show an agent is busy —
  replaces generic spinners. Not for determinate progress, page skeletons or
  hero visuals. Triggers: thinking orb, AI loading indicator, agent spinner,
  LLM loading state.
---

# thinking-orbs — orbes que "piensan" mientras el agente trabaja (referencia externa)

## Cómo invocarla

- Dilo: "pon un indicador de que el agente está pensando", "cambia ese spinner por
  algo acorde a la IA", "orbe de carga para el chat", "estado pensando/escribiendo
  en el asistente", "loading de un LLM que se vea bien".
- EN: "thinking orb", "AI loading indicator", "agent spinner".
- Instalación en el proyecto cliente: `npm install thinking-orbs` (v0.3.2
  verificado en el registry de npm el 2026-12-10; única dependencia: peer
  `react >=18`; sin dependencias de runtime; ESM + CJS + tipos).

## Qué resuelve

Nueve estados animados — cada uno un verbo distinto que el agente puede estar
haciendo, en lugar del spinner genérico de siempre:

```tsx
import { ThinkingOrb } from 'thinking-orbs';

<ThinkingOrb state="working" />     {/* partículas en órbitas inclinadas */}
<ThinkingOrb state="searching" />   {/* meridiano de barrido sobre un globo punteado */}
<ThinkingOrb state="solving" />     {/* bandas que se desordenan y encajan resueltas */}
<ThinkingOrb state="listening" />   {/* forma de onda rodando por los anillos */}
<ThinkingOrb state="connecting" />  {/* constelación que se cablea sola */}
<ThinkingOrb state="weaving" />     {/* tres hebras trenzando la esfera */}
<ThinkingOrb state="composing" />   {/* cinta multibanda ondulante */}
<ThinkingOrb state="breathing" />   {/* anillo que respira */}
<ThinkingOrb state="shaping" />     {/* contorno punteado: círculo → triángulo → cuadrado */}
```

Dos tamaños afinados por separado (no son un factor de escala: cada uno tiene sus
propios puntos, tamaños y velocidad):

- `size={64}` — escala de avatar de chat.
- `size={20}` — escala de texto en línea, junto a "Buscando en la web…",
  "Ejecutando código…", "Leyendo ficheros…".

Tema monocromo automático: `theme="auto"` (por defecto) lee un ancestro con
`data-theme="dark|light"` o la clase `dark`/`light` (convención Tailwind/shadcn,
vigilada con `MutationObserver`) y, si no lo hay, `prefers-color-scheme`. Se puede
fijar con `theme="dark"` o `theme="light"`.

Props útiles: `speed={1.5}` (multiplicador sobre la velocidad afinada), `paused`
(congelar el fotograma actual) y `aria-label` (sobrescribe el texto por estado).
El resto de props del `<canvas>` pasan directo (`className`, `style`, `data-*`).

Dos avisos de integración:

- **Next.js App Router:** el paquete no trae directiva `"use client"` — importarlo
  desde un fichero marcado con `"use client"` (el canvas se pinta en el cliente,
  SSR-seguro).
- **Subpath `thinking-orbs/engine` (≥0.3.0):** geometría separada de la pintura,
  para renderers propios sobre el mismo motor.

Puertos nativos: existe un puerto React Native dentro del repo (no publicado en
npm; exige `@shopify/react-native-skia` + `react-native-reanimated`) y un SwiftUI.
Auditarlos aparte si algún día se usan.

## Cuándo usar y cuándo no

- Usar: avatar del asistente mientras genera la respuesta; estado en línea por paso
  del agente (búsqueda, código, ficheros, voz); sustituir spinner genérico,
  `Loader2 animate-spin` o los tres puntos de "escribiendo" en UIs de IA.
- No usar:
  - progreso determinado (subidas, pasos conocidos) → barra de progreso: el orbe no
    tiene valor de progreso;
  - esqueletos de página o de ruta → el orbe dice "un agente trabaja", no "carga el
    layout";
  - heroes grandes → los tamaños afinados son 64 y 20 px; escalar el canvas con CSS
    lo borra;
  - decenas de orbes simultáneos en una lista larga → uno por paso activo.

## Accesibilidad y rendimiento (por qué encaja bien en pymes)

- `role="img"` con `aria-label` propio de cada estado; con
  `prefers-reduced-motion: reduce` pinta un fotograma estático representativo y
  sigue el tema en vivo.
- Se pausa sola al salir de pantalla (`IntersectionObserver`) o con la pestaña
  oculta, y reanuda en fase: todas las instancias comparten un único reloj.
- Canvas 2D puro: arcos, sin `ctx.filter`, sin filtros SVG, sin WebGL — los mismos
  píxeles en Chrome, Safari y Firefox, barato en equipos modestos. DPR limitado a 2.

## Cuándo combinarla

- Con `coleccion-diseno-animacion-web` (tema + animación coherentes en la web del
  cliente) y `design-taste-frontend` (criterio anti-slop): el orbe es el detalle de
  acabado que dice "esto es una UI de IA", no una plantilla.
- Con `despliegue-web`: el paquete es dependencia de build del proyecto, se instala
  al desplegar, nada global.

## Origen y licencia

- Origen: https://github.com/Jakubantalik/thinking-orbs (fuente canónica del
  paquete: `Jakubantalik/Libraries.dev`, `packages/thinking-orbs`).
  Demo: https://libraries.dev/orbs · npm: `thinking-orbs` (MIT © Jakub Antalik).
- Auditoría propia: **APTO, riesgo BAJO** en
  [`auditorias/auditoria-thinking-orbs-2026-12-10.md`](../../../auditorias/auditoria-thinking-orbs-2026-12-10.md)
  — sin red, sin eval, sin hooks de instalación, publicación npm con provenance.
  Esta ficha documenta, no redistribuye.
