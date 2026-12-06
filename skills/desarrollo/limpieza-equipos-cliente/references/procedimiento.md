# Procedimiento: limpieza de equipos cliente con BCU

> [ES] Checklist operativo de la asociación. Versión 0.1.0 (2026-11).
> Herramienta: Bulk Crap Uninstaller (BCU) v6.x · open source, Apache-2.0.

## 1. Preparación (antes de ir al cliente o conectar en remoto)

- [ ] Llevar BCU **portable** en el USB de trabajo o instalarlo por winget:
      `winget install Klocman.BulkCrapUninstaller`
- [ ] No llevar nunca instaladores descargados de sitios no oficiales.
      Fuentes válidas: GitHub Releases (`github.com/BCUninstaller/Bulk-Crap-Uninstaller/releases`),
      winget (`Klocman.BulkCrapUninstaller`), `www.bcuninstaller.com`, FossHub.
      **NO usar** `bcuninstaller.org` (no verificable) ni páginas de IObit (bundlers).
- [ ] Pedir al cliente la lista (aunque sea hablada) de los programas que usa:
      facturación, TPV, navegador, correo. Son los intocables.

## 2. Proteger (obligatorio, sin excepciones)

- [ ] Crear **punto de restauración de Windows**:
      ```powershell
      # PowerShell como administrador
      Enable-ComputerRestore -Drive "$env:SystemDrive\"
      Checkpoint-Computer -Description "Limpieza BCU - <nombre cliente>" -RestorePointType MODIFY_SETTINGS
      ```
      (Windows solo permite 1 punto de restauración por tipo cada 24 h; si da
      error por eso, anotarlo en la ficha: el PC ya tiene uno reciente.)
- [ ] Confirmar con el cliente que hay copia de sus datos (no toca BCU los
      datos personales, pero la disciplina es preguntarlo siempre).

## 3. Limpiar (la disciplina)

1. Abrir BCU y esperar el inventario completo.
2. Ordenar por **uso** (última ejecución) o tamaño; empezar por lo obvio
   (barras, utilidades del fabricante, antiguos antivirus, juegos).
3. Desinstalar **uno a uno con el cliente delante**, confirmando cada bloque.
   **PROHIBIDO "Seleccionar todo"** y el desinstalado en masa sin revisar.
4. Cuando BCU pregunte por **restos**:
   - Aceptar solo confianza **"Good", "Very Good" o "Confirmed"**.
   - Ignorar **"Poor", "Doubtful"** y las carpetas de datos del usuario que
     contengan documentos (marcarlas para conservar).
   - Activar la opción de **backup de registro** que BCU ofrece en la
     eliminación de restos.
5. Marcar también: entradas de arranque sobrantes (Autorun) y accesos
   directos muertos. NO tocar tareas programadas de antivirus o TPV.

## 4. Verificar

- [ ] Reiniciar el equipo.
- [ ] Abrir los 2–3 programas críticos del cliente (TPV, navegador, correo).
- [ ] Confirmar que el arranque quedó más rápido y sin ventanas sobrantes.
- [ ] Si algo se rompió: restaurar punto de restauración (Paso 2) o
      reinstalar el programa dañado. No improvisar limpiando más.

## 5. Recoger

- [ ] En visita: **no dejar BCU instalado**. Desinstalar BCU desde BCU
      mismo (se limpia a sí) o usar la versión portable y retirarla.
- [ ] Registrar en la ficha del cliente: fecha, programas quitados,
      restos eliminados, incidencias.

## Falsos positivos de Defender (gestionar sin miedo)

Desde v5.9 los binarios de BCU **no van firmados** y Defender puede marcar
el portable como sospechoso (falsos positivos documentados por el autor,
issues #770 y #774 del repo oficial). Protocolo:

1. Verificar el origen: solo GitHub Releases o winget.
2. Preferir el **setup.exe** (menos FP que el portable .7z) o instalar por winget.
3. Si el AV bloquea y ya verificamos origen: exclusión temporal documentada
   en la ficha del cliente, retirarla al acabar la visita.
4. Nunca desactivar Defender de forma permanente ni en clientes.

## Mantenimiento periódico del PC propio (asociación)

BCU no desinstala nada solo (y no debe hacerlo). Montaje real (PC de la
asociación, 2026-11, BCU 6.3 portable en una carpeta `Tools\BCUninstaller` del PC):

1. **Informe mensual** (tarea programada `Asociacion-BCU-InformeMensual`,
   día 1 de cada mes a las 10:00): ejecuta
   `Tools\BCUninstaller\informe-mensual.ps1`, que escribe en
   `Tools\BCUninstaller\informes\informe-AAAA-MM.txt` el inventario completo
   de programas (claves de registro + apps Store). Solo lectura: no toca nada.
   Nota: no usamos `BCU-console` para esto — se queda esperando entrada en
   contextos no interactivos; el inventario por registro es fiable y cero
   dependencias.
2. **Recordatorio mensual** (tarea `Asociacion-BCU-Recordatorio`, día 1 a las
   10:05): abre la interfaz de BCU para la revisión manual con el mismo
   criterio: punto de restauración → uno a uno → restos "Good" → verificar.
   Ambas tareas tienen `StartWhenAvailable`: si el PC estaba apagado el día 1,
   se ejecutan en el siguiente arranque.
3. Lo que NO se automatiza nunca: desinstalaciones silenciosas programadas.

## Origen y auditoría (2026-11)

- Auditoría de la skill `auditoria-repo-github` sobre
  `BCUninstaller/Bulk-Crap-Uninstaller`: veredicto **APTO CON LIMITACIONES**,
  riesgo BAJO-MEDIO, gestionado con este procedimiento.
  Repo: 22.476 estrellas, Apache-2.0, activo desde 2016, CI limpia
  (acciones fijadas por SHA), sin CVEs conocidos, digests SHA-256 por asset.
- Revo Uninstaller: propietario, sin repo oficial; los repos "Revo Full" /
  "Revo Portable" de GitHub son falsos (cracks, malware). Fuente legítima
  única: `revouninstaller.com`. Descartado como herramienta del servicio.
