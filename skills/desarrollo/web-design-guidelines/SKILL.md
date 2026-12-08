---
name: web-design-guidelines
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa web-design-guidelines (origen: comunidad):
  revisa el código de interfaz contra las Web Interface Guidelines — accesibilidad,
  UX, foco de teclado, estados, jerarquía — para auditorías "revisa mi UI", "comprueba
  mi diseño", "revisa mi web contra las buenas prácticas". Usar como revisión formal
  de accesibilidad y usabilidad de una web de cliente. Disparadores: revisa mi UI,
  auditoría de accesibilidad, buenas prácticas de interfaz.
  [EN] Reference sheet for the external web-design-guidelines skill (community): review
  UI code against the Web Interface Guidelines — accessibility, UX, keyboard focus,
  states. Triggers: review my UI, accessibility audit.
---

# web-design-guidelines — la revisión formal de la interfaz (referencia externa)

## Cómo invocarla

- Dilo: "revisa mi interfaz contra las buenas prácticas", "audita la accesibilidad de
  esta web", "comprueba foco de teclado, estados y jerarquía".
- EN: "review my UI against the guidelines", "accessibility audit".
- Instalación: máquina del agente de trabajo (`~\.agents\skills\web-design-guidelines`).

## Qué resuelve

La checklist formal que convierte "la web se ve bien" en "la web CUMPLE": foco de
teclado visible, estados de todos los controles, jerarquía semántica, contraste,
objetivos táctiles, textos de error útiles. Es el complemento técnico de
`browser-qa` (que prueba en vivo) y `design-taste-frontend` (que fija el nivel).

## Cuándo usar y cuándo no

- Usar: en la revisión previa a la entrega de cualquier web de cliente — y siempre
  que un cliente pregunte "¿es accesible?".
- No usar: como sustituto de pruebas con usuarios reales cuando el proyecto lo
  amerita.

## Qué entrega

Informe de cumplimiento por punto con el código concreto a corregir.

## Origen y licencia

- Origen: colección de terceros en `~\.agents\skills`; licencia sin declarar —
  auditar antes de redistribuir. Ficha de SKILLS_PARA_TODOS. Auditoría: pendiente.
