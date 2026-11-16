---
name: psicologia-marketing
version: 0.1.0
estado: beta
categoria: marketing
description: |
  [ES] Aplica psicología del marketing a cualquier pieza del universo: por qué
       la gente presta atención (ciencia de ganchos, sesgos, principios de
       Cialdini), y por qué los algoritmos la muestran (señales de retención,
       guardados, compartidos, watch time). Eslabón 3 del pipeline
       marketing-universo y transversal a marca, contenido y campañas. Usar
       cuando se creen textos, ganchos, ofertas o landings y se quiera que
       funcionen con personas reales y no solo "bonitos". Cuándo NO usarla:
       decisiones legales (legal-marketing) o producción de una red concreta
       (delega en ig-*/yt-*).
       Disparadores: psicología marketing, gancho, por qué no funciona el anuncio,
       Cialdini, sesgos, captar atención, algoritmo, retención.
  [EN] Applies marketing psychology to every universe piece: attention science
       (hooks, biases, Cialdini) plus algorithm signals (retention, saves,
       shares, watch time). Pipeline step 3, cross-cutting. Triggers: marketing
       psychology, hook, attention, algorithm.
---

# Psicología Marketing

Cada pieza del universo compite contra dos filtros: **el cerebro humano** (que ignora
lo irrelevante en milisegundos) y **el algoritmo** (que promueve lo que retiene y
genera reacción). Esta skill es el filtro común: se consulta al crear cualquier
gancho, oferta, texto o landing — y siempre se usa **ética**: persuadir explicando
mejor, no engañar.

## Cuándo usarla

- Escribir el gancho de un reel/post/spot → elegir fórmula con mecanismo, no por moda.
- Redactar una oferta o precio → framing correcto (pérdida, anclaje, packs).
- Crear una landing o pieza de campaña → revisar con los principios antes de publicar.
- Revisar por qué una pieza "no funciona" → diagnosticar qué barrera conductual falla.

## Cuándo NO usarla

- Producción mecánica de la red (delegar en `ig-reel`, `yt-script`… y aplicar aquí el filtro).
- Afirmaciones de "neuromarketing" sin evidencia — esta skill descarta mitos.

## Método (3 pasos, en orden)

### 1. Diagnóstico de la barrera

¿Qué impide hoy la acción? Catálogo: **indiferencia** (no se fija), **confusión**
(no se entiende la oferta), **incredulidad** (no se cree el diferencial), **diferimiento**
("lo miraré luego"), **fricción** (demasiados pasos). Una pieza, una barrera principal.

### 2. Principio elegido con mecanismo

Del catálogo (`references/catalogo-principios.md`), 2-3 máximos por pieza, **siempre
con el mecanismo declarado**: "usamos prueba social porque la incredulidad se rompe
con señales de otros" — no "ponemos testimonios porque queda bien". Catálogo:
principios de influencia (reciprocidad, prueba social, autoridad, afinidad,
escasez, compromiso), sesgos aplicables (anclaje, aversión a la pérdida, efecto
señalado/meta, costo cero) y ciencia de atención (curiosidad con gap honrado,
concreción, pérdida/valor de apertura).

### 3. Cambio concreto y verificable

Traducir el principio a un cambio medible en la pieza: titular, primer frame,
orden de la oferta, CTA único. Nada de "mejorar el copy" en abstracto.
Si la pieza es web/landing → los cambios entran con el arsenal de diseño del repo
(`design-taste-frontend`, `landing-page`) y se verifican (`playwright-web-testing`).

## El filtro de algoritmo (la otra mitad)

Cada red premia señales distintas; el catálogo las resume por plataforma:
- **Retención en los 3 primeros segundos** (Reels/Shorts): el gancho se decide ahí —
  si el gancho falla, no se publica esa versión.
- **Guardados y compartidos** (IG): útiles y polémica suave baten los "bonitos".
- **Watch time y satisfacción** (YouTube): `yt-retention` mide dónde se van.
- **Consistencia de formato** (todas): el algoritmo aprende qué es la cuenta y a quién
  mostrársela — publicar disperso castiga.

Regla de integración: las skills por red (`ig-*`, `yt-*`) puntuarán los ganchos con
sus fórmulas; esta skill añade **el porqué psicológico** y el test de barrera.
Los dos juntos: qué se dice (psicología) × cómo se encaja (algoritmo).

## Delegación y crédito (skills de terceros, instalación global opcional)

La comunidad ya ha empacado parte de este conocimiento (en inglés):
- `marketing-psychology` (borghei/Claude-Skills) — 70+ modelos mentales para diagnósticos.
- `cialdini-influence-audit` (johnericforte) — auditoría de piezas contra los 7 principios.

Para uso intenso: instalar con `finding-skills` + auditoría (`auditoria-repo-github`)
+ aprobación humana, en `.opencode/` global (regla 4: nunca se suben al repo).
Nuestra skill aporta la integración con el universo y el español.

## Referencias

- Catálogo completo de principios + señales por red: `references/catalogo-principios.md`.
- Eslabones: `marca-pyme` ← aquí → `plan-marketing-pyme` (y transversal a todo).
