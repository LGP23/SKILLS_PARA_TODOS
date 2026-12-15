# Plantillas de salida — informe, ciclo y CHANGE

[ES] Los tres formatos que produce esta skill. [EN] The three output templates.

## 1. Informe general de auditoría

```markdown
# Auditoría: <proyecto> — <fecha>

Auditoría: <NN>/100, <banda>, con <top 2 riesgos> como los que corregir primero.

**Bloqueadores** (arreglar antes de entregar/lanzar):
- <hallazgo — fichero:línea>

**Arreglos de alto valor**:
- <hallazgo — fichero:línea>

**Evidencia revisada**: ficheros, comandos, CI, logs revisados.
**Evidencia que falta**: qué cambiaría la confianza si se aportara.
**Siguiente acción**: una acción concreta.
```

Bandas: 0-49 bloqueado · 50-69 arriesgado · 70-84 con reservas · 85-100 fuerte.
Topes: sin rollback / sin auth en datos sensibles / camino crítico sin probar →
tope 84; secretos expuestos o webhooks no idempotentes → tope 69. La puntuación
fuerza prioridad, no pretende certeza matemática: **siempre** se lista la
evidencia revisada.

## 2. Informe de ciclo (bucle de agentes)

```markdown
# Ciclo N — <proyecto> — <fecha>
Perfil: trading | web-pyme

## Validación de propuestas anteriores
| CHANGE | Estado | Horizonte | Veredicto (con datos) |
|---|---|---|---|
| CHANGE-007 | aplicada | V2 (≥30 ops) | validada / en espera (12 ops) / rechazada |

## Estado vs evidencia
- <divergencia o confirmación — fichero:línea>

## Hallazgos
- <severidad CRÍTICA/ALTA/MEDIA/BAJA> — <hallazgo — fichero:línea>

## Observaciones (opinión, no genera propuesta)
- <sin evidencia citable todavía: qué medición haría falta>

## Propuestas nuevas
- CHANGE-008, CHANGE-009 ...
```

## 3. Propuesta de cambio (copiada del contrato del proyecto)

El formato canónico es el de `auditoria/README.md` del proyecto (si existe) —
se respeta ese, no este. Formato base:

```markdown
# CHANGE-NNN: <título>
Estado: propuesta | aceptada | aplicada | rechazada | validada
Fecha: AAAA-MM-DD · Autor: LLM-Auditor (ciclo <n>)

## Evidencia (obligatorio: "validado con datos", nunca opinión)
- fichero:línea / medida / métrica comparada

## Reglas afectadas
- R#/P#/V#/C# de reglas.md (si ninguna: "ninguna")

## Cambio propuesto
- alcance y, sobre todo, QUÉ NO TOCA

## Test que lo valida
- qué prueba falla antes y pasa después

## Rollback
- cómo se deshace

## Horizonte de evaluación
- V1 misma sesión · V2 ≥30 ops / 14 días · V3 ≥30 días + golden set
```
