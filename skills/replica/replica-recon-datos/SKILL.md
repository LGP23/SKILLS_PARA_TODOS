---
name: replica-recon-datos
version: 0.1.0
estado: beta
categoria: replica
description: |
  [ES] Eslabón de datos reales del pack Replica: tras el mapa de reconocimiento de
       replica-recon, captura el tráfico de red real del objetivo con rae
       (reverse-api-engineer) y verifica el modelo de datos contra los endpoints,
       payloads y respuestas JSON que la app intercambia de verdad. Produce
       endpoints.md, fixtures.json y recon-datos.md que alimentan a
       replica-architect, replica-backend y replica-test. Aplica a cualquier
       web, app o programa tras consentimiento explícito del usuario.
       Cuándo usarla: después de replica-recon, cuando el clonado necesita la
       capa de datos verificada en lugar de inferida. Disparadores: capturar
       endpoints, datos reales de la app, verificar modelo de datos, fixtures
       reales, recon con datos, rae. Cuándo NO usarla: si el objetivo ya tiene
       API oficial documentada (usarla directamente) o si el usuario no da
       consentimiento para la captura.
  [EN] Replica pack data-layer step: after replica-recon, capture the target's
       real network traffic with rae (reverse-api-engineer) and verify the data
       model against real endpoints, payloads and JSON responses. Outputs
       endpoints.md, fixtures.json and recon-datos.md. Requires explicit user
       consent per target. Triggers: capture endpoints, real app data, verify
       data model, real fixtures, rae.
---

# replica-recon-datos

[ES] El recon clásico infiere el modelo de datos desde lo público. Este eslabón
lo **verifica contra la realidad**: captura el tráfico de red del objetivo con
rae, documenta los endpoints reales y entrega fixtures auténticos para construir
y para los tests deterministas. La diferencia entre clonar "por lo que parece"
y clonar "por lo que se sabe".

## Cuándo usarla

- Después de `replica-recon`, para sustituir el "modelo de datos inferido" por
  el modelo de datos **observado** (rutas, autenticación, paginación, campos).
- Cuando `replica-architect`/`replica-backend` necesitan contratos de API con
  evidencia, no suposiciones.
- Cuando `replica-test` necesita fixtures deterministas sacados de datos reales.
- Investigación de producto propia: entender qué datos ofrece una fuente antes
  de diseñar una app nueva (proyectos de la asociación o de clientes).

## Cuándo NO usarla

- El objetivo tiene **API oficial documentada**: usarla directamente y saltar
  la captura (la capa de datos ya es pública).
- El usuario no da consentimiento en la compuerta: se degrada a "solo recon"
  y se deja nota en el dossier.
- Solo se necesita el mapa de pantallas y flujos (eso lo cubre replica-recon).

## Compuerta de consentimiento (obligatoria, antes de cualquier captura)

[ES] Esta skill trabaja con **cualquier web, app o programa si el usuario lo
necesita**. La decisión es siempre del usuario. Antes de la primera captura de
cada objetivo, el agente pregunta y espera respuesta explícita:

> Vamos a capturar el tráfico de red real de `<objetivo>` con rae.
> Posibles riesgos: puede incumplir los términos de servicio del objetivo y
> sistemas anti-bot pueden bloquear la captura; si aparecieran datos
> personales, su tratamiento queda sujeto a la ley aplicable (RGPD en la UE).
> Usted decide y asume la responsabilidad del uso.

Opciones que se ofrecen:

1. **Aceptar esta sesión** — se captura solo para esta ejecución.
2. **Aceptar para todo el proyecto** — queda registrado en el dossier y no se
   vuelve a preguntar por ese objetivo.
3. **Cancelar** — no se captura nada; la skill continúa en modo degradado
   (solo recon) y anota la decisión.

La respuesta elegida se registra en la cabecera de `replica/recon-datos.md`
(fecha, objetivo, opción elegida). Importante: el consentimiento **desbloquea
el trabajo, no cambia las leyes aplicables** — se informa así y se respeta la
decisión del usuario.

## Flujo de trabajo

[ES] Detalle completo de cada fase en `references/metodologia.md`.

1. **Base del recon** — leer `replica/recon.md` y `replica/features.csv`;
   elegir los flujos clave cuya capa de datos hay que verificar.
2. **Preparar rae** — si no está instalado:
   `uv tool install reverse-api-engineer` (o `pip install`) y, para el agente,
   `npx skills add kalil0321/reverse-api-engineer`. Node 22+ para el modo agent.
3. **Compuerta** — preguntar, registrar la decisión.
4. **Captura** — recorrer los flujos del recon capturando con rae (modo manual
   con el navegador del usuario, o modo agent). Guardar el HAR de cada tanda.
5. **Síntesis** — de cada captura: endpoints, método, autenticación, payloads
   de entrada/salida, paginación y errores. Anonimizar cualquier dato personal
   que aparezca en los fixtures.
6. **Entrega** — escribir las salidas y marcar en `features.csv` qué
   funcionalidades quedan respaldadas por datos reales.

## Salidas

```
replica/endpoints.md     catálogo de endpoints: ruta, método, auth, payloads
replica/fixtures.json    datos reales anonimizados, listos como fixtures
replica/recon-datos.md   recon verificado: qué cambió respecto al inferido
```

Las tres fichas viven en la carpeta `replica/` del proyecto, igual que el resto
del pack, para que el siguiente eslabón las lea sin configuración.

## Handoff a la cadena

- `replica-architect`: recibe `recon-datos.md` → schema SQL respaldado por
  payloads reales en lugar de inferido.
- `replica-backend`: recibe `endpoints.md` → contratos de API con evidencia.
- `replica-test`: recibe `fixtures.json` → tests deterministas con datos reales.
- `replica-diff`: la paridad puede puntuarse también contra comportamiento real.

## Notas de uso

- Si el objetivo bloquea la captura (anti-bot agresivo): parar, no insistir
  con trucos, degradar a solo recon y dejarlo anotado en el dossier.
- El código generado por rae se revisa antes de ejecutar (aviso del propio rae).
- Nunca copiar código, marcas ni contenido del original: se reconstruye
  funcionalidad, clean-room (regla del pack Replica).
- Antes de conectar capturas o integraciones a un sistema de cliente, pasar la
  revisión de `meta/revision-automatizacion`.

## Referencias

- rae (reverse-api-engineer): https://github.com/kalil0321/reverse-api-engineer (MIT)
- Pack Replica: https://github.com/Jakeschincariol/replica-skill (MIT)
- Metodología detallada: `references/metodologia.md` en esta carpeta

## Estado

- Fecha guardado: 2026-11-27 · rae instalado y smoke test superado (run b7bd76791771)
- Smoke test 2026-11-27 sobre deseostudio.es (SPA sin API): instalación,
  compuerta, captura HAR, cliente generado y verificado (HTTP 200 en rutas y
  assets), fichas endpoints.md + fixtures.json + recon-datos.md producidas.
  Coste 0 € con cerebro opencode/big-pickle, sdk: opencode por defecto.
  Lección fijada: validar el dominio con el usuario antes de la captura.
  Pendiente para `estable`: un eslabón validado sobre objetivo con API real
  y un handoff leído por replica-architect en un clonado completo.
