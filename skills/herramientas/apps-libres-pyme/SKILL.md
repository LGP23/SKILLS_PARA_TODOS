---
name: apps-libres-pyme
version: 0.2.0
estado: beta
categoria: herramientas
description: |
  [ES] Referencia de HeyPuter/everything: catálogo open source (MIT) de ~40 apps web
       que sustituyen SaaS de pago — hoja de cálculo (Excel), documentos (Word),
       presentaciones (PowerPoint), CRM (Salesforce), facturación (FreshBooks),
       POS (Square), ayuda (Zendesk), fotos (Photoshop), CAD (AutoCAD)…
       Cuándo usarla: proponer alternativas software libre a una pyme, calcular
       ahorro de licencias en una propuesta, buscar base para proyecto propio.
       Disparadores: alternativa open source a Excel, sustituir SaaS de pago,
       software libre para pyme, ahorro de licencias, HeyPuter everything, puter.
       Cuándo NO usarla: si el cliente ya tiene una herramienta decidida y solo
       pide soporte o integración; o para software de escritorio nativo.
  [EN] Reference for HeyPuter/everything: an MIT open-source catalog of ~40 web
       apps that replace paid SaaS (spreadsheets, docs, CRM, invoicing, POS,
       Photoshop, CAD…). Triggers: open-source alternative to Excel, replace
       paid SaaS, license savings, HeyPuter everything.
---

# Apps libres para pyme (HeyPuter/everything)

[ES] El proyecto **Everything** de Puter ("the world's software, rebuilt and
open-sourced") es un monorepo con ~40 aplicaciones web que recrean, desde cero
y con licencia **MIT**, alternativas libres a los SaaS propietarios más pagados
del mundo. Cada app es un paquete Node independiente dentro de `src/`, con demo
pública en `*.puter.com`.

## Cuándo usarla

- Una pyme pregunta por una alternativa libre a un SaaS de pago
  (Microsoft 365, Salesforce, Zendesk, FreshBooks, DocuSign…).
- Preparar una propuesta con ahorro de licencias: comparar lo que paga hoy
  con una app MIT autoalojada.
- Buscar una base de código propia en lugar de empezar de cero.

## Cuándo NO usarla

- Ninguna app está evaluada todavía por el equipo: es **material de estudio**,
  no una solución validada para poner en producción de un cliente sin auditar.
- Software de escritorio nativo (GIMP, LibreOffice ya cubren esos casos maduros).
- El cliente ya tiene herramienta decidida y pide solo integración o soporte.

## Catálogo por categorías

| Categoría | Apps destacadas (alternativa a) |
|---|---|
| Oficina | Spreadsheet (Excel), Documents (Word), Presentation (PowerPoint), Whiteboard (Miro), PDF (Acrobat), Notes (OneNote), Records (Airtable) |
| Colaboración | Meetings (Zoom), Teamchat (Slack), Email (Gmail), Contacts, Calendar, Signatures (DocuSign) |
| Creativas | Photo Studio (Photoshop), Video Studio (Premiere), Vector Studio (Illustrator), Audio/Music Studio, 3D Studio (Maya) |
| Ingeniería | CAD (AutoCAD), Parametric (SolidWorks), Circuits (Altium), Building Design (Revit) |
| Productividad | Tasks (Todoist), Projects (Trello), Wiki (Notion), Time Tracking (Toggl), Surveys (Typeform) |
| Finanzas | Accounting (QuickBooks), Invoicing (FreshBooks), Expenses (Expensify), Cap Table (Carta) |
| Negocio | CRM (Salesforce), Help Desk (Zendesk), Contracts, POS (Square), Inventory, Hiring, Shifts, Legal, Fleet, Property Management |
| Desarrollo | API Client (Postman) |
| Juegos | Chess, Backgammon, Checkers, Solitaire, Sudoku |

## Destacado: CRM de verdad (Twenty)

[ES] La referencia consolidada para CRM de pyme es **Twenty**
(https://github.com/twentyhq/twenty, ~61.6k estrellas, TypeScript/NestJS +
Postgres + Redis, AGPL-3.0): la alternativa open source a Salesforce, con
objetos y vistas como código (SDK `defineObject`), workflows y agentes de IA,
REST + GraphQL, webhooks y servidor MCP nativo por workspace. Mucho más madura
que el CRM de Puter listado arriba.

- **Self-host (gratis):** Docker Compose (Postgres y Redis incluidos), mínimo
  2 GB RAM, instalación en una línea con `packages/twenty-docker/scripts/install.sh`.
  Puntos críticos: `ENCRYPTION_KEY` (si se pierde, se pierden los secrets),
  SSL tras proxy inverso y backups programados con `pg_dump`.
- **Cloud de pago (referencia de mercado):** Pro $9/usuario/mes; Organization
  $39 (roles por campo/fila, SSO). Salesforce Pro ronda $100/usuario/mes.
- **Licencia, con matices:** núcleo AGPL-3.0 (si se modifica y se sirve por
  red, la §13 obliga a publicar la fuente); las apps construidas con su SDK
  están **exentas** de la AGPL (excepción §7, se pueden licenciar como se
  quiera); los ficheros marcados `/* @license Enterprise */` requieren
  suscripción Enterprise — no usarlos en despliegues de cliente.
- **Agent skills oficiales** (instalables con el CLI de skills):
  `npx skills add https://github.com/twentyhq/twenty/tree/agent-skills --list`
  — create-app, develop-app, manage-app, publish-app, use-twenty-mcp.
  Instalarlas cuando surja el primer proyecto de CRM.
- **RGPD:** self-host en VPS europeo = datos del cliente en su servidor.
- Para desplegar: `desarrollo/despliegue-web`.

## Cómo se usa

```bash
# Requisito: Node.js 22.12 o más nuevo
git clone https://github.com/HeyPuter/everything.git
cd everything/src/<nombre-app>     # p. ej. spreadsheet, invoicing, crm
npm install
npm run dev
```

Cada app también tiene demo pública, por ejemplo:

- https://spreadsheet.puter.com/ · https://documents.puter.com/
- https://crm.puter.com/ · https://invoicing.puter.com/
- https://ps.puter.com/ (Photo Studio) · https://cad.puter.com/

## Notas de uso

- Apps jóvenes y sin auditar por nosotros: antes de proponerla a un cliente,
  revisar app a app (funcionalidad, dónde guardan los datos, RGPD, despliegue).
- Algunas demos no están desplegadas aún (Expenses, Property Management,
  Field Service); verificar el enlace antes de enseñarla.
- Licencia MIT (salvo librerías de terceros con su propia licencia).
- Para desplegar una app en producción de cliente, usar la skill
  `desarrollo/despliegue-web`.

## Referencias

- Repositorio: https://github.com/HeyPuter/everything
- README en español: README.es.md dentro del repo
- Licencia MIT · ~8.3k estrellas · ~905 forks · mantenimiento muy activo

## Estado

- Fecha guardado: 2026-11-13 · Solo catálogo leído, apps pendientes de evaluar
- 2026-11-28: añadido Twenty como referencia seria de CRM (v0.2.0) — licencia
  AGPL verificada en el LICENSE del repo, requisitos self-host y agent skills
  oficiales revisados. Apps de HeyPuter siguen pendientes de evaluar.
- Al validar alguna app con un caso real: subir `estado: estable`, versión 1.0.0
