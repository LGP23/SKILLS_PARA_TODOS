---
name: security-review
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Ficha de referencia de la skill externa security-review (origen: ECC, MIT):
  checklist y patrones de seguridad para usar al añadir autenticación, manejar datos de
  usuario, secretos, endpoints de API o pagos y datos sensibles. Complementa (no
  sustituye) a security-audit. Usar al tocar cualquiera de esas zonas en un proyecto de
  cliente. Disparadores: revisión de seguridad, añadir login, secretos, pagos, API.
  [EN] Reference sheet for the external security-review skill (origin: ECC, MIT):
  security checklist and patterns when adding authentication, handling user input,
  secrets, API endpoints or payment/sensitive features. Triggers: security review,
  adding login, secrets, payments, API.
---

# security-review — checklist de seguridad al construir (referencia externa)

## Cómo invocarla

- Dilo: "revisa la seguridad de este cambio", "voy a añadir login, ¿qué debo cuidar?",
  "revisa cómo manejamos los secretos y los pagos".
- EN: "run a security review", "we're adding auth, review it".
- Instalación: ya está en la máquina global (`~\.config\opencode\skills\security-review`).

## Qué es y qué resuelve

Checklist comprehensive de seguridad con patrones de corrección, pensada para
**mientras se construye**: autenticación, entrada de usuario, secretos, endpoints de
API, pagos y datos sensibles. Es la revisión rápida de cada cambio; la auditoría
profunda de un proyecto entero es otra cosa.

## Cuándo usar y cuándo no

- Usar: en cada cambio que toque autenticación, formularios, ficheros, secretos o
  dinero — y antes de cada entrega a cliente.
- No usar: como auditoría completa de un repo ya construido (para eso, la skill
  `security-audit` de tradingview o una revisión con `auditoria-repo-github`).

## Qué entrega

Lista de comprobaciones pass/fail sobre el cambio, con el patrón recomendado para cada
fallo encontrado (en lenguaje entendible por el cliente).

## Origen y licencia

- Origen: colección ECC (affaan-m/ECC), licencia MIT. Ficha de SKILLS_PARA_TODOS.
- Auditoría de seguridad: pendiente de revisión completa.
