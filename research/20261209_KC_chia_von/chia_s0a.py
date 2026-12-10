import os, io, contextlib, time
OUT = os.path.abspath("out"); os.makedirs(OUT, exist_ok=True)
os.chdir("/home/claude/repo/research/20261206_S0_vs_ETF_MA40")
src = open("nen_yen.py").read().split("\nr0 = run(None)")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
P = Cl.ffill(); E10 = P.ewm(span=10, adjust=False, ignore_na=True).mean(); E200 = P.ewm(span=200, adjust=False, ignore_na=True, min_periods=200).mean()
KC = (E10/E200 - 1)*100; LO_, HI_ = 11.8, 36.8
def simw(tgt, cost, wfun):
    Cf = Cl.ffill(); last_day = Cl.apply(lambda s: s.last_valid_index())
    dser = pd.Series(days, index=days); dl = list(days); pos = {d: i for i, d in enumerate(dl)}
    plan = {}
    for wk_, tg_ in tgt.items():
        x = dser[(dser <= wk_) & (dser > wk_ - pd.Timedelta(days=7))]
        if len(x) and pos[x.iloc[-1]]+1 < len(dl): plan[dl[pos[x.iloc[-1]]+1]] = (tg_, bool(ok40.loc[wk_]))
    held, pb, ps, stopped = set(), set(), set(), set(); rets, expo = [0.0], [0.0]; W = {}
    for i in range(1, len(dl)):
        d, prev = dl[i], dl[i-1]; lo = lambda s: LIMD(s, d)
        if d in plan:
            tg_, ok = plan[d]; stopped = set(); ps = held - tg_; pb = tg_ - held
            if not ok: pb = set()
        for s in list(held):
            if last_day[s] is not None and d > last_day[s]: held.discard(s); ps.discard(s)
        sold, bought = {}, {}
        for s in list(ps):
            if s not in held: ps.discard(s); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or px <= ref*(1-lo(s))*1.003: continue
            sold[s] = px; held.discard(s); ps.discard(s)
        for s in list(pb):
            if s in stopped: pb.discard(s); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or pd.isna(ref) or px >= ref*(1+lo(s))*0.997: continue
            bought[s] = px; pb.discard(s); W[s] = wfun(s, prev)
        den = max(N, sum(W[s] for s in held | set(sold) | set(bought)))
        r = 0.0
        for s in held:
            c, cp = Cl.at[d, s], Cf.at[prev, s]
            if not pd.isna(c) and not pd.isna(cp): r += (c/cp-1)*W[s]/den
        for s, px in sold.items(): r += (px/Cf.at[prev, s]-1)*W[s]/den - cost*W[s]/den
        for s, px in bought.items(): r += (Cl.at[d, s]/px-1)*W[s]/den - cost*W[s]/den; held.add(s)
        rets.append(r); expo.append(sum(W[s] for s in held)/max(N, sum(W[s] for s in held)) if held else 0.0)
        for s in list(held):
            c, cp = Cl.at[d, s], Cf.at[prev, s]
            if pd.isna(c) or pd.isna(cp): continue
            if c <= cp*(1-lo(s))*1.003: ps.add(s); stopped.add(s); pb.discard(s)
    rr, e = pd.Series(rets, index=days), pd.Series(expo, index=days)
    return rr + (1-e)*DR(0.04)
def cg2(x, skip=None):
    z = x["2013":]
    if skip: z = z[z.index.year != skip]
    eq = (1+z).cumprod(); y = (x["2013":].index[-1]-x["2013":].index[0]).days/365.25 - (1 if skip else 0)
    return round((eq.iloc[-1]**(1/y)-1)*100, 2)
def per(x): return dict(cagr=cg(x)[0], bo2021=cg2(x, 2021), h1=cg(x, b="2019-12-31")[0], h2=cg(x, "2020-01-01")[0], sut=cg(x)[1])
TG = tg2(sc52, OK["A"])
def wkc(s, d):
    k = KC.at[d, s]
    return 0.5 if k >= HI_ else (1.3 if k <= LO_ else 1.0)
t0 = time.time()
b = simw(TG, 0.002, lambda s, d: 1.0); print("S0+A (khung moi, w=1)", per(b), round(time.time()-t0), flush=True)
x = simw(TG, 0.002, wkc); R = {"S0+A": per(b), "S0+A chia von KC": per(x)}; print(R, flush=True)
# ty le nhom trong cac lan mua
cnt = {"x": 0, "g": 0, "n": 0}
def wcount(s, d):
    w = wkc(s, d); cnt["x" if w == .5 else ("g" if w == 1.3 else "n")] += 1; return w
simw(TG, 0.002, wcount); tot = sum(cnt.values()); px, pg = cnt["x"]/tot, cnt["g"]/tot; print("ty le xa/gan", round(px*100, 1), round(pg*100, 1), flush=True)
pl = []
for sd in range(50):
    rng = np.random.default_rng(sd); memo = {}
    def wr(s, d):
        if (s, d) not in memo:
            u = rng.random(); memo[(s, d)] = 0.5 if u < px else (1.3 if u < px + pg else 1.0)
        return memo[(s, d)]
    pl.append(cg2(simw(TG, 0.002, wr), 2021))
pl = np.array(pl); R["S0+A chia von KC"].update(pl_tv=round(float(np.median(pl)), 2), hon_pl=f"{int((pl < R['S0+A chia von KC']['bo2021']).sum())}/50", ty_le_xa=round(px*100, 1), ty_le_gan=round(pg*100, 1))
np.savetxt(f"{OUT}/placebo_s0a.csv", pl, fmt="%.3f")
Y = pd.DataFrame({"S0+A": yr(b), "S0+A chia von KC": yr(x)}).loc[2013:2026]; dd = (Y.iloc[:, 1] - Y.iloc[:, 0]).drop(2021)
R["S0+A chia von KC"]["thang_nam"] = f"{int((dd > 0).sum())}/13"
T = pd.DataFrame(R).T; print(T.to_string()); print(Y.round(1).to_string()); T.to_csv(f"{OUT}/s0a_tong.csv"); Y.to_csv(f"{OUT}/s0a_nam.csv")
