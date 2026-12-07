"""Phep 2: S0 chi mua moi ma co tin hieu Ban 4 trong 20 phien. + 50 lan chan ngau nhien."""
import io, contextlib, os, pickle, sys
src = open("s0_20w_rs.py").read().split("\nR = {}")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
B4R = pickle.load(open("/home/claude/b4r_new.pkl", "rb"))["B4R"]
sig = B4R.astype(float).rolling(20, min_periods=1).max().fillna(0).astype(bool)
BOK = sig.resample(rule).last().reindex(index=C.index, columns=C.columns).fillna(False).astype(bool)
def cg(r, a="2013-01-01", b="2026-12-31"):
    x = r[(r.index >= a) & (r.index <= b)]; eq = (1+x).cumprod(); y = (x.index[-1]-x.index[0]).days/365.25
    return round((eq.iloc[-1]**(1/y)-1)*100, 2), round(((eq/eq.cummax())-1).min()*100, 1)
yr = lambda r: ((1+r).groupby(r.index.year).prod()-1)*100
run = lambda bo: (lambda r, e: (r + (1-e)*DR(0.04), e))(*simulate(tg2(sc52, bo), 0.002, fix=True))
r0, e0 = run(None); r1, e1 = run(BOK)
print("S0     ", cg(r0), cg(r0, "2023-01-01"), "von dung", round(e0.mean()*100))
print("S0+B4  ", cg(r1), cg(r1, "2023-01-01"), "von dung", round(e1.mean()*100))
print(pd.DataFrame({"S0": yr(r0), "S0_B4": yr(r1)}).loc[2013:2026].round(1).T.to_string())
blocked = {}
for t in C.index:
    s = sc52.loc[t][elig.loc[t]].dropna().index
    blocked[t] = (list(s), int((~BOK.loc[t].reindex(s).fillna(False)).sum()))
print("TB % ma bi chan:", round(np.mean([k/len(s) for s, k in blocked.values() if len(s)])*100))
pl = []
for sd in range(50):
    rng = np.random.default_rng(sd); rows = {}
    for t, (s, k) in blocked.items():
        m = pd.Series(True, index=s)
        if k and len(s): m.iloc[rng.choice(len(s), size=min(k, len(s)), replace=False)] = False
        rows[t] = m
    BO = pd.DataFrame(rows).T.reindex(index=C.index).fillna(False).astype(bool)
    r, e = run(BO); pl.append((cg(r)[0], cg(r, "2023-01-01")[0]))
pl = np.array(pl)
print("Ngau nhien: CAGR trung vi %.2f (min %.2f max %.2f); S0+B4 hon %d/50; 23-26 trung vi %.2f" % (np.median(pl[:, 0]), pl[:, 0].min(), pl[:, 0].max(), (pl[:, 0] < cg(r1)[0]).sum(), np.median(pl[:, 1])))
