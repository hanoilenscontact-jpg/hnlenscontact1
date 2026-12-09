import io, contextlib
src = open("nen_yen.py").read().split("\nr0 = run(None)")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
E20 = Cl.ewm(span=20, adjust=False, ignore_na=True).mean(); E50 = Cl.ewm(span=50, adjust=False, ignore_na=True).mean()
GOC = (E20/E20.shift(5) - 1) - (E50/E50.shift(5) - 1)
GOCw = wk(GOC)
def cg2(x, skip=None):
    z = x["2013":]
    if skip: z = z[z.index.year != skip]
    eq = (1+z).cumprod(); y = (x["2013":].index[-1]-x["2013":].index[0]).days/365.25 - (1 if skip else 0)
    return round((eq.iloc[-1]**(1/y)-1)*100, 2), round(((eq/eq.cummax())-1).min()*100, 1)
def per(x): return dict(cagr=cg(x)[0], sut=cg(x)[1], h1=cg(x, b="2019-12-31")[0], h2=cg(x, "2020-01-01")[0], g2326=cg(x, "2023-01-01")[0])
res, Y = {}, {}
for nm, ok in [("S0+A", OK["A"]), ("S0+A + goc>=1.07%", OK["A"] & (GOCw >= 0.0107).fillna(False)), ("S0+A + goc>=0 (tham khao)", OK["A"] & (GOCw >= 0).fillna(False))]:
    x = run(ok); Y[nm] = yr(x).loc[2013:2026]
    res[nm] = dict(**per(x), bo2021=cg2(x, 2021)[0])
    s_ = []
    for t in C.index:
        s = sc52.loc[t][elig.loc[t]].dropna().index
        if len(s): s_.append((~ok.loc[t].reindex(s).fillna(True)).mean())
    res[nm]["chan%"] = round(np.mean(s_)*100, 1)
    print(nm, res[nm], flush=True)
Y = pd.DataFrame(Y); T = pd.DataFrame(res).T
for nm in T.index[1:]: T.loc[nm, "nam_hon"] = f"{int((Y[nm] > Y['S0+A']).sum())}/14"
print(Y.round(1).to_string()); print(T.to_string()); Y.to_csv("goc_s0a_nam.csv"); T.to_csv("goc_s0a_tong.csv")
