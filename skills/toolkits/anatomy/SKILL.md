---
name: anatomy
version: 0.1.0
estado: beta
categoria: toolkits
description: |
  [ES] Ficha de referencia de la skill externa anatomy (licencia MIT): construye figuras
  SVG isométricas interactivas y muy detalladas que explican una idea técnica como un
  objeto físico real (un banco de pruebas, un medidor, un mueble de cajones), con
  sombreado de cuatro tonos, orden de pintura correcto, tarjeta enmarcada con título y
  lectura en vivo, y movimiento calmado. Framework-agnostic (TypeScript/JS que escribe
  SVG) y para React/Next.js; también imprime la figura como PDF A4. Usar para
  ilustraciones isométricas, diagramas explicativos para docs, landing pages o
  artículos, estilo "dibujo técnico premium". Disparadores: ilustración isométrica,
  diagrama técnico, figura explicativa, estilo Linear de dibujo técnico.
  [EN] Reference sheet for the external anatomy skill (MIT license): crafted interactive
  isometric SVG figures that explain a technical idea as a physical object; A4 PDF print
  too. Triggers: isometric illustration, technical diagram, explainer figure.
---

# anatomy — diagramas técnicos que parecen objetos reales (referencia externa)

## Cómo invocarla

- Dilo: "dibuja una figura isométrica que explique cómo funciona esto", "ilustración
  técnica para la landing del cliente", "explica el flujo como un dibujo técnico
  interactivo".
- EN: "draw an isometric explainer figure", "technical illustration for the docs".
- Instalación: ya está en la máquina global (`~\.config\opencode\skills\anatomy`),
  junto a su kit (`kit/`) y scripts de render. En la infografía de este repo se usa
  con la variable `KIT_ANATOMY_DIR`.

## Qué es y qué resuelve

Figuras SVG isométricas interactivas con el nivel de una ilustración técnica premium:
piezas sólidas precisas, sombreado en cuatro tonos, orden de pintura correcto, marco
con título y lectura en vivo, y movimiento calmado. Sirve para docs, landings y
artículos — y también se imprime como PDF A4.

## Cuándo usar y cuándo no

- Usar: cuando un cliente pyme necesita ENTENDER visualmente cómo funciona algo (un
  flujo, un sistema, un proceso) — en la web, en documentación o en material
  comercial.
- No usar: para logos ni ilustraciones de mascota (mejor `logo-design` de marketing).

## Qué entrega

SVG interactivo (o PDF A4) listo para incrustar, con animación calmada y lectura en
vivo de datos.

## Origen y licencia

- Origen: skill externa con licencia MIT. Ficha de SKILLS_PARA_TODOS.
- Auditoría de seguridad: pendiente de revisión completa.
