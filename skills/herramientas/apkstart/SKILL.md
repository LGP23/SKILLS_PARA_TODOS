---
name: apkstart
version: 0.1.0
estado: beta
categoria: herramientas
description: |
  [ES] Referencia de ApkStart (RoutineMiku/apkstart): ejecutor de apps Android en
       Windows con runtime QEMU autocontenido — doble clic en un APK y la app corre
       en ventana independiente con icono de escritorio, sin emulador de Android
       Studio. Cuándo usarla: instalar/probar APKs en Windows, "ejecutar apps de
       Android en PC", "abrir un APK", probar una app Android empaquetada. Cuándo
       NO usarla: APKs de origen dudoso (no es antivirus), Linux/FydeOS sin revisar
       rama aparte, entornos que exijan software firmado digitalmente.
  [EN] Reference for ApkStart: Android app runner for Windows with self-contained
       QEMU runtime (double-click an APK, app opens in its own window). Triggers:
       run Android apps on Windows, open an APK, test an APK, Android emulator on
       PC. Not for suspicious APKs or signed-only corporate environments.
---

# ApkStart — ejecutar apps Android en Windows

[ES] Herramienta open source (MIT, JavaScript/Electron) para Windows que instala
y ejecuta APKs **sin emulador de Android Studio**: trae su propio runtime
(QEMU + platform-tools + imagen Android-x86) dentro del instalador. La app Android
corre en una **ventana independiente con icono en el escritorio**, y su ADB usa el
puerto dedicado **5044** (no se pisa con el adb de Android Studio/scrcpy del 5037).

## Auditoría de seguridad (2026-12-06)

Veredicto: **APTO CON LIMITACIONES** · Riesgo global: **BAJO** (repo
`RoutineMiku/apkstart`, MIT, 11,5k⭐, activo). Puntos clave verificados:

- **Una sola dependencia runtime** (`@napi-rs/lzma`); sin dependencias de terceros.
- **Descargas solo de fuentes oficiales**: QEMU (`qemu.weilnetz.de`),
  platform-tools (`developer.android.com`), imágenes (`dl.google.com`), VC++ (`aka.ms`).
- Instalación **sin administrador** (`asInvoker`, per-usuario); el instalador completo
  ya incluye el runtime, luego **no vuelve a descargar nada**.
- Actualizador con **verificación SHA-256** en actualizaciones incrementales,
  protección zip-slip y rollback automático.
- Limitación: el **Setup.exe no está firmado digitalmente** → SmartScreen advertirá;
  la portátil completa (zip ~100MB) solo se protege con HTTPS, sin hash. Verificar el
  SHA-256 contra el Release oficial antes de ejecutar.

## Cuándo usarla

- Instalar o probar un APK en Windows (app de cliente, propia, o en pruebas).
- Ejecutar apps Android en ventana independiente con icono de escritorio.
- Testear empaquetado de apps antes de subirlas a las tiendas.

## Cuándo NO usarla

- APKs de origen desconocido: el emulador **no sustituye a un antivirus**; el APK se
  instala dentro de la VM, pero el riesgo de datos sigue siendo del usuario final.
- Linux/FydeOS: existe target AppImage, pero esta auditoría solo cubrió Windows.
- Entornos que exijan instaladores firmados digitalmente (empresa con política estricta).

## Instalación segura

```bash
# 1) Descargar SOLO desde el Release oficial (no espejos de terceros)
#    https://github.com/RoutineMiku/apkstart/releases
#    - ApkStart-<version>-Setup.exe  → instalador completo (recomendado, offline)
#    - ApkStart-<version>-win64-portable.zip → portable (descarga runtime al 1er uso)

# 2) Verificar hash contra el Release si se descargó en local
powershell -Command "Get-FileHash .\ApkStart-0.6.6-Setup.exe -Algorithm SHA256"

# 3) Ejecutar (SmartScreen mostrará advertencia por falta de firma: es esperado)
```

## Notas de uso

- Requisitos: Windows 10+; para aceleración por hardware (WHPX) hay que activar
  "Plataforma de máquinas virtuales" en Características de Windows (opcional).
- El ADB del runtime corre en **5044**; para conectar con `adb` propio:
  `$env:ANDROID_ADB_SERVER_PORT = 5044` → `adb devices`.
- No hacer `adb connect :5555` manual: salta diálogo de depuración USB de la imagen
  Play Store encima de la ventana de la app.
- Actualizaciones: solo desde su propio GitHub Release / espejo Gitee (mismo repo),
  con hash verificado en los paquetes incrementales.

## Referencias

- Repositorio: https://github.com/RoutineMiku/apkstart
- Releases (instaladores): https://github.com/RoutineMiku/apkstart/releases
- Fuentes de QEMU oficial: https://qemu.weilnetz.de/w64/
- platform-tools de Google: https://developer.android.com/tools/releases/platform-tools
- Licencia MIT · 11.509⭐ · 1.088 forks · ~150 commits activos · auditoría 2026-12-06

## Estado

- Fecha guardado: 2026-12-06 · Pendiente de probar en Windows
- Al probarla con éxito: `estado: estable`, versión 1.0.0
