---
name: skill-stocktake
version: 0.1.0
estado: beta
categoria: meta
description: |
  [ES] Ficha de referencia de la skill externa skill-stocktake (origen: ECC): audita la
  calidad de las skills y comandos de Claude — modos de escaneo rápido (solo lo
  cambiado) y recuento completo, con evaluación por lotes de subagentes secuenciales.
  Usar para revisar la calidad del propio catálogo de skills. Disparadores: auditar
  skills, revisar calidad de comandos, stocktake de skills.
  [EN] Reference sheet for the external skill-stocktake skill (origin: ECC): audit the
  quality of Claude skills and commands — quick scan and full stocktake modes with
  sequential subagent batch evaluation. Triggers: audit skills, review command quality.
---

# skill-stocktake — auditoría de calidad del propio catálogo (referencia externa)

## Cómo invocarla

- Dilo: "audita la calidad de nuestras skills", "haz un recuento completo del
  catálogo", "escanea las skills que cambian a menudo".
- EN: "run a skill stocktake", "audit skill quality".
- Instalación: ya está en la máquina global
  (`~\.config\opencode\skills\skill-stocktake`).

## Qué es y qué resuelve

Auditoría de calidad sobre las propias skills y comandos — dos modos: escaneo rápido
(únicamente lo cambiado desde la última auditoría) y recuento completo, con evaluación
por lotes usando subagentes secuenciales. Es la herramienta de control de calidad del
pañol mismo.

## Cuándo usar y cuándo no

- Usar: cada pocas semanas sobre este catálogo, y antes de declarar "estable" una
  skill que lleva tiempo en beta.
- No usar: como sustituto del validador de forma (`tests/validar_skills.py`) —
  comprueba calidad de contenido, no forma.

## Qué entrega

Informe por skill con hallazgos de calidad y prioridades de mejora.

## Origen y licencia

- Origen: colección ECC (affaan-m/ECC). Ficha de SKILLS_PARA_TODOS; verificar licencia
  del pack antes de cualquier redistribución del original.
- Auditoría de seguridad: pendiente de revisión completa.
