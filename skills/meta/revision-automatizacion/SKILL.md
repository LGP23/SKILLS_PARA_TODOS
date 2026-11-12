---
name: revision-automatizacion
version: 0.1.0
estado: beta
categoria: meta
description: |
  [ES] Revisa flujos de automatización, scripts, APIs, GitHub Actions y agentes de IA
       antes de conectarlos a sistemas o datos de clientes: seguridad, trazabilidad,
       reversibilidad. Disparadores: revisar automatización, revisar script antes de
       producción, conectar API a cliente, revisar GitHub Actions.
  [EN] Reviews automation flows, scripts, APIs, GitHub Actions and AI agents before
       wiring them to client systems. Triggers: review automation, review script.
---

# Revisión de automatización

## Objetivo
Garantizar que una automatización sea segura, trazable, reversible y adecuada
para una pyme antes de ponerla en producción.

## Revisa siempre
- Entradas y salidas de datos.
- Permisos de APIs, OAuth, tokens y cuentas conectadas.
- Manejo de errores, reintentos y registros.
- Posibilidad de enviar datos fuera de la organización.
- Cumplimiento del principio de mínimo privilegio.
- Puntos de aprobación humana para acciones irreversibles.
- Copias de seguridad y plan de reversión.

## Prohibido
- Conectar Gmail, Drive, Slack, CRM, pasarelas de pago o bases de datos de producción
  sin autorización explícita.
- Enviar datos personales o confidenciales a servicios externos sin revisión.
- Ejecutar acciones destructivas sin confirmación.

## Entregable
Genera:
1. Diagrama textual del flujo.
2. Riesgos detectados.
3. Permisos mínimos necesarios.
4. Recomendaciones de control y aprobación humana.
5. Plan de prueba en entorno aislado.
