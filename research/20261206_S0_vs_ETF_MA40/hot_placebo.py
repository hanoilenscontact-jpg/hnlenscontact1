import io, contextlib, os, sys
src = open("s0_20w_rs.py").read().split("\nR = {}")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
HOK = (Cl.ffill().pct_change(20).resample(rule).last().reindex(index=C.index, columns=C.columns) <= 0.30)
def cg(r, a="2013-01-01", b="2026-12-31"):
    x = r[(r.index >= a) & (r.index <= b)]; eq = (1+x).cumprod(); y = (x.index[-1]-x.index[0]).days/365.25
    return round((eq.iloc[-1]**(1/y)-1)*100, 2), round(((eq/eq.cummax())-1).min()*100, 1)
yr = lambda r: ((1+r).groupby(r.index.year).prod()-1)*100
run = lambda bo: (lambda r, e: r + (1-e)*DR(0.04))(*simulate(tg2(sc52, bo), 0.002, fix=True))
r0 = run(None); r1 = run(HOK)
print("S0      ", cg(r0), "23-26", cg(r0, "2023-01-01"))
print("S0-nong ", cg(r1), "23-26", cg(r1, "2023-01-01"))
Y = pd.DataFrame({"S0": yr(r0), "S0_bo_nong": yr(r1)}).loc[2013:2026]; Y["chenh"] = Y.S0_bo_nong - Y.S0
blocked = {}
for t in C.index:
    s = sc52.loc[t][elig.loc[t]].dropna().index
    blocked[t] = (list(s), int((~HOK.loc[t].reindex(s).fillna(False)).sum()))
print("TB % ma bi chan:", round(np.mean([k/len(s) for s, k in blocked.values() if len(s)])*100, 1))
pl = []; PY = []
for sd in range(1, 51):
    rng = np.random.default_rng(sd); rows = {}
    for t, (s, k) in blocked.items():
        m = pd.Series(True, index=s)
        if k and len(s): m.iloc[rng.choice(len(s), size=min(k, len(s)), replace=False)] = False
        rows[t] = m
    BO = pd.DataFrame(rows).T.reindex(index=C.index).fillna(False).astype(bool)
    r = run(BO); pl.append((cg(r)[0], cg(r, "2023-01-01")[0])); PY.append(yr(r).loc[2013:2026])
pl = np.array(pl); PY = pd.DataFrame(PY)
Y["ngau_nhien_tv"] = PY.median().values; Y["hon_ngau_nhien"] = (PY.values < Y.S0_bo_nong.values).sum(0)
print(Y.round(1).to_string())
print("Ngau nhien: CAGR tv %.2f (min %.2f max %.2f); luat hon %d/50; 23-26 tv %.2f, luat hon %d/50" % (np.median(pl[:,0]), pl[:,0].min(), pl[:,0].max(), (pl[:,0] < cg(r1)[0]).sum(), np.median(pl[:,1]), (pl[:,1] < cg(r1,"2023-01-01")[0]).sum()))
Y.to_csv("lai_nam_bo_nong.csv")
