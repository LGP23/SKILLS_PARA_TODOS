---
name: error-handling
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa error-handling (origen: ECC, MIT):
  patrones de manejo robusto de errores en TypeScript, Python y Go — errores tipados,
  límites de error, reintentos, cortacircuitos (circuit breakers) y mensajes que una
  persona entiende. Usar al diseñar tipos de error, reintentos o mensajes de fallo en
  cualquier proyecto. Disparadores: manejo de errores, errores tipados, reintentos,
  circuit breaker, mensajes de error.
  [EN] Reference sheet for the external error-handling skill (origin: ECC, MIT):
  robust error handling patterns across TypeScript, Python and Go — typed errors,
  error boundaries, retries, circuit breakers, user-facing messages. Triggers: error
  handling, typed errors, retries, circuit breaker, error messages.
---

# error-handling — errores que no rompen el negocio (referencia externa)

## Cómo invocarla

- Dilo: "revisa cómo manejamos los errores", "diseña los tipos de error de la API",
  "añade reintentos al conector de pagos", "los mensajes de error no los entiende el
  cliente".
- EN: "review our error handling", "design typed errors", "add retries".
- Instalación: ya está en la máquina global (`~\.config\opencode\skills\error-handling`).

## Qué es y qué resuelve

Patrones probados para que los fallos se manejen con gracia: errores tipados por
lenguaje, dónde poner los límites de error, cuándo reintentar y cuándo cortar (circuit
breaker), y cómo escribir mensajes que un usuario pyme entienda en vez de ver un stack
trace.

## Cuándo usar y cuándo no

- Usar: en cualquier proyecto con integraciones externas (pagos, correo, APIs de
  terceros) — justo donde las pymes más sufren los fallos silenciosos.
- No usar: como sustituto de tests que verifiquen el manejo (combínalo con
  `tdd-workflow`).

## Qué entrega

Esquema de errores del proyecto (tipos, dónde se capturan, qué se muestra al usuario) y
correcciones aplicadas a los puntos de fallo detectados.

## Origen y licencia

- Origen: colección ECC (affaan-m/ECC), licencia MIT. Ficha de SKILLS_PARA_TODOS.
- Auditoría de seguridad: pendiente de revisión completa.
