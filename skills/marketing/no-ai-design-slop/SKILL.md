---
name: no-ai-design-slop
version: 0.1.0
estado: beta
categoria: marketing
description: |
  [ES] Ficha de referencia de la skill externa no-ai-design-slop (origen: comunidad):
  previene y elimina los defectos típicos del diseño generado por IA — defaults
  genéricos, elecciones visuales incoherentes y defectos de interfaz establecidos —
  mientras se crea, revisa o corrige una web o app. Actúa como control de calidad
  pasivo durante cualquier trabajo de UI o como limpieza anti-slop explícita,
  conservando la dirección de arte elegida. Usar cuando una web "parece hecha con
  IA". Disparadores: parece hecha por IA, diseño genérico, limpieza de slop,
  revisión de diseño.
  [EN] Reference sheet for the external no-ai-design-slop skill (community): prevent
  and remove AI-design clichés and generic defaults while creating or reviewing UI.
  Triggers: looks AI-made, generic design, slop cleanup.
---

# no-ai-design-slop — que las webs de clientes no "parezcan de IA" (referencia externa)

## Cómo invocarla

- Dilo: "esta web parece hecha por IA, límpiala", "revisa si hay defaults genéricos",
  "dame una lista de qué quitar antes de enseñárselo al cliente".
- EN: "this looks AI-made, clean it up", "slop audit".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\no-ai-design-slop`).

## Qué resuelve

Detecta y elimina los tics reconocibles del diseño por IA: gradientes morados, sombras
de plástico, iconos mezclados de tres estilos, textos de relleno, tarjetas idénticas
en fila — sin tirar la dirección de arte que SÍ funciona.

## Cuándo usar y cuándo no

- Usar: en la revisión final de cualquier web/app entregada a cliente; combina con
  `web-design-guidelines` y con el filtro `audit-ai-design-slop`.
- No usar: para rediseñar por gusto — quita defectos, no impone otro estilo.

## Qué entrega

Lista de defectos con evidencia + correcciones aplicadas sin cambiar la identidad.

## Origen y licencia

- Origen: comunidad. Licencia: verificar antes de redistribuir. Ficha de
  SKILLS_PARA_TODOS. Auditoría: pendiente.
