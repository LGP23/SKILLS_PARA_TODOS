# Auditoría de repositorio — kernc/backtesting.py

**Fecha:** 2026-12-08 · **Método:** clon shallow a carpeta temporal
`%TEMP%\opencode\auditoria-backtesting`, revisión **estática** (README, licencia,
setup, workflows, código fuente completo de `backtesting/`, scripts de CI y docs),
**sin ejecutar** ningún código, test, instalador ni notebook del repo.
**Finalidad prevista:** clonar para uso local como **librería de backtesting de
referencia** de la Asociación Galicia Bot; instalación en máquina de cliente solo
bajo decisión posterior.
**Revisión basada en:** `master` @ `ca2e2611621e472542ba90f7243a1fa06a7d7108`
("BUG: Size shared memory by materialized array, not lazy Index.nbytes", 2026-08-05).
Última release documentada en el propio repo: **0.6.6 (2026-07-22)**, CHANGELOG
completo y actualizado hasta esa fecha.

## Veredicto: APTO · Riesgo global: BAJO

Librería madura y muy conocida (referencia de facto del backtesting en Python),
activamente mantenida (commit de agosto de 2026, CI en 6 jobs con acciones de
GitHub fijadas por hash de commit). **El código de la librería no descarga nada de
la red, no ejecuta comandos, no lee credenciales y no tiene ofuscación**: los
datos de ejemplo (GOOG, BTCUSD, EURUSD) van **embebidos como CSV** en el paquete.
Los únicos contactos con la red son (a) un **píxel de telemetría** inyectado en
los HTML de los gráficos generados (se visita al abrir el gráfico en un
navegador, no al importar la librería) y (b) código de Analytics/AdSense que se
añade **solo a la documentación publicada** (no al paquete instalado). Ninguno de
los dos es malware; son elementos habituales de proyectos open source, pero
conviene conocerlos antes de usar la librería en entornos de cliente.

## Hallazgos (por gravedad)

### MEDIO (privacidad/telemetría)
1. **Píxel de telemetría embebido en los gráficos generados.**
   `backtesting/_plotting.py` (función `_add_popcon()`, línea ~91) inyecta en
   **cada HTML de gráfico** que produce `bt.plot()` un script invisible que, al
   abrirse el gráfico en un navegador, descarga
   `https://kernc.github.io/backtesting.py/plx.gif.html?utm_source=<tu_dominio>`
   en un iframe oculto (píxel de "popularity contest" del autor). Solo se activa
   al visualizar el gráfico en navegador o Jupyter; no hay descarga al importar
   ni al ejecutar el backtest. No envía datos del backtest, pero **filtra el
   hecho de usar la librería y desde qué origen**. → En entornos de cliente,
   generar gráficos con `bt.plot(open_browser=False)` no basta (el script va en
   el HTML); la mitigación real es abrir esos HTML sin conexión o suprimir el
   callback (es un JS público y trivial de localizar/neutrar en un fork local).

### BAJO
2. **Google Analytics + AdSense solo en la documentación publicada.**
   `doc/build.sh` (líneas 55–64) añade GAnalytics (id `G-C4YF12M4PY`) y un
   script de AdSense a los HTML de la doc **cuando se construye una release
   oficial**. No afecta al paquete instalado ni al clon; solo aplica si se
   visita la doc en `kernc.github.io`.
3. **`setup_requires=['setuptools_git', 'setuptools_scm']` en `setup.py`.**
   Mecanismo setuptools antiguo y deprecado: si se instala desde el código
   fuente sin esas herramientas presentes, pip/setuptools puede resolverlas
   descargándolas de PyPI en el momento de la instalación. Es superficie
   supply-chain estándar y no específica de este repo (los paquetes son
   mantenidos), pero con `pip install backtesting` desde **PyPI/rueda** no se
   ejecuta nada de `setup.py`, así que el riesgo práctico es mínimo.
4. **Ninguna descarga de datos de mercado en la librería.** A diferencia de lo
   que podría esperarse, el propio repo **no** incluye fetchers de Google/Yahoo
   Finance: los CSV de ejemplo están embebidos
   (`backtesting/test/{GOOG,BTCUSD,EURUSD}.csv`) y la doc recomienda traer los
   datos con librerías externas del usuario (`pandas-datareader`, `yFinance` —
   ver `doc/examples/Quick Start User Guide.py`). Lo único que la librería
   "abre" es el gráfico generado con el navegador por defecto
   (`bokeh.show(open_browser=...)`, configurable con `open_browser=False`).
5. **Sin señales de riesgo en el grep de supply-chain.** Cero `eval(`/`exec(`
   dinámico, cero `subprocess`/`os.system`/`child_process` en el paquete, cero
   base64 ejecutable, cero lectura de tokens/SSH/llaveros/navegadores, cero
   persistencia (schtasks/crontab/registro), cero ofuscación. El único `curl`
   del repo está en `doc/build.sh` (verificación de enlaces rotos de la doc) y
   el `urllib` solo en helpers de la doc. Los únicos usos de pickle son internos
   (optimización multiproceso de la propia librería) — no carga pickles
   externos.
6. **Workflows de CI correctos.** `.github/workflows/ci.yml` fija todas las
   acciones de GitHub por hash de commit (buena práctica anti supply-chain);
   `deploy-docs.yml` usa tags móviles (`@v4/@v5`) — se ejecuta solo en el repo
   upstream al publicar tags, no afecta al clon. `deploy-gh-pages.sh` usa el
   `GITHUB_TOKEN` estándar para publicar la doc; nada fuera de lo normal.
7. **Historial de mantenimiento con hueco ya cerrado.** Entre 0.3.3 (2021) y
   0.4.0 (2025) hubo ~3 años con pocos lanzamientos; desde 2025 el proyecto está
   claramente activo de nuevo (0.5.0 → 0.6.6 en 18 meses, commit de 2026-08,
   CI programado mensual con `workflow-keepalive`). El proyecto está **vivo**,
   no abandonado.
8. **Licencia AGPL-3.0** — ver apartado de implicaciones más abajo. No es un
   riesgo de seguridad, pero sí una obligación legal relevante si algún día se
   integra en software distribuido a clientes.

## Dependencias principales y CVEs

Dependencias de ejecución (`setup.py`, `install_requires`):

| Dependencia | Pin | Rol | CVEs relevantes |
|---|---|---|---|
| numpy | ≥ 1.17.0 | cálculo numérico | ninguno activo relevante para este uso |
| pandas | ≥ 0.25.0, ≠ 0.25.0 | datos OHLC | ninguno activo relevante para este uso |
| bokeh | ≥ 3.0.0, ≠ 3.0.*, ≠ 3.2.* | gráficos interactivos | **CVE-2026-21883** (GHSA-793v-589g-574v, publicado 2026-01-06, severidad baja/moderada): validación incompleta de origen en WebSockets de **aplicaciones Bokeh Server**. Corregido en **3.8.2**. **No aplica** a backtesting.py: esta librería solo genera HTML estático y gráficos en Jupyter, nunca despliega un Bokeh Server. |

Notas de CVE:
- El CVE de bokeh afecta a despliegues de Bokeh Server; backtesting.py produce
  salida standalone (HTML estático), que el propio advisory excluye
  explícitamente de su alcance. Aun así, instalar bokeh ≥ 3.8.2 cuesta nada.
- `pip install backtesting` hoy resuelve bokeh a la última 3.x/4.x publicada
  (≥ 3.10), ya corregida. Si se clona e instala desde fuente, los pins de
  `setup.py` no garantizan ≥ 3.8.2 → fijarlo manualmente.
- Dependencias extra solo para tests/docs/dev (`extras_require`): matplotlib,
  scikit-learn, sambo, tqdm, pdoc3, jupytext, nbconvert, flake8, coverage, mypy.
  No se necesitan para usar la librería; solo `[test]` si se quieren correr los
  tests (que aquí no se han ejecutado, por mandato de la auditoría estática).

## Salud del proyecto (a partir del contenido del repo)

- Último commit: 2026-08-05; última release en CHANGELOG: 0.6.6 (2026-07-22).
- CHANGELOG detallado desde 2019, con fixes de calidad recientes (CAGR #1346,
  pandas 3.0, rendimiento de `plot()` #1350).
- CI en GitHub Actions: lint (flake8+mypy), coverage, build en Python 3.x,
  pre-releases, docs, y job Windows 64 explícito; acciones fijadas por SHA.
- CONTRIBUTING.md, plantillas de issues y Codecov: proyecto maduro y bien
  gobernado.
- 9K+ stars, PyPI activo (badges en README indican descargas diarias
  sostenidas) — adopción amplia como mitigación adicional de supply-chain
  (anomalías se detectarían rápido).

## Implicaciones de la licencia AGPL-3.0

- **Uso interno / local / referencial: permitido sin fricción.** Clonar,
  estudiar, ejecutar backtests y producir estrategias propias está cubierto: el
  README lo explicita ("you remain in complete ownership of all the trading
  strategies you produce"). Las estrategias que la asociación escriba contra la
  API son obra propia; usar la librería como herramienta no "contamina" el
  resultado.
- **Si se integrara en software distribuido a clientes:** AGPL-3.0 es una
  licencia *copyleft fuerte con cláusula de red* (sección 13). Si un producto
  distribuido a un cliente incorpora, enlaza o deriva de backtesting.py, ese
  producto debe publicarse completo bajo AGPL-3.0 con el código fuente
  correspondiente — **aunque el cliente solo acceda por red sin recibir
  binarios** (p. ej. un SaaS o dashboard web que use la librería en el
  servidor). Distribuir binarios/código de la librería a un cliente obliga igual
  a entregarle a él el código fuente de la obra combinada. **No** se puede
  cerrar ese producto sin acuerdo comercial del titular (o sustituyendo la
  librería).
- Además, la propia librería estampa una marca de agua ("Created with
  Backtesting.py") en los gráficos: no es una obligación de la licencia, pero en
  entregables de cliente conviene saber que los HTML de plots la llevan
  (alpha 0.09, muy tenue, y trivial de eliminar si se tiene que quitar por
  imagen de marca; la marca de agua no es una restricción legal adicional).
- Conclusión práctica para la asociación: **uso de referencia, aprendizaje y
  backtests internos = sin problema.** Cualquier integración en un entregable a
  cliente requiere antes: (a) revisión de si el entregable "contiene" la
  librería y (b) decisión de publicar la parte derivada bajo AGPL-3.0 o de usar
  una alternativa con licencia permisiva (ver `doc/alternatives.md` del repo).

## Recomendaciones concretas

1. **Anclar la copia al commit auditado** `ca2e2611621e472542ba90f7243a1fa06a7d7108`
   (o al tag 0.6.6 si se prefiere release). Cualquier actualización posterior =
   re-auditoría del diff, no auto-update.
2. **Instalar preferentemente desde PyPI en entorno aislado** (`pip install
   backtesting` en venv): la rueda no ejecuta `setup.py` ni sus
   `setup_requires`, reduciendo la única superficie supply-chain detectada.
   Si se instala desde el clon, fijar antes `setuptools_scm` en el entorno.
3. **Fijar `bokeh>=3.8.2`** explícitamente (CVE-2026-21883; irrelevante para el
   flujo normal de la librería, pero es un pin gratuito).
4. **En entornos de cliente, si se generan gráficos:** evitar abrir los HTML de
   `bt.plot()` en navegador con red saliente, o neutralizar el píxel de
   `_add_popcon()` en un fork local (los gráficos no necesitan ese callback
   para funcionar). Usar siempre `open_browser=False` en llamadas a `plot()`.
5. **No llevar la librería a un producto distribuido a cliente sin revisar la
   sección AGPL de arriba.** Para entregables cerrados, valorar alternativas
   listadas en `doc/alternatives.md` con licencias permisivas.
6. **Nota sobre la finalidad prevista:** la librería NO trae datos de mercado
   en vivo; si los backtests deben usar datos reales, la descarga se hará con
   herramientas externas del usuario (yfinance, pandas-datareader o CSVs
   propios), que será objeto de su propia revisión.

## Pasos seguros de instalación (para cuando se decida)

```powershell
# 1) Entorno aislado
python -m venv .venv-bt
.\.venv-bt\Scripts\Activate.ps1

# 2) Instalación desde PyPI (rueda, no ejecuta setup.py del repo)
pip install "backtesting" "bokeh>=3.8.2"

# 3) Verificación sin ejecutar nada del repo aún:
#    comprobar versión instalada e imports del paquete
python -c "import backtesting; print(backtesting.__version__)"

# (Opcional, si se prefiere el clon auditado en lugar de PyPI)
# git -C <carpeta-temporal-del-clon> checkout ca2e2611621e472542ba90f7243a1fa06a7d7108
pip install "setuptools_scm" .
```

Todo ello es ejecución de código: se hace solo tras aprobación humana, en
venvenv aislado y nunca en la máquina de un cliente sin decisión explícita.

## Limitaciones de la revisión

- **Estática y shallow:** un solo commit (shallow clone); no se revisó el
  historial completo ni las ramas/PRs abiertos del upstream. Los cambios
  posteriores al 2026-08-05 no están cubiertos.
- **No se ejecutó código** (ni tests, ni notebooks, ni instalación): el
  comportamiento en runtime (p. ej. qué hace exactamente bokeh al renderizar)
  se infiere del código y de la doc, no de observación directa.
- **Dependencias transitivas no auditadas** (numpy, pandas, bokeh y sus árboles
  completos se aceptan como ecosistema estándar; solo se revisaron sus CVEs
  conocidos publicados).
- La revisión del grep cubrió todo el paquete `backtesting/` y los scripts de
  CI/docs; los notebooks de `doc/examples/` se examinaron por búsqueda de
  patrones, no celda a celda de forma exhaustiva.
- La evaluación legal de AGPL-3.0 es orientación técnica de auditoría, no
  asesoramiento jurídico; para un caso concreto de distribución a cliente,
  contrastar con asesoría legal.
