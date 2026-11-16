---
name: marca-pyme
version: 0.1.0
estado: beta
categoria: marketing
description: |
  [ES] Crea el kit de marca completo de una pyme en un documento vivo:
       fundamentos, naming verificado, voz de marca, identidad visual y brief
       de logo. Eslabón 2 del pipeline marketing-universo. Usar cuando se quiera
       crear una marca desde cero, redefinir una existente, o cuando cualquier
       pieza de marketing necesite "¿cómo hablamos?" y no exista respuesta.
       Cuándo NO usarla: para campañas (campania-pyme) o para rebranding de
       apps clonadas (replica-brand).
       Disparadores: crear marca, identidad de marca, naming, voz de marca,
       logo para mi negocio, cómo hablamos de nosotros.
  [EN] Builds a complete SME brand kit in one living document: foundations,
       verified naming, brand voice, visual identity and logo brief. Pipeline
       step 2 of marketing-universo. Triggers: brand identity, naming, logo brief.
---

# Marca Pyme

La marca no es el logo: es **qué dices, a quién, y cómo lo reconocen**. Este eslabón
convierte el diagnóstico (`marketing/diagnostico.md`) en un kit de marca que el resto
del universo lee en cada pieza. Todo queda en un único documento vivo:
`marketing/marca.md`.

## Cuándo usarla

- Negocio nuevo o existente sin marca definida: nombre informal, colores al azar, "cada uno escribe como puede".
- Se quiere homogeneizar el tono antes de activar redes o campañas.
- Se va a rediseñar la web o abrir un local nuevo y hace falta coherencia.

## Cuándo NO usarla

- Rebranding de una app clonada → `replica-brand` (eso es software, no negocio).
- Ya existe `marketing/marca.md` vigente → leerlo y aplicarlo, no regenerarlo salvo revisión semestral.
- Solo se quiere el logo terminado → dejar el brief listo aquí y trabajar con diseñador (ver paso 5).

## Flujo (en orden, sin saltarse)

### 1. Fundamentos (del diagnóstico, no del aire)

Tres frases obligatorias, extraídas de `marketing/diagnostico.md`:
- **Para quién:** el cliente ideal del diagnóstico.
- **Diferencial:** el hueco detectado, en una frase propia.
- **Promesa:** lo que el cliente obtiene siempre (lo que justifica volver).

Si alguna no sale clara, volver al diagnóstico: la marca no se inventa, se destila.

### 2. Naming (si hay que nombrar)

- 5-10 candidatos, evaluados por: fácil de decir al teléfono, memorable, disponible
  (dominio .es/.com, handles de redes), sin colisión obvia en el sector.
- **Verificación en vivo:** dominio (registro WhoIs o la web del registrador) y
  búsqueda web del candidato + sector. Aparece otra empresa igual → descartado.
- Marca registrada: la comprobación formal se hace con `legal-marketing` (OEPM/EUIPO)
  antes de invertir en publicidad — aquí solo se criba lo evidente.

### 3. Voz de marca (la parte que nadie hace y todo el mundo necesita)

Documentar en `marca.md`:
- **Personalidad:** 3-5 adjetivos (ej. cercano, experto, directo, con humor seco).
- **Tonos por canal:** la misma voz se ajusta (web ≠ Instagram ≠ WhatsApp).
- **Vocabulario SÍ:** palabras que usamos siempre (ej. "presupuesto cerrado" vs "a consultar").
- **Vocabulario NO:** palabras prohibidas (jerga, anglicismos sin sentido, superlativos vacíos tipo "el mejor").
- **3 ejemplos reales:** el mismo mensaje escrito bien y mal, para que cualquiera lo aplique.

Toda pieza posterior del universo (`contenido-pyme`, `campania-pyme`) debe pasar
el filtro de esta sección. Si hay skills de humanización instaladas (`ig-human`),
usarlas como lint de la voz.

### 4. Identidad visual

- **Paleta:** 1 color principal, 1 acento, 2 neutros. Con códigos HEX y contraste
  verificado (texto principal sobre fondo ≥ WCAG AA, 4.5:1). Sin paleta, no se toca un pixel.
- **Tipografía:** 1 para titulares + 1 para texto, de Google Fonts o licencia libre.
  Si hay skills de criterio visual instaladas (`brand-identity`, `design-taste-frontend`),
  delegar la definición en ellas y volcar el resultado aquí.
- **Estilo de imagen:** fotos reales del negocio (locales, personas, producto) antes
  que banque; reglas de encuadre y luz para que cualquier foto nueva encaje.

### 5. Brief de logo (no el logo)

Una página para el diseñador (o para trabajar con skills de logo instaladas como
`logo-design`): qué debe transmitir, dónde vivirá (fachada, web, favicon 16px,
rotulación), color de un solo tinte, y qué NO (efectos, degradados si no procede…).
El logo final entra a `marketing/activos/` con el documento que lo acompaña.

### 6. Consolidar — `marketing/marca.md`

Documento único con las 6 secciones (fundamentos, naming, voz, visual, logo, usos).
Regla de oro: **un documento, una verdad** — cada pieza del universo consulta este
archivo antes de escribir una palabra.

## Referencias

- Plantilla completa del kit: `references/estructura-marca.md`.
- Salida: `marketing/marca.md` (+ `marketing/activos/`).
- Eslabón anterior: `diagnostico-marketing` · siguiente: `plan-marketing-pyme`.
