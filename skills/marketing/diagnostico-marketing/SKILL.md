---
name: diagnostico-marketing
version: 0.2.0
estado: beta
categoria: marketing
description: |
  [ES] Auditoría 360° del marketing de una pyme: negocio, competencia, presencia
       digital y posicionamiento, con puntuación por ejes y prioridades. La puerta
       del pipeline marketing-universo, con Cuestionario Maestro progresivo de 3
       niveles y homenaje previo (el agente investiga lo público antes de preguntar).
       Usar cuando se empiece a trabajar el marketing de un cliente ("quiero
       marketing para mi negocio", "empecemos el marketing"), se quiera saber qué
       tal está la marca online, o se pida un análisis de la competencia. Cuándo
       NO usarla: para producir contenido (contenido-pyme) o para el plan
       (plan-marketing-pyme).
       Disparadores: diagnóstico marketing, auditoría de marketing, cuestionario
       marketing, análisis de competencia, qué tal está mi marca, empezar el marketing.
  [EN] 360° SME marketing audit: business, competitors, digital presence and
       positioning, scored by axis with priorities. Entry step of
       marketing-universo with a 3-level master questionnaire and prior research.
       Triggers: marketing audit, marketing questionnaire, competitor analysis.
---

# Diagnóstico Marketing

El primer paso del universo: **saber dónde estamos antes de mover nada.** Sin diagnóstico,
el plan es una apuesta; con él, una decisión. La salida queda escrita en el proyecto y el
siguiente eslabón (`marca-pyme`) la lee sin preguntar de nuevo.

## Principio rector: homenaje antes de preguntar

**El agente nunca pregunta lo que ya es público.** Antes de abrir el cuestionario,
investiga la web, la ficha de Google, las reseñas y las redes del cliente (solo lectura),
y convierte cada pregunta en *confirmar/corregir*: "Veo que destacáis entrega en 24h y
4,8 en reseñas — ¿ese es vuestro diferencial, o algo distinto?". El cliente de una pyme
no inventa redacciones: confirma. Es la diferencia entre 5 minutos de formulario y una
sesión de consultoría que parece mágica.

## Cuándo usarla

- Cliente nuevo: "quiero que me hagas marketing" → esto antes que nada.
- Revisión anual o semestral: ¿seguimos donde pensábamos?
- Antes de decidir invertir en ads o en redes: ¿dónde está el hueco real?

## Cuándo NO usarla

- Solo se quiere audit Instagram o YouTube → usar `ig-audit` / `yt-audit` (globales) directamente.
- Ya existe `marketing/diagnostico.md` del semestre en curso → revisar y actualizar, no repetir.
- Piden contenido, campañas o plan → esos son otros eslabones del pipeline.

## Flujo (en orden, sin saltarse)

### 1. Homenaje previo (silencioso, antes del cuestionario)

Con el nombre y localización del cliente: web, ficha de Google (reseñas: número, media,
temas repetidos), redes activas, directorios del sector. Unas notas de 10 líneas con lo
descubierto — es la munición del cuestionario y el inicio de la sección "presencia digital".
Reglas: solo páginas públicas, nunca iniciar sesión en cuentas del cliente, nunca pedir contraseñas.

### 2. Cuestionario Maestro — `references/cuestionario-maestro.md`

Progresivo, 3 niveles, con el homenaje como materia prima:
- **Nivel 1 — Exprés (5-8 preguntas, 5 min):** cierre de negoción, cliente ideal,
  diferencial (propuesto por el agente desde el homenaje, el cliente confirma), presupuesto
  tiempo+€, zona. Opciones cerradas con ejemplos; "no lo sé" tiene respuesta por defecto.
- **Nivel 2 — Profundo (solo si se quiere marca/campaña completa):** voz de marca,
  prohibiciones, historial de marketing, competencia admirada, el miedo real del negocio.
- **Nivel 3 — Contextual:** cada eslabón posterior añade sus 3-5 preguntas propias
  (campaña: oferta y plazo; voz local: uso del audio). Nunca se re-pregunta lo común: se lee del archivo.

Cada respuesta cae directamente en su archivo (`marketing/diagnostico.md`,
`marketing/marca.md`) — el cuestionario no es un formulario, es la escritura del universo.

### 3. Presencia digital (datos públicos, solo lectura)

- Web: ¿existe? ¿rápida? ¿móvil? ¿explica qué vendéis y cómo contactar?
- Google Business Profile: ficha, reseñas (número, media, si respondéis).
- Redes: canales activos, frecuencia real (últimos 10 posts), engagement aproximado.
- Directorios y reseñas: TripAdvisor/JustEat/el del sector que toque.

Reglas de lectura: solo páginas públicas, nunca iniciar sesión en cuentas de clientes,
nunca pedir contraseñas. Si hay IG/YT activos, delegar la parte de redes en
`ig-audit` y `yt-audit` (globales) y volcar su resumen aquí.

### 4. Competencia (3-5 rivales reales)

Por cada rival: oferta y precios, web y ficha de Google, redes (frecuencia y qué publican),
reseñas (número y media), y **qué hacen mal** (el hueco). Fuentes: búsqueda web normal,
páginas públicas, nunca herramientas de scraping agresivas.

### 5. Posicionamiento y hueco

Una tabla de una página: vosotros vs. rivales en precio, calidad percibida, presencia
digital y servicio. El hueco (lo que el cliente ideal quiere y nadie da) es la semilla
de la marca y de todas las campañas posteriores.

### 6. Informe — `marketing/diagnostico.md`

Estructura fija:
- Resumen ejecutivo (5 líneas, lenguaje de no-técnicos).
- Puntuación por eje (1-10): web, ficha Google, redes, reseñas, marca, diferenciación.
- Las 3 prioridades del semestre (con lo que mueve más dinero arriba).
- Tabla de competencia.
- Hueco detectado.

Cada puntuación con su evidencia (qué se miró y cuándo). El informe se muestra al cliente
en lenguaje claro; si pide versión formal, estructurarla con tono de `informe-seguridad-cliente`.

## Referencias

- **Cuestionario Maestro (3 niveles + homenaje):** `references/cuestionario-maestro.md` — sin el Nivel 1 completo no se continúa.
- Salida de este paso: `marketing/diagnostico.md` (en el proyecto del cliente).
- Siguiente eslabón: `marca-pyme` (lee el diagnóstico).
- Pipeline completo: `skills/meta/orquestador/pipelines/marketing-universo.json`.
