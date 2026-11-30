---
name: emulador-android-pc
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Ficha de emuladores de Android para PC: Androidbox (open source, sin
       anuncios) como recomendación principal, con BlueStacks, Waydroid y el
       emulador de Google comparados. Incluye la auditoría de seguridad de
       Androidbox (dominios, checksums, instalador, licencia MIT) y las
       condiciones de instalación segura.
       Cuándo usarla: cuando alguien pregunte por emular Android en el PC,
       juegue a juegos móviles en escritorio o pida una alternativa a
       BlueStacks/LDPlayer/Nox.
       Disparadores: emulador de Android para PC, alternativa a BlueStacks,
       jugar juegos de Android en el ordenador, Androidbox, Waydroid,
       emulador sin anuncios, correr apps de Android en Windows.
       Cuándo NO usarla: para emular otras consolas (RetroArch, Dolphin),
       para desarrollo Android con Android Studio, o si solo hace falta
       instalar una app puntual (mejor un teléfono o WSA).
  [EN] Reference card for Android emulators on PC: Androidbox (open source,
       ad-free) as the main recommendation, compared with BlueStacks, Waydroid
       and Google's emulator. Includes the Androidbox security audit (domains,
       checksums, installer, MIT license) and safe-install conditions.
       Triggers: Android emulator for PC, BlueStacks alternative, play Android
       games on desktop, Androidbox, Waydroid, ad-free emulator.
---

# Emulador de Android para PC

[ES] Ficha de referencia para elegir e instalar con criterio un emulador de
Android en Windows/Linux. La recomendación principal es **Androidbox**
(proyecto open source auditado el 2026-11-30), con BlueStacks como opción
comercial consolidada y Waydroid como referencia en Linux.

## Cuándo usarla

- Un usuario quiere jugar a juegos de Android en el PC (con teclado/ratón).
- Piden "una alternativa a BlueStacks que no tenga anuncios".
- Hay que recomendar un emulador seguro para un cliente o compañero.
- Dudas sobre si un emulador concreto es de fiar (revisar su ficha abajo).

## Cuándo NO usarla

- Emulación de otras consolas (SNES, PS2, GameCube…) → RetroArch, Dolphin, PCSX2.
- Desarrollo de apps Android → Android Studio (su emulador oficial).
- Solo hace falta abrir una app de móvil una vez → mejor el móvil directamente,
  o scrcpy para espejar el teléfono en el PC (gratis, open source).

## Comparativa rápida

| | Androidbox | BlueStacks | Waydroid | Emulador Google |
|---|---|---|---|---|
| Licencia | MIT (open source) | Propietaria (gratis con anuncios) | GPL-3.0 | Apache-2.0 |
| Anuncios | Ninguno | Sí (promociones) | Ninguno | Ninguno |
| Plataformas | Windows 10/11, Linux | Windows, Mac | **Solo Linux** | Win/Mac/Linux |
| Google Play | Sí (Android 16 y 11) | Sí | No (GMS aparte) | Sí (imágenes playstore) |
| Controles de juego / macros | Sí | Sí | No (sin frontend gaming) | No (herramienta dev) |
| Raíz (root) | No → apps bancarias OK | Variable | Sí | Configurable |
| Madurez | 2 meses, 51 ⭐ | Desde 2011 | Desde 2021, 12.6k ⭐ | Muy maduro |
| Telemetría | Ninguna verificada | Datos de uso anónimos | Ninguna | Google SDK |

**Regla práctica:** en Linux → Waydroid; en Windows buscando comodidad y sin
anuncios → Androidbox; en Windows sin querer complicarse y aceptando anuncios →
BlueStacks oficial; para desarrollar → emulador de Google.

## Auditoría de seguridad de Androidbox (2026-11-30)

Revisión del código fuente completo (160 commits, ~30 módulos Python), no solo
del README.

**Verificado a favor:**

- **Dominios contactados:** solo `dl.google.com` (emulador e imágenes de
  Android), `api.github.com` y `github.com/releases` (actualizaciones),
  `product-details.mozilla.org` / `archive.mozilla.org` /
  `addons.mozilla.org` (Firefox, solo si se pide) y AdGuard DNS (bloqueo de
  anuncios). Ningún dominio propio del autor ni desconocido.
- **Sin telemetría:** no hay código de analíticas, ni cuentas, ni envío de
  datos. Las listas de juegos solo se leen de GitHub.
- **Integridad verificada:** los paquetes de Google se comprueban con su
  SHA-1 publicado y las actualizaciones con el SHA-256 de GitHub; si no
  cuadra, se descartan (`androidbox/updates.py`, `androidbox/installer.py`).
- **Instalador revisado** (`setup.iss`): solo instala archivos, añade a PATH
  y activa la Windows Hypervisor Platform con `dism`. Nada sospechoso.
- **Dependencias:** 6 paquetes mainstream pineados (PySide6, grpcio,
  protobuf, pysdl2, av/FFmpeg). Sin dependencias raras.
- **Licencia MIT** — permite uso, modificación y distribución.

**Riesgos conocidos:**

1. Proyecto muy nuevo (creado 2026-09-29, 51 ⭐, un solo mantenedor).
2. Instalador **sin firmar digitalmente** → Windows muestra SmartScreen
   ("editor desconocido").
3. Actualizaciones automáticas verificadas contra GitHub: si la cuenta del
   autor se comprometiera, controlaría archivo y checksum (riesgo de cadena
   de suministro).
4. Sin SECURITY.md ni avisos de seguridad publicados.
5. Trae plugin Claude Code / servidor MCP **opt-in (apagado por defecto)**:
   solo activarlo si se quiere controlar el emulador desde un agente.

**Veredicto:** aprobado con condiciones — software legítimo y verificable;
el riesgo principal es la inmadurez del proyecto, no la malicia.

## Cómo se usa

> **Principio de casa — homenaje antes de preguntar:** el agente nunca pregunta
> lo que ya es público. Antes de preguntar al usuario, investiga (web, fuentes
> oficiales) y formula cada pregunta como *confirmar/corregir* desde lo
> investigado.

```bash
# 1) Requisitos: Windows 10/11 64-bit con Windows Hypervisor Platform activo
#    (el instalador ofrece activarlo) o Linux con KVM. ~4 GB de disco + 10 GB/instancia.

# 2) Descargar SOLO de la release oficial (nunca espejos ni páginas terceras):
#    https://github.com/Wolklaw/Androidbox/releases/latest
#    (Windows: Androidbox-Setup-<version>.exe — SmartScreen: Más info → Ejecutar igualmente)

# 3) Primera ejecución: "Download and install" (baja el emulador de dl.google.com
#    y verifica sus checksums) → "Start Android".

# 4) Alternativa Linux (Fedora/Ubuntu/SparkOS), desde el código de la release:
git clone https://github.com/Wolklaw/Androidbox.git
cd Androidbox
bash packaging/linux/install.sh --user
```

**Condiciones de uso seguras:**

- Descarga solo de `github.com/Wolklaw/Androidbox/releases` (oficial).
- No instalar APK de fuentes de terceros dentro del emulador → Google Play Store.
- Mantener actualizado; desactivar auto-descarga si se prefiere control manual.
- Si el antivirus avisa: puede ser falso positivo por virtualización, pero
  verificar siempre que la fuente sea la oficial.

## Alternativas según el caso

- **Linux (mejor opción allí):** [Waydroid](https://github.com/waydroid/waydroid)
  — 12.6k ⭐, contenedor ligero, GPL-3.0, sin frontend gaming.
- **Espejar el teléfono real en el PC:** [scrcpy](https://github.com/Genymobile/scrcpy)
  — gratis, open source, sin emulador.
- **Desarrollo:** emulador oficial de Android Studio.
- **BlueStacks si ya se usa:** aceptable si se descarga de
  `bluestacks.com` oficial (auditado 2026-11-30: limpio en VirusTotal, pero
  con recopilación de datos de uso anónimos y promociones integradas).

## Referencias

- Repositorio: https://github.com/Wolklaw/Androidbox (MIT, Python/PySide6)
- Web del proyecto: https://wolklaw.dev/projects/androidbox/
- Waydroid: https://github.com/waydroid/waydroid
- scrcpy: https://github.com/Genymobile/scrcpy
- BlueStacks (oficial): https://www.bluestacks.com

## Estado

- 2026-11-30: creada v0.1.0 tras auditoría de seguridad del código fuente de
  Androidbox (dominios, checksums, instalador, dependencias). Estado beta,
  **pendiente de probar en una instalación real**.
- Al probarlo en una máquina real: documentar la experiencia y subir a
  `estado: estable` v1.0.0 con revisión de otro miembro del equipo.
