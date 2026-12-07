import io, contextlib, sys, time
src = open("s0_20w_rs.py").read().split("\nR = {}")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
def cg(r, a, b):
    x = r[(r.index >= a) & (r.index <= b)]; eq = (1+x).cumprod(); yrs = (x.index[-1]-x.index[0]).days/365.25
    return round((eq.iloc[-1]**(1/yrs)-1)*100, 2), round(((eq/eq.cummax())-1).min()*100, 1)
seeds = [int(x) for x in sys.argv[1].split(",")]
# k_t trong nhom du dieu kien
blocked = {}
for t in C.index:
    s = sc52.loc[t][elig.loc[t]].dropna().index
    ok = RSok.loc[t].reindex(s).fillna(False)
    blocked[t] = (list(s), int((~ok).sum()))
out = []
for sd in seeds:
    rng = np.random.default_rng(sd); rows = {}
    for t, (s, k) in blocked.items():
        m = pd.Series(True, index=s)
        if k and len(s): m.iloc[rng.choice(len(s), size=min(k, len(s)), replace=False)] = False
        rows[t] = m
    BO = pd.DataFrame(rows).T.reindex(index=C.index).fillna(False).astype(bool)
    t0 = time.time(); r, e = simulate(tg2(sc52, BO), 0.002, fix=True); r = r + (1-e)*DR(0.04)
    y = ((1+r).groupby(r.index.year).prod()-1).loc[2013:2026]*100
    out.append([sd, cg(r, "2013-01-01", "2026-12-31")[0], cg(r, "2013-01-01", "2026-12-31")[1]] + y.round(2).tolist())
    print(sd, out[-1][1], round(time.time()-t0), flush=True)
pd.DataFrame(out, columns=["seed", "cagr", "sut"] + list(range(2013, 2027))).to_csv(f"placebo_rs{os.environ.get('RSN',20)}_{seeds[0]}.csv", index=False)
