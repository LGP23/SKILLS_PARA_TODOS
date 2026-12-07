---
name: trader-risk
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de referencia de la skill externa trader-risk (pack trader, instalada en
  proyecto): el Gestor de Riesgo — comprueba cada orden propuesta contra tus límites
  antes de que llegue al broker y bloquea todo lo que se pase: valores prohibidos,
  tamaño máximo y mínimo de orden, porcentaje máximo de posición tras la ejecución,
  colchón de efectivo, margen, ventas en corto, opciones y cripto (desactivados salvo
  permiso), órdenes mal formadas, duplicadas y límite diario de órdenes. Imprime PASA o
  BLOQUEA con el motivo de cada orden y guarda los veredictos para que trader-broker
  solo muestre órdenes que pasaron. Usar siempre antes de trader-broker. Disparadores:
  "revisa mis órdenes", "¿es seguro esto?", "control de riesgo", "¿puedo colocar esta?".
  [EN] Reference sheet for the external trader-risk skill (trader pack): checks every
  proposed order against your limits and blocks violations; PASS or BLOCK with reasons.
  Always used before trader-broker.
---

# trader-risk — el portero antes del broker (referencia externa)

## Cómo invocarla

- Dilo: "revisa mis órdenes", "¿puedo colocar esta?", "¿rompe mis reglas?", "hazme el
  control de riesgo antes de nada".
- EN: "check my orders", "risk check", "is this safe".
- Instalación: en la carpeta de skills del proyecto (`.opencode/skills/trader-risk`).

## Qué es y qué resuelve

El portero del pack: valida cada orden propuesta contra TUS límites — valores
prohibidos, tamaños máx/mín, porcentaje máximo de posición, colchón de efectivo,
margin/cortos/opciones/cripto desactivados salvo permiso explícito, malformadas,
duplicadas y límite diario. Cada orden recibe PASA o BLOQUEA con motivo, y los
veredictos quedan guardados.

## Cuándo usar y cuándo no

- Usar: SIEMPRE, inmediatamente antes de cualquier paso de broker. Sin excepción.
- No usar: nunca lo saltes "solo esta vez" — para eso está.

## Qué entrega

Veredicto por orden (PASA/BLOQUEA + motivo) y registro para que solo las órdenes
aprobadas lleguen al broker.

## Origen y licencia

- Origen: pack de trader de terceros instalado localmente; **sin licencia declarada** —
  auditar antes de redistribuir o usar en clientes.
- Auditoría de seguridad: pendiente — es la pieza que más conviene revisar a fondo
  (maneja dinero).
