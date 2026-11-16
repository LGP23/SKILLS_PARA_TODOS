---
name: contenido-pyme
version: 0.1.0
estado: beta
categoria: marketing
description: |
  [ES] Operación de contenido de una pyme: banco de ideas, producción aplicando
       la voz de marca, ritmo del calendario y flujo de aprobación humana antes
       de publicar. Eslabón 5 del pipeline marketing-universo; delega la
       producción por red en las skills globales (ig-*, yt-*, X/LinkedIn) y
       aporta el marco de marca y calendario. Usar cuando se pida "qué
       publicamos", organizar la semana de contenido o producir posts/reels.
       Cuándo NO usarla: campañas con presupuesto (campania-pyme) o estrategia
       (plan-marketing-pyme).
       Disparadores: contenido, qué publico, posts de la semana, calendario de
       contenido, banco de ideas, reels para mi negocio.
  [EN] SME content operation: idea bank, on-brand production, calendar rhythm
       and human approval before publishing. Delegates per-network production
       to global skills (ig-*, yt-*). Pipeline step 4. Triggers: content, posts, calendar.
---

# Contenido Pyme

El contenido regular no es creatividad suelta: es **el calendario + la voz de marca +
un flujo de aprobación que nunca se salta**. Este eslabón orquesta; la producción fina
de cada red se hace con las mejores skills del mundo ya instaladas (Instagram ×13,
YouTube ×11, X/LinkedIn de social-skills).

## Cuándo usarla

- "¿Qué publicamos esta semana?" → banco de ideas + calendario.
- Producir un post, reel, story o vídeo del cliente → delegar por red con la voz de marca.
- Reponer el banco de ideas cuando se agota (revisar `medicion-ciclo`: lo que funcionó, se repite).

## Cuándo NO usarla

- Campaña con presupuesto y fecha → `campania-pyme`.
- Definir estrategia o canales → `plan-marketing-pyme`.
- Aun así hay que publicar algo sin marca definida → primera pieza que pasa por `marca-pyme`.

## Flujo

### 1. Estado del calendario — `marketing/calendario.md`

Leer lo comprometido (hitos del plan, campañas activas) y el ritmo pactado por canal
(pasos 5-6 del plan). Si no hay calendario, no se improvisa: volver a `plan-marketing-pyme`.

### 2. Banco de ideas — `marketing/banco-ideas.md`

Reponerse de 4 fuentes, en este orden:
1. **Lo que ya funcionó** (informes de `medicion-ciclo` / `ig-audit` / `yt-retention`): repetir formato con tema nuevo.
2. **Preguntas reales de clientes** de las últimas 2 semanas (cada pregunta = 1 post).
3. **El calendario del negocio:** temporada, producto del mes, novedad.
4. **El diferencial de `marketing/marca.md`:** contenido que demuestre el hueco, no que lo grite.

Mantener 10-15 ideas con formato y red asignada. Descartar ideas que necesitan
recursos que el cliente no tiene (vídeo drone si no hay drone).

### 3. Producción por red (delegación)

| Red | Skills globales | Regla extra del universo |
|---|---|---|
| Instagram | `ig-reel`, `ig-carousel`, `ig-story`, `ig-caption` | aplicar voz de marca; ≤ 5 hashtags |
| YouTube | `yt-script`, `yt-package`, `yt-shorts` | gancho puntuado antes de grabar |
| X / LinkedIn | pack social-skills (`x-post`, `li-post`) | menos frecuencia, más valor |
| Cualquiera | `ig-human` como lint final | nada con "pinta de IA" sale |

En cada pieza: la voz de `marketing/marca.md` manda (vocabulario SÍ/NO, ejemplos).
El agente produce **borradores**, nunca publica: nada se publica sin aprobación humana
(política del repo) — se publica a mano o con el programador oficial de la plataforma.

### 4. Imagen y voz

- Fotos reales del negocio primero (estilo de `marketing/marca.md`).
- Locuciones si procede → `voz-marca-local` (local y gratis).
- Imágenes generadas con IA → aplicar `legal-marketing` (etiquetado AI Act art. 50) y política del repo: criterio antes que volumen.

### 5. Actualizar calendario — `marketing/calendario.md`

Cada pieza producida/programada queda anotada: fecha, red, tema, estado
(borrador → aprobado → publicado). El calendario es la memoria: si falta una
entrada, no se publicó o no se produjo — así se detecta el abandono antes.

## Referencias

- Salidas: `marketing/banco-ideas.md` + `marketing/calendario.md`.
- Eslabones: `plan-marketing-pyme` ← aquí → `legal-marketing` (antes de publicar campañas) → `medicion-ciclo`.
