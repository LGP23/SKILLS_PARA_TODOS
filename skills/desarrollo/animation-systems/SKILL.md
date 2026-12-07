---
name: animation-systems
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa animation-systems (origen: comunidad):
  principios y guía para diseñar e implementar movimiento de nivel producto (Stripe,
  Linear, Apple, Vercel) — principios de motion, duraciones y easing por defecto,
  coreografía de patrones, interacciones scroll/hover, rendimiento y accesibilidad
  (movimiento reducido). Usar al definir el lenguaje de animación de una web o app de
  cliente. Disparadores: lenguaje de animación, motion design, coreografía de
  transiciones, duraciones y easing.
  [EN] Reference sheet for the external animation-systems skill (community): motion
  principles, default easings/durations, choreography, accessibility for product-grade
  web motion. Triggers: motion language, choreography, easing.
---

# animation-systems — el lenguaje de movimiento del producto (referencia externa)

## Cómo invocarla

- Dilo: "define el lenguaje de animación de esta web", "¿qué duraciones y easing
  usamos como estándar?", "haz que las transiciones se sientan de producto premium".
- EN: "define the motion system", "standardize easings and durations".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\animation-systems`).

## Qué resuelve

Antes de animar nada, decide CÓMO se mueve todo el producto: principios, curvas de
easing canónicas, duraciones por tipo de interacción, coreografía de entradas/salidas
y reglas de accesibilidad — para que cada animación nueva encaje sin pensar dos veces.

## Cuándo usar y cuándo no

- Usar: al empezar un proyecto de cliente con ambición visual; y para sanear webs
  con animaciones caseras inconsistentes.
- No usar: en webs donde el movimiento no aporta (bodegones simples de info).

## Qué entrega

Ficha de sistema de movimiento (tokens de easing/duración + patrones) lista para
aplicar con `gsap`.

## Origen y licencia

- Origen: comunidad. Licencia: verificar antes de redistribuir. Ficha de
  SKILLS_PARA_TODOS. Auditoría: pendiente.
