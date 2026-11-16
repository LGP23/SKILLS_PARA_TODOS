---
name: diagnostico-marketing
version: 0.1.0
estado: beta
categoria: marketing
description: |
  [ES] Auditoría 360° del marketing de una pyme: negocio, competencia, presencia
       digital y posicionamiento, con puntuación por ejes y prioridades. Eslabón 1
       del pipeline marketing-universo. Usar cuando se empiece a trabajar el
       marketing de un cliente ("quiero marketing para mi negocio", "empecemos
       el marketing"), se quiera saber qué tal está la marca online, o se pida
       un análisis de la competencia. Cuándo NO usarla: para producir contenido
       (contenido-pyme) o para el plan (plan-marketing-pyme).
       Disparadores: diagnóstico marketing, auditoría de marketing, análisis de
       competencia, qué tal está mi marca, empezar el marketing.
  [EN] 360° SME marketing audit: business, competitors, digital presence and
       positioning, scored by axis with priorities. Pipeline step 1 of
       marketing-universo. Triggers: marketing audit, competitor analysis.
---

# Diagnóstico Marketing

El primer paso del universo: **saber dónde estamos antes de mover nada.** Sin diagnóstico,
el plan es una apuesta; con él, una decisión. La salida queda escrita en el proyecto y el
siguiente eslabón (`marca-pyme`) la lee sin preguntar de nuevo.

## Cuándo usarla

- Cliente nuevo: "quiero que me hagas marketing" → esto antes que nada.
- Revisión anual o semestral: ¿seguimos donde pensábamos?
- Antes de decidir invertir en ads o en redes: ¿dónde está el hueco real?

## Cuándo NO usarla

- Solo se quiere audit Instagram o YouTube → usar `ig-audit` / `yt-audit` (globales) directamente.
- Ya existe `marketing/diagnostico.md` del semestre en curso → revisar y actualizar, no repetir.
- Piden contenido, campañas o plan → esos son otros eslabones del pipeline.

## Flujo (en orden, sin saltarse)

### 1. Descubrimiento del negocio (con el cliente, 15-20 min)

Las preguntas que desbloquean todo:
1. ¿Qué vendéis exactamente y a qué precio?
2. ¿Quién es vuestro cliente ideal y por qué os elige a vosotros?
3. ¿De dónde viene hoy vuestro dinero (boca-oreja, Google, paseo, teléfono)?
4. ¿Cuál es vuestro diferencial en una frase?
5. ¿Cuánto podéis invertir en marketing al mes (tiempo + dinero)?
6. ¿Qué habéis probado antes y por qué lo dejasteis?
7. ¿Qué zona geográfica atendéis?
8. ¿Tenéis fotos/vídeos propios del negocio?

Sin respuestas a 1-4 no hay diagnóstico que valga: el resto son datos públicos.

### 2. Presencia digital (datos públicos, solo lectura)

- Web: ¿existe? ¿rápida? ¿móvil? ¿explica qué vendéis y cómo contactar?
- Google Business Profile: ficha, reseñas (número, media, si respondéis).
- Redes: canales activos, frecuencia real (últimos 10 posts), engagement aproximado.
- Directorios y reseñas: TripAdvisor/JustEat/el del sector que toque.

Reglas de lectura: solo páginas públicas, nunca iniciar sesión en cuentas de clientes,
nunca pedir contraseñas. Si hay IG/YT activos, delegar la parte de redes en
`ig-audit` y `yt-audit` (globales) y volcar su resumen aquí.

### 3. Competencia (3-5 rivales reales)

Por cada rival: oferta y precios, web y ficha de Google, redes (frecuencia y qué publican),
reseñas (número y media), y **qué hacen mal** (el hueco). Fuentes: búsqueda web normal,
páginas públicas, nunca herramientas de scraping agresivas.

### 4. Posicionamiento y hueco

Una tabla de una página: vosotros vs. rivales en precio, calidad percibida, presencia
digital y servicio. El hueco (lo que el cliente ideal quiere y nadie da) es la semilla
de la marca y de todas las campañas posteriores.

### 5. Informe — `marketing/diagnostico.md`

Estructura fija:
- Resumen ejecutivo (5 líneas, lenguaje de no-técnicos).
- Puntuación por eje (1-10): web, ficha Google, redes, reseñas, marca, diferenciación.
- Las 3 prioridades del semestre (con lo que mueve más dinero arriba).
- Tabla de competencia.
- Hueco detectado.

Cada puntuación con su evidencia (qué se miró y cuándo). El informe se muestra al cliente
en lenguaje claro; si pide versión formal, estructurarla con tono de `informe-seguridad-cliente`.

## Referencias

- Salida de este paso: `marketing/diagnostico.md` (en el proyecto del cliente).
- Siguiente eslabón: `marca-pyme` (lee el diagnóstico).
- Pipeline completo: `skills/meta/orquestador/pipelines/marketing-universo.json`.
