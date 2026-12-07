---
name: api-design
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa api-design (origen: ECC, MIT): patrones de
  diseño de APIs REST — nombrado de recursos, códigos de estado, paginación, filtrado,
  respuestas de error, versionado y límites de tasa para APIs de producción. Usar al
  diseñar o revisar endpoints, nombres de recursos, códigos de estado o paginación.
  Disparadores: diseñar API, revisar endpoints, paginación, códigos de estado, rate
  limiting.
  [EN] Reference sheet for the external api-design skill (origin: ECC, MIT): REST API
  design patterns — resource naming, status codes, pagination, filtering, error
  responses, versioning, rate limiting. Triggers: design API, review endpoints,
  pagination, status codes, rate limiting.
---

# api-design — diseño de APIs REST (referencia externa)

## Cómo invocarla

- Dilo: "diseña la API del panel", "revisa estos endpoints", "¿está bien el versionado
  y la paginación?".
- EN: "design the API", "review these endpoints", "check pagination and versioning".
- Instalación: ya está en la máquina global (`~\.config\opencode\skills\api-design`).

## Qué es y qué resuelve

Patrones de diseño REST para APIs que aguantan producción: cómo nombrar recursos, qué
código de estado devolver en cada caso, cómo paginar y filtrar sin sorpresas, cómo
escribir errores útiles, cuándo versionar y cómo proteger con límites de tasa.

## Cuándo usar y cuándo no

- Usar: al diseñar el backend de una app clonada (paso `replica-backend` del pack
  replica), al revisar una API existente de cliente o al documentar endpoints.
- No usar: para APIs que no son HTTP/REST (websockets, GraphQL puro) ni como
  sustituto de pruebas reales.

## Qué entrega

Decisiones de diseño justificadas (nombres, códigos, paginación, errores, versionado)
y una lista de correcciones si se revisa una API existente.

## Origen y licencia

- Origen: colección ECC (affaan-m/ECC), licencia MIT. Ficha de SKILLS_PARA_TODOS.
- Auditoría de seguridad: pendiente de revisión completa.
