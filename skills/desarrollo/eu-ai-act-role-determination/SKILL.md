---
name: eu-ai-act-role-determination
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa eu-ai-act-role-determination-oliver-
  schmidt-prietz: determina el rol de la organización según el Reglamento Europeo de
  IA (proveedor, desplegador, importador, distribuidor o cuasi-proveedor) y evalúa el
  riesgo de cuasi-proveedor del art. 25. Se activa con "determina nuestro rol",
  "¿somos proveedor o desplegador?", "riesgo del art. 25", "ajuste fino (finetuning)".
  Disparadores: rol según el AI Act, proveedor o desplegador, art. 25.
  [EN] Reference sheet for the external EU AI Act role determination skill: provider,
  deployer, importer, distributor or quasi-provider roles and art. 25 risk.
---

# eu-ai-act-role-determination — ¿proveedor o desplegador? (referencia externa)

## Cómo invocarla

- Dilo: "determina nuestro rol según el AI Act", "¿somos proveedores o desplegadores
  de este sistema?", "¿asumimos riesgo de cuasi-proveedor si ajustamos este modelo?".
- EN: "determine our AI Act role", "art. 25 risk".
- Instalación: máquina del agente de trabajo (`~\.agents\skills\eu-ai-act-role-
  determination-oliver-schmidt-prietz`).

## Qué resuelve

El Reglamento asigna OBLIGACIONES según el rol, no según el tamaño. Esta skill
determina cuál es el vuestro (y el del cliente) caso a caso — incluido el truco del
art. 25: ponerle marca blanca a un sistema de terceros puede convertir en proveedor
a quien solo desplegaba.

## Cuándo usar y cuándo no

- Usar: tras la evaluación rápida (`eu-ai-act-quick-assessment`), antes del mapeo de
  obligaciones.
- No usar: como veredicto jurídico — confirma con abogado.

## Qué entrega

Rol determinado con justificación artículo a artículo.

## Origen y licencia

- Origen: oliver-schmidt-prietz; licencia sin declarar — auditar antes de
  redistribuir. Ficha de SKILLS_PARA_TODOS. Auditoría: pendiente.
