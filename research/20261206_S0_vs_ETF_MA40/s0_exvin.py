import io, contextlib, os
src = open("s0_20w_rs.py").read().split("\nR = {}")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
X = pd.read_csv("vni_exvin_daily.csv", index_col=0, parse_dates=True)
lv = (1 + X.r_exvin.fillna(0)).cumprod()
wk = lv.resample(rule).last()
ok_ex = (wk >= wk.rolling(40).mean()).where(wk.rolling(40).mean().notna()).reindex(weeks)
ok40_vni = ok40.copy()
ok40_ex = ok_ex.where(ok_ex.notna(), ok40_vni).astype(bool)
lvd = lv.reindex(days).ffill()
RSok_ex = (Cl.ffill().pct_change(20).sub(lvd.pct_change(20), axis=0)).resample(rule).last().reindex(weeks) > 0
R = {}
for nm, gate, bo in [("S0", ok40_vni, None), ("S0_RS", ok40_vni, RSok), ("E1", ok40_ex, None), ("E2", ok40_ex, RSok_ex)]:
    ok40 = gate
    r, e = simulate(tg2(sc52, bo), 0.002, fix=True)
    R[nm] = r + (1-e)*DR(0.04)
ok40 = ok40_vni
yr = lambda r: ((1+r).groupby(r.index.year).prod()-1)*100
Y = pd.DataFrame({k: yr(v) for k, v in R.items()}).loc[2013:2026]
Y["tuan_cong_khac"] = (ok40_ex != ok40_vni).groupby(weeks.year).sum().reindex(Y.index)
print(Y.round(1).to_string())
def cg(r, a="2013-01-01", b="2026-12-31"):
    x = r[(r.index >= a) & (r.index <= b)]; eq = (1+x).cumprod(); y = (x.index[-1]-x.index[0]).days/365.25
    return round((eq.iloc[-1]**(1/y)-1)*100, 2), round(((eq/eq.cummax())-1).min()*100, 1)
for k, v in R.items(): print(k, cg(v), "2025-26:", cg(v, "2025-01-01"))
Y.to_csv("lai_nam_exvin.csv")
