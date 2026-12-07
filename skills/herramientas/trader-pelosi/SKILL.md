---
name: trader-pelosi
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de referencia de la skill externa trader-pelosi (pack trader, instalada en
  proyecto): el Seguidor del Congreso — vigila las operaciones bursátiles que los
  miembros del Congreso de EE. UU. deben revelar bajo la STOCK Act: lee los informes
  públicos (PTR) del Clerk de la Cámara en cuanto se publican, avisa una vez por ficha
  nueva y convierte cada PDF en filas limpias (quién, titular real, valor, ticker,
  compra o venta, strike y vencimiento de opciones, fecha, rango de importe, días
  tardados en revelar). Marca las operaciones en valores que poseas. Los informes del
  Senado cubren una vía manual documentada. Usar con "¿qué compra Pelosi?", "operações
  del Congreso", "avísame cuando Pelosi presente".
  [EN] Reference sheet for the external trader-pelosi skill (trader pack): watches
  STOCK Act congressional trade disclosures, parses PTR PDFs into clean rows, flags
  trades in your holdings. Triggers: what is Pelosi buying, congress trades.
---

# trader-pelosi — lo que compran los congresistas (referencia externa)

## Cómo invocarla

- Dilo: "¿qué ha comprado Pelosi?", "sigue las operaciones del Congreso",
  "avísame cuando Pelosi presente el informe", "¿algún congresista ha comprado X?".
- EN: "what is Pelosi buying", "track congress trades", "alert me when Pelosi files".
- Instalación: en la carpeta de skills del proyecto (`.opencode/skills/trader-pelosi`).

## Qué es y qué resuelve

Lee los informes periódicos de transacciones (PTR) que la STOCK Act obliga a publicar,
en cuanto salen: avisa una vez por ficha nueva y convierte cada PDF en filas limpias y
comparables — quién (y el titular real de la cuenta), valor, ticker, compra/venta,
opciones con strike y vencimiento, rango de importe y los días que tardó en revelarse.
Marca las operaciones que tocan valores que poseas.

## Cuándo usar y cuándo no

- Usar: como fuente de curiosidad de mercado con datos públicos — con perspectiva, no
  como señal de compra.
- No usar: como estrategia — copiar al Congreso no es copiar a un fondo profesional.

## Qué entrega

Avisos por ficha nueva + tabla limpia de operaciones (PDF → filas).

## Origen y licencia

- Origen: pack de trader de terceros instalado localmente; **sin licencia declarada** —
  auditar antes de redistribuir o usar en clientes.
- Auditoría de seguridad: pendiente.
