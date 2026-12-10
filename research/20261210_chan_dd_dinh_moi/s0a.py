import os, io, contextlib
OUT = "/home/claude/repo/research/20261210_chan_dd_dinh_moi/out"; os.makedirs(OUT, exist_ok=True)
os.chdir("/home/claude/repo/research/20261206_S0_vs_ETF_MA40")
src = open("nen_yen.py").read().split("\nr0 = run(None)")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
def cg2(x, skip=None, a="2013"):
    z = x[a:]
    if skip: z = z[z.index.year != skip]
    eq = (1+z).cumprod(); y = (x[a:].index[-1]-x[a:].index[0]).days/365.25 - (1 if skip else 0)
    return round((eq.iloc[-1]**(1/y)-1)*100, 2)
def per(x): return dict(cagr=cg(x)[0], bo2021=cg2(x, 2021), h1=cg(x, b="2019-12-31")[0], h2_bo2021=cg2(x, 2021, "2020-01-01"), sut=cg(x)[1])
r = Cl.ffill().pct_change(fill_method=None)
DDw = r.rolling(60, min_periods=48).std().resample(rule).last().reindex(index=C.index, columns=C.columns)
RK = DDw.where(elig).rank(axis=1, pct=True)
HI52 = HI.rolling(52, min_periods=40)
wk_ago = HI.rolling(52, min_periods=40).apply(lambda x: len(x) - 1 - np.nanargmax(x), raw=True)
A = OK["A"]; base = run(A); Yb = yr(base).loc[2013:2026]; S = {"S0+A (moc)": per(base)}; Y = {"S0+A (moc)": Yb}
def block(q, wks): return (RK > 1 - q) & (wk_ago <= wks - 1)
def blk_rate(B):
    fr = []
    for t in C.index:
        s = sc52.loc[t][elig.loc[t]].dropna().index
        if len(s): fr.append(B.loc[t].reindex(s).fillna(False).mean())
    return np.mean(fr)
B0 = block(.2, 2).fillna(False); x = run(A & ~B0); Y["Ban chinh"] = yr(x).loc[2013:2026]; S["Ban chinh (top20%, dinh <=2 tuan)"] = per(x)
d = (Y["Ban chinh"] - Yb).drop(2021); S["Ban chinh (top20%, dinh <=2 tuan)"]["thang_nam"] = f"{int((d > 0).sum())}/13"
S["Ban chinh (top20%, dinh <=2 tuan)"]["chan%_nhom_du_dk"] = round(blk_rate(B0)*100, 2)
print(S, flush=True)
# placebo: chan ngau nhien dung so ma moi tuan trong nhom du dieu kien
blocked = {}
for t in C.index:
    s = sc52.loc[t][elig.loc[t]].dropna().index; blocked[t] = (list(s), int(B0.loc[t].reindex(s).fillna(False).sum()))
pl = []
for sd in range(50):
    rng = np.random.default_rng(sd); rows = {}
    for t, (s, k) in blocked.items():
        m = pd.Series(True, index=s)
        if k and len(s): m.iloc[rng.choice(len(s), size=min(k, len(s)), replace=False)] = False
        rows[t] = m
    BO = pd.DataFrame(rows).T.reindex(index=C.index, columns=C.columns).fillna(True).astype(bool)
    pl.append(cg2(run(A & BO), 2021))
pl = np.array(pl); np.savetxt(f"{OUT}/placebo_s0a.csv", pl, fmt="%.3f")
k = "Ban chinh (top20%, dinh <=2 tuan)"; S[k].update(pl_tv=round(float(np.median(pl)), 2), hon_pl=f"{int((pl < S[k]['bo2021']).sum())}/50")
G = []
for q in (.1, .2, .3):
    for w in (1, 2, 4):
        z = run(A & ~block(q, w).fillna(False)); g = per(z); g.update(top=q, tuan=w); G.append(g)
G = pd.DataFrame(G); G.to_csv(f"{OUT}/s0a_luoi.csv", index=False)
T = pd.DataFrame(S).T; T.to_csv(f"{OUT}/s0a_tong.csv"); Yd = pd.DataFrame(Y); Yd.to_csv(f"{OUT}/s0a_nam.csv")
print(T.to_string()); print(Yd.round(1).to_string()); print(G.to_string()); print("luoi hon moc:", int((G.bo2021 > S["S0+A (moc)"]["bo2021"]).sum()), "/9")
