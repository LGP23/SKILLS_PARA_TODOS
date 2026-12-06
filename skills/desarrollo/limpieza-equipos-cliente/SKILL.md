---
name: limpieza-equipos-cliente
version: 0.1.0
estado: beta
categoria: desarrollo
description: |
  [ES] Limpia equipos de pymes cliente (bloatware, programas tozuegos, restos de
       desinstalaciones) con Bulk Crap Uninstaller (BCU, open source Apache-2.0)
       siguiendo el procedimiento seguro de la asociación: punto de restauración
       previo, revisión uno a uno con el cliente, restos solo de confianza alta y
       verificación final. Incluye gestión de falsos positivos de Defender y
       automatización mensual para el PC propio. Usar cuando haya que limpiar,
       desinstalar programas en masa o preparar un equipo de cliente.
       Disparadores: limpiar PC, desinstalar programas, bloatware, restos de
       desinstalación, programas tozuegos, BCU, Bulk Crap Uninstaller,
       limpieza de equipos, desinstalador masivo.
  [EN] Clean SME client PCs (bloatware, stubborn programs, uninstall leftovers)
       with Bulk Crap Uninstaller following the association's safe procedure:
       restore point first, one-by-one review with the client, high-confidence
       leftovers only, final verification. Includes Defender false-positive
       handling and monthly self-PC automation. Triggers: clean PC, uninstall
       programs, bloatware, Bulk Crap Uninstaller, bulk uninstaller.
---

# Limpieza de equipos cliente

[ES] Procedimiento estándar de la asociación para dejar un PC de pyme limpio, con
herramienta open source auditada y sin riesgos legales de licencia.

## Cuándo usarla

- Preparar o entregar un equipo nuevo de cliente (quitar bloatware del fabricante).
- Un PC de cliente va lento o lleno de programas que no usa nadie.
- Una desinstalación falló y quedan restos (programas tozuegos, huérfanos).
- Mantenimiento periódico del PC propio de la asociación.

## Cuándo NO usarla

- Si el cliente quiere una herramienta para él solo → recomendar Revo Free
  (doméstico) y cerrar la conversación; BCU nunca se deja al cliente.
- Si el problema no es software (hardware, disco lleno de datos del cliente,
  virus activo) → derivar a `security-audit` o informe técnico propio.
- En servidores del cliente sin ventana de mantenimiento acordada.

## Regla de oro

**El cliente no toca la herramienta. El técnico opera BCU, portable o instalado,
siempre con el cliente delante (presencial o en remoto).**

## Herramienta elegida (y por qué)

**Bulk Crap Uninstaller (BCU)** — `github.com/BCUninstaller/Bulk-Crap-Uninstaller`,
Apache-2.0 (uso comercial libre), auditada en 2026-11: CI limpia, sin CVEs,
publicada en winget por su propio autor. Revo Free se descartó como herramienta
del servicio: sin Forced Uninstall ni lote (solo Pro) y EULA ambiguo para uso
comercial. Revo Free queda solo como recomendación de cortesía doméstica.

```powershell
# Instalación limpia (PC propio o de cliente, canal verificado)
winget install Klocman.BulkCrapUninstaller
```

## Flujo de 5 pasos (resumen)

1. **Instalar** → winget o portable oficial desde GitHub Releases.
2. **Proteger** → punto de restauración de Windows ANTES de tocar nada.
3. **Limpiar** → lista con el cliente, nunca "seleccionar todo"; restos solo
   con confianza "Good" o superior.
4. **Verificar** → reiniciar y abrir los programas críticos del cliente.
5. **Recoger** → BCU se desinstala a sí mismo; en visita, preferir portable
   y no dejar rastro.

El procedimiento completo (checklist imprimible, gestión de falsos positivos de
Defender, automatización mensual del PC propio) está en
[references/procedimiento.md](references/procedimiento.md).

## Referencias

- Repo oficial: <https://github.com/BCUninstaller/Bulk-Crap-Uninstaller>
- Web oficial: <https://www.bcuninstaller.com/> (ojo: `bcuninstaller.org` NO es oficial)
- Auditoría de la skill: ver `references/procedimiento.md`, sección "Origen y auditoría".
