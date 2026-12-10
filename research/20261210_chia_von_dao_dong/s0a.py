import os, io, contextlib, time
OUT = "/home/claude/repo/research/20261210_chia_von_dao_dong/out"; os.makedirs(OUT, exist_ok=True)
os.chdir("/home/claude/repo/research/20261206_S0_vs_ETF_MA40")
src = open("/home/claude/repo/research/20261209_KC_chia_von/chia_s0a.py").read().split("TG = tg2(sc52, OK")[0]
src = src.replace('OUT = os.path.abspath("out"); os.makedirs(OUT, exist_ok=True)\n', '').replace('os.chdir("/home/claude/repo/research/20261206_S0_vs_ETF_MA40")\n', '')
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
r = Cl.ffill().pct_change(fill_method=None)
TG = tg2(sc52, OK["A"])
# xep hang dao dong theo tuan trong nhom du dieu kien S0
RK = {}
for n in (30, 60, 90):
    DD = r.rolling(n, min_periods=int(n*0.8)).std()
    W = DD.resample(rule).last().reindex(index=C.index, columns=C.columns)
    RK[n] = W.where(elig).rank(axis=1, pct=True)
wk_of = pd.Series(C.index, index=C.index)
def wfun_maker(n, q, w):
    R = RK[n]
    def f(s, d):
        k = C.index.searchsorted(d, side="right") - 1
        if k < 0: return 1.0
        v = R.iat[k, R.columns.get_loc(s)] if s in R.columns else np.nan
        return w if (np.isfinite(v) and v > 1 - q) else 1.0
    return f
def sharpe(x):
    z = x["2013":]; z = z[z.index.year != 2021]; return round(z.mean()/z.std()*np.sqrt(250), 2)
def per(x): return dict(cagr=cg(x)[0], bo2021=cg2(x, 2021), h1=cg(x, b="2019-12-31")[0], h2=cg2(x["2020":], 2021) if False else None, sut=cg(x)[1], sharpe=sharpe(x))
def h2b(x):
    z = x["2020-01-01":]; z = z[z.index.year != 2021]; eq = (1+z).cumprod(); y = (x["2020-01-01":].index[-1]-x["2020-01-01":].index[0]).days/365.25 - 1
    return round((eq.iloc[-1]**(1/y)-1)*100, 2)
def full(x):
    d = per(x); d["h2_bo2021"] = h2b(x); d.pop("h2"); return d
t0 = time.time()
base = simw(TG, 0.002, lambda s, d: 1.0); R = {"S0+A (moc)": full(base)}; Y = {"S0+A (moc)": yr(base)}
cnt = {"m": 0, "t": 0}; f0 = wfun_maker(60, .2, .5)
def fc(s, d):
    v = f0(s, d); cnt["t"] += 1; cnt["m"] += (v < 1); return v
x = simw(TG, 0.002, fc); R["Ban chinh DD60 top20% x50%"] = full(x); Y["Ban chinh"] = yr(x); frac = cnt["m"]/cnt["t"]
R["Ban chinh DD60 top20% x50%"]["ty_le_lenh_giam"] = round(frac*100, 1)
print(R, round(time.time()-t0), flush=True)
pl = []
for sd in range(50):
    rng = np.random.default_rng(sd); memo = {}
    def wr(s, d):
        if (s, d) not in memo: memo[(s, d)] = 0.5 if rng.random() < frac else 1.0
        return memo[(s, d)]
    pl.append(cg2(simw(TG, 0.002, wr), 2021))
pl = np.array(pl); np.savetxt(f"{OUT}/placebo_s0a.csv", pl, fmt="%.3f")
R["Ban chinh DD60 top20% x50%"].update(pl_tv=round(float(np.median(pl)), 2), hon_pl=f"{int((pl < R['Ban chinh DD60 top20% x50%']['bo2021']).sum())}/50")
print("placebo", R["Ban chinh DD60 top20% x50%"], round(time.time()-t0), flush=True)
G = []
for n in (30, 60, 90):
    for q in (.1, .2, .3):
        for w in (.3, .5, .7):
            z = simw(TG, 0.002, wfun_maker(n, q, w)); d = full(z); d.update(cua_so=n, top=q, ty_trong=w); G.append(d); print(d, flush=True)
G = pd.DataFrame(G); G.to_csv(f"{OUT}/s0a_luoi.csv", index=False)
T = pd.DataFrame(R).T; T.to_csv(f"{OUT}/s0a_tong.csv"); Yd = pd.DataFrame(Y).loc[2013:2026]; Yd.to_csv(f"{OUT}/s0a_nam.csv")
print(T.to_string()); print(Yd.round(1).to_string()); print("luoi hon moc (bo2021):", int((G.bo2021 > R["S0+A (moc)"]["bo2021"]).sum()), "/27")
