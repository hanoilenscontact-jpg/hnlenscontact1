import os
OUT = os.path.abspath("out"); os.makedirs(OUT, exist_ok=True)
os.chdir("/home/claude/repo/research/20261208_F17_EMA_RSI_MACD")
import numpy as np, pandas as pd
src = open("f17.py").read(); exec(src.split("rows, placebo, port = [], {}, {}")[0])
exec("Cf = C.ffill().values" + src.split("Cf = C.ffill().values")[1].split("for pn in PAIRS:\n    for vn in")[0])
g = open("/home/claude/repo/research/20261209_goc_S0A_Ban4/goc_b4.py").read()
exec("\n".join(g.split("R, Y = {}, {}")[0].split("\n")[3:]))
vc = idx["close"].reindex(days)
RS = {n: (C.ffill().pct_change(n, fill_method=None)).sub(vc.pct_change(n), axis=0) for n in (10, 30, 60)}
def res(M):
    d = trades(M); eq = account(d)
    yy = eq.groupby(eq.index.year).last(); y = ((yy/yy.shift(1).fillna(1)) - 1)*100
    return d, eq, y, dict(lenh=len(d), lai_lenh=round(d.lai.mean()*100, 2), thang=round((d.lai > 0).mean()*100, 1), ca_ky=stats(eq)[0], sut=stats(eq)[1],
        n1319=stats(eq, "2013", "2019")[0], n2026=stats(eq, "2020", "2026")[0], bo2021=stats(eq, skip=2021)[0])
_, _, yb, R0 = res(B4); R = {"Ban 4": R0}; Y = {"Ban 4": yb}; print("Ban 4", R0, flush=True)
B4v = B4.values
for nm, m in [("B1: RS10>RS30", 30), ("B2: RS10>RS60", 60)]:
    cond = ~(RS[10] <= RS[m]); M = B4 & cond
    d, eq, y, r_ = res(M); Y[nm] = y; R[nm] = r_
    yy = (y - yb).loc[2013:2026].drop(2021); R[nm]["thang_nam"] = f"{int((yy > 0).sum())}/13"
    blk = (B4 & ~cond).values; R[nm]["chan%"] = round(blk[start_i:].sum()/B4v[start_i:].sum()*100, 1)
    pl = []
    for sd in range(50):
        rng = np.random.default_rng(sd); A = B4v.copy()
        for i in np.where(blk.any(1))[0]:
            js = np.where(B4v[i])[0]; k = int(blk[i].sum())
            A[i, rng.choice(js, size=k, replace=False)] = False
        _, e2, _, r2 = res(pd.DataFrame(A, index=days, columns=syms)); pl.append(r2["bo2021"])
    pl = np.array(pl); R[nm]["pl_tv"] = round(float(np.median(pl)), 2); R[nm]["hon_pl"] = f"{int((pl < r_['bo2021']).sum())}/50"
    np.savetxt(f"{OUT}/placebo_{m}.csv", pl, fmt="%.3f"); print(nm, R[nm], flush=True)
Y = pd.DataFrame(Y).loc[2013:2026]; Y["VNI"] = (vc.groupby(vc.index.year).last().pct_change()*100).loc[2013:2026]
T = pd.DataFrame(R).T; print(Y.round(1).to_string()); print(T.to_string())
Y.to_csv(f"{OUT}/lai_tung_nam.csv"); T.to_csv(f"{OUT}/tong_hop.csv")
