---
name: hiopos-presupuesto
version: 1.0.0
estado: beta
categoria: herramientas
description: |
  [ES] Genera presupuestos profesionales HIOPOS (Excel con fórmulas + PDF con diseño
  moderno) usando la tarifa canónica del repo HIPOS_FERROL de la asociación. Skill
  propia: nunca inventa precios — todos salen de 02_TARIFA/tarifa-canonica.csv. Usar
  cuando un cliente pida un presupuesto para TPV/HIOPOS, pida calcular un pack (bar,
  restaurante, retail, supermercado, panadería, heladería, peluquería, hotel), diga
  "presupuesto", "¿cuánto costaría?", "¿qué incluirías para [local]?", o quiera añadir
  líneas de instalación, formación, artículos o migración. Disparadores: presupuesto,
  cuánto costaría, pack HIOPOS, tarifa TPV, qué incluirías para.
  [EN] Generates professional HIOPOS quotes (Excel with formulas + modern-styled PDF)
  using the association's canonical tariff from the HIPOS_FERROL repo — never invents
  prices. Triggers: quote, how much would it cost, HIOPOS pack.
---

# hiopos-presupuesto — presupuestos HIOPOS con tarifa canónica

## Cómo invocarla

- Dilo: "hazme un presupuesto HIOPOS para este bar", "¿cuánto costaría para un
  restaurante de 2 puestos?", "¿qué incluirías para esta peluquería?", "añade la línea
  de migración de datos".
- EN: "make a HIOPOS quote", "how much for this pack".
- Requisito: se trabaja DENTRO del repo HIPOS_FERROL (ahí viven la tarifa, las
  plantillas y las herramientas). El agente lo detecta por los disparadores.

## Qué hace

1. Recopila 5 datos del cliente (si faltan, los pide en UN solo mensaje):
   contacto y local+zona · tipo de negocio · nº de puestos y módulos
   (comandero/pantalla cocina/kiosco/reservas/online) · nº de artículos a cargar
   (0 si los entrega el cliente) · instalación estándar sí/no.
2. **Nunca inventa precios**: los toma de `02_TARIFA/tarifa-canonica.csv` (con IVA
   incluido) y de `02_TARIFA/precios-operativos.md` para servicios.
3. Genera con `python tools/generar_presupuesto.py --manifest <fichero>.json`:
   XLSX con fórmulas (software mensual / hardware único / instalación / servicios,
   totales con IVA 21% y panel "Cuota mensual") y HTML→PDF del mismo contenido.
4. Guarda en `04_PRESUPUESTOS/{año}/` y copia a la carpeta compartida de Drive de
   HIOPOS/PRESUPUESTOS&FACTURAS (si la unidad no responde, avisa y entrega solo local).
5. Presenta al cliente el resumen legible y las 3 cifras clave: entrada + cuota
   mensual + instalación.

## Reglas inquebrantables

- **Fuente única de precios**: tarifa-canonica.csv. Cualquier precio nuevo se registra
  ahí (con fuente y fecha) — nunca "en el aire" del chat.
- Validez de 2 meses + leyenda "Tarifa orientativa sujeta a confirmación".
- Si el cliente pide equipos datáfonos (iTOS BP-50/CM35), advertir: precio 0 en
  tarifa, confirmar con la pasarela bancaria antes de firmar.
- Lote de artículos e instalación se presupuestan SIEMPRE (aunque la cantidad sea 0).
- No exponer costes internos de distribuidor en el presupuesto emitido.
- Nunca se sobreescribe un presupuesto ya emitido.

## Comando de demo

- `python tools/generar_presupuesto.py --demo` — presupuesto de prueba con un cliente
  ficticio, para validar el diseño.

## Referencias del repo

- `03_CHECKLISTS/levantamiento.md` — preguntar TODO antes de dar precio
- `02_PLANTILLAS/presupuesto-plantilla.md` — estructura exacta del documento
- `01_CATALOGO/legal-verifactu.md` — línea legal que sale al pie

## Origen

- Skill propia de SKILLS_PARA_TODOS (autoría de la asociación). Los datos y precios
  viven en el repo privado de trabajo HIPOS_FERROL; esta ficha no contiene tarifas
  ni datos de clientes.
