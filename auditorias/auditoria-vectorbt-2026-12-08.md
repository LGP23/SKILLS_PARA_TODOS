# Auditoría de repositorio — polakowo/vectorbt

**Fecha:** 2026-12-08 · **Método:** clon shallow a carpeta temporal
`%TEMP%\opencode\auditoria-vectorbt`, revisión **estática** (lectura de código,
grep de señales de riesgo, revisión de workflows y build). **Sin ejecutar código,
scripts, tests ni instaladores del repo.**
**Finalidad prevista:** motor de investigación/backtesting vectorizado en Python
(10K+ stars) como **librería de referencia local** de la asociación; instalación en
máquina de cliente solo decisión posterior.
**Revisión basada en:** `master` @ `16eae93` ("chore(release): bump version to 1.2.2",
2026-11-28, Oleg Polakow) = v1.2.2, que coincide con la **última versión publicada en
PyPI** (verificado en `pypi.org/pypi/vectorbt/json` el día de la auditoría).

## Veredicto: APTO CON LIMITACIONES · Riesgo global: BAJO

Sin hallazgos críticos ni de riesgo alto. No se detectaron **telemetría, telefonía a
casa, comprobaciones de licencia remotas ni límites artificiales de la versión Pro**:
la versión Pro es un producto separado y de pago; este repositorio es el clon de la
edición comunitaria y no contacta con ningún servicio del autor. No hay ofuscación,
secretos hardcodeados (todas las API keys/tokens por defecto a `None`) ni
descargas de binarios. Las limitaciones son: (1) **licencia "Fair Code"**
(Apache 2.0 + Commons Clause) que prohíbe vender el software como producto/servicio,
(2) **superficie de dependencias amplia** (17 dependencias núcleo + extras opcionales
que tocan exchanges reales) y (3) un **motor Rust opcional distribuido como rueda
binaria de PyPI** (su fuente está en el repo y coincide de versión, pero el binario
no se auditó aquí).

## Hallazgos (por gravedad)

### MEDIO (superficie supply-chain, mitigada)

1. **Huella de dependencias grande y motor Rust binario opcional.** El núcleo arrastra
   17 dependencias directas (numpy, pandas≥3.0.3, numba≥0.66, scipy, scikit-learn,
   plotly, dill, imageio, requests, dateparser…), y el extra `[rust]` fija
   `vectorbt-rust==1.2.2`, que llega como **rueda binaria compilada** (maturin/PyO3)
   desde PyPI. El código Rust fuente está en el propio repo (`rust/Cargo.toml`:
   solo pyo3, numpy, ndarray, rand, rand_chacha — **ninguna crate de red**) y la
   versión coincide con la del núcleo; los wheels se publican con trusted publishing
   de GitHub Actions (sin secretos largos). No se detectó nada anómalo, pero el
   binario de PyPI no se auditó en esta revisión. → Instalar en **venv aislado** y
   solo si se necesita el motor Rust; el núcleo funciona igual con Numba.

### BAJO

2. **Licencia leída completa: Apache 2.0 + Commons Clause v1.0 ("fair-code").**
   - **Lo que permite:** uso libre (individuos y organizaciones), copia, modificación,
     distribución y licencia de patente, tal y como el README declara.
   - **Lo que prohíbe:** "**Sell**" — usar el software para ofrecer a terceros, a cambio
     de pago u otra contraprestación, un producto o servicio cuyo valor derive
     *entera o sustancialmente* de la funcionalidad del software (incluye hosting,
     consultoría o soporte basados en el software). Toda redistribución debe
     **incluir el aviso de Commons Clause** junto a las atribuciones.
   - **Marca:** Apache 2.0 §6 no concede derechos sobre nombres comerciales, marcas o
     nombres de producto del licenciatario ("vectorbt", "VectorBT PRO"): usar el nombre
     solo para describir el origen del trabajo. Copyright 2026 Oleg Polakow.
   - Para el uso previsto (copia local de referencia, interna, sin cobrar por ella)
     **es compatible**. GitHub lo lista como "NOASSERTION" precisamente por esta
     condición híbrida, no por código restrictivo.
   - **Sin nada que se ejecute al respecto:** grep de `license|expire|trial|telemetry`
     solo devuelve cabeceras de copyright y la doc; **no hay phone-home**.

3. **`eval`/`exec` y serialización con `dill`: por diseño, con riesgo si se alimenta
   con datos no confiables.** `vectorbt/utils/template.py` hace `eval(expression)` de
   plantillas; `signals/factory.py` e `indicators/factory.py` generan funciones con
   `exec(code)` a partir de nombres de parámetros; `utils/config.py` serializa
   configuraciones con dill (pickle ampliado), que **ejecuta código arbitrario al
   cargar**. Es un patrón intencional de la librería (las plantillas existen para que
   el usuario meta código), no un backdoor. → **Nunca cargar** configs/templates
   `.p`/`.json` de origen desconocido; solo ficheros creados por uno mismo.

4. **Extras opcionales que tocan exchanges y servicios reales.** `[full]` trae
   `yfinance` (endpoints no oficiales de Yahoo), `ccxt`, `python-binance`,
   `alpaca-py`, `python-telegram-bot`, `ray`, `TA-Lib`, `quantstats`, `kaleido`.
   Las credenciales viven en `vbt.settings.data.{alpaca,binance}.{api_key,secret}` y
   `messaging.telegram.token` — **todas a `None` por defecto**; solo salen del
   equipo si el usuario las configura. Los módulos de datos (`data/custom.py`) no
   contienen URLs propias: delegan en yfinance/ccxt/alpaca-py. → El extra `[full]`
   **no hace falta** para backtesting local con CSV; evitarlo reduce superficie a la
   mitad (ray acumula CVEs históricos de dashboard/RCE).

5. **Única llamada HTTP directa del núcleo: Giphy sobre HTTP plano.**
   `utils/requests_.py::text_to_giphy_url` consulta
   `http://api.giphy.com/v1/gifs/translate` **sin TLS**, y solo desde el módulo de
   mensajería (`send_giphy`), que requiere haber configurado una API key de Giphy.
   Sin uso en rutas de datos ni backtesting. → Nota informativa; si algún día se
   usa Telegram+Giphy, sería preferible que el código usara `https://`.

6. **Workflows de CI limpios y con privilegios mínimos.** `.github/workflows/`
   (tests, pypi, docker, docs): actions oficiales ancladas a versiones (`actions/checkout@v4`,
   `astral-sh/setup-uv@v5`, `PyO3/maturin-action@v1`, `pypa/gh-action-pypi-publish@release/v1`),
   `permissions: contents: read`, publicación a PyPI por **trusted publishing** con
   `id-token`, y secretos solo de Docker Hub. Sin curl/wget ni pasos raros.
   El `Dockerfile` del repo es un Jupyter estándar que instala el paquete con pip.

7. **Scripts con subprocess/eval fuera de la librería, benignos.**
   `docs/generate_api.py` (generación de documentación, subprocess a git/grep — no se
   instala), `benchmarks/bench_matrix.py` (ejecutar benchmarks, no se instala) y
   `tests/test_indicators.py` (subprocess para lanzar un script de prueba — solo al
   ejecutar tests). Nada de esto corre al `pip install` ni al importar.

8. **Descargo de responsabilidad explícito.** README: "This software is for
   educational purposes only. Do not risk money you cannot afford to lose." Sin
   garantías; no es asesoramiento financiero.

## Dependencias y vulnerabilidades conocidas

**Requisitos:** Python ≥3.11,<3.15 (pyproject). No hay `requirements.txt`; todo en
`pyproject.toml`. Setup trivial (`setuptools`, sin hooks de build personalizados;
`setup.py` solo llama a `setup()`). No se ejecuta nada en el install/import salvo el
JIT de Numba (compilación local, sin red).

| Dependencia | Pin | Nota |
|---|---|---|
| numpy | ≥2.4.6 | piso moderno; sin CVEs relevantes abiertos |
| pandas | ≥3.0.3,<4.0 | piso moderno |
| numba | ≥0.66 | sin CVEs significativos conocidos |
| scipy, scikit-learn | sin pin | scikit-learn: CVE-2024-34397 (DoS por colisión de hash en TfidfVectorizer, corregido en 1.4.2) — se instala la última, parcheada |
| plotly | ≥4.12.0 | **piso antiguo (2019)**: con pin al mínimo habría problemas históricos; pip fresco instala la última |
| nbformat | ≥4.2.0 | piso antiguo (2017); ídem |
| ipywidgets / anywidget | ≥7.0.0 / sin pin | widgets de Jupyter |
| requests | sin pin | CVE-2023-32681, CVE-2024-35195, CVE-2024-47081 corregidos en 2.32.4+; se instala la última |
| dill, tqdm, dateparser, imageio, schedule, pytz, mypy_extensions, matplotlib | sin pin | estándar |
| **[rust]** vectorbt-rust | ==1.2.2 | binario de PyPI (fuente en el repo, misma versión) |
| **[full]** ray | ≥1.4.1 | antecedentes CVE graves (p. ej. CVE-2023-48022, RCE en dashboard); evitar salvo necesidad |
| **[full]** ccxt, python-binance, alpaca-py, yfinance, TA-Lib, quantstats, kaleido, python-telegram-bot, ta, pandas-ta-classic | varios | conectores reales; credenciales `None` por defecto |

**Conclusión:** todos los pins son **mínimos** (pip instalará lo último publicado),
así que una instalación fresca hereda las versiones parcheadas. El riesgo CVE real
está en: (a) fijar versiones antiguas al piso del pyproject (sobre todo plotly,
nbformat, requests), y (b) el extra `[full]` con ray.

## Recomendaciones concretas

1. **Usarla como copia local de referencia está permitido** por la licencia: uso
   interno gratuito, modificación y redistribución con el aviso de licencia intacto.
   Lo que **no se puede hacer jamás**: cobrar por un producto/servicio cuyo valor
   derive sustancialmente de vectorbt (hosting, consultoría, soporte), ni usar la
   marca "vectorbt" como nombre propio. Si algún día se empaqueta trabajo derivado,
   conservar LICENSE.md completo con el bloque Commons Clause.
2. Instalar en **venv aislado**, solo `vectorbt==1.2.2` (núcleo). Extras solo bajo
   demanda y revisados: `[rust]` si se quiere el motor binario; **`[full]` solo si
   se necesitan conectores concretos**, y en ese caso con credenciales de solo
   lectura o paper trading.
3. Nunca cargar plantillas, configs `.p` ni cualquier fichero serializado de origen
   no confiable (dill/pickle ejecutan código al cargar).
4. Fijar la revisión auditada (`16eae93`, v1.2.2); cualquier actualización futura =
   re-auditoría del diff (la librería avanza rápido: release el 2026-11-28).
5. Registrar el uso en el inventario de software de terceros; instalación en cliente
   solo tras repetir este procedimiento sobre la versión exacta a desplegar.

## Pasos seguros de instalación (si se aprueba)

```powershell
# No ejecutar nada del clon directamente; instalar desde PyPI en venv aislado
python -m venv .venv-vectorbt
.\.venv-vectorbt\Scripts\Activate.ps1
pip install --upgrade pip
pip install "vectorbt==1.2.2"            # núcleo: numpy/pandas/numba/plotly…
python -c "import vectorbt; print(vectorbt.__version__)"   # 1.2.2
# Opcional, solo si se quiere el motor Rust:
# pip install "vectorbt[rust]==1.2.2"
# NO instalar [full] sin necesidad (ray, ccxt, binance, alpaca, TA-Lib…)
```

Nota: el primer `import vectorbt` compila kernels de Numba (puede tardar minutos la
primera vez; luego usa caché local). No hay actividad de red al importar; la red solo
entra si se descargan datos (`vbt.YFData.download…`) o se configura mensajería.

## Limitaciones de la revisión

- **Estática y sin ejecutar nada**: ni pip install, ni tests, ni import de la
  librería (requieren aprobación explícita).
- Clon shallow: solo se ve el commit de la release (`16eae93`); no se auditó el
  historial completo ni los PRs intermedios.
- No se auditó el binario `vectorbt-rust` de PyPI (solo su fuente en `rust/`) ni el
  código interno de las ~17 dependencias transitivas.
- El extra `[full]` y la app de ejemplo (`apps/candlestick-patterns`, Dash) se
  revisaron por listado de dependencias y encabezados, no en profundidad.
- Estado de mantenimiento verificado por fecha del último commit y PyPI; no se
  revisaron issues/PRs abiertos en GitHub en vivo.
