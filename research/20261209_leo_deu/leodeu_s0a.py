import io, contextlib
src = open("nen_yen.py").read().split("\nr0 = run(None)")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
E20 = Cl.ewm(span=20, adjust=False, ignore_na=True).mean(); E50 = Cl.ewm(span=50, adjust=False, ignore_na=True).mean()
GOC = (E20/E20.shift(5) - 1) - (E50/E50.shift(5) - 1)
CROSS = (E20 > E50) & (E20.shift(1) <= E50.shift(1))
GOC_CAT = GOC.where(CROSS).ffill()
TREN = (E20 > E50)
COND = TREN & (GOC_CAT >= 0.0107)
rr_ = Cl.pct_change(fill_method=None)
pos = (rr_ > 0).astype(float).where(rr_.notna()).rolling(250, min_periods=200).mean()
neg = (rr_ < 0).astype(float).where(rr_.notna()).rolling(250, min_periods=200).mean()
ID = np.sign(Cl.ffill()/Cl.ffill().shift(250) - 1) * (neg - pos)
IDw = wk(ID); medw = IDw.where(elig).median(axis=1)
L1w = IDw.lt(medw, axis=0).fillna(False)
ar = np.arange(len(Cl))[:, None] * np.ones((1, Cl.shape[1]))
lastc = pd.DataFrame(np.where(CROSS.values, ar, np.nan), index=Cl.index, columns=Cl.columns).ffill()
since = pd.DataFrame(ar, index=Cl.index, columns=Cl.columns) - lastc
L2 = TREN & (GOC_CAT < 0.0107) & (since >= 60)
L2w = wk(L2.astype(float)).fillna(0) > 0
def cg2(x, skip=None):
    z = x["2013":]
    if skip: z = z[z.index.year != skip]
    eq = (1+z).cumprod(); y = (x["2013":].index[-1]-x["2013":].index[0]).days/365.25 - (1 if skip else 0)
    return round((eq.iloc[-1]**(1/y)-1)*100, 2), round(((eq/eq.cummax())-1).min()*100, 1)
def per(x): return dict(cagr=cg(x)[0], sut=cg(x)[1], h1=cg(x, b="2019-12-31")[0], h2=cg(x, "2020-01-01")[0], g2326=cg(x, "2023-01-01")[0])
res, Y = {}, {}
for nm, ok in [("S0+A", OK["A"]), ("S0+A + L1 leo deu (ID)", OK["A"] & L1w), ("S0+A + L2 cat thoai >=60 phien", OK["A"] & L2w)]:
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
print(Y.round(1).to_string()); print(T.to_string()); Y.to_csv("leodeu_s0a_nam.csv"); T.to_csv("leodeu_s0a_tong.csv")
