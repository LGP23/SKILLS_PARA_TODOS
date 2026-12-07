# Auditoría de repositorio — QuantConnect/Lean

**Fecha:** 2026-12-08 · **Método:** clon shallow a carpeta temporal
`%TEMP%\opencode\auditoria-lean`, revisión estática, sin ejecutar código, tests,
scripts ni instaladores. Grep de señales de riesgo + lectura de README, Dockerfiles,
scripts de arranque, `.github/workflows/`, `config.json` y manifests de dependencias.
**Finalidad prevista:** clonar para uso local como **motor de backtesting de referencia**
(pymes, asociación Galicia Bot). Instalación en máquina de cliente solo decisión posterior.
**Revisión basada en:** `master` @ `0ab297a8e6fe1f5468a13e4d4a4d4c7a47cd01f9`
("Add the 24X National, Texas Stock and MX2 Options exchanges", 2026-12-07). Repositorio
muy activo (último commit el día anterior a la auditoría). ~6.555 archivos en el clon.
**Licencia:** Apache-2.0 (verificada en `LICENSE`), completa y sin cláusulas añadidas.

## Veredicto: APTO · Riesgo global: BAJO

Motor de trading algorítmico open source maduro (23K+ estrellas, desarrollo corporativo
de QuantConnect, actividad diaria). **Sin hallazgos críticos ni de riesgo alto.** No se
detectó telemetría oculta, ofuscación, credenciales hardcodeadas, persistencia ni
comunicación con dominios no documentados. Todos los endpoints externos en el código
corresponden a APIs de datos y brokers legítimas y documentadas (quantconnect.com,
binance, coinbase, interactive brokers, tradier, kraken, fred, CME, ICE, etc.). Las
observaciones MEDIO son de **supply-chain en la vía Docker recomendada** y de **alcance
de uso** (live trading vs. backtesting), no de código malicioso.

## Hallazgos (por gravedad)

### MEDIO

1. **La instalación oficial recomendada va por Docker con imágenes opacas de Docker Hub.**
   `Dockerfile` hereda de `FROM quantconnect/lean:foundation` (sin tag de versión), y el
   `DockerfileLeanFoundation` (18 KB, no revisable línea a línea en imagen publicada)
   descarga y compila binarios y paquetes de `cdn.quantconnect.com`: Miniconda, JDK 17 de
   Oracle, `pyrb-master-250054e.zip`, `ssm-master-646e188.zip`, `uni2ts`, `chronos`,
   `foundation.zip` (fuentes), `pandas_ta` e **instalador de IB Gateway** (`.sh`). También
   `wget https://aka.ms/getvsdbgsh | /bin/sh` (depurador de Microsoft, desde dominio
   oficial pero ejecutado sin verificación de hash). Todo está fijado por versión o hash
   de commit y procede del CDN de QuantConnect o de Microsoft/Oracle, pero **sin
   verificación de checksums** y con base de imagen sin tag: el contenido de la imagen
   `foundation` no es auditable desde este clon. → Uso local recomendado: **compilar sin
   Docker** (`dotnet build QuantConnect.Lean.sln`, pasos abajo) o construir la foundation
   a partir del Dockerfile del repo en vez de confiar en la publicada.

2. **Superficie de live trading real.** El repo integra ~40 brokers reales y el motor
   carga las claves de API/secret desde `Launcher/config.json` en texto plano. Para la
   finalidad de backtesting esto es irrelevante (los handlers por defecto son
   `BacktestingTransactionHandler` y `BacktestingResultHandler`, sin red hacia brokers),
   pero cualquier activación de live trading en una máquina de cliente expondría claves
   reales. → **Regla para la asociación: solo backtesting**; nunca configurar claves de
   broker en `config.json` en entornos de cliente.

3. **Endpoint de datos live en claro:** `live-data-url` por defecto es
   `ws://www.quantconnect.com/api/v2/live/data/` (**ws://, sin TLS**). Solo se usa con el
   handler de datos live en la nube; para backtesting no se contacta. Riesgo nulo en uso
   local, pero si alguna vez se usa el modo live vía este endpoint, las credenciales
   viajarían sin cifrar. → Cambiar a `wss://` si se usara (no previsto).

### BAJO

4. **Sin telemetría oculta ni endpoints raros.** Inventario de dominios de todo el repo
   (más de 200 únicos extraídos con grep): dominado por licencias Apache (5.067
   menciones), fuentes de datos de mercado (CME, ICE, CBOE, Eurex, FRED, Nasdaq,
   S&P/optionsclearing) y APIs de brokers documentadas (Binance, Coinbase, Kraken,
   Bitstamp, Interactive Brokers, Tradier, Schwab, Tastytrade, Alpaca, dYdX…).
   CuantitConnect contacta solo a `quantconnect.com` / `api.quantconnect.com`
   (API documentada de datos de pago y de cloud, opcional, requiere token que el usuario
   define en `config.json`, vacío por defecto) y `cdn.quantconnect.com` (descargas
   de datos). **Ningún dominio sospechoso, ningún servicio de analytics/tracking** (0
   resultados para telemetry/analytics/mixpanel/google-analytics en código ejecutable).

5. **Sin secretos, sin ofuscación, sin persistencia.** No hay claves privadas, tokens
   AWS, GitHub PATs ni API keys reales en el código (el único match de `AKIA…` es un
   ejemplo de AWS en un test). `config.json` trae todos los campos de credenciales
   vacíos. `Convert.FromBase64String` aparece solo en decodificación funcional
   (Extensiones y tests de notificaciones FTP). `Process.Start` tiene 4 usos, todos
   benignos: lanzar el propio motor desde el optimizador, convertir datos AlgoSeek,
   descomprimir con 7-Zip y un helper de tests.

6. **CI seguro para terceros.** Los 9 workflows de `.github/workflows/` se ejecutan en
   **runners self-hosted de QuantConnect** (no en GitHub-hosted), usan secrets propios
   (`PYPI_API_TOKEN`, `QC_GIT_TOKEN`) y solo se activan en CI del upstream: **nada de
   esto se ejecuta al clonar**. `ci_build_stubs.sh` es un pipeline de publicación de
   stubs a PyPI (solo corre bajo tag + secrets). Los scripts de raíz
   (`run_syntax_check.py`, `run_benchmarks.py`, `find_datasource_repos.py`) son
   utilidades de desarrollo sin efectos de red sospechosos.

7. **Dependencias razonables y mayormente al día.** Target **.NET 10** (SDK actual).
   Versiones que ya incluyen sus parches de CVE conocidos: `Newtonsoft.Json 13.0.2`
   (post-CVE-2024-21907), `SharpZipLib 1.3.3` (post-CVE-2021-23712), `DotNetZip 1.16.0`
   (post zip-slip). Resto: `MathNet.Numerics`, `QLNet`, `Accord 3.6.0`, `Deedle`,
   `protobuf-net 3.1.33`, `NetMQ 4.0.1.6`, `RestSharp 106.12.0` (antigua pero sin CVE
   crítico conocido), `Moq`, `NUnit`. NuGet estándar de nuget.org; el feed local
   `LocalPackages/` está vacío (solo readme) y el `.nuget/NuGet.config` apunta a él de
   forma benigna. Python: no hay `requirements.txt` de producción; el entorno Python se
   define en los Dockerfiles (Miniconda de cdn.quantconnect.com).

8. **Naturaleza financiera del software.** Motor de backtesting y trading: los resultados
   de backtest no predicen resultados reales (slippage, comisiones, llenado de órdenes).
   No es asesoramiento financiero. Para la asociación: usarlo como referencia educativa
   y de comparación, nunca como base de decisiones de inversión de clientes.

## Recomendaciones concretas

1. **Compilar sin Docker** para uso de referencia local (vía más auditable): instalar
   .NET 10 SDK + Python 3.11, `dotnet build QuantConnect.Lean.sln` y ejecutar
   `Launcher/bin/Debug/QuantConnect.Lean.Launcher.dll`. Los datos de ejemplo/data folder
   se configuran en `Launcher/config.json` (`data-folder`, vacío por defecto).
2. Si se necesita la imagen completa (IB Gateway, Jupyter, librerías ML): **construir
   `quantconnect/lean:foundation` desde `DockerfileLeanFoundation` de este clon** en vez
   de descargar la publicada; así todo lo que se instala queda bajo control. Re-auditar
   el diff del Dockerfile en cada actualización.
3. **Congelar el commit** `0ab297a8…` como copia de referencia; re-auditoría del diff
   (`git log`/`git diff` entre commits) antes de cualquier `git pull` futuro.
4. **Solo backtesting**: no rellenar credenciales de brokers ni `api-access-token` en
   `config.json`; dejar los handlers por defecto (`Backtesting*`).
5. Si alguien abriera modo live: endpoint `live-data-url` debe cambiarse a `wss://`,
   claves en variables de entorno/fichero fuera del repo, y nunca en máquina de cliente
   sin aprobación explícita del cliente.

## Pasos seguros de instalación (uso local de referencia)

1. Clonar con `git clone https://github.com/QuantConnect/Lean.git` en carpeta propia
   (o copiar el clon auditado, que es shallow: un `git fetch --unshallow` si se quiere
   historial completo) y verificar el hash `0ab297a8e6fe1f5468a13e4d4a4d4c7a47cd01f9`.
2. Instalar .NET 10 SDK desde `dotnet.microsoft.com` y Python 3.11 (Python.net necesita
   `PYTHONNET_RUNTIME` ajustado; ver `Algorithm.Python/readme.md`).
3. `dotnet build QuantConnect.Lean.sln` — NuGet descarga paquetes de nuget.org
   (repositorio público estándar).
4. Ejecutar el launcher con un `data-folder` local con datos propios o de muestra;
   **no introducir tokens**. Alternativa Jupyter solo si hace falta
   (`DockerfileJupyter` requiere Docker).
5. Registrar en el log de la asociación: fecha, hash del commit, ruta de instalación.

## Limitaciones de la revisión

- **Tamaño del repositorio (~6.555 archivos, ~650 K LOC equivalentes):** la revisión fue
  **acotada a lo material** — grep dirigido de patrones de riesgo, lectura de Dockerfiles,
  scripts, workflows, `config.json`, manifests de dependencias y muestras de código de
  `Api`, `Engine/DataFeeds`, `Messaging` y `LocalPackages`. **No se leyó archivo por
  archivo** el código de los ~40 integradores de broker ni el grueso de `Engine/` y
  `Common/`; un payload malicioso muy localizado en esos módulos podría no haberse
  detectado (mitigado por la naturaleza corporativa del proyecto, su historial público y
  la imposibilidad de ocultar tráfico con dominios desconocidos en el inventario global).
- Clon **shallow**: solo se examinó el último commit (`0ab297a8`, 2026-12-07); no se
  revisó el historial completo ni commits intermedios.
- **No se ejecutó nada**: la revisión es 100 % estática; no se verificó el comportamiento
  en runtime ni el contenido real de las imágenes Docker publicadas.
- Revisión de CVEs por versión de dependencia y conocimiento del auditor, **sin consulta
  en vivo de bases de datos de vulnerabilidades** (OSSG/Advisory DB no consultadas
  online durante la auditoría).

## Conclusión

**APTO · Riesgo BAJO.** Proyecto corporativo, maduro, activo a diario, Apache-2.0, sin
señales de malicia. Recomendado para la finalidad prevista como motor de backtesting de
referencia, compilando localmente y sin credenciales configuradas. La decisión de
instalación en máquina de cliente queda pospuesta y, si se llegase a plantear, exigiría
restricción explícita a backtesting y una nueva auditoría del diff actualizado.
