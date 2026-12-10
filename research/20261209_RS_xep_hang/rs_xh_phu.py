"""Kiem them NGOAI luat chot: mua theo RS nhung BO 2 ma/tuan theo diem 52 tuan nhu S0 (de xem ket qua kem co phai do doi luat ban)."""
import os, io, contextlib
OUT = os.path.abspath("out")
os.chdir("/home/claude/repo/research/20261206_S0_vs_ETF_MA40")
src = open("nen_yen.py").read().split("\nr0 = run(None)")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
def cg2(x, skip=None):
    z = x["2013":]
    if skip: z = z[z.index.year != skip]
    eq = (1+z).cumprod(); y = (x["2013":].index[-1]-x["2013":].index[0]).days/365.25 - (1 if skip else 0)
    return round((eq.iloc[-1]**(1/y)-1)*100, 2)
def tg3(bscore, dscore, buyok):
    cur, out, prev = set(), {}, set(); nb = 0
    for t in C.index:
        s = dscore.loc[t][elig.loc[t]].dropna(); b = bscore.loc[t][elig.loc[t]].dropna()
        if len(s) < 2 * N: cur = set()
        else:
            cur = {x for x in cur if x in s.index}
            if cur: cur -= set(s[list(cur)].nsmallest(2).index)
            if ok40.loc[t]:
                for x in b.sort_values(ascending=False).index:
                    if len(cur) >= N: break
                    if x in cur: continue
                    if not bool(buyok.loc[t].get(x, False)): continue
                    cur.add(x); nb += 1
        tl = TL.loc[t]; o = {x for x in cur if tl.get(x, 0) == 1}
        if not ok40.loc[t]: o &= prev
        out[t] = o; prev = o
    return out, nb
def go(bs, ds):
    t, nb = tg3(bs, ds, OK["A"]); rr, e = simulate(t, 0.002, fix=True); return rr + (1-e)*DR(0.04), nb
POOL = (sc52 >= 0.80) & elig; P = Cl.ffill()
def score_from(v): return sc52.where(~POOL, 2 + v.where(POOL).rank(axis=1, pct=True))
res = {}; Y = {}
x, nb = go(sc52, sc52); res["S0+A"] = dict(cagr=cg(x)[0], bo2021=cg2(x, 2021), h1=cg(x, b="2019-12-31")[0], h2=cg(x, "2020-01-01")[0], sut=cg(x)[1], so_lan_mua=nb); Y["S0+A"] = yr(x)
for n in [30, 45, 60]:
    rs = P.pct_change(n, fill_method=None).sub(vni_d.pct_change(n), axis=0)
    sc = score_from(rs.resample(rule).last().reindex(index=C.index, columns=C.columns))
    for nm, bs, ds in [(f"RS{n} (luat chot: mua+bo theo RS)", sc, sc), (f"RS{n} mua theo RS, bo theo 52 tuan", sc, sc52)]:
        x, nb = go(bs, ds); res[nm] = dict(cagr=cg(x)[0], bo2021=cg2(x, 2021), h1=cg(x, b="2019-12-31")[0], h2=cg(x, "2020-01-01")[0], sut=cg(x)[1], so_lan_mua=nb); Y[nm] = yr(x)
        print(nm, res[nm], flush=True)
T = pd.DataFrame(res).T; print(T.to_string()); T.to_csv(f"{OUT}/kiem_them_luat_ban.csv")
Y = pd.DataFrame(Y).loc[2013:2026]; print(Y.round(1).to_string()); Y.to_csv(f"{OUT}/kiem_them_luat_ban_nam.csv")
