---
name: reverse-api-engineer
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de referencia de la skill externa reverse-api-engineer (instalada en
  ~\.agents\skills): ingeniería inversa de la API HTTP privada de una web para
  construir un cliente tipado y ejecutable (Python, TypeScript, Go y más) con su CLI.
  Un navegador hace la tarea mientras la skill lee el tráfico real de red; luego un
  modelo escribe el cliente. NO usar cuando la web ya ofrece API oficial o SDK — para
  eso está la API oficial. Disparadores: ingeniería inversa de API, cliente de esta
  web, esta web no tiene API pública.
  [EN] Reference sheet for the external reverse-api-engineer skill (~\.agents\skills):
  reverse-engineer a website's private HTTP API into a typed runnable client. Skip
  when an official API/SDK exists.
---

# reverse-api-engineer — APIs privadas a clientes tipados (referencia externa)

## Cómo invocarla

- Dilo: "necesito datos de esta web y no tiene API pública", "hazme un cliente para
  su API interna", "reconstruye las llamadas que hace esta web".
- EN: "reverse engineer this site's API", "build a client for this website".
- Instalación: máquina del agente de trabajo (`~\.agents\skills\reverse-api-engineer`).

## Qué resuelve

Cuando una plataforma no ofrece API y los datos importan (precios de competencia,
catálogos, seguimiento), la skill observa el tráfico real del navegador durante la
tarea y produce un cliente tipado y reproducible — en vez de scripts frágiles a mano.

## Cuándo usar y cuándo no

- Usar: integraciones de datos para la asociación donde no hay API oficial y los
  términos de uso lo permiten.
- No usar: contra servicios que lo prohíben en sus términos, ni para evadir límites
  de pago — es ingeniería de integración, no burla de contratos.

## Qué entrega

Cliente tipado (varios lenguajes) + CLI + documentación de los endpoints.

## Origen y licencia

- Origen: colección de terceros en `~\.agents\skills`; licencia sin declarar —
  auditar antes de redistribuir. Ficha de SKILLS_PARA_TODOS. Auditoría: pendiente.
