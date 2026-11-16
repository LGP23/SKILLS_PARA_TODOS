---
name: medicion-ciclo
version: 0.1.0
estado: beta
categoria: marketing
description: |
  [ES] Cierra el ciclo del universo marketing: mide los KPIs del plan contra la
       realidad (objetivos, canales, campañas, redes), produce el informe mensual
       con qué funcionó y qué no, y realimenta el plan y el banco de ideas para
       el mes siguiente. Eslabón 9 del pipeline marketing-universo. Usar una vez
       al mes (o al cerrar una campaña) cuando se pida "¿qué tal va el
       marketing?", "informe del mes", "por qué no funcionó X". Cuándo NO
       usarla: diagnósticos de arranque (diagnostico-marketing) o estrategia
       (plan-marketing-pyme).
       Disparadores: medición marketing, informe mensual, KPIs, ¿qué tal va?,
       análisis de resultados, cierre de campaña.
  [EN] Closes the marketing-universe loop: measures plan KPIs against reality,
       produces the monthly report and feeds back into the plan and idea bank.
       Pipeline step 9. Triggers: marketing measurement, monthly report, KPIs.
---

# Medición Ciclo

Lo que distingue al universo de una caja de herramientas: **el círculo se cierra**.
Medir → aprender → ajustar el plan → producir mejor contenido → volver a medir.
Sin este eslabón, el marketing de pyme es una rueda que gira sin saber hacia dónde.

## Cuándo usarla

- Ritual mensual (fijo en el calendario del plan): "informe del mes".
- Cierre de una campaña (`campanias/<nombre>/resultados.md` ya escrito).
- Mid-semestre: ¿vamos bien hacia los objetivos del plan o hay que corregir?

## Cuándo NO usarla

- Primer encuentro con el cliente → `diagnostico-marketing` (es la foto inicial, no la métrica).
- Discutir el plan completo de nuevo → revisión semestral con `plan-marketing-pyme` vN+1.

## Flujo (en orden, sin saltarse)

### 1. Recoger los datos del mes (fuente por fuente)

- **Objetivos del plan:** estado de cada objetivo (métrica declarada: caja, formulario, ficha…).
- **Campañas:** `campanias/*/resultados.md` — objetivo vs. real, coste por resultado.
- **Redes:** datos públicos del propio cliente (con el usuario presente); si hay
  skills globales, delegar: `ig-audit` (Instagram), `yt-retention` (YouTube), y su
  resumen volcado aquí. Nunca iniciar sesión en cuentas de clientes ni pedir contraseñas.
- **Web/landing:** si hay analítica propia del cliente (GA4/plausible), leerla con él.

Regla honesta: si un dato no se puede conseguir sin credenciales del cliente, se
anota `⚠️ dato pendiente — pedir a <quién> antes del <fecha>`, no se inventa.

### 2. Informe mensual — `marketing/medicion/informe-<aaaa-mm>.md`

Estructura fija (1 página, lenguaje de no-técnicos):
- Objetivos del plan: 🟢 en camino / 🟡 atascado / 🔴 parado, con el número real.
- Qué funcionó (top 3 con dato) y qué no (bottom 2 con dato).
- Dinero: gastado vs. presupuesto del plan, coste por resultado.
- Una decisión obligatoria: **qué se dobla, qué se corta, qué se prueba** (los tres verbos, siempre).

### 3. Realimentar (el círculo)

- `marketing/plan.md`: ajustar objetivos atascados con causa (no con esperanza);
  nueva versión solo si cambia algo estructural — parchear, no reescribir.
- `marketing/banco-ideas.md`: las 3 piezas que funcionaron → repetir formato con
  tema nuevo (el formato ganador es un activo, no casualidad).
- `marketing/calendario.md`: ritmo del mes siguiente ajustado a lo aprendido.
- Si un canal no da señales en 2 meses seguidos con esfuerzo razonable → propuesta
  explícita de sustitución en el plan (nada se mantiene por inercia).

### 4. Acuerdo con el cliente

El informe se presenta en 15 minutos, con las decisiones pedidas de forma explícita
(doblar/cortar/probar). El marketing de pyme se muere por abandono silencioso:
la cita mensual con informe es el antídoto.

## Referencias

- Salidas: `marketing/medicion/informe-<aaaa-mm>.md` + parches en plan/banco/calendario.
- Eslabones: cierra el círculo → `plan-marketing-pyme` / `contenido-pyme` del mes siguiente.
