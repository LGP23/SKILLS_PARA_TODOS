---
name: intent-driven-development
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa intent-driven-development (origen: ECC,
  MIT): convierte cambios de producto o de ingeniería ambiguos o de alto impacto en
  criterios de aceptación concretos y verificables, antes o junto a la implementación.
  Usar cuando hay que aclarar una funcionalidad, definir criterios de aceptación o
  hacer que una petición compleja sea comprobable. NO usar para ediciones triviales o
  código de debug. Disparadores: criterios de aceptación, aclarar la funcionalidad,
  definir cuándo estará hecho, cambiar la petición a algo comprobable.
  [EN] Reference sheet for the external intent-driven-development skill (origin: ECC,
  MIT): turn ambiguous or high-impact changes into scoped, verifiable acceptance
  criteria. Triggers: acceptance criteria, clarify the feature, make it testable.
---

# intent-driven-development — de petición vaga a criterios comprobables (referencia externa)

## Cómo invocarla

- Dilo: "define los criterios de aceptación de esta funcionalidad", "¿cuándo podemos
  decir que esto está hecho?", "convierte esta petición del cliente en algo comprobable".
- EN: "define acceptance criteria", "when is this done?".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\intent-driven-development`).

## Qué es y qué resuelve

Toma una petición ambigua ("quiero que la web venda más", "añade pagos") y la baja a
criterios de aceptación concretos y verificables ANTES de escribir código — o en
paralelo. Es la protección contra el proyecto que "está terminado" pero no hace lo que
el cliente imaginaba.

## Cuándo usar y cuándo no

- Usar: en cambios de producto o de datos con impacto (seguridad, migraciones,
  integraciones) y en cualquier funcionalidad que se vaya a entregar a un cliente pyme.
- No usar: en ediciones triviales, código de debug o cuando los criterios ya están
  claros de todos.

## Qué entrega

Lista de criterios de aceptación numerados y comprobables, con los riesgos que cubre
cada uno.

## Origen y licencia

- Origen: colección ECC (affaan-m/ECC), licencia MIT. Ficha de SKILLS_PARA_TODOS.
- Auditoría de seguridad: pendiente de revisión completa.
