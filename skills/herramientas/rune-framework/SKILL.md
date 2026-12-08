---
name: rune-framework
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de referencia del framework Rune (anomalyco/rune, clon local auditado):
  apps de escritorio NATIVAS en Rust con GPU — sin Electron — donde la app se
  verifica a sí misma: captura de pantalla (--snap), árbol accesible de elementos y
  roles (--tree), reproducción determinista de clics y teclas (--script) y grabación
  de demo (--video). Instalación verificada en el equipo de la asociación: Rust
  1.99.1 (versión exacta que exige el repo), MSVC Build Tools, build release del
  ejemplo hello en ~8m42s, commit upstream fijado. Usar cuando un proyecto pida una
  app de escritorio nativa construida y verificada por el agente. Disparadores: app
  de escritorio nativa, app Rust, sin Electron, app que se verifica a sí misma.
  [EN] Reference sheet for the Rune framework (anomalyco/rune, verified local clone):
  native Rust desktop apps with GPU — no Electron — with self-verification via
  --snap/--tree/--script/--video. Verified install: Rust 1.99.1, MSVC, pinned commit.
  Triggers: native desktop app, Rust app.
---

# rune-framework — apps de escritorio nativas que se verifican solas (referencia externa)

## Cómo invocarla

- Dilo: "hazme una app de escritorio nativa en Rust", "una app de escritorio sin
  Electron", "monta un mini-panel de escritorio con Rune y que el agente la
  verifique solo".
- EN: "native desktop app in Rust", "no Electron desktop app".
- Instalación: clon local ya verificado en la carpeta `RUNE_FRAMEWORK_` del
  escritorio de proyectos de la asociación, con commit upstream fijado (423e7775,
  12-nov-2026) — patrón de arranque en `examples/hello`.

## Qué resuelve

Apps de escritorio nativas (Rust + GPU, sin Electron) con una propiedad que cambia
el flujo del agente: **la app se examina a sí misma**. El agente escribe la
interfaz (funciones `view` en Rust) y verifica su propio trabajo sin humanos en el
bucle:

```text
.\app.exe --snap captura.png    # se mira a sí misma (captura real)
.\app.exe --tree arbol.json     # lee elementos, roles y posiciones
.\app.exe --script test.json    # reproduce clics/teclas de forma determinista
.\app.exe --video demo.mp4      # graba la demo
```

Corrige y repite hasta que el árbol + la captura confirman que la interfaz es la
que debía ser.

## Requisitos de entorno (verificados en nuestro equipo)

- Toolchain Rust exacta que exige el repo (1.99.1 en nuestra instalación).
- MSVC Build Tools en Windows (necesarios para enlazar).
- Primera compilación lenta (el ejemplo hello: ~8m42s en release) — preverla.

## Cuándo usar y cuándo no

- Usar: herramientas de escritorio para la asociación o un cliente donde Electron
  no encaja (peso, consumo) y la verificación automática de UI aporta.
- No usar: si el proyecto exige web multiplataforma (eso es `despliegue-web` +
  Three.js/Tailwind); el build lento penaliza iteraciones de prueba y error.

## Origen y licencia

- Origen: https://github.com/anomalyco/rune — clon local con commit fijado; la
  actualización exige re-auditoría del diff (política de REPOS_TRADING_AUDITADOS
  aplicada a frameworks). Esta ficha documenta, no redistribuye.
- Auditoría: instalación verificada por sesión propia (2026-12-08); revisión
  completa pendiente de registrar en `auditorias/`.
