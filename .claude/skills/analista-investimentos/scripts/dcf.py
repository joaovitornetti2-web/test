#!/usr/bin/env python3
"""DCF (FCFF) com WACC via CAPM, matriz de sensibilidade WACC x g e cenários.

Uso: python dcf.py premissas.json
Todas as premissas devem vir de fontes declaradas no relatório — o script não inventa nada.

Formato do JSON (valores em mesma moeda/unidade, nominal):
{
  "receita_base": 1000.0,             # receita do último ano (ano 0)
  "crescimento": [0.08,0.07,0.06,0.05,0.05],   # por ano de projeção
  "margem_ebit": [0.15,0.15,0.16,0.16,0.16],
  "aliquota": 0.34,
  "da_pct_receita": 0.04, "capex_pct_receita": 0.06, "cg_pct_receita": 0.10,
  "rf": 0.11, "beta": 1.0, "premio_mercado": 0.055, "premio_pais": 0.0,
  "kd": 0.13, "peso_divida": 0.30,     # D/V alvo
  "g_terminal": 0.045,
  "divida_liquida": 300.0, "minoritarios": 0.0, "acoes": 100.0, "preco": 12.0,
  "cenarios": {"pessimista": {"crescimento_delta": -0.03, "margem_delta": -0.02, "wacc_delta": 0.01},
               "otimista":   {"crescimento_delta":  0.02, "margem_delta":  0.01, "wacc_delta": -0.005}}
}
"""
import json, sys
import numpy as np


def wacc(p, delta=0.0):
    ke = p["rf"] + p["beta"] * p["premio_mercado"] + p.get("premio_pais", 0)
    wd = p["peso_divida"]
    return ke * (1 - wd) + p["kd"] * (1 - p["aliquota"]) * wd + delta, ke


def valuation(p, w, g, cdelta=0.0, mdelta=0.0):
    rec, pv, fcfs = p["receita_base"], 0.0, []
    for t, (cr, mg) in enumerate(zip(p["crescimento"], p["margem_ebit"]), 1):
        prev, rec = rec, rec * (1 + cr + cdelta)
        nopat = rec * (mg + mdelta) * (1 - p["aliquota"])
        fcf = nopat + rec * p["da_pct_receita"] - rec * p["capex_pct_receita"] - (rec - prev) * p["cg_pct_receita"]
        fcfs.append(fcf); pv += fcf / (1 + w) ** t
    if w <= g:
        return None
    n = len(fcfs)
    vt = fcfs[-1] * (1 + g) / (w - g)
    pv_vt = vt / (1 + w) ** n
    ev = pv + pv_vt
    eq = ev - p["divida_liquida"] - p.get("minoritarios", 0)
    return {"fcfs": fcfs, "ev": ev, "pv_vt_pct": pv_vt / ev, "equity": eq, "por_acao": eq / p["acoes"]}


def main():
    p = json.load(open(sys.argv[1]))
    req = ["receita_base", "crescimento", "margem_ebit", "aliquota", "da_pct_receita", "capex_pct_receita",
           "cg_pct_receita", "rf", "beta", "premio_mercado", "kd", "peso_divida", "g_terminal",
           "divida_liquida", "acoes"]
    falt = [k for k in req if k not in p]
    if falt:
        sys.exit(f"DADOS INSUFICIENTES: premissas ausentes: {falt}")
    w, ke = wacc(p)
    g = p["g_terminal"]
    base = valuation(p, w, g)
    print(f"Ke (CAPM) = {ke:.2%}   WACC = {w:.2%}   g terminal = {g:.2%}")
    print("FCFF projetados:", [round(x, 1) for x in base["fcfs"]])
    print(f"EV = {base['ev']:.1f}  (valor terminal = {base['pv_vt_pct']:.0%} do EV)")
    print(f"Equity = {base['equity']:.1f}   Valor justo/ação = {base['por_acao']:.2f}")
    if "preco" in p:
        ms = (base["por_acao"] - p["preco"]) / base["por_acao"]
        print(f"Preço = {p['preco']:.2f}   Margem de segurança = {ms:.1%}")

    print("\nMatriz de sensibilidade (valor/ação) — linhas WACC, colunas g:")
    ws = [w + d for d in (-0.02, -0.01, 0, 0.01, 0.02)]
    gs = [g + d for d in (-0.01, -0.005, 0, 0.005, 0.01)]
    print("WACC\\g  " + "".join(f"{x:>9.2%}" for x in gs))
    for wi in ws:
        row = [valuation(p, wi, gi) for gi in gs]
        print(f"{wi:>7.2%} " + "".join(f"{r['por_acao']:>9.2f}" if r else f"{'n/a':>9}" for r in row))

    print("\nMatriz crescimento (Δ p.p.) x margem (Δ p.p.):")
    cds, mds = (-0.03, -0.015, 0, 0.015, 0.03), (-0.03, -0.015, 0, 0.015, 0.03)
    print("Δcresc\\Δmarg" + "".join(f"{m:>9.1%}" for m in mds))
    for c in cds:
        print(f"{c:>11.1%} " + "".join(f"{valuation(p, w, g, c, m)['por_acao']:>9.2f}" for m in mds))

    print("\nCenários:")
    print(f"  base: {base['por_acao']:.2f}")
    for nome, c in p.get("cenarios", {}).items():
        r = valuation(p, w + c.get("wacc_delta", 0), g + c.get("g_delta", 0),
                      c.get("crescimento_delta", 0), c.get("margem_delta", 0))
        print(f"  {nome}: {r['por_acao']:.2f}" if r else f"  {nome}: inválido (WACC <= g)")


if __name__ == "__main__":
    main()
