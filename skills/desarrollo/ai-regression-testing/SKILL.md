---
name: ai-regression-testing
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa ai-regression-testing (origen: ECC, MIT):
  estrategias de regresión para desarrollo asistido por IA — pruebas de API en modo
  sandbox sin dependencias de base de datos, flujos automatizados de caza de bugs y
  patrones para capturar los puntos ciegos cuando el mismo modelo escribe y revisa el
  código. Usar al añadir cobertura de regresión a código hecho con IA. Disparadores:
  regresión de IA, blind spots, pruebas sandbox, bug-check del agente.
  [EN] Reference sheet for the external ai-regression-testing skill (origin: ECC, MIT):
  regression testing strategies for AI-assisted development — sandbox API tests, bug
  hunt workflows, patterns for AI blind spots. Triggers: AI regression, blind spots,
  sandbox tests, agent bug-check.
---

# ai-regression-testing — cazando los puntos ciegos de la IA (referencia externa)

## Cómo invocarla

- Dilo: "añade cobertura de regresión a este código hecho con IA", "busca los puntos
  ciegos del agente en este módulo", "monta pruebas de API en sandbox sin base de
  datos".
- EN: "add regression coverage for AI-written code", "find the AI blind spots".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\ai-regression-testing`).

## Qué es y qué resuelve

El problema conocido del desarrollo con IA: el mismo modelo escribe y revisa, y se
queda ciego ante sus propios errores. Esta skill aporta estrategias concretas — pruebas
de API en sandbox sin base de datos, flujos de caza de bugs y patrones que fuerzan la
revisión desde fuera del punto ciego.

## Cuándo usar y cuándo no

- Usar: en proyectos donde la IA ha escrito una parte grande del código y hay negocio
  detrás; justo antes de una entrega importante.
- No usar: para sustituir pruebas humanas reales — es una red extra, no la única.

## Qué entrega

Suite de regresión enfocada a los puntos ciegos detectados + lista de suposiciones del
código original que las pruebas ahora vigilan.

## Origen y licencia

- Origen: colección ECC (affaan-m/ECC), licencia MIT. Ficha de SKILLS_PARA_TODOS.
- Auditoría de seguridad: pendiente de revisión completa.
