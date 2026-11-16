---
name: legal-marketing
version: 0.1.0
estado: beta
categoria: marketing
description: |
  [ES] Control legal del marketing en España: RGPD/LOPDGDD (datos, imágenes,
       consentimientos), LSSI (email comercial, opt-out), Ley 13/2022 (etiquetado
       de publicidad y patrocinios en redes), marca registrada (OEPM/EUIPO),
       AI Act art. 50 (etiquetado de contenido y voces generadas por IA) y
       propiedad intelectual (imágenes, música). Eslabón 8 del pipeline
       marketing-universo — obligatorio antes de lanzar cualquier campaña.
       Cuándo NO usarla: para el mapa legal de una web o propuesta técnica
       (propuesta-pyme) o compliance de seguridad (security-audit).
       Disparadores: legal marketing, RGPD campañas, consentimiento imagen
       cliente, etiquetar publicidad, registrmar marca OEPM, voz IA legal.
  [EN] Legal control of marketing in Spain: GDPR, LSSI, Ley 13/2022 ad
       labelling, trademark (OEPM/EUIPO), AI Act art. 50, IP. Mandatory gate
       before campaign launch. Triggers: GDPR campaigns, ad labelling, trademark.
---

# Legal Marketing España

El universo marketing con cumplimiento **de fábrica**: en España, un sorteo mal hecho,
un email comercial sin permiso o una foto de cliente sin consentimiento acaban en sanción
que multiplica lo ahorrado. Principio rector (el mismo de `propuesta-pyme`):
**la skill nunca sabe la ley de memoria** — sabe dónde está la fuente oficial, la
verifica en vivo, la cita con fecha y la marca con caducidad de 90 días. Si algo no
se puede verificar ahora → `⚠️ verificar en [fuente]` y remitir. Jamás se inventan
artículos ni cuantías.

## Cuándo usarla

- Puerta previa a lanzar cualquier campaña (`campania-pyme` paso 4) — **obligatoria**.
- Antes de publicar piezas con personas identificables, datos de terceros o contenido IA.
- Antes de invertir en un nombre/marca (comprobación OEPM/EUIPO).
- Dudas concretas del cliente: "¿puedo poner fotos de mis clientes?", "¿necesito algo para el sorteo?"

## Cuándo NO usarla

- Mapa legal de una web/proyecto técnico → `propuesta-pyme` (paso 2).
- Auditoría de seguridad del sistema → `security-audit`.
- Consultas de otra jurisdicción → derivar a letrado; esta skill es España.

## Flujo (checklist por pieza/campaña)

### 1. Datos personales (RGPD/LOPDGDD)

- Formularios de campaña/landing: base legal declarada, información en capas,
  minimización (pedir solo lo necesario), no casillas premarcadas.
- Listas de contactos: origen lícito documentado; listas compradas, fuera.
- Imágenes de clientes/personas: consentimiento documentado (quién, cuándo, para qué);
  fachadas y local propio, sí; trabajadores, consentimiento.

### 2. Comunicaciones comerciales (LSSI art. 21)

- Email/SMS comercial: consentimiento previo expreso (B2C). B2B: persona de contacto
  corporativa y análoga, origen lícito, opt-out visible — verificar matiz en fuente oficial.
- Cada comunicación: remitente identificado, opt-out real que funcione.
- Sorteos/promociones: bases en web accesibles, datos publicados con consentimiento,
  impuestos de la promoción según normativa de juego si aplica — verificar en vivo.

### 3. Publicidad en redes (Ley 13/2022)

- Contenido de pago o patrocinado: etiquetado claro (#publicidad/patrocinado) en la
  primera impresión; influencers: condiciones también aplican a colaboraciones permuta.
- Ofertas: precio final visible, plazo y condiciones claros.

### 4. Contenido y voces generadas con IA (AI Act art. 50)

- Imágenes, vídeos y voces sintéticas dirigidas al público: marcado/etiquetado
  correspondiente — aplicar las skills legales instaladas
  (`eu-ai-act-transparency-assessor`) cuando el volumen lo justifique.
- Voces clonadas: solo del titular con consentimiento (regla de `voz-marca-local`).

### 5. Marca y propiedad intelectual

- Nombre/marca: búsqueda OEPM + EUIPO antes de invertir en publicidad; si hay
  colisión → renombrar con `marca-pyme`, no litigar.
- Imágenes y música: licencias verificadas (propias > banque/libre > compra) —
  nada de "descargada de Google".

### 6. Registro — `marketing/campanias/<nombre>/checklist-legal.md`

Cada comprobación con: fuente oficial consultada, fecha, obligación o recomendación.
Entregable para el cliente en lenguaje claro. Duodécima regla del universo:
**sin checklist legal firmado, no se lanza.**

## Referencias

- Checklist completo de España: `references/checklist-marketing-es.md`.
- Skills legales instaladas (verificar nº y estado en uso): `eu-ai-act-transparency-assessor`,
  `privacy-notice-generator`, `nis2-navigator`.
- Eslabón anterior: `campania-pyme` / `contenido-pyme` · siguiente: `medicion-ciclo`.
