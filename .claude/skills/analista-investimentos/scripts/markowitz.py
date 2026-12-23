#!/usr/bin/env python3
"""Análise de Markowitz: efeito da inclusão de uma ação na carteira.

Entrada: CSV de preços ajustados por proventos (coluna de data + uma coluna por ativo,
incluindo a nova ação e, opcionalmente, o benchmark).

Exemplo:
  python markowitz.py precos.csv --pesos '{"ITUB4":0.3,"VALE3":0.3,"BOVA11":0.4}' \
      --nova WEGE3 --rf 0.105 --benchmark BOVA11 --freq 252 \
      --grid 0,0.025,0.05,0.10,0.15 --monte-carlo 20000 --setores '{"ITUB4":"Financeiro",...}'

Saídas: estatísticas por ativo, matrizes de correlação/covariância, comparação
A (original) x B/C (pesos da nova ação), contribuição ao risco e carteira de máximo Sharpe
simulada (Monte Carlo, sem venda a descoberto). Retornos HISTÓRICOS, não esperados.
"""
import argparse, json, sys
import numpy as np
import pandas as pd
pd.set_option("display.width", 200); pd.set_option("display.max_columns", 50)


def max_drawdown(r):
    cum = (1 + r).cumprod()
    return float((cum / cum.cummax() - 1).min())


def stats(r, rf, freq, bench=None):
    mu = (1 + r).prod() ** (freq / len(r)) - 1          # retorno anualizado geométrico
    vol = r.std(ddof=1) * np.sqrt(freq)
    rf_p = (1 + rf) ** (1 / freq) - 1
    down = np.minimum(r - rf_p, 0)
    dd = np.sqrt((down ** 2).mean()) * np.sqrt(freq)
    out = {"retorno_anual": mu, "vol_anual": vol,
           "sharpe": (mu - rf) / vol if vol else np.nan,
           "sortino": (mu - rf) / dd if dd else np.nan,
           "max_drawdown": max_drawdown(r)}
    if bench is not None:
        ex, exb = r - rf_p, bench - rf_p
        out["beta"] = float(np.cov(ex, exb, ddof=1)[0, 1] / exb.var(ddof=1))
    return out


def risk_contrib(w, cov):
    sp = np.sqrt(w @ cov @ w)
    mcr = cov @ w / sp
    return w * mcr / sp  # fração da volatilidade total


def main():
    p = argparse.ArgumentParser()
    p.add_argument("csv")
    p.add_argument("--pesos", required=True, help="JSON {ativo: peso} da carteira atual")
    p.add_argument("--nova", required=True, help="ticker da ação candidata")
    p.add_argument("--rf", type=float, required=True, help="taxa livre de risco anual (ex. 0.105)")
    p.add_argument("--benchmark")
    p.add_argument("--freq", type=int, default=252, help="252 diário, 52 semanal, 12 mensal")
    p.add_argument("--grid", default="0,0.025,0.05,0.10,0.15")
    p.add_argument("--monte-carlo", type=int, default=0)
    p.add_argument("--setores", help="JSON {ativo: setor}")
    a = p.parse_args()

    px = pd.read_csv(a.csv, index_col=0, parse_dates=True).sort_index()
    pesos = json.loads(a.pesos)
    ativos = list(pesos) + ([a.nova] if a.nova not in pesos else [])
    falt = [t for t in ativos + ([a.benchmark] if a.benchmark else []) if t not in px.columns]
    if falt:
        sys.exit(f"DADOS INSUFICIENTES: colunas ausentes no CSV: {falt}")
    r = px.pct_change().dropna(how="any")
    if len(r) < a.freq:
        print(f"AVISO: apenas {len(r)} observações (< 1 ano) — estimativas pouco confiáveis.")
    bench = r[a.benchmark] if a.benchmark else None
    R = r[ativos]
    print(f"Período: {R.index[0].date()} a {R.index[-1].date()} ({len(R)} obs.)  Rf={a.rf:.2%}\n")

    print("== Estatísticas por ativo (históricas) ==")
    print(pd.DataFrame({t: stats(R[t], a.rf, a.freq, bench) for t in ativos}).T.round(4), "\n")
    print("== Correlação ==\n", R.corr().round(3), "\n")
    cov = R.cov().values * a.freq
    print("== Covariância anualizada ==\n", pd.DataFrame(cov, ativos, ativos).round(5), "\n")

    w0 = np.array([pesos.get(t, 0.0) for t in ativos]); w0 = w0 / w0.sum()
    linhas = []
    for g in [float(x) for x in a.grid.split(",")]:
        w = w0 * (1 - g) if a.nova not in pesos else w0.copy()
        if a.nova not in pesos:
            w[ativos.index(a.nova)] = g
        rp = R.values @ w
        s = stats(pd.Series(rp, R.index), a.rf, a.freq, bench)
        s["peso_nova"] = g
        s["n_efetivo"] = 1 / np.sum(w ** 2)
        s["contrib_risco_nova"] = risk_contrib(w, cov)[ativos.index(a.nova)]
        if a.setores:
            st = json.loads(a.setores)
            ws = pd.Series(w, ativos).groupby(lambda t: st.get(t, "N/D")).sum()
            s["hhi_setorial"] = float((ws ** 2).sum())
        linhas.append(s)
    print("== A (peso 0) x B/C (pesos alternativos da nova ação) ==")
    print(pd.DataFrame(linhas).set_index("peso_nova").round(4), "\n")

    print("== Contribuição ao risco — carteira original ==")
    print(pd.Series(risk_contrib(w0, cov), ativos).round(4), "\n")

    if a.monte_carlo:
        rng = np.random.default_rng(42)
        W = rng.dirichlet(np.ones(len(ativos)), a.monte_carlo)
        mu = R.mean().values * a.freq  # média aritmética anualizada
        rets, vols = W @ mu, np.sqrt(np.einsum("ij,jk,ik->i", W, cov, W))
        sh = (rets - a.rf) / vols
        i, j = sh.argmax(), vols.argmin()
        print(f"== Monte Carlo ({a.monte_carlo} carteiras, sem short) ==")
        print("Máx. Sharpe:", {t: round(float(x), 3) for t, x in zip(ativos, W[i])}, f"ret={rets[i]:.2%} vol={vols[i]:.2%} sharpe={sh[i]:.2f}")
        print("Mín. variância:", {t: round(float(x), 3) for t, x in zip(ativos, W[j])}, f"ret={rets[j]:.2%} vol={vols[j]:.2%}")
        print("ATENÇÃO: pesos ótimos baseados em médias históricas são instáveis (erro de estimação).")


if __name__ == "__main__":
    main()
