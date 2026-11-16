---
name: campania-pyme
version: 0.1.0
estado: beta
categoria: marketing
description: |
  [ES] Lleva una campaña de marketing de una pyme desde el brief hasta el
       lanzamiento y el seguimiento: objetivo único, oferta, audiencia, creativos,
       presupuesto de ads, control legal previo (RGPD, LSSI, Ley 13/2022) y
       registro de resultados. Eslabón 6 del pipeline marketing-universo. Usar
       cuando se quiera lanzar una promoción, una campaña de ads o una acción
       con fecha de inicio y fin. Cuándo NO usarla: contenido regular del
       calendario (contenido-pyme) o estrategia general (plan-marketing-pyme).
       Disparadores: campaña, promoción, lanzamiento, publicidad pagada, ads,
       oferta del mes, black friday.
  [EN] Takes an SME marketing campaign from brief to launch and tracking:
       single goal, offer, audience, creatives, ads budget, legal pre-check
       and results log. Pipeline step 5. Triggers: campaign, ads, promotion, launch.
---

# Campaña Pyme

Una campaña es una apuesta con fecha: objetivo único, oferta concreta, presupuesto
asignado, control legal antes de gastar el primer euro, y **resultados escritos** —
para que la siguiente campaña aprenda de esta. Todo vive en
`marketing/campanias/<nombre>/`.

## Cuándo usarla

- Promoción con fecha: rebajas, apertura, evento, oferta de temporada.
- Presupuesto de publicidad pagada (Meta, Google, TikTok) por pequeño que sea.
- Acción coordinada de varios canales alrededor de una misma oferta.

## Cuándo NO usarla

- Contenido regular del calendario → `contenido-pyme`.
- Primera vez que se habla de marketing con el cliente → `diagnostico-marketing` primero.
- No hay `marketing/plan.md` ni `marketing/marca.md` → la campaña sale de ellos; volver al pipeline.

## Flujo (en orden, sin saltarse)

### 1. Brief — `marketing/campanias/<nombre>/brief.md`

Campos obligatorios (plantilla en `references/plantilla-brief.md`):
- **Objetivo único** y medible (una campaña, un objetivo: vender X unidades, Y leads, Z asistentes).
- **Oferta:** qué, precio, condición, plazo (la oferta es el 80% de la campaña).
- **Audiencia:** de la buyer persona del plan; añadir exclusión si procede (ej. no clientes actuales).
- **Canal principal** y canales de apoyo.
- **Presupuesto:** € totales, partida por canal, fecha inicio-fin.
- **Cómo se mide:** fuente de verdad de los resultados (caja, formulario, landing, UTM).

### 2. Creativos

- **Textos** con la voz de `marketing/marca.md` (vocabulario SÍ/NO como lint).
- **Imágenes/vídeo:** fotos reales del negocio primero; si se generan con IA,
  reglas de `legal-marketing` (etiquetado AI Act art. 50) aplican.
- **Locución** si procede → `voz-marca-local` (gratis y local).
- Variaciones para probar (mínimo 2 titulares por creativo) — se decide por datos, no por gusto.

### 3. Destino de la campaña

Landing simple o ficha/formulario existente. Si hay que montar página: usar el
arsenal del repo (`landing-page`, `design-taste-frontend`) y verificar antes de
lanzar (`playwright-web-testing`). UTMs fijos: `utm_source/campaign/content`
documentados en el brief — sin UTMs, no hay resultados.

### 4. Control legal — obligatorio antes de gastar

Pasada completa con `legal-marketing` sobre la campaña concreta: base legal de los
datos del formulario, texto del aviso de publicidades/permisos de imagen, etiquetado
de publicidad y patrocinios (Ley 13/2022), voces/creativos IA (AI Act), condiciones
de la oferta (precio, plazo, stock). **Sin checklist legal firmado, no se lanza.**

### 5. Lanzamiento y seguimiento

- Configurar la campaña en la plataforma (el cliente tiene la cuenta; nunca
  iniciar sesión en cuentas de clientes ni pedir credenciales).
- Seguimiento en el brief: € gastados, objetivo cumplido, coste por resultado.
  Nota honesta si la plataforma bloquea la lectura: medición manual del cliente.

### 6. Resultados — `marketing/campanias/<nombre>/resultados.md`

Al terminar (y a mitad, si dura > 2 semanas): objetivo vs. real, coste por resultado,
qué variación ganó, qué haríamos distinto. Tres aprendizajes máximo, con datos.
El siguiente eslabón (`medicion-ciclo`) los recoge para el informe mensual.

## Referencias

- Plantilla del brief: `references/plantilla-brief.md`.
- Eslabones: `plan-marketing-pyme` ← aquí → `legal-marketing` (paso 4) → `medicion-ciclo`.
