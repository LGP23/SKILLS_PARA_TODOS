# Análisis de seguridad de Wiretap (referencia completa)

> [ES] Anexo técnico de la skill `auditoria-red-wiretap`. Auditoría realizada el
> 2026-12-03 sobre Wiretap **v1.10.0** (release de 2026-12-01). Se lee solo si
> hace falta profundizar: para el flujo normal basta el SKILL.md.
> [EN] Technical annex of the `auditoria-red-wiretap` skill. Audit performed
> 2026-12-03 on Wiretap v1.10.0. Read only when deeper detail is needed.

## 1. Qué es

Firewall de aplicación y monitor de red en tiempo real, open source
**AGPL-3.0**, Python (FastAPI) + React/Electron. Muestra cada conexión saliente
(proceso, destino, geolocalización) y añade detección de exfiltración
correlacionada con la presencia del usuario (`UNATTENDED_EXFIL`).

| Dato | Valor (2026-12-03) |
|---|---|
| Repo | `github.com/aixisstudio/Wiretap` |
| Estrellas / forks | ~950 / ~72 |
| Creado | 2026-10-01 |
| Licencia | AGPL-3.0 |
| Tests | 423 en CI (Ubuntu, macOS, Windows) |
| Versión auditada | v1.10.0 |

## 2. Verificación de integridad (obligatoria antes de instalar)

Publicado en el release v1.10.0:

```
SHA256: bbb9fcb58629b9c44d1ea3a948d7f417924bf2519b905a882bbd67b9371d7bf5
Tamaño: 199.497.248 bytes (Wiretap-Setup-windows.exe)
```

Comprobación en PowerShell:

```powershell
(Get-FileHash .\Wiretap-Setup-windows.exe -Algorithm SHA256).Hash
# Debe coincidir exactamente con el valor publicado en GitHub Releases
```

## 3. Resultado de la auditoría de código (2026-12-03)

| Comprobación | Resultado |
|---|---|
| Código ofuscado, `exec()`/`eval()` | ✅ ninguno |
| `shell=True` en subprocess | ✅ ninguno en todo el backend |
| Backdoors / envío de datos del usuario | ✅ no encontrados |
| Tráfico saliente | ✅ solo a servicios legítimos documentados: `download.db-ip.com` (geo), `threatfox.abuse.ch` / `StevenBlack/hosts` / `openphish.com` (blocklists), AbuseIPDB/OTX/VirusTotal (**opt-in, apagado**) |
| Frontend (Electron) | ✅ solo habla con `127.0.0.1` |
| API | ✅ token por petición + CORS allowlist + solo loopback |
| Dependencias Python (7 paquetes pineados) | ✅ sin CVEs (fastapi 0.165.0, uvicorn 0.54.0, websockets 17.4, pyyaml 6.0.4, psutil 7.2.2, maxminddb 3.3.0, aiofiles 25.1.0) |
| `npm audit` (272 paquetes) | ✅ 0 vulnerabilidades |
| Instalador NSIS (URLs embebidas) | ✅ solo DigiCert (CRL/OCSP) + URL del repo oficial; sin `powershell`/`schtasks`/`cmd.exe`/creación de servicios |
| Firma Authenticode | ⚠️ certificado de prueba ("Snitch [OSS]" — nombre anterior del proyecto); SignPath en trámite → SmartScreen avisa |

### Advisory conocido

- **GHSA-cxcw-m6jp-fxqw** (CVSS 7.5, CWE-400): DoS por agotamiento de memoria
  con IPs spoofed en diccionarios sin tope (`anomaly.py`, `api/main.py`).
  **Corregido en v1.10.0** — la versión auditada ya incluye el fix.

### Límites de la auditoría (honestidad)

- Se revisó el **código fuente dirigido** (red, ejecución dinámica, ofuscación,
  frontend), no las 434 archivos línea por línea.
- No se descompiló el binario; se inspeccionaron sus cadenas y URLs.
- Sin herramienta de CVEs local (pip-audit no disponible); los CVEs se
  consultaron uno a uno contra la GitHub Advisory Database.

## 4. Instalación segura (Windows)

1. Descargar SOLO de `github.com/aixisstudio/Wiretap/releases/latest`.
2. Verificar SHA256 (sección 2). **Si no coincide → no instalar.**
3. Instalar **Npcap** desde `npcap.com/#download`:
   - Marcar ☑ *"Install Npcap in WinPcap API-compatible Mode"* (obligatorio
     para Wiretap/Wireshark).
   - Versión **Free** basta (≤5 equipos; ilimitado si solo se usa con
     Wireshark/Nmap). OEM solo si se redistribuye con producto propio.
   - EULA: licencia, no venta; 5 equipos máx.; sin garantía; ley de Delaware.
4. Ejecutar `Wiretap-Setup-windows.exe`:
   - UAC → **Sí**.
   - SmartScreen → *"Más información → Ejecutar de todas formas"*.
5. Primer arranque: pedirá admin (captura de paquetes). Alternativa sin
   permisos: modo demo `WIRETAP_DEMO=1` (tráfico sintético).

## 5. Post-instalación (checklist)

- [ ] Desactivar auto-update (Ajustes, o `WIRETAP_NO_UPDATE=1`).
- [ ] Mantener threat intel **apagado** (opt-in; si se activa, con API key propia).
- [ ] Mantener webhooks, pairing LAN y DNS firewall apagados hasta necesitarlos.
- [ ] Interfaz en español (Ajustes → Idioma).
- [ ] Revisar puntuación de privacidad y alertas críticas en las primeras 24 h.

## 6. Alternativas comparadas

| Herramienta | ⭐ | Plataforma | Fortaleza |
|---|---|---|---|
| evilsocket/opensnitch | ~14.400 | Linux | Firewall por proceso, maduro |
| safing/portmaster | ~14.200 | Win/Linux/mac | Blocklists de trackers + privacidad |
| wireshark/wireshark | ~10.500 | Todas | Forense de paquetes, estándar |
| henrypp/simplewall | ~9.400 | Windows | Bloqueo por app (WFP), ligero |
| obdev/littlesnitch-linux | ~920 | Linux | Little Snitch oficial (Rust) |
| aixisstudio/Wiretap | ~950 | Todas | Puntuación privacidad + LAN + exfiltración por presencia (único) |

**Conclusión:** Wiretap es el mejor para *ver* (puntuación, rastreadores, LAN);
Portmaster/simplewall para *bloquear* con confianza. Combinables.
