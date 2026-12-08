---
name: stirling-pdf
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de referencia de Stirling-PDF (suite PDF de código abierto, autoalojada):
  manipulación completa de PDF en local — dividir, fusionar, convertir, comprimir,
  OCR, firmar, proteger y editar — sin subir documentos de clientes a servicios en la
  nube. Estado en la asociación: instalado en el equipo (pendiente de arrancar tras
  el reinicio pendiente). Usar para cualquier trabajo con PDF de clientes (fusionar
  facturas, comprimir dossiers, OCR de escaneos). Disparadores: manipular PDF,
  fusionar PDF, comprimir PDF, OCR de documento, PDF en local.
  [EN] Reference sheet for Stirling-PDF (open-source self-hosted PDF suite): split,
  merge, convert, compress, OCR, sign, protect — all local, no cloud. Status:
  installed, startup pending after reboot.
---

# stirling-pdf — PDFs de clientes sin mandarlos a la nube (referencia externa)

## Cómo invocarla

- Dilo: "fusiona estas facturas en un PDF", "comprime este dossier para enviarlo por
  correo", "hazme el OCR de este escaneo", "protege este PDF con contraseña".
- EN: "merge these PDFs", "compress this PDF", "OCR this scan".
- Instalación: instalado en el equipo de la asociación (autoalojado); **arranque
  pendiente tras el reinicio del equipo** — si al invocar no responde, ese es el
  primer sospechoso.

## Qué resuelve

Casi cualquier operación con PDF en local: dividir, fusionar, convertir, comprimir,
OCR, firma, protección y edición — sin que los documentos de clientes salgan de la
oficina. Es la alternativa local honesta a los "PDF online" que suben tus facturas
a un servidor desconocido.

## Cuándo usar y cuándo no

- Usar: TODO trabajo con PDFs de clientes (es la regla de datos del repo: nada
  sensible a la nube si hay alternativa local).
- No usar: generación de documentos estructurados con tarifas (eso es
  `hiopos-presupuesto`, que produce su propio PDF con fórmulas).

## Qué entrega

PDF transformado + registro de la operación realizada.

## Origen y licencia

- Origen: proyecto open source (Stirling-PDF). Ficha de SKILLS_PARA_TODOS;
  documentación de uso local, no redistribución.
- Auditoría: instalación pendiente de verificar tras el reinicio (arrancar,
  comprobar puertos y que no expone nada fuera de la red local).
