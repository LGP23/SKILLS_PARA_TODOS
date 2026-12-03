---
name: auditoria-red-wiretap
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Auditoría de red local para pymes con Wiretap (firewall y monitor de red
       open source, AGPL-3.0): instalación verificada paso a paso (hash SHA256,
       Npcap, UAC, modo demo), lectura de su puntuación de privacidad, detección
       de rastreadores, inventario de dispositivos LAN y alternativas de mayor
       reputación (Portmaster, OpenSnitch, simplewall). Usar cuando haya que
       revisar qué tráfico sale del PC de un cliente, cazar rastreadores o
       inventariar la red local de una pyme.
       Disparadores: auditar red, qué sale de mi PC, rastreadores, puntuación de
       privacidad, Wiretap, dispositivos LAN, monitor de tráfico, tráfico
       sospechoso, firewall de aplicación.
  [EN] Local network audit for SMEs using Wiretap (open-source firewall and
       network monitor): verified step-by-step install (SHA256 hash, Npcap, UAC,
       demo mode), reading its privacy score, tracker detection, LAN device
       inventory and higher-reputation alternatives (Portmaster, OpenSnitch,
       simplewall). Use when reviewing outbound traffic of a client PC, hunting
       trackers or inventorying an SME's local network. Triggers: network audit,
       what leaves my PC, trackers, privacy score, Wiretap, LAN devices,
       traffic monitor, application firewall.
---

# Auditoría de red con Wiretap

[ES] Procedimiento de la asociación para auditar el tráfico de red de un PC de
pyme con **Wiretap** (github.com/aixisstudio/Wiretap), una herramienta open
source que muestra cada conexión saliente, puntúa la privacidad del tráfico e
inventa la red local. Incluye la verificación de seguridad ya realizada y el
camino de instalación seguro.

## Cuándo usarla

- El cliente pregunta "¿qué datos salen de mi PC?" o notó el equipo lento/sospechoso.
- Hay que detectar rastreadores y redes publicitarias en el tráfico de la pyme.
- Se quiere inventariar los dispositivos de la red local (cámaras, TV, móviles…).
- Se prepara una auditoría de seguridad básica de un equipo (junto a `security-audit`).

## Cuándo NO usarla

- Si se necesita bloquear tráfico con reglas firmes → mejor **Portmaster** o
  **simplewall** (más maduros); Wiretap sirve sobre todo para *ver* y detectar.
- Análisis forense profundo de paquetes → **Wireshark** (estándar del sector).
- En servidores Linux de producción → revisar `security-audit` primero.

## Regla de oro

**Verificar antes de instalar.** Todo instalador se descarga de GitHub Releases
oficiales y se contrasta su SHA256 con el publicado. Si el hash no coincide, no
se instala. El detalle completo está en
[references/analisis-wiretap.md](references/analisis-wiretap.md).

## Flujo de 5 pasos (resumen)

1. **Descargar** → solo de `github.com/aixisstudio/Wiretap/releases/latest`.
2. **Verificar** → comparar SHA256 del `.exe` con el publicado en el release.
3. **Npcap** (Windows) → instalar desde `npcap.com` marcando
   *"Install Npcap in WinPcap API-compatible Mode"*.
4. **Instalar Wiretap** → UAC "Sí"; SmartScreen "Más info → Ejecutar de todas
   formas" (firma de prueba hasta que SignPath se resuelva).
5. **Configurar** → desactivar auto-update; dejar todo lo "opt-in" (threat intel,
   webhooks, pairing) apagado al inicio. Probar antes con `WIRETAP_DEMO=1`.

## Qué mirar en el panel

- **Puntuación de privacidad** (0–100): por debajo de 50 → revisar quién la hunde.
- **Rastreadores y redes publicitarias** contactados por proceso.
- **Dispositivos LAN / Hosts externos**: buscar aparatos desconocidos en la WiFi.
- **Alertas** (`UNATTENDED_EXFIL`, escaneos, beaconing): investigar antes de ignorar.

## Alternativas de mayor reputación (si el cliente quiere bloquear, no solo ver)

| Herramienta | ⭐ | Uso principal |
|---|---|---|
| Portmaster | ~14.200 | Firewall de privacidad con blocklists (Win/Linux/mac) |
| OpenSnitch | ~14.400 | Firewall por proceso para Linux |
| simplewall | ~9.400 | Bloqueo por app en Windows (WFP) |
| Wireshark | ~10.500 | Análisis forense de paquetes |

## Referencias

- Análisis de seguridad completo (CVEs, EULA de Npcap, hash, auditoría de código):
  [references/analisis-wiretap.md](references/analisis-wiretap.md)
- Repo oficial: <https://github.com/aixisstudio/Wiretap>
- Releases: <https://github.com/aixisstudio/Wiretap/releases/latest>
- Npcap (Windows): <https://npcap.com/>
