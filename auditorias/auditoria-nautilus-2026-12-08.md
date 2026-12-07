# Auditoría de repositorio — nautechsystems/nautilus_trader

**Fecha:** 2026-12-08 · **Método:** clon shallow a carpeta temporal
`%TEMP%\opencode\auditoria-nautilus`, revisión **estática** (lectura de fuentes,
scripts, workflows, manifiestos de dependencias y metadatos git), **sin ejecutar**
ningún código, script, test ni instalador del repo.
**Finalidad prevista:** usarlo como motor de trading de referencia en uso local de la
asociación; su instalación en máquina de cliente queda como decisión posterior y
requeriría re-auditoría de la versión exacta desplegada.
**Revisión basada en:** `master` @ `3cee2aff714205b2fb365ed42bd10934bf2cca95`
("Standardize adapter instrument caches", Chris Sellers, 2026-12-07) — commit del
día anterior a la auditoría, rama de máxima actividad. Versión del workspace Rust
`0.70.0`, paquete Python `2.0.0rc11` (transición mayor a v2 en curso).

## Veredicto: APTO · Riesgo global: BAJO

No se detectó nada sospechoso: sin ofuscación, sin secretos, sin persistencia, sin
descargas ocultas ni dominios anómalos. Todo lo que se conecta a internet es el
comportamiento **documentado y esperado** de un motor de trading (adapters a
exchanges/brokers) o tooling de CI. Lo que hace excepcional a este repo es su
**disciplina de supply-chain**: `cargo vet` con ~7.600 líneas de auditorías de
dependencias, `cargo-deny`, `osv-scanner`, `gitleaks`, acciones de GitHub fijadas por
SHA completo, `harden-runner` con salida de red restringida, imágenes Docker fijadas
por digest, publicaciones con attestations y verificación Rekor, y cooldown de 3 días
para crates.io. Los riesgos residuales son de **superficie y madurez**, no de
intención: árbol de ~921 crates, versión en transición (release candidate de la v2),
y algunas vulnerabilidades aceptadas documentadas.

## Hallazgos (por gravedad)

### MEDIO (inherente al proyecto, no malicioso)

1. **Árbol de dependencias muy grande y en parte aceptado con riesgo.** `Cargo.lock`
   resuelve ~921 crates (stack Arrow/DataFusion/tokio + todos los adapters). El propio
   repo documenta en `osv-scanner.toml` / `deny.toml` las vulnerabilidades que acepta,
   con razones. La más relevante para funciones DeFi/Blockchain: **RUSTSEC-2026-0387**
   (fugas de timing en `crypto-bigint` al firmar transacciones, sin fix compatible
   todavía). El resto son crates sin mantenimiento en rutas transitivas o de solo
   build (`paste`, `derivative`, `unsafe-libyaml`, `unic-*`, SQLx SQLite solo en
   lockfile). → Para uso como motor de referencia **sin adapter DeFi/Blockchain**, el
   riesgo práctico es bajo; si algún día se activan adapters on-chain, revisar el
   estado de RUSTSEC-2026-0387 antes.
2. **Versión en transición: release candidate de una migración mayor.** El clon está
   en la era v2 (`2.0.0rc11`, guía `MIGRATION_V2.md` de 75 KB; la v1 solo recibe
   backports críticos en `develop_v1`). Un release candidate de una reescritura mayor
   es, por definición, el punto menos maduro del proyecto. → Como **referencia local
   no es problema**; para producción en cliente convendría esperar un release estable
   v2 (o evaluar la v1 estable actual) y re-auditar.
3. **Ruta de instalación precompilada = confianza en la infraestructura del
   editor.** Las dos vías rápidas son ruedas de PyPI y binarios del CLI descargados de
   `packages.nautechsystems.io` (Cloudflare R2), con checksums sha256 servidos desde
   el mismo dominio. La verificación de checksum evita corrupción de CDN, pero no
   firma criptográfica independiente. → Para máxima garantía, **compilar desde
   fuente** (Makefile con `--locked` en Cargo y `uv sync --locked` en Python) o usar
   las ruedas de PyPI verificando attestation/Rekor, no el instalador curl del CLI.

### BAJO

4. **`build.rs` revisado y benigno.** Solo hay build scripts propios en `crates/plugin`
   (lee la versión de `rustc --version`) y `crates/core` (lee `pyproject.toml` con
   `toml`). Ninguno ejecuta descargas ni código arbitrario remoto.
5. **Descarga legítima en `testkit`.** `python/nautilus_trader/testkit/providers.py`
   descarga fixtures de test desde `raw.githubusercontent.com` por HTTPS **solo** si
   falta el directorio `test_data` local (p. ej. en build desde fuente al ejecutar
   tests). URL fija y User-Agent propio; no toca datos de usuario ni credenciales.
   Solo afecta a quien ejecuta tests, no al motor.
6. **Señales de riesgo grepeadas: todo benigno y explicable.**
   - `curl/wget`: solo scripts de CI y de instalación de herramientas de seguridad
     (osv-scanner, cargo-nextest, prek), todos HTTPS a fuentes oficiales.
   - `base64`: crate de firma criptográfica de adapters (Binance, Coinbase, OKX,
     Kalshi, Hyperliquid…) y uso en tests; nunca para ocultar payload.
   - `eval(`/`exec(`: solo `ast.literal_eval` en generación de stubs y tests (seguro);
     un `asyncio.create_subprocess_exec` en un test de integración hosteado.
   - Sin `http://` inseguro (el único match es un test que verifica que se bloquea),
     sin pastebin/ngrok/onion, sin patrones de credenciales, sin llamadas a
     `eval()`/`exec()` reales en el runtime del motor.
7. **Higiene de CI ejemplar.** Todas las `uses:` de workflows fijadas por SHA de
   commit con versión comentada; `step-security/harden-runner` (monitorización y
   bloqueo de salida de red); `make check-github-action-pins` como job de CI;
   `pull_request_target` **no** se usa; secretos solo `GITHUB_TOKEN`/publicación
   con `id-token: write` (PyPI y crates.io Trusted Publishing, sin contraseñas
   persistentes); scripts de verificación de Rekor y de cooling-down de crates.io.
   Imágenes Docker fijadas **por digest**.
8. **Conexiones externas documentadas (función del producto, no riesgo).** Los
   adapters conectan a Binance, Bybit, Coinbase Interactive, Databento, Betfair,
   Interactive Brokers, Polymarket, Kalshi, Kraken, OKX, Deribit, dYdX, Hyperliquid,
   etc. Credenciales por config/env del usuario (`.env.example` solo define
   `NAUTILUS_PATH` de datos). Es exactamente lo que un motor de trading debe hacer;
   nada contacta donde no deba.
9. **Repositorio con política de seguridad activa** (`SECURITY.md`, respuesta en 48h,
   GitHub Security Advisories, correo PGP) y OpenSSF Scorecard en CI.

## Dependencias y vulnerabilidades conocidas

- **Rust (workspace `0.70.0`, edition 2024, MSRV 1.100.1):** stack principal
  `tokio/hyper/hyper-rustls` (TLS via rustls + `aws-lc-rs`), `arrow`/`parquet` 60.2,
  `datafusion` 56, `pyo3` 0.30 (bindings), `mimalloc`, `redis`, `redb`, `object_store`
  (fs), `rust_decimal`, `blake3`, `ed25519-dalek`. Cifrado TLS moderno; FIPS
  deshabilitado deliberadamente (aws-lc-fips exige Go) y documentado.
- **Python (`2.0.0rc11`, requiere 3.13–3.15):** **cero dependencias** en runtime
  (`dependencies = []`); opcionales solo para visualización (pandas, plotly,
  kaleido, simplejson). Build con `maturin==1.16.0` fijado y `uv.lock` con
  `exclude-newer = 7 days` y `no-build-package` que **prohíbe** compilar sdists de
  terceros (falla el lock en vez de construir a ciegas).
- **Vulnerabilidades aceptadas (documentadas en `osv-scanner.toml`/`deny.toml`):**
  - `RUSTSEC-2026-0387` — crypto-bigint: fugas de timing en firma (afecta la ruta de
    signing de adapters DeFi; sin fix compatible al cierre de esta auditoría).
  - `RUSTSEC-2026-0459` — SQLx SQLite solo en lockfile (no se compila).
  - Varios crates sin mantenimiento (transitivos, build-only o dev-only).
- **No se encontraron CVEs/CVSS altas conocidas aplicables** a la versión auditada en
  la búsqueda pública del día (el proyecto no figura con avisos de seguridad
  relevantes); el escáner OSV integrado del repo es la guardia continua.

## Recomendaciones concretas

1. **Uso como referencia: compilar desde fuente**, no usar el instalador curl del
   CLI. `make build` hace `uv sync --locked` + `maturin develop --release --locked`
   con cooldown de crates.io activado (`min-publish-age = 3 days`).
2. **Fijar el commit** `3cee2aff714205b2fb365ed42bd10934bf2cca95` (o el release estable
   que se escoja) y anotarlo en el inventario. No seguir `master` a ciegas: commit del
   día = código en máxima actividad.
3. **No activar los adapters DeFi/Blockchain** (firmas on-chain con crypto-bigint) en
   este uso inicial; la ruta estándar de datos/backtest/live CEX no pasa por ahí.
4. **Credenciales nunca en el repo ni en la máquina de referencia:** solo variables de
   entorno/config local del usuario, y empezar en **paper trading / sandbox** (el
   proyecto trae adapter `sandbox` y soporte de backtest para validar sin dinero real).
5. **Si se integra en software distribuido a clientes (decisión posterior), revisar
   LGPL-3.0:** ver sección siguiente.
6. Repetir la auditoría del diff antes de cualquier actualización (el repo mueve
   cientos de commits al día).

## Implicaciones de LGPL-3.0 (software distribuido a clientes)

`nautilus_trader` es **LGPL-3.0-only** (verificado en `LICENSE` y en los manifiestos
de ambos lados). Para la asociación:

- **Uso interno/local:** sin obligaciones beyond conservar avisos de licencia.
- **Software a clientes que *usa* la librería sin modificarla:** LGPL permite
  enlazarla dinámicamente sin que el código propio se vuelva GPL. Riesgos a controlar:
  - **Enlazado dinámico, no estático.** La vía estándar (rueda de PyPI: extensión
    `.pyd`/`.so` cargada como librería separada) es enlazado dinámico y cumple el
    espíritu de LGPL. Compilar crates Rust dentro de un binario propio propio
    (enlazado estático) crea obligaciones de reenlazado que Rust no resuelve bien —
    evitar integraciones que incrusten el crate en un binario cerrado.
  - **Si modifican nautilus_trader y lo distribuyen,** las modificaciones de la
    librería deben publicarse bajo LGPL-3.0 y permitir reconstruir el binario del
    cliente con esa versión modificada (obligación de "relink" / ofrecer el fuente de
    la librería). La forma más barata y segura: **no forkarlo**; usarlo como
    dependencia intocable y poner la lógica propia en módulos aparte (Python ya lo
    facilita).
  - **Redistribuir la rueda tal cual** (instalar `nautilus-trader` de PyPI) es
    permisible con conservación de licencia y atribución; reproducir el aviso
    LGPL-3.0 y el enlace al fuente en la documentación del producto.
- Para cliente pymes, lo razonable: **instalar como dependencia estándar no
  modificada** (pip/maturin wheel) y desacoplar la lógica de estrategia en módulos
  propios. Si algún día se hiciera un fork, consultoría legal antes de distribuir.

## Pasos seguros de instalación (si se aprueba)

```bash
git clone --depth 1 https://github.com/nautechsystems/nautilus_trader
git -C nautilus_trader rev-parse HEAD   # debe ser 3cee2aff714205b2fb365ed42bd10934bf2cca95 (o el release fijado)
git -C nautilus_trader checkout <tag-release-estable>   # preferible a master

# Requisitos: Rust 1.100.1+ (MSRV = última estable), Python 3.13-3.15, uv 0.13, maturin
# Windows x86_64 está soportado (target msvc, crt-static ya configurado en .cargo/config.toml)

cd nautilus_trader
make build          # uv sync --locked + maturin develop --release --locked (con cooldown de crates.io)
# O instalar la rueda precompilada verificada de PyPI si se acepta confiar en la
# infraestructura de publicación del editor (attestations + Rekor disponibles)
```

Alternativa aislada: `.docker/nautilus_trader.dockerfile` (imágenes base fijadas por
digest) para no tocar el sistema anfitrión.

## Limitaciones de la revisión

- **Revisión estática:** no se ejecutaron build, tests, ni el Makefile; no se compiló
  el árbol Rust (el build es precisamente el momento en que los ~921 crates entran).
- Clon **shallow** (1 commit): no se verificó el historial completo ni tags/release
  previos; el análisis del diff histórico está fuera de alcance.
- No se leyó línea a línea el código del motor (~código masivo en 30+ crates y
  bindings Python): la revisión se centró en puntos de entrada de ejecución (build
  scripts, instalación, CI, tooling, red, secretos) y en muestreo del runtime Python.
- `.docker/entrypoint.sh`, `scripts/cli/install.sh` y Dockerfiles revisados por
  lectura; los workflows de CI se inspeccionaron por patrón (pins, permisos, secretos,
  `pull_request_target`), no en su totalidad línea a línea.
- La búsqueda pública de CVEs específicos del proyecto no arrojó resultados
  aplicables en el momento de la auditoría; los escáneres integrados del propio repo
  (OSV, cargo-deny, cargo vet) son la evidencia continua principal.
- Cualquier commit nuevo en `master` (actividad diaria) invalida parcialmente este
  informe: fijar hash y re-auditar diffs ante actualización.
