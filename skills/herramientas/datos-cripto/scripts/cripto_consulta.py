#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
cripto_consulta.py — Consultas de datos cripto: CoinGecko (mercado) + DefiLlama (on-chain).

Pensado para la asociacion: solo biblioteca estandar de Python (sin dependencias),
con presupuesto local de llamadas mensuales a CoinGecko y bloqueo duro para no
superarlo. DefiLlama es gratis e ilimitado, no se contabiliza.

Reglas de calidad (docs CoinGecko "AI agents"):
  1. Resolver IDs SIEMPRE antes de consultar (la cache evita repetir llamadas).
  2. Las salidas incluyen unidad (USD/EUR) siempre.
  3. Campos ausentes se muestran como "N/D" (nulo sin cascar).
  4. Batch por defecto: muchos pares en una sola llamada (cada llamada cuenta 1).
  5. Atribucion: cada salida lleva "Datos: CoinGecko" (obligatorio en plan Demo).

Comandos:
  resolver <consulta>          -> busca el ID de CoinGecko de un token
  precio <pares o ids>         -> precio actual (batch). Acepta nombres de la watchlist
  mercado <pares o ids>        -> radiografia: precio, mcap, volumen, 24h (batch)
  ohlc <pares o ids>           -> velas OHLC (--dias 30 por defecto, max 360 en Demo)
  trending                     -> lo mas buscado hoy
  watchlist                    -> radiografia de TODA la watchlist en 1 llamada
  tvl [protocolo]              -> TVL: top 10 o la de un protocolo (DefiLlama)
  fees <protocolo>             -> fees e ingresos de un DEX/protocolo (DefiLlama)
  yields                       -> pools con mejor APY, TVL > 1M$ (DefiLlama)
  presupuesto                  -> consumo del mes de CoinGecko
Extra: --reiniciar-contador  (resetea el contador, pide confirmacion)
       --divisa eur|usd      (moneda de las salidas; usd por defecto)

Variables de entorno:
  COINGECKO_API_KEY             -> key Demo (cabecera x-cg-demo-api-key)
  COINGECKO_ENV                 -> "pro" para pro-api.coingecko.com (cabecera x-cg-pro-api-key)
  COINGECKO_PRESUPUESTO_MENSUAL -> presupuesto (default 9000, techo Demo: 10000)

Uso tipico (Windows):
  python cripto_consulta.py precio BTC,ETH,SOL
  python cripto_consulta.py watchlist
  python cripto_consulta.py tvl
"""

import json
import os
import sys
import time
import urllib.request
import urllib.error
from datetime import datetime, date
from pathlib import Path

# ---------------------------------------------------------------------------
# Configuracion
# ---------------------------------------------------------------------------

CARPETA_DATOS = Path.home() / ".cripto_datos"
FICHERO_USO = CARPETA_DATOS / "uso_coingecko.json"
FICHERO_RESUELTOS = CARPETA_DATOS / "resueltos.json"

BASE_DEMO = "https://api.coingecko.com/api/v3"
BASE_PRO = "https://pro-api.coingecko.com/api/v3"
DEFILLAMA = "https://api.llama.fi"
DEFILLAMA_YIELDS = "https://yields.llama.fi"

PRESUPUESTO = int(os.environ.get("COINGECKO_PRESUPUESTO_MENSUAL", "9000"))
INTERVALO_MIN_SEG = 0.65  # demo: 100 llamadas/min -> no pegamos mas rapido que esto

# Watchlist de la asociacion: par TradingView -> id de CoinGecko
# (verificado el 2026-11-12; el resolver cubre cualquier otro)
WATCHLIST = {
    "BTCUSD": "bitcoin", "ETHUSDT": "ethereum", "SOLUSDT": "solana",
    "ATOMUSDT": "cosmos", "DOTUSDT": "polkadot", "ARBUSDT": "arbitrum",
    "GALAUSDT": "gala", "GASUSDT": "gas", "IOTAUSDT": "iota",
    "KSMUSDT": "kusama", "SNXUSDT": "havven",
    "EWTUSDT": "energy-web-token", "THETAUSDT": "theta-token",
    "TIAUSDT": "celestia", "TONUSDT": "the-open-network",
    "XMRUSD": "monero", "XRPUSDT": "ripple", "DOGEUSDT": "dogecoin",
    "BONKUSDT": "bonk", "FLOKIUSDT": "floki", "NOTUSDT": "notcoin",
    "SHIBUSDC": "shiba-inu", "PEPEUSDT": "pepe", "MYXUSDT": "myx-finance",
}

# ---------------------------------------------------------------------------
# Presupuesto y ritmo (solo CoinGecko; DefiLlama no consume)
# ---------------------------------------------------------------------------

def _carpeta():
    CARPETA_DATOS.mkdir(parents=True, exist_ok=True)
    return CARPETA_DATOS

def _leer_uso():
    try:
        dato = json.loads(FICHERO_USO.read_text(encoding="utf-8"))
    except Exception:
        dato = {}
    mes = date.today().strftime("%Y-%m")
    if dato.get("mes") != mes:  # reinicio automatico con el mes
        dato = {"mes": mes, "llamadas": 0, "detalle": {}}
    return dato

def _guardar_uso(dato):
    _carpeta()
    FICHERO_USO.write_text(json.dumps(dato, ensure_ascii=False, indent=1),
                           encoding="utf-8")

def registrar_llamada(endpoint):
    dato = _leer_uso()
    dato["llamadas"] += 1
    dato["detalle"][endpoint] = dato["detalle"].get(endpoint, 0) + 1
    _guardar_uso(dato)
    return dato["llamadas"]

def comprobar_presupuesto():
    """Bloqueo duro: se niega a llamar si el presupuesto esta agotado."""
    uso = _leer_uso()
    if uso["llamadas"] >= PRESUPUESTO:
        print(f"X PRESUPUESTO AGOTADO: {uso['llamadas']}/{PRESUPUESTO} llamadas "
              f"CoinGecko este mes ({uso['mes']}).")
        print("  Alternativa gratuita: DefiLlama (tvl / fees / yields) cubre precio, TVL y APY.")
        print("  Para revisar:  python cripto_consulta.py presupuesto")
        sys.exit(1)

def presupuesto_info():
    uso = _leer_uso()
    restantes = max(PRESUPUESTO - uso["llamadas"], 0)
    print(f"Presupuesto CoinGecko ({uso['mes']}): "
          f"{uso['llamadas']} usadas | {restantes} restantes de {PRESUPUESTO}")
    for k, v in sorted(uso["detalle"].items(), key=lambda x: -x[1]):
        print(f"   {k:20s} {v}")
    print("(El plan Demo tiene 10.000/mes; hay 1.000 de reserva para usos externos "
          "a este script, p. ej. el MCP.)")

# ---------------------------------------------------------------------------
# HTTP
# ---------------------------------------------------------------------------

def _http(url, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": "SKILLS_PARA_TODOS/1.0",
                                               **(headers or {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def _cg(url, endpoint):
    """Llamada a CoinGecko con presupuesto, ritmo y key demo/pro."""
    comprobar_presupuesto()
    base = BASE_PRO if os.environ.get("COINGECKO_ENV", "").lower() == "pro" else BASE_DEMO
    headers = {}
    key = os.environ.get("COINGECKO_API_KEY")
    if key:
        h = "x-cg-pro-api-key" if base == BASE_PRO else "x-cg-demo-api-key"
        headers[h] = key
    try:
        dato = _http(base + url, headers)
    except urllib.error.HTTPError as e:
        if e.code == 429:
            print("X Limite de ritmo alcanzado (429). Espera unos segundos y reintenta.")
        elif e.code == 401:
            print("X Key invalida (401). Revisa COINGECKO_API_KEY en el entorno.")
        else:
            print(f"X Error HTTP {e.code}: {e.read().decode()[:200]}")
        sys.exit(1)
    registrar_llamada(endpoint)
    time.sleep(INTERVALO_MIN_SEG)
    return dato

def _llama(url):
    try:
        return _http(url)
    except urllib.error.HTTPError as e:
        print(f"X Error DefiLlama HTTP {e.code}")
        sys.exit(1)

# ---------------------------------------------------------------------------
# Resolver (regla 1: ID antes que nombre) con cache local
# ---------------------------------------------------------------------------

def _leer_resueltos():
    try:
        return json.loads(FICHERO_RESUELTOS.read_text(encoding="utf-8"))
    except Exception:
        return {}

def _guardar_resueltos(d):
    _carpeta()
    FICHERO_RESUELTOS.write_text(json.dumps(d, ensure_ascii=False, indent=1),
                                 encoding="utf-8")

def resolver_id(consulta, usar_cache=True):
    """Devuelve (id_coin_gecko, nombre) para una consulta por nombre o simbolo."""
    consulta = consulta.strip().lower()
    if consulta in WATCHLIST:  # alias de la watchlist
        consulta = WATCHLIST[consulta]
    resueltos = _leer_resueltos() if usar_cache else {}
    if consulta in resueltos:
        r = resueltos[consulta]
        return r["id"], r["nombre"]
    busqueda = _cg(f"/search?query={urllib.request.quote(consulta)}", "search")
    monedas = busqueda.get("coins", [])
    if not monedas:
        print(f"X Sin resultados para '{consulta}'.")
        sys.exit(1)
    c = monedas[0]
    resueltos[consulta] = {"id": c["id"], "nombre": c["name"]}
    _guardar_resueltos(resueltos)
    return c["id"], c["name"]

def resolver_varios(entradas):
    """Lista de entradas -> lista de IDs CoinGecko (batch-friendly)."""
    ids, nombres = [], {}
    for e in entradas:
        cid, nombre = resolver_id(e)
        ids.append(cid)
        nombres[cid] = nombre
    return ids, nombres

# ---------------------------------------------------------------------------
# Salidas (regla 2: unidades; regla 3: N/D)
# ---------------------------------------------------------------------------

def fmt(x, unidad="USD", decimales=6):
    if x in (None, "", 0) or (isinstance(x, float) and x != x):
        return f"N/D{'' if not unidad else ' ' + unidad}"
    return f"{x:,.{decimales}g} {unidad}"

def mostrar_mercado(fila, divisa):
    sym = (fila.get("symbol") or "?").upper()
    print(f"  {sym:7s} {(fila.get('name') or '?')[:18]:18s} "
          f"{fmt(fila.get('current_price'), divisa.upper(), 8):>20s}  "
          f"mcap {fmt(fila.get('market_cap'), divisa.upper(), 6):>18s}  "
          f"24h {('N/D' if fila.get('price_change_percentage_24h') is None else format(fila.get('price_change_percentage_24h'), '+.2f') + '%')}")

# ---------------------------------------------------------------------------
# Comandos CoinGecko
# ---------------------------------------------------------------------------

def cmd_resolver(consulta):
    cid, nombre = resolver_id(consulta, usar_cache=False)
    print(f"  '{consulta}' -> id: {cid}  ({nombre})  [Datos: CoinGecko]")

def cmd_precio(entradas, divisa):
    ids, nombres = resolver_varios(entradas)
    url = f"/simple/price?ids={','.join(ids)}&vs_currencies={divisa}" \
          f"&include_market_cap=true&include_24hr_vol=true&include_24hr_change=true"
    d = _cg(url, "simple_price")
    print(f"== PRECIO ACTUAL ({divisa.upper()}) ==")
    for cid, v in d.items():
        chg = "N/D" if v.get(f"{divisa}_24h_change") is None else \
              f"{v[f'{divisa}_24h_change']:+.2f}%"
        print(f"  {(nombres.get(cid) or cid)[:20]:20s} "
              f"{fmt(v.get(divisa), divisa.upper(), 8):>20s}  24h {chg}")
    print("\n[Datos: CoinGecko]")

def cmd_mercado(entradas, divisa):
    ids, _ = resolver_varios(entradas)
    url = f"/coins/markets?vs_currency={divisa}&ids={','.join(ids)}" \
          f"&order=market_cap_desc&per_page=250"
    d = _cg(url, "coins_markets")
    print(f"== MERCADO ({divisa.upper()}) ==")
    for fila in d:
        mostrar_mercado(fila, divisa)
    print("\n[Datos: CoinGecko]")

def cmd_watchlist(divisa):
    ids = list(set(WATCHLIST.values()))
    url = f"/coins/markets?vs_currency={divisa}&ids={','.join(ids)}" \
          f"&order=market_cap_desc&per_page=250"
    d = _cg(url, "coins_markets")
    print(f"== WATCHLIST DE LA ASOCIACION ({len(d)} de {len(ids)} pares, {divisa.upper()}) ==")
    for fila in d:
        mostrar_mercado(fila, divisa)
    faltan = [k for k, v in WATCHLIST.items() if v not in {f.get('id') for f in d}]
    if faltan:
        print(f"\n  Sin datos en esta llamada: {', '.join(faltan)}")
    print("\n[Datos: CoinGecko]")

def cmd_ohlc(entradas, divisa, dias):
    dias = min(max(dias, 1), 360)  # Demo: historico OHLC hasta 1 ano
    for e in entradas:
        cid, nombre = resolver_id(e)
        d = _cg(f"/coins/{cid}/ohlc?vs_currency={divisa}&days={dias}", "ohlc")
        print(f"== OHLC {nombre} ({dias} dias, {divisa.upper()}) ==")
        if not d:
            print("  Sin datos OHLC para ese rango.")
            continue
        for o in d[-10:]:
            fecha = datetime.fromtimestamp(o[0] / 1000).strftime("%Y-%m-%d %H:%M")
            print(f"  {fecha}  "
                  f"A {fmt(o[1], divisa.upper(), 8):>16s}  "
                  f"M {fmt(o[2], divisa.upper(), 8):>16s}  "
                  f"m {fmt(o[3], divisa.upper(), 8):>16s}  "
                  f"C {fmt(o[4], divisa.upper(), 8):>16s}")
        print(f"  (... {len(d)} velas en total; ultimas 10 mostradas)\n")
    print("[Datos: CoinGecko]")

def cmd_trending():
    d = _cg("/search/trending", "trending")
    print("== TENDENCIAS DE BUSQUEDA (24h) ==")
    for i in d.get("coins", [])[:10]:
        c = i["item"]
        print(f"  {c['symbol']:10s} {c['name'][:22]:22s} "
              f"rank {c.get('market_cap_rank') or 'N/D'}")
    print("\n[Datos: CoinGecko]")

# ---------------------------------------------------------------------------
# Comandos DefiLlama (gratis, ilimitado)
# ---------------------------------------------------------------------------

def cmd_tvl(protocolo):
    if not protocolo:
        protos = _llama(f"{DEFILLAMA}/protocols")
        top = sorted(protos, key=lambda x: x.get("tvl", 0) or 0, reverse=True)[:10]
        print("== TOP 10 PROTOCOLOS POR TVL ==")
        for t in top:
            cat = t.get("category") or "N/D"
            print(f"  {t['name'][:24]:24s} {t['tvl']/1e9:9.2f} B USD  ({cat})")
        print("\n[Datos: DefiLlama]")
    else:
        tvl = _llama(f"{DEFILLAMA}/tvl/{protocolo}")
        print(f"  TVL de '{protocolo}': {fmt(tvl, 'USD', 6)}  [Datos: DefiLlama]")

def cmd_fees(protocolo):
    d = _llama(f"{DEFILLAMA}/summary/fees/{protocolo}?dataType=dailyFees")
    total = d.get("total24h")
    print(f"== FEES DE '{protocolo}' ==")
    print(f"  Fees 24h:    {fmt(total, 'USD', 6)}")
    if d.get("totalDataChart"):
        primero, ultimo = d["totalDataChart"][0], d["totalDataChart"][-1]
        desde = datetime.fromtimestamp(primero[0]).date()
        print(f"  Historial:   {len(d['totalDataChart'])} dias (desde {desde})")
    print("\n[Datos: DefiLlama]")

def cmd_yields():
    d = _llama(f"{DEFILLAMA_YIELDS}/pools")
    pools = [p for p in d.get("data", []) if (p.get("tvlUsd") or 0) > 1e6]
    top = sorted(pools, key=lambda x: x.get("apy") or 0, reverse=True)[:10]
    print("== TOP POOLS APY (TVL > 1M USD) ==")
    for p in top:
        apy = p.get("apy")
        print(f"  {p['symbol'][:16]:16s} {p['project'][:16]:16s} "
              f"APY {'N/D' if apy is None else f'{apy:.1f}%':>7s}  "
              f"TVL {p['tvlUsd']/1e6:9.1f} M USD  ({p.get('chain','N/D')})")
    print("\n[Datos: DefiLlama]")

# ---------------------------------------------------------------------------

def main():
    args = sys.argv[1:]
    if "--reiniciar-contador" in args:
        confirmado = input("Seguro que quieres reiniciar el contador de llamadas? (escribe SI): ")
        if confirmado.strip() == "SI":
            _guardar_uso({"mes": date.today().strftime("%Y-%m"),
                          "llamadas": 0, "detalle": {}})
            print("Contador reiniciado.")
        sys.exit(0)

    divisa = "usd"
    if "--divisa" in args:
        i = args.index("--divisa")
        divisa = args[i + 1].lower()
        del args[i:i + 2]

    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return

    cmd, *resto = args
    if cmd == "presupuesto":
        presupuesto_info()
    elif cmd == "resolver" and resto:
        cmd_resolver(" ".join(resto))
    elif cmd == "precio" and resto:
        cmd_precio(" ".join(resto).split(","), divisa)
    elif cmd == "mercado" and resto:
        cmd_mercado(" ".join(resto).split(","), divisa)
    elif cmd == "watchlist":
        cmd_watchlist(divisa)
    elif cmd == "ohlc" and resto:
        dias = 30
        if "--dias" in resto:
            i = resto.index("--dias")
            dias = int(resto[i + 1])
            del resto[i:i + 2]
        cmd_ohlc(" ".join(resto).split(","), divisa, dias)
    elif cmd == "trending":
        cmd_trending()
    elif cmd == "tvl":
        cmd_tvl(resto[0] if resto else None)
    elif cmd == "fees" and resto:
        cmd_fees(resto[0])
    elif cmd == "yields":
        cmd_yields()
    else:
        print(__doc__)
        sys.exit(1)

if __name__ == "__main__":
    main()
