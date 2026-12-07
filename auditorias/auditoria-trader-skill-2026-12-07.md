# Auditoría de repositorio — Jakeschincariol/trader-skill

**Fecha:** 2026-12-07 · **Método:** `auditoria-repo-github` (clon shallow a carpeta temporal
`%TEMP%\opencode\auditoria-trader-skill`, revisión estática, sin ejecutar código ni tests)
**Finalidad prevista:** pack de 11 skills Claude para investigación bursátil (copiar carteras
vía 13F, seguimiento de noticias y divulgaciones del Congreso US, dimensionado de presupuesto,
ticket de orden con aprobación humana). Candidato a uso personal del socio y referencia del
catálogo; instalación en cliente solo bajo decisión posterior.
**Revisión basada en:** `main` @ `5189e79` (único commit, "The Trader skill: 11 Claude skills,
v1.0", 2026-10-14).

## Veredicto: APTO CON LIMITACIONES · Riesgo global: BAJO

Sin hallazgos críticos ni de riesgo alto. El código es Python **solo stdlib** (sin
`requirements.txt`, cero dependencias pip), legible y con suite de tests propia con fixtures
offline. Sin ofuscación, sin persistencia, sin descargas de binarios, sin secretos
hardcodeados. Las limitaciones son de **gobernanza del proyecto** (1 commit, PRs sin
revisar) y de **alcance financiero** (data con retraso legal, no es asesoramiento).

## Hallazgos (por gravedad)

### MEDIO (gobernanza supply-chain)
1. **Historial de un solo commit y 5 PRs externos sin fusionar.** Todo el repo llegó en un
   push del 2026-10-14; no hay trazabilidad de revisión ni releases (0 releases). 6 issues
   abiertos, 5 PRs pendientes sin revisión del autor. → Instalar solo como copia local
   verificada (hash del commit `5189e79`), no como plugin de marketplace que se actualiza
   solo. Cualquier actualización futura = re-auditoría del diff.
2. **El skill de broker delega la ejecución en un MCP externo (`alpaca-mcp-server` vía
   `uvx`).** `ticket.py` NO contacta Alpaca: solo renderiza tickets y registra el log de
   decisión. La orden real la coloca el servidor MCP que el usuario instala aparte, y que
   `uvx` descarga de PyPI en el primer arranque (superficie supply-chain estándar de uvx).
   Mitigaciones que trae el propio repo: `ALPACA_PAPER_TRADE: "true"` en la config de
   ejemplo, claves solo en fichero local ("paste your paper key here, in this file only",
   nunca en el chat), `trader-risk` obligatorio previo y `ticket.py approve` que exige un
   "sí" explícito para UNA orden concreta (un sí no cubre lotes ni órdenes distintas).
   → Si se activa broker: mantener paper trading, revisar el diff de `alpaca-mcp-server`
   antes de cada `uvx` (fijar versión) y no dar jamás claves live al entorno del agente.

### BAJO
3. **Subprocess único y benigno:** `trader-pelosi/ptr.py` llama `pdftotext` (Poppler) vía
   `shutil.which` para parsear los PDFs de divulgaciones del Congreso; si no está instalado,
   devuelve `None` con degradación limpia. No descarga el binario; hay que instalarlo a mano.
   Timeout de 60 s. Sin riesgo apreciable.
4. **Solo datos públicos y gratis, con sus limitaciones:** dominios contactados son SEC
   (`data.sec.gov`, `efts.sec.gov`, `www.sec.gov`), House Clerk (disclosures-clerk.house.gov),
   Yahoo Finance (RSS + endpoint no oficial de gráficos), Stooq, OpenFIGI y el calendario
   horario de NYSE. Los 13F se publican trimestralmente con retraso (lo que ves es lo que
   *tenían*, no lo que *tienen*); las operaciones del Congreso se divulgan hasta 45 días
   después (STOCK Act): es información pública, no privilegiada. Yahoo endpoint no oficial:
   puede cambiar sin aviso. → No usar como fuente de decisión urgente; contrastar con el
   broker antes de operar.
5. **Variables de entorno esperadas y benignas:** `SEC_USER_AGENT` (requisito de SEC para
   identificarse) y `OPENFIGI_API_KEY` (opcional). No lee credenciales de navegador, llaveros
   ni SSH. Sin `eval`/`exec`/base64; imports solo stdlib (`urllib`, `xml.etree`, `csv`…).
6. **No es asesoramiento financiero y no hay historial de resultados.** A diferencia del
   pack hermano crypto (`crypto-trader-skill`, que publicó su backtest de 37.401 trades
   admitiendo que ningún setup tuvo edge tras costes), este pack no incluye backtesting ni
   métricas propias. `trader-tax` hace aritmética de lots/wash-sale explícitamente marcada
   como "no es consejo fiscal".

## Dependencias y vulnerabilidades conocidas

- **Pack:** Python 3.8+, stdlib únicamente. Nada que pip-installar. Sin package.json,
  Dockerfile, workflows de GitHub ni scripts de instalación.
- **Externo opcional:** `alpaca-mcp-server` (PyPI, vía uvx) — solo si se quiere broker.
  En esta revisión no se detectaron CVEs aplicables al código del pack (superficie mínima:
  parseo XML/CSV/JSON de fuentes públicas; los XML se leen con `xml.etree`, que no resuelve
  entidades externas en la práctica de este uso).

## Recomendaciones concretas

1. Instalación permitida **como copia de carpetas** (`trader-*` → carpeta de skills),
   fijando el commit `5189e79`, no como plugin auto-actualizable.
2. Empezar por las skills de solo lectura (`copycat`, `analyst`, `screener`, `news`,
   `pelosi`); `trader-broker` queda **desactivado por defecto** y solo se activa en paper
   con las dos reglas: claves en fichero local y `ALPACA_PAPER_TRADE=true`.
3. Registrar el uso en el inventario; si algún día entra en una máquina de cliente,
   repetir auditoría sobre la versión exacta desplegada.

## Pasos seguros de instalación (si se aprueba)

```bash
git clone https://github.com/Jakeschincariol/trader-skill.git   # o descargar tarball
git -C trader-skill rev-parse HEAD                              # debe ser 5189e79...
# revisar diff de cualquier actualización antes de copiar
cp -r trader-skill/trader-* <carpeta-de-skills>/                # sin ejecutar nada aún
# SEC exige identificarse: config con "sec_user_agent": "Nombre email" (solo lectura pública)
```

## Limitaciones de la revisión

- Revisión estática: no se ejecutaron tests, scripts ni Skills (requiere aprobación explícita).
- No se auditó `alpaca-mcp-server` (proyecto externo, PyPI) — requisito previo si se activa broker.
- Fixture `tests/fixtures/trader-pelosi/2026FD.zip` contiene datos de ejemplo; revisados por
  listado, no descomprimidos individualmente.
- El repo es joven (2 meses, 1 commit): la auditoría cubre esa versión; cualquier commit
  nuevo invalida este informe.
