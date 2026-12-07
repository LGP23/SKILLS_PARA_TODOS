---
name: product-lens
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa product-lens (origen: ECC, MIT): valida el
  "por qué" de un producto antes de construirlo con cuatro diagnósticos — un diagnóstico
  de producto estilo YC que produce PRODUCT-BRIEF.md con recomendación de seguir o no,
  una revisión de señales de encaje con el mercado, una auditoría del recorrido del
  usuario midiendo el tiempo hasta el valor, y priorización de funcionalidades con ICE.
  Usar para presionar una idea antes de invertir, elegir entre funcionalidades o
  convertir una idea vaga en un brief real. Disparadores: validar producto, product
  brief, priorizar funcionalidades, ¿vale la pena esta idea?.
  [EN] Reference sheet for the external product-lens skill (origin: ECC, MIT): four
  product diagnostics — YC-style diagnostic with PRODUCT-BRIEF.md, PMF signals review,
  user-journey time-to-value audit and ICE prioritization. Triggers: validate product,
  product brief, prioritize features.
---

# product-lens — validar el "por qué" de un producto (referencia externa)

## Cómo invocarla

- Dilo: "valida esta idea de producto antes de construirla", "hazme el product brief",
  "¿qué funcionalidad hago primero?", "mide el tiempo hasta el valor del usuario".
- EN: "validate this product idea", "create a product brief", "prioritize features".
- Instalación: ya está en la máquina global (`~\.config\opencode\skills\product-lens`).

## Qué es y qué resuelve

Cuatro diagnósticos que presionan una idea ANTES de gastar en ella: el brief estilo YC
(con recomendación de go / no-go), las señales de encaje producto-mercado, el recorrido
del usuario medido por tiempo hasta el valor, y la priorización ICE de funcionalidades.
Evita construir lo que nadie pedirá.

## Cuándo usar y cuándo no

- Usar: cuando un cliente pyme trae una idea de app/web y hay que decidir si y por dónde
  empezar; antes de pasar al pack replica.
- No usar: cuando el producto ya existe y solo hay que mantenerlo o mejorar lo técnico.

## Qué entrega

PRODUCT-BRIEF.md con recomendación, puntuaciones de señales de encaje, mapa de
tiempo-hasta-valor y ranking ICE de funcionalidades.

## Origen y licencia

- Origen: colección ECC (affaan-m/ECC), licencia MIT. Ficha de SKILLS_PARA_TODOS.
- Auditoría de seguridad: pendiente de revisión completa.
