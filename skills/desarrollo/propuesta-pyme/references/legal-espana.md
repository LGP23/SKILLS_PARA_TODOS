# Mapa legal España — verificación en vivo

El mapa normativo del proyecto del cliente. REGLA GENERAL: cada línea del mapa de obligaciones lleva [norma] + [fuente oficial consultada] + [fecha de verificación] + [obligación|recomendación]. Si no se pudo verificar ahora: `⚠️ verificar en [fuente]`. Doble fuente antes de afirmar una cuantía o plazo.

## El árbol de decisiones

```
¿El entregable es una web o app pública?
├─ SÍ → LSSI-CE (Ley 34/2002):
│        · art. 10 — aviso legal (titular, NIF, domicilio, contacto) — OBLIGACIÓN
│        · art. 22 — cookies: consentimiento salvo estrictas — OBLIGACIÓN
│          → criterio: guía de cookies de la AEPD (actualizada)
├─ ¿Vende online o contrata por la web?
│  └─ SÍ → TRLGDCU (RDL 1/2007): condiciones de compra,
│          desistimiento 14 días, garantías — OBLIGACIÓN
│        + ¿cobra con tarjeta? → PCI-DSS (SAQ-A típico) — según pasarela
├─ ¿Trata datos personales (formularios, clientes, empleados)?
│  └─ SÍ → RGPD (UE 2016/679) + LOPDGDD (LO 3/2018):
│          · responsable = EL CLIENTE; encargado = quien trata por él
│            → CONTRATO DE ENCARGO art. 28 por escrito — OBLIGACIÓN
│          · deber de información arts. 13/14 — OBLIGACIÓN
│            → generar con privacy-notice-generator (cubre España, .docx)
│          · minimización, plazos conservación, art. 30 registro si >250
│            empleados o tratamiento de riesgo — OBLIGACIÓN/según caso
│          · datos sensibles o perfilado masivo → EIPD art. 35 — OBLIGACIÓN
├─ ¿El entregable usa IA (chatbot, generación de contenido, recomendador)?
│  └─ SÍ → Reglamento (UE) 2024/1689 (AI Act):
│          1. eu-ai-act-quick-assessment — ¿aplica y en qué nivel?
│          2. eu-ai-act-role-determination — proveedor / implantador / usuario
│             (¡art. 25: reintegrar/wrapper puede convertir en proveedor!)
│          3. eu-ai-act-transparency-assessor — art. 50: identificarse como IA,
│             etiquetar contenido sintético (fotos IA en la web cuentan)
│          4. eu-ai-act-obligations-mapper — matriz de obligaciones del rol
│          Autoridad española de referencia: AESIA (A Coruña)
│          OBLIGACIÓN (transparencia) / verificación por caso
├─ ¿Tamaño y sector del cliente?
│  └─ nis2-navigator (directiva UE 2022/2555 — perfil España):
│      · sector esencial + mediana/grande → probable NIS2 — OBLIGACIÓN
│      · pyme pequeña fuera de sectores esenciales → normalmente FUERA
│        (decirlo también: no asustar)
├─ ¿Cliente público o contratista de la administración?
│  └─ SÍ → ENS (RD 311/2022) + accesibilidad RD 942/2022 (WCAG 2.1 AA,
│          EN 301 549) — OBLIGACIÓN
│  └─ Pyme privada sin contrato público → accesibilidad WCAG 2.1 AA
│          = RECOMENDACIÓN (obligatoria solo por tamaño/sector — verificar
│          la Ley 11/2023 en su redacción vigente)
├─ ¿Cámaras o videovigilancia en el proyecto?
│  └─ SÍ → skill vision-pymes (checklist AEPD completa)
├─ Marca: logos, fuentes, fotos
│  └─ LPI (RD 1/1996) + licencias de terceros verificadas — OBLIGACIÓN
│      (fuentes OFL, stock con licencia comercial, IA → etiquetar art. 50)
└─ SIEMPRE (obligación del propio proyecto):
   · security-audit (Cloudflare, 6 fases) sobre el código
   · factura y presupuesto con IVA vigente → AEAT (verificar tipo en vivo)
   · agentes digitalizadores / bonos → acelerapyme.gob.es/kit-digital
```

## Flujos de verificación (cómo comprobar en vivo)

| Fuente | Qué dar | Si falla la lectura simple |
|---|---|---|
| `www.boe.es` | Texto consolidado de cada ley (LSSI: BOE-A-2002-13758) | Reintentar con URL de consolidada |
| `aepd.es` | Guías (cookies, textos web), FacilitaRGPD | Suele bloquear fetch simple → usar `agent-reach` web o browser tools |
| `acelerapyme.gob.es/kit-digital` | Cuantías del bono por segmento, categorías, convocatorias vigentes | Buscar "kit digital acelerapyme [año]" |
| `sede.agenciatributaria.gob.es` | Tipo de IVA, modelos, calendario del contribuyente del año | Buscar "calendario del contribuyente [año] AEAT" |
| `eur-lex.europa.eu` | AI Act (UE 2024/1689), directiva NIS2 | Directo |
| `aesia.es` | Autoridad española de supervisión de IA | Directo |
| `incibe.es` / INCIBE-CERT | Guías de ciberseguridad pyme, kit de respuesta | Directo |

## Reglas de redacción del mapa

- Una línea por obligación. Formato: `[obligación] — [norma, artículo] — [fuente + fecha] — [OBLIGACIÓN|RECOMENDACIÓN]`.
- La sección de "marco legal aplicable" de la propuesta es ESTE mapa, traducido a lenguaje llano.
- Nada de citas de memoria: si hoy no se verificó, hoy lleva ⚠️.
