---
name: verification-loop
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa verification-loop (origen: ECC, MIT):
  verificación en seis fases del trabajo de una sesión — build, comprobación de tipos,
  lint, pruebas con cobertura, rastreo de patrones sensibles y revisión del diff — con
  informe final PASS/FAIL. Usar al terminar una funcionalidad o refactor, antes de
  crear un PR, o cuando los candados de calidad deben pasar. Disparadores: verificar el
  trabajo, verificación completa, informe de verificación, antes del PR.
  [EN] Reference sheet for the external verification-loop skill (origin: ECC, MIT):
  six-phase verification of a session's work — build, type check, lint, tests with
  coverage, security grep, diff review — ending in a PASS/FAIL report. Triggers:
  verify the work, full verification, verification report, before PR.
---

# verification-loop — verificación en seis fases (referencia externa)

## Cómo invocarla

- Dilo: "verifica todo lo de esta sesión", "dame el informe de verificación", "antes de
  abrir el PR, verifica build, tipos, lint y tests".
- EN: "run the verification loop", "produce the verification report".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\verification-loop`).

## Qué es y qué resuelve

Una pasada estructurada en seis fases sobre el trabajo hecho: que compile, que los
tipos cuadren, que el lint esté limpio, que las pruebas pasen con cobertura, que no
haya patrones sensibles y que el diff sea lo que se prometía. Sale un informe
PASS/FAIL — lo mismo que exige este repo en su CI, aplicado al trabajo local.

## Cuándo usar y cuándo no

- Usar: antes de cada PR en este repo y en los proyectos de cliente; especialmente
  cuando el mismo agente ha escrito Y revisado el código (punto ciego conocido).
- No usar: como sustituto del CI del repo — es la pasada previa, no la última palabra.

## Qué entrega

Informe de verificación PASS/FAIL fase por fase, con lo que falla y qué corregir.

## Origen y licencia

- Origen: colección ECC (affaan-m/ECC), licencia MIT. Ficha de SKILLS_PARA_TODOS.
- Auditoría de seguridad: pendiente de revisión completa.
