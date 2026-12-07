import io, contextlib, os, sys
src = open("s0_20w_rs.py").read().split("\nR = {}")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
P = Cl.ffill(); r = P.pct_change(fill_method=None)
BD = r.shift(21).rolling(40, min_periods=30).std() / r.shift(81).rolling(60, min_periods=45).std()
hot = P.pct_change(20, fill_method=None) > 0.30
up = P / P.shift(20) >= 1.30
dropa = P[::-1].rolling(10, min_periods=1).min()[::-1].shift(-1) <= 0.8 * P
E = (up & dropa).astype(float)
KX = E.shift(31).rolling(110, min_periods=1).max() > 0
wk = lambda X: X.resample(rule).last().reindex(index=C.index, columns=C.columns)
BDw, HOTw, KXw = wk(BD), wk(hot).fillna(False).astype(bool), wk(KX).fillna(False).astype(bool)
calm = (BDw <= 1.1).fillna(True)   # thieu du lieu -> khong chan
OK = {"A": ~(HOTw & ~calm), "B": calm, "C": calm & ~KXw}
def cg(x, a="2013-01-01", b="2026-12-31"):
    z = x[(x.index >= a) & (x.index <= b)]; eq = (1+z).cumprod(); y = (z.index[-1]-z.index[0]).days/365.25
    return round((eq.iloc[-1]**(1/y)-1)*100, 2), round(((eq/eq.cummax())-1).min()*100, 1)
yr = lambda x: ((1+x).groupby(x.index.year).prod()-1)*100
run = lambda bo: (lambda rr, e: rr + (1-e)*DR(0.04))(*simulate(tg2(sc52, bo), 0.002, fix=True))
r0 = run(None); Y = pd.DataFrame({"S0": yr(r0)}).loc[2013:2026]; S = {}
def per(x): return dict(cagr=cg(x)[0], sut=cg(x)[1], h1=cg(x, b="2019-12-31")[0], h2=cg(x, "2020-01-01")[0], g2326=cg(x, "2023-01-01")[0])
S["S0"] = per(r0)
for k, ok in OK.items():
    x = run(ok); Y[k] = yr(x).loc[2013:2026]; S[k] = per(x)
    blocked = {}
    for t in C.index:
        s = sc52.loc[t][elig.loc[t]].dropna().index
        blocked[t] = (list(s), int((~ok.loc[t].reindex(s).fillna(True)).sum()))
    S[k]["chan%"] = round(np.mean([kk/len(s) for s, kk in blocked.values() if len(s)])*100, 1)
    pl = []
    for sd in range(1, 51):
        rng = np.random.default_rng(sd); rows = {}
        for t, (s, kk) in blocked.items():
            m = pd.Series(True, index=s)
            if kk and len(s): m.iloc[rng.choice(len(s), size=min(kk, len(s)), replace=False)] = False
            rows[t] = m
        BO = pd.DataFrame(rows).T.reindex(index=C.index).fillna(False).astype(bool)
        z = run(BO); pl.append((cg(z)[0], cg(z, "2023-01-01")[0]))
    pl = np.array(pl); S[k]["ngau_nhien_tv"] = round(float(np.median(pl[:, 0])), 2); S[k]["hon_nn"] = int((pl[:, 0] < S[k]["cagr"]).sum())
    S[k]["hon_nn_2326"] = int((pl[:, 1] < S[k]["g2326"]).sum())
    print(k, S[k], flush=True)
Y["nam_A>S0"] = Y.A > Y.S0; print(Y.round(1).to_string()); print(pd.DataFrame(S).T.to_string())
for k in OK: print(k, "nam thang S0:", int((Y[k] > Y.S0).sum()), "/14")
Y.to_csv("lai_nam_nen_yen.csv"); pd.DataFrame(S).T.to_csv("tom_tat_nen_yen.csv")
