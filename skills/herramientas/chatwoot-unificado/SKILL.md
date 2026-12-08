---
name: chatwoot-unificado
version: 1.0.0
estado: beta
categoria: herramientas
description: |
  [ES] Bandeja de mensajería UNIFICADA de clientes con Chatwoot, autoalojada: reúne
  WhatsApp, Messenger, Instagram DM, Telegram y chat web en una sola bandeja con
  asignación a personas, notas internas y plantillas. Patrón propio de la asociación,
  PROBADO en producción con el cliente LPE Petit Can (proyecto
  app-lepetitcan-chatwoot). Usar para unificar la atención al cliente de una pyme y
  como capa de recepción del pipeline atencion-mensajes. Disparadores: bandeja
  unificada, centralizar WhatsApp e Instagram, atención al cliente unificada,
  chatwoot.
  [EN] Unified customer messaging inbox with self-hosted Chatwoot: WhatsApp, Messenger,
  Instagram DM, Telegram and web chat in one inbox. Own pattern, proven in production
  with the LPE Petit Can client. Triggers: unified inbox, chatwoot.
---

# chatwoot-unificado — todas las conversaciones del cliente en una bandeja

## Cómo invocarla

- Dilo: "unifica el WhatsApp, Instagram y la web del cliente en una bandeja",
  "monta Chatwoot para este negocio", "revisa la bandeja de la semana: qué quedó
  sin responder".
- EN: "unify WhatsApp and Instagram inboxes", "set up Chatwoot".
- Instalación: patrón propio — la referencia es el proyecto
  `app-lepetitcan-chatwoot` de la asociación (integración app LPE Petit Can ↔
  Chatwoot, en producción).

## Qué resuelve

El cliente pyme recibe mensajes por 5 sitios y responde mal en todos. Chatwoot los
une en UNA bandeja: WhatsApp Business, Messenger, Instagram DM, Telegram y el chat
de la web — con asignación a una persona, notas internas, etiquetas y plantillas de
respuesta. La conversación sigue al cliente aunque cambie de canal.

## Cómo se usa en el día a día

1. Configurar los canales del negocio (uno a uno, con sus credenciales oficiales).
2. Reglas de asignación: quién responde qué (dueño, dependiente, gestor).
3. Revisión semanal: conversaciones sin responder, tiempos de primera respuesta.
4. Lo que el agente hace: informes de la bandeja y borradores de respuesta — la
   respuesta al cliente la envía una persona (regla del repo).

## Cuándo usar y cuándo no

- Usar: cualquier cliente pyme con más de 2 canales de mensajería — es la pieza que
  hace posible el pipeline `atencion-mensajes`.
- No usar: negocios de un solo canal sin volumen — añade fricción sin valor.

## Qué entrega

Instancia Chatwoot configurada con los canales del negocio + reglas de asignación +
informe semanal de la bandeja.

## Origen

- Skill propia de SKILLS_PARA_TODOS (patrón verificado en producción con LPE Petit
  Can). La herramienta Chatwoot es open source; esta ficha documenta el patrón de
  integración de la asociación.
