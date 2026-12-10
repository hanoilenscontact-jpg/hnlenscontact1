import os, io, contextlib, time
OUT = os.path.abspath("out"); os.makedirs(OUT, exist_ok=True)
os.chdir("/home/claude/repo/research/20261206_S0_vs_ETF_MA40")
src = open("nen_yen.py").read().split("\nr0 = run(None)")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
def cg2(x, skip=None):
    z = x["2013":]
    if skip: z = z[z.index.year != skip]
    eq = (1+z).cumprod(); y = (x["2013":].index[-1]-x["2013":].index[0]).days/365.25 - (1 if skip else 0)
    return round((eq.iloc[-1]**(1/y)-1)*100, 2)
def per(x): return dict(cagr=cg(x)[0], sut=cg(x)[1], h1=cg(x, b="2019-12-31")[0], h2=cg(x, "2020-01-01")[0], bo2021=cg2(x, 2021))
A = OK["A"]; P = Cl.ffill()
RS = {n: P.pct_change(n, fill_method=None).sub(vni_d.pct_change(n), axis=0).resample(rule).last().reindex(index=C.index, columns=C.columns) for n in [10, 30, 60]}
base = run(A); Yb = yr(base).loc[2013:2026]; S = {"S0+A": per(base)}; Y = {"S0+A": Yb}
for nm, m in [("B1: RS10>RS30", 30), ("B2: RS10>RS60", 60)]:
    cond = ~(RS[10] <= RS[m])   # NaN -> khong chan
    x = run(A & cond); Y[nm] = yr(x).loc[2013:2026]; S[nm] = per(x)
    yy = Y[nm].drop(2021) - Yb.drop(2021); S[nm]["thang_nam"] = f"{int((yy>0).sum())}/13"
    blocked = {}; fr = []
    for t in C.index:
        s = sc52.loc[t][elig.loc[t]].dropna().index
        k = int((~cond.loc[t].reindex(s).fillna(True)).sum()); blocked[t] = (list(s), k)
        if len(s): fr.append(k/len(s))
    S[nm]["chan%"] = round(np.mean(fr)*100, 1)
    pl = []
    for sd in range(50):
        rng = np.random.default_rng(sd); rows = {}
        for t, (s, k) in blocked.items():
            mm = pd.Series(True, index=s)
            if k and len(s): mm.iloc[rng.choice(len(s), size=k, replace=False)] = False
            rows[t] = mm
        BO = pd.DataFrame(rows).T.reindex(index=C.index, columns=C.columns).fillna(True).astype(bool)
        pl.append(cg2(run(A & BO), 2021))
    pl = np.array(pl); S[nm]["pl_tv"] = round(float(np.median(pl)), 2); S[nm]["hon_pl"] = f"{int((pl < S[nm]['bo2021']).sum())}/50"
    np.savetxt(f"{OUT}/placebo_{m}.csv", pl, fmt="%.3f"); print(nm, S[nm], flush=True)
Y = pd.DataFrame(Y); Y["VNI"] = yr(idx.pct_change().fillna(0)).loc[2013:2026]; T = pd.DataFrame(S).T
print(Y.round(1).to_string()); print(T.to_string()); Y.to_csv(f"{OUT}/lai_tung_nam.csv"); T.to_csv(f"{OUT}/tong_hop.csv")
