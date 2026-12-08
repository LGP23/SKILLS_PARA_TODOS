---
name: agent-reach
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de referencia de la skill externa agent-reach (instalada en ~\.agents\skills):
  lectura SOLO-LECTURA de contenido de plataformas — buscar y leer posts, comentarios,
  subtítulos, cotizaciones y ofertas en Xiaohongshu, Bilibili, Twitter/X, Reddit,
  YouTube, GitHub, V2EX, Xueqiu, LinkedIn/Boss直聘 e Instagram. No hace operaciones de
  escritura (nada de publicar, comentar, seguir) y no sustituye al navegador cuando
  las herramientas propias ya resuelven. Usar para investigar lo que se dice de una
  marca o mercado en esas plataformas. Disparadores: lee este post, busca en X,
  subtítulos de YouTube, qué dicen en Reddit.
  [EN] Reference sheet for the external agent-reach skill (~\.agents\skills): read-only
  access to platform content across Xiaohongshu, Bilibili, X, Reddit, YouTube and more;
  never writes. Triggers: read this post, YouTube subtitles.
---

# agent-reach — leer plataformas, nunca escribir (referencia externa)

## Cómo invocarla

- Dilo: "lee este post de X y resume el hilo", "saca los subtítulos de este vídeo de
  YouTube", "qué se dice en Reddit sobre [tema]", "mira las ofertas de LinkedIn para
  [puesto]".
- EN: "read this post", "get the subtitles", "search Reddit".
- Instalación: máquina del agente de trabajo (`~\.agents\skills\agent-reach`).

## Qué resuelve

Acceso de solo lectura a plataformas sin API cómoda: buscar, leer posts y comentarios,
descargar subtítulos y cotizaciones. Sus límites son su virtud: **no publica, no
comenta, no likea, no pide contraseñas** — todo lo de escribir va por las skills de
marketing con flujo humano.

## Cuándo usar y cuándo no

- Usar: investigación de competencia y mercado (estudio de la competencia de
  `diagnostico-marketing`), seguimiento de hilos de clientes.
- No usar: para publicar en nombre del cliente (eso es `contenido-pyme` con
  aprobación humana) ni para platarformas donde basta la búsqueda web normal.

## Qué entrega

Contenido leído y resumido con enlaces, sin alterar nada en las plataformas.

## Origen y licencia

- Origen: colección de terceros en `~\.agents\skills`; licencia sin declarar —
  auditar antes de redistribuir. Ficha de SKILLS_PARA_TODOS. Auditoría: pendiente.
