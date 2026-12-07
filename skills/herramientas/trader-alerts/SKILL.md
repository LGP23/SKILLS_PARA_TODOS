---
name: trader-alerts
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de referencia de la skill externa trader-alerts (pack trader, instalada en
  proyecto): avisos de precio que suenan una sola vez — objetivo de precio, stop o
  campanada de apertura del NYSE — con reglas arriba/abajo/stop, movimientos porcentuales
  desde el cierre anterior, horario NYSE con festivos 2026-2027 y cierres anticipados de
  las 13:00, cotizaciones retrasadas gratuitas (Yahoo, Stooq) de un ticker cada vez y
  escritura de trader/prices.json para las demás skills del pack. Disparadores:
  "avísame cuando", "dime si AAPL llega a", "fija un stop", "¿está abierta la bolsa?".
  [EN] Reference sheet for the external trader-alerts skill (trader pack, project-local):
  one-shot price alerts, NYSE hours, free delayed quotes, writes trader/prices.json.
---

# trader-alerts — avisos de precio que no ensucian (referencia externa)

## Cómo invocarla

- Dilo: "avísame cuando AAPL llegue a 250", "fija un stop en mi posición", "¿está
  abierta la bolsa?", "dame los precios antes de dimensionar la orden".
- EN: "alert me when", "set a stop", "is the market open".
- Instalación: en la carpeta de skills del proyecto (`.opencode/skills/trader-alerts`).
  En otro proyecto: copiar la carpeta del pack (ver nota de licencia al final).

## Qué es y qué resuelve

Avisos de precio con reglas (arriba/abajo/stop, % desde cierre) que **suenan una vez**
— sin spam. Conoce el horario del NYSE con festivos de 2026 y 2027 y cierres
anticipados, trae cotizaciones retrasadas gratuitas de un ticker por llamada y deja
los precios en `trader/prices.json` para el resto del pack.

## Cuándo usar y cuándo no

- Usar: seguimiento de valores concretos, stops y objetivos; refresco de precios
  antes de dimensionar o revisar riesgo.
- No usar: para análisis profundo (usa `trader-analyst`) ni para ejecutar órdenes.

## Qué entrega

Alerta puntual al cumplirse la condición + `trader/prices.json` actualizado.

## Origen y licencia

- Origen: pack de trader de terceros instalado localmente en el proyecto; **sin
  licencia declarada** — auditar antes de redistribuir o usar en clientes.
- Auditoría de seguridad: pendiente (verifica qué hace con las claves de API si las
  conectas a un broker).
