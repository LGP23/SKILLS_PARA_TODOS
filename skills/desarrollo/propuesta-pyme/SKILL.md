---
name: propuesta-pyme
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Prepara propuestas profesionales para pymes españolas — de la primera reunión
       al documento firmable — con el mapa de obligaciones legales verificadas en vivo
       (LSSI, RGPD/LOPDGDD, AI Act, NIS2, ENS, Kit Digital) y disclaimers correctos.
       Usar cuando un cliente pyme pida una propuesta, presupuesto o plan de proyecto,
       o pregunte qué leyes le aplican. Disparadores: propuesta, presupuesto,
       plan de proyecto web, qué leyes me aplican.
  [EN] Prepares professional proposals for Spanish SMEs with a live-verified legal
       obligations map (LSSI, GDPR, AI Act, NIS2, ENS). Triggers: proposal, quote.
---

# Propuesta Pyme España

De la primera conversación con una pyme a una propuesta profesional que se puede firmar: descubrimiento → mapa de obligaciones legales verificadas → solución → plan → presupuesto honesto. La primera skill del catálogo pensada para pymes españolas con normativa verificada en vivo.

## Principio rector

**La skill nunca "sabe" la ley de memoria.** Sabe dónde está la fuente oficial, la verifica en vivo, la cita con fecha, y contrasta con una segunda fuente. Las cuantías y plazos cambian cada año; el método no. Si algo no se puede verificar ahora → se marca `⚠️ verificar en [fuente]` y se remite — **jamás se inventan cifras ni plazos**.

## Flujo (en orden, sin saltarse)

### 1. Descubrimiento — `references/descubrimiento.md`

Las 10 preguntas que desbloquean todo el proyecto (qué vende, cliente ideal, objetivo, presupuesto-rango, plazo, ¿vende online?, ¿qué datos tratará?, ¿sector público o le contrata?, competencia, canales). Sin respuestas a las preguntas 5-8 no se puede cerrar el mapa legal.

### 2. Mapa de obligaciones — `references/legal-espana.md`

Con las respuestas, recorrer el árbol legal y producir el **MAPA DE OBLIGACIONES** del proyecto concreto — ni más ni menos. Cada línea: obligación, norma, fuente oficial consultada, fecha de verificación, y si es **obligación o recomendación**. Si el entregable usa IA → usar las skills legales instaladas: `eu-ai-act-quick-assessment` → `eu-ai-act-role-determination` → `eu-ai-act-transparency-assessor` (art. 50: etiquetado) → `eu-ai-act-obligations-mapper`. Si el tamaño/sector puede entrar en NIS2 → `nis2-navigator` (tiene perfil España). Política de privacidad del entregable → `privacy-notice-generator` (cubre España, genera .docx).

### 3. Estrategia y marca — con el arsenal

`product-lens` (estrategia y go/no-go) → `brand-identity` (brief visual de 8 secciones) → `design-taste-frontend` (aplicarla con criterio premium). Si hay que estudiar la competencia: `agent-reach` (web/RSS) o `reverse-api-engineer` (si necesita cliente de API).

### 4. Plan técnico — Spec Kit

Proyecto de desarrollo real → `specify init <proyecto> --integration opencode` y el flujo constitution → specify → plan → tasks. Ajuste rápido → la skill `intent-driven-development`.

### 5. Seguridad — obligatoria siempre

`security-audit` (Cloudflare, 6 fases) sobre el entregable antes de proponer entrega + `npx ecc-agentshield scan` si el proyecto usa agentes. El informe para el cliente → `informe-seguridad-cliente`.

### 6. Redactar la propuesta — `references/estructura-propuesta.md`

Las 8 secciones, tono claro para no-técnicos, presupuesto por **supuestos y rangos** (nunca precio mágico sin supuestos).

### 6.5 Muestra audiovisual — "ver antes de firmar" — `references/muestra-audiovisual.md`

Mockup de portada empotrado en el PDF (HTML → PNG con Chrome headless — SIEMPRE) + vídeo de presentación opcional (Ken Burns rápido con ffmpeg, o film cinematográfico con `huashu-motion`). El cliente firma viendo.

### 7. Cláusulas — `references/clausulas-base.md`

Solo las que toque, siempre con su nota: **PLANTILLA ORIENTATIVA — validar con letrado antes de firmar**.

### 8. Entregable

Markdown limpio como fuente; si el cliente quiere PDF, render local (weasyprint o HTML imprimible). El documento lleva: fecha de verificación legal, versión, y los disclaimers de plantilla.

## Reglas inquebrantables

1. **Verificación en vivo con doble fuente y fecha citada** en cada afirmación legal. Fuentes: BOE, AEPD (si bloquea la lectura simple, usar `agent-reach` web o browser tools), acelerapyme.gob.es, AEAT/TGSS, EUR-Lex, AESIA.
2. **No verificable → marcado y remitido** a la fuente oficial. Nunca inventado.
3. **La skill prepara y orienta; no asesora jurídicamente** — el disclaimer va en PLANTILLA, no como parche final.
4. **Responsable del tratamiento = el cliente; encargado = GaliciaBot** — contrato de encargo (art. 28 RGPD) por escrito cuando se traten datos personales.
5. **Contenido generado por IA etiquetado como tal** (AI Act art. 50).
6. **Fecha de verificación legal impresa en el documento** — caduca a los 90 días.
7. **Obligación ≠ recomendación** — distinción explícita en cada línea del mapa. No asustar con leyes que no aplican (NIS2 a una panadería), no relajar las que sí (ENS a un contratista público).
8. **Sin promesas**: ni de resultados, ni de rentabilidad, ni de posición SEO.