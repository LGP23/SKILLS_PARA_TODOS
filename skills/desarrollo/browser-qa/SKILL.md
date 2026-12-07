---
name: browser-qa
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa browser-qa (origen: ECC, MIT): verificación
  automática de una web desplegada con un navegador — errores de consola, Core Web Vitals,
  formularios y flujos de acceso, comparación visual en tres tamaños de pantalla y auditoría
  de accesibilidad con veredicto final SHIP / NO PUBLICAR. Usar cuando un cliente pide
  "revisa que la web funciona", antes de dar por terminado un despliegue o al revisar un
  cambio de front. Disparadores: QA de web, revisar web desplegada, errores de consola,
  accesibilidad, veredicto de publicación.
  [EN] Reference sheet for the external browser-qa skill (origin: ECC, MIT): automated QA of
  a deployed site in a real browser — console errors, Core Web Vitals, forms and auth flows,
  visual comparison across three breakpoints and an axe accessibility audit ending in a
  SHIP / DO-NOT-SHIP verdict. Triggers: site QA, deployed web review, console errors,
  accessibility, ship verdict.
---

# browser-qa — QA de webs desplegadas (referencia externa)

## Cómo invocarla

- Dilo en el proyecto: "haz un QA de la web desplegada", "revisa que el formulario y el
  login funcionan", "¿puedo publicar esto? revisa accesibilidad y rendimiento".
- EN: "run a browser QA on the deployed site", "check accessibility before shipping".
- Instalación: ya está en la máquina global (`~\.config\opencode\skills\browser-qa`) —
  el agente la carga solo cuando la tarea encaja. En otro equipo: instalar la colección
  de origen o copiar la carpeta de la skill.

## Qué es y qué resuelve

Verificación post-despliegue de una web con un navegador real, en cuatro comprobaciones:
errores de consola y Core Web Vitals; interacción con formularios y flujos de acceso;
comparación visual en móvil, tablet y escritorio; y auditoría de accesibilidad con axe.
Termina con un veredicto claro: SHIP (publicar) o DO-NOT-SHIP (no publicar) y por qué.

## Cuándo usar y cuándo no

- Usar: tras cada despliegue, antes de avisar al cliente, y al revisar un PR de front.
- No usar: para probar código que aún no está en producción (usa `playwright-web-testing`
  para pruebas e2e de desarrollo) ni para proyectos sin navegador (APIs).

## Qué entrega

Un informe de QA con el veredicto y la lista priorizada de defectos, con capturas de
pantalla como evidencia en tres anchos de pantalla.

## Origen y licencia

- Origen: colección ECC (affaan-m/ECC), licencia MIT. Esta ficha es de SKILLS_PARA_TODOS:
  documenta la skill, no redistribuye su código.
- Auditoría de seguridad: pendiente de revisión completa (revisada por encima al montar
  el catálogo, sin hallazgos).
