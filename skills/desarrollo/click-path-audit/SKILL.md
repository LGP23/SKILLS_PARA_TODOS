---
name: click-path-audit
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa click-path-audit (origen: comunidad):
  traza el recorrido completo de cada botón o punto de contacto de una interfaz a través
  de su secuencia de cambios de estado, para cazar bugs donde las funciones funcionan
  individualmente pero se anulan entre sí, producen un estado final equivocado o dejan
  la interfaz inconsistente. Usar cuando el debugging sistemático no encuentra el bug
  pero los usuarios lo reportan, o tras un refactor grande de estado compartido.
  Disparadores: auditar botones, recorrido de clics, estado inconsistente, los botones
  fallan.
  [EN] Reference sheet for the external click-path-audit skill (origin: community):
  trace every user-facing touchpoint through its full state-change sequence to find
  bugs where functions cancel each other out. Triggers: audit buttons, click paths,
  inconsistent state, broken buttons.
---

# click-path-audit — el recorrido completo de cada botón (referencia externa)

## Cómo invocarla

- Dilo: "audita el recorrido de todos los botones del panel", "los usuarios dicen que
  falla y no encuentro el bug", "revisa el estado de la interfaz tras el refactor".
- EN: "audit the click paths", "trace every button's state sequence".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\click-path-audit`).

## Qué es y qué resuelve

Traza cada punto de contacto usuario-interfaz a través de TODA su cadena de cambios de
estado — lo que hace clic a clic — para cazar el tipo de bug que las pruebas unitarias
no ven: funciones que de por sí funcionan pero se cancelan entre sí, dejan el estado
final equivocado o dejan la interfaz inconsistente (el clásico "el botón se quedó
cargando para siempre").

## Cuándo usar y cuándo no

- Usar: cuando el debugging normal no encuentra nada pero los usuarios siguen
  reportando fallos; y tras refactor grandes que tocan estado compartido (tiendas,
  contexto global).
- No usar: para bugs que ya se han reproducido y aislado — ahí vale la depuración
  directa.

## Qué entrega

Mapa de recorridos con los puntos donde el estado se rompe y lista de correcciones
concretas por botón.

## Origen y licencia

- Origen: comunidad (colección pública de skills). Licencia: verificar la del autor
  antes de cualquier redistribución. Ficha de SKILLS_PARA_TODOS.
- Auditoría de seguridad: pendiente de revisión completa.
