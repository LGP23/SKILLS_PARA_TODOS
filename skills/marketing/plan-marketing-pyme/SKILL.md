---
name: plan-marketing-pyme
version: 0.1.0
estado: beta
categoria: marketing
description: |
  [ES] Plan estratégico de marketing semestral para una pyme: objetivos medibles,
       buyer persona, canales elegidos por donde están los clientes, presupuesto
       realista y calendario. Eslabón 4 del pipeline marketing-universo. Usar
       cuando el cliente pida "un plan de marketing", después del diagnóstico y
       la marca, o cada semestre para revisar el plan con la medición.
       Cuándo NO usarla: para ejecutar una campaña concreta (campania-pyme) o
       para el ritmo semanal de publicaciones (contenido-pyme).
       Disparadores: plan de marketing, estrategia de marketing, plan semestral,
       calendario de marketing, presupuesto de marketing.
  [EN] Semi-annual SME marketing plan: measurable goals, buyer persona, channel
       selection, realistic budget and calendar. Pipeline step 3 of
       marketing-universo. Triggers: marketing plan, strategy, calendar, budget.
---

# Plan Marketing Pyme

Un plan de marketing de pyme no es un PDF de 40 páginas: es **una hoja que se usa cada
semana**. Este eslabón convierte diagnóstico + marca en objetivos, canales, presupuesto
y calendario — con la norma de oro: **todo objetivo medible, todo presupuesto asignado,
nada de canales "porque hay que estar".**

## Cuándo usarla

- Tras `diagnostico-marketing` + `marca-pyme`: el arranque del cliente.
- Revisión semestral: `medicion-ciclo` produce el informe → este eslabón actualiza el plan.
- Cambio de contexto: local nuevo, nuevo servicio, baja de ventas, nueva zona.

## Cuándo NO usarla

- Ejecutar el plan (contenido semanal) → `contenido-pyme`.
- Una campaña concreta con presupuesto → `campania-pyme`.
- Solo se quiere el calendario de publicaciones de una red → `ig-plan` / `yt-plan` (globales).

## Flujo (en orden, sin saltarse)

### 1. Punto de partida

Leer `marketing/diagnostico.md` y `marketing/marca.md`. Si no existen, no hay plan:
volver a los eslabones 1-2. Anotar fecha y versión del plan (v1, v2…).

### 2. Objetivos del semestre (2-4, nunca más)

Formato: **qué + cuánto + cuándo + cómo se mide**. Ejemplos correctos y de pyme:
- "+30 reseñas en Google (de 12 a 42) antes del 30 de junio, midiendo ficha semanal."
- "20 presupuestos entrados por web al mes (hoy 8), midiendo formulario."
- "1.000 €/mes de venta extra en el nuevo servicio, midiendo caja."

Todo objetivo nace de una prioridad del diagnóstico. Si un objetivo no se puede medir
con algo que el cliente ya tiene (caja, formulario, ficha, IG), se redefine hasta que se pueda.

### 3. Buyer persona (1-2, no más)

Del descubrimiento del diagnóstico: quién compra, qué le frena, dónde se informa,
qué le hace decidir. Una persona real descrita en 10 líneas vale más que una demografía de 2 páginas.

### 4. Canales (elegir pocos y hacerlos bien)

Regla: **estar solo donde esté el cliente y poder sostenerlo con el tiempo disponible.**
Por cada candidato (web/SEO, ficha Google, Instagram, YouTube/Shorts, WhatsApp Business,
email, carta local, colaboradores locales): ¿está el cliente ahí? ¿podemos mantener el ritmo?
¿qué gasto mensual exige (tiempo + dinero)? Descartar con criterio explícito lo que no entra.

Cada canal elegido lleva su objetivo asignado y su métrica. Si el canal es Instagram o
YouTube, el ritmo semanal se apoya en `ig-plan` / `yt-plan` (globales).

### 5. Presupuesto (tiempo Y dinero)

Dos columnas honestas por canal: horas/mes del cliente y €/mes. El presupuesto de tiempo
es el que mata los planes de pyme: si el cliente tiene 2 h/semana, el plan no puede exigir 5 posts
de calidad + 2 vídeos. Presupuesto que no se puede sostener → objetivo que no se cumple.

### 6. Calendario semestral — `marketing/calendario.md`

Por meses: hito del semestre (ej. rebajas de enero, feria de mayo), campaña asociada
si procede, contenido base por semana (del que produce `contenido-pyme`). El calendario
es un archivo vivo: cada eslabón posterior lo actualiza.

### 7. Consolidar — `marketing/plan.md`

Documento de 2 páginas máximo: objetivos, personas, canales con presupuesto, KPIs,
riesgos (qué pasa si se para de publicar 1 mes). El plan se muestra al cliente en
lenguaje claro y se firma como compromiso de ambos lados (el cliente pone el tiempo).

## Referencias

- Plantilla completa: `references/estructura-plan.md`.
- Salidas: `marketing/plan.md` + `marketing/calendario.md`.
- Eslabones: `marca-pyme` ← aquí → `campania-pyme` / `contenido-pyme`.
