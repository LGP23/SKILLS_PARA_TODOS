---
name: tdd-workflow
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa tdd-workflow (origen: ECC, MIT): flujo de
  desarrollo dirigido por pruebas — escribir primero una prueba que falle, verla fallar,
  implementar el cambio mínimo para pasarla y refactorizar, con objetivo de cobertura
  del 80% en pruebas unitarias, de integración y e2e. Usar al construir funcionalidades
  nuevas, arreglar bugs o cuando se pida escribir pruebas antes del código. Disparadores:
  tdd, pruebas primero, test driven, cobertura de tests, escribe el test primero.
  [EN] Reference sheet for the external tdd-workflow skill (origin: ECC, MIT): test-driven
  development flow — write a failing test first, watch it fail, implement the minimal
  change to green, then refactor; 80%+ coverage. Triggers: tdd, tests first, coverage.
---

# tdd-workflow — pruebas primero (referencia externa)

## Cómo invocarla

- Dilo: "hazlo con TDD", "escribe primero el test que falla", "quiero 80% de cobertura
  en esta funcionalidad".
- EN: "do it TDD-style", "write the failing test first", "80% coverage".
- Instalación: ya está en la máquina global (`~\.config\opencode\skills\tdd-workflow`).

## Qué es y qué resuelve

El ciclo TDD completo con disciplina: prueba que falla → ver el fallo → mínimo código
en verde → refactor. Cubre pruebas unitarias, de integración y e2e, con objetivo de
cobertura del 80% y pruebas que documentan el comportamiento.

## Cuándo usar y cuándo no

- Usar: en funcionalidades nuevas de proyectos de cliente con negocio detrás (pagos,
  cálculos, reglas), y para arreglar un bug dejando el test como defensa.
- No usar: en prototipos desechables ni para UI puramente visual (ahí mejor
  `browser-qa` / `playwright-web-testing`).

## Qué entrega

Código con su batería de pruebas en verde, informe de cobertura y refactor documentado.

## Origen y licencia

- Origen: colección ECC (affaan-m/ECC), licencia MIT. Ficha de SKILLS_PARA_TODOS.
- Auditoría de seguridad: pendiente de revisión completa.
