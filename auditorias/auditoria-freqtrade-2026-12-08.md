# Auditoría de repositorio — freqtrade/freqtrade

**Fecha:** 2026-12-08 · **Método:** clon shallow a carpeta temporal
`%TEMP%\opencode\auditoria-freqtrade`, revisión estática (lectura de código, scripts,
workflows y dependencias), **sin ejecutar** ningún código, script, test ni instalador del repo.
**Finalidad prevista:** clonar como motor de trading/backtesting de referencia para uso local
de la asociación; instalación en máquina de cliente solo como decisión posterior.
**Revisión basada en:** rama `develop` @ `11a3d48c9cbd99433ecf6206bb7b8e64eba84cbe`
("test: update tests for new CCXT output location", Matthias, 2026-12-07). Versión del
paquete: `2026.11-dev`. Licencia verificada: **GPL-3.0** (texto íntegro en `LICENSE`).

## Veredicto: APTO CON LIMITACIONES · Riesgo global: MEDIO

No hay hallazgos críticos ni indicios de código malicioso, ofuscación ni telemetría extraña.
El riesgo **MEDIO no proviene de defectos del código sino de la naturaleza del proyecto**: es
un bot que ejecuta estrategias Python arbitrarias, contacta exchanges reales con claves de API,
expone una API web local y arrastra una superficie de dependencias grande (ccxt, pandas,
scipy, FastAPI, Telegram). La higiene de seguridad del repo es notablemente buena para un
proyecto de su tamaño (sanitización de secretos, auditoría de workflows con zizmor, protecciones
anti zip-slip). La limitación principal del veredicto: **no debe operar dinero real** en esta
etapa (dry-run/backtest) y toda actualización futura exige re-auditoría del diff, porque el
clon es shallow y no cubre el historial ni las releases firmadas.

## Contexto del proyecto

- Bot de trading de cripto open source (~57K estrellas, Python 3.12+), mantenimiento muy
  activo: el commit auditado es del día anterior a la auditoría (2026-12-07). Documentación
  oficial en freqtrade.io, CI en GitHub Actions, artículos científico-técnicos (JOSS).
- Arquitectura: núcleo `freqtrade/` (motor de trading/backtesting), `ft_client/` (cliente REST),
  FreqAI opcional (ML, PyTorch, ~700 MB extra), interfaz web freqUI descargada aparte,
  persistencia SQLite, control por Telegram o API REST.
- Instalación soportada: script `setup.sh`/`setup.ps1`, pip (`pip install -e .`) y Docker
  (`Dockerfile` + `docker-compose.yml`), la vía recomendada por la documentación.

## Hallazgos (por gravedad)

### MEDIO

1. **Ejecución de código arbitrario por diseño (estrategias y modelos).** El bot carga y
   ejecuta como Python cualquiera estrategia colocada en `user_data/strategies/` — es su
   funcionalidad esencial, pero implica que cualquier estrategia de terceros es código de
   terceros con acceso completo a la máquina. Además:
   - `freqtrade/resolvers/strategy_resolver.py` admite estrategias codificadas en **base64**
     (`NombreEstrategia:base64`) como conveniencia de config. El propio repo ya bloquea esta
     vía en la API web (`api_schemas.py` rechaza "base64 encoded strategies are not allowed"),
     pero sigue activa por fichero de configuración. → No aceptar nunca estrategias base64
     ni estrategias de origen no revisado.
   - FreqAI deserializa modelos con `cloudpickle.load` y `torch.load(..., weights_only=False)`
     (`freqtrade/freqai/data_drawer.py`). Cargar un modelo FreqAI de terceros = ejecución
     remota de código vía pickle. → Solo usar modelos entrenados localmente.
2. **Superficie de dependencias amplia y de alta exposición.** `requirements.txt` fija
   versiones recientes (2026-11/12), lo que reduce CVEs conocidos pendientes, pero el stack
   concentra riesgo en: **ccxt 4.5.96** (gestiona autenticación y órdenes de todos los
   exchanges: la dependencia de mayor impacto; cualquier defecto de firma/endpoint en ccxt
   es directo), **aiohttp/requests/urllib3** (toda la red), **fastapi+uvicorn+pyjwt** (servidor
   API con password/JWT, que por defecto escucha en localhost pero se suele exponer),
   **python-telegram-bot** (canal de control remoto), y opcionalmente **PyTorch** (FreqAI-RL).
   → Ejecutar `pip-audit` tras cada instalación y en cada actualización; fijar versiones.
3. **Descarga de binarios/artefactos externos en instalación y arranque.** Tres vías, todas
   legítimas y documentadas, pero suply-chain real:
   - `freqtrade install-ui` (`commands/deploy_ui.py`) consulta
     `https://api.github.com/repos/freqtrade/frequi/releases` y descarga el zip de freqUI.
     Ya trae protección anti zip-slip (`Dangerous path in zipfile`, verificado con tests).
   - Descarga rápida de datos históricos desde `https://data.binance.vision` (archivos
     públicos de velas/trades de Binance) — dominio oficial, solo lectura de datos.
   - `setup.sh` ejecuta `curl https://bootstrap.pypa.io/get-pip.py | python` cuando falta pip
     y, en macOS, el instalador de Homebrew vía `curl … | ruby`. Patrón estándar pero
     curl-pipe-shell: si se usa, hacerlo en red confiable.
4. **Clon shallow sin historial ni tags.** La revisión cubre un único commit; no se pudieron
   verificar las releases oficiales (freqtrade publica versiones mensuales tipo `2025.x`,
   `2026.x`), las firmas ni que el commit auditado pertenezca a una release etiquetada.
   → Clonar el tag estable concreto antes de uso real y re-verificar el hash.

### BAJO

5. **Manejo de secretos correcto y defendido.** El repo separa claves del código: la config
   admite credenciales por variables de entorno (`FREQTRADE__EXCHANGE__KEY/SECRET`, api_server,
   telegram, webhook) y `configuration/config_secrets.py` mantiene una lista explícita de
   claves sensibles que se censuran al mostrar/serializar config (incluida la censura de
   password en la URI de la BD). No se detectó ningún log que imprima secretos ni secretos
   hardcodeados. Los workflows solo usan secrets de CI (DockerHub, Discord, token de release)
   y están auditados con **zizmor** (linter de seguridad de GitHub Actions, presente también
   en el pre-commit del repo); no se encontró `pull_request_target` ni patrones peligrosos.
6. **Docker razonable.** `Dockerfile` usa imagen oficial `python:3.14-slim`, usuario no root
   `ftuser`, y el único sudo concedido es `NOPASSWD: /bin/chown` (ámbito mínimo). Los ficheros
   systemd (`freqtrade.service`, `freqtrade.service.watchdog`) son definiciones estándar con
   `Type=simple` y notify, sin privilegios excesivos.
7. **Dominios contactados: todos esperables.** Exchanges soportados vía ccxt (Binance, Bybit,
   Kraken, OKX, Gate, Bitget, HTX, Hyperliquid…), CoinGecko (conversión fiat, con wrapper
   propio para API key demo), Telegram (si se configura), Binance Vision (datos), GitHub API
   (freqUI). Ningún endpoint desconocido, sin telemetría del proyecto hacia servidores propios.
8. **Exposición del API server.** El servidor FastAPI tiene autenticación por usuario/contraseña
   + JWT + token WS generados aleatoriamente en la config nueva; el riesgo real aparece solo
   si se publica fuera de localhost. Existe disparador de modos peligrosos (apagar bot, enviar
   órdenes) — correcto para el propósito, pero es una superficie que hay que no exponer.
9. **GPL-3.0: sin problema para uso interno.** Clonar, instalar y usar localmente está
   permitido sin condiciones adicionales. Solo generaría obligaciones si se redistribuyera
   el software o derivados (no es el caso previsto).

## Dependencias y vulnerabilidades conocidas

Pins principales (`requirements.txt`): `numpy 2.5.5`, `pandas 3.1.1`, `scipy 1.18.1`,
`ccxt 4.5.96`, `cryptography 50.0.2`, `aiohttp 3.14.5`, `SQLAlchemy 2.1.9`,
`python-telegram-bot 22.8`, `requests 2.34.2`, `urllib3 2.8.0`, `jinja2 3.1.6`,
`fastapi 0.165.0`, `pydantic 2.14.4`, `pyjwt 2.15.1`, `websockets 17.4`, `pyarrow 26.0.1`.
Opcionales: hyperopt (`requirements-hyperopt.txt`), FreqAI/PyTorch (`requirements-freqai*.txt`),
plotly (`requirements-plot.txt`).

- Todas las versiones son recientes (2026), por lo que los CVEs históricos de estas familias
  (aiohttp DoS 2023-49082/49083, jinja2 sandbox bypass CVE-2024-56326, urllib3/requests de
  2024, python-telegram-bot de 2024) están corregidos en los pins actuales.
- La dependencia de mayor superficie sigue siendo **ccxt**: implementa la autenticación de
  decenas de exchanges y cambia con frecuencia; su versión está fija (`==4.5.96`), lo que
  permite auditarla aisladamente si fuera necesario.
- Recomendación operativa: `pip-audit` tras instalar y en cada actualización, y mantener el
  venv/docker reconstruido desde los pins (no `pip install --upgrade` libre).

## Recomendaciones concretas

1. **Solo referencia y dry-run en esta etapa.** Para la asociación: usar el bot en modo
   `dry_run: true` y backtesting con datos descargados. Ninguna clave de API de exchange real
   en máquinas de la asociación. `setup.sh` y la propia documentación insisten en empezar en
   dry-run; mantenerlo como política.
2. **Fijar la versión exacta.** Usar el último **tag estable** (no `develop`, que es la rama
   auditada y cambia a diario). Registrar el hash del commit en el inventario. Toda
   actualización futura = revisar el diff (es un repo activo con varios commits al día).
3. **Preferir Docker** frente a `setup.sh`: aísla dependencias, no toca el sistema anfitrión
   y es la vía documentada. Si se instala nativo, usar venv y Python 3.12–3.14 de confianza.
4. **Si algún día hay claves reales:** crear claves de exchange con permisos **solo trading**
   (sin retiradas/withdrawals), IP whitelisting si el exchange lo permite, y secretos por
   variables de entorno (nunca en el JSON versionado). La sección de sanitización del repo
   (`config_secrets.py`) es de ayuda, pero no sustituye esta regla.
5. **No cargar código ni modelos de terceros:** estrategias propias o revisadas línea a línea;
   nada de estrategias base64 ni modelos FreqAI descargados (pickle = RCE).
6. **API server y Telegram:** mantener `api_server.listen_ip: 127.0.0.1`; si se accede
   remotamente, solo por túnel (SSH/VPN). Telegram desactivado salvo necesidad.
7. **Ejecutar `pip-audit`** después de cada instalación/actualización de dependencias.

## Pasos seguros de instalación (si se aprueba)

1. En un directorio de trabajo, clonar el tag estable elegido (no `develop`):
   `git clone --branch <tag> --depth 1 https://github.com/freqtrade/freqtrade.git`
2. Verificar el hash del checkout contra el publicado en la release de GitHub.
3. Vía recomendada (aislada): `docker-compose` de la documentación oficial de Docker
   Quickstart; alternativa nativa: `./setup.sh -i` (crea `.venv`, instala los pins y
   `freqtrade install-ui`) — en Windows, `setup.ps1`.
4. Generar config: `freqtrade new-config -c user_data/config.json`, con `dry_run: true` y
   `stake_currency` ficticia. Sin claves reales.
5. Descargar datos de backtest (`freqtrade download-data`) y validar el flujo completo en
   backtesting/webserver antes de cualquier cosa parecida al trading real.
6. Tras el primer arranque: revisar logs, ejecutar `pip-audit` y anotar versiones en el
   inventario de la asociación.

## Limitaciones de la revisión

- **Clon shallow de un solo commit** (`11a3d48c`, rama `develop`, 2026-12-07): sin historial,
  sin tags ni releases; no se comparó contra la última release estable ni contra commits
  anteriores (posible análisis de commits recientes sospechosos no realizado).
- **Estática y sin ejecución:** no se instalaron dependencias ni se ejecutó `pip-audit`
  real; el estado CVE se evalúa por los pins y conocimiento a la fecha, no por escaneo.
- El código de **ccxt y del resto de dependencias pip no está en el repo** (se instalan de
  PyPI); la auditoría no cubre su contenido, solo la versión fijada.
- Muestras de código revisadas de forma dirigida (scripts de instalación, red, secretos,
  deserialización, workflows, Docker); no se leyó línea a línea el ~100% del árbol.
- Las cifras de estrellas/releases del contexto son externas al clon (GitHub), no verificadas
  desde los propios archivos del repositorio.
