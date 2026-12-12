# Khung S0+A dung chung (tu 20261209_KC_chia_von/chia_s0a.py), them: chan co thay ma (buyok), mua 2 lan (add).
import os, io, contextlib
HERE = "/home/claude/repo/research/20261211_4_huong_dao_dong/"; OUT = HERE + "out"
os.chdir("/home/claude/repo/research/20261206_S0_vs_ETF_MA40")
src = open("nen_yen.py").read().split("\nr0 = run(None)")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
os.chdir(HERE)
import numpy as np, pandas as pd
Cf = Cl.ffill(); LAST = Cl.apply(lambda s: s.last_valid_index())
def simw(tgt, cost=0.002, wfun=None, addX=None, addsel=None, logbuy=None, addp=None, rng=None):
    """wfun(s, prev) -> ty trong luc mua (1 = du 1 suat 1/N). addX: neu khac None, ma dang giu ty trong < 1 va
    gia dong cua >= gia mua*(1+addX) -> mua phan con lai o gia mo cua phien sau (khong mua duoc khi tran thi thu lai hom sau).
    addsel(s, prev): ma nao duoc ap mua 2 lan (None = moi ma co ty trong < 1)."""
    dser = pd.Series(days, index=days); dl = list(days); pos = {d: i for i, d in enumerate(dl)}
    plan = {}
    for wk_, tg_ in tgt.items():
        x = dser[(dser <= wk_) & (dser > wk_ - pd.Timedelta(days=7))]
        if len(x) and pos[x.iloc[-1]]+1 < len(dl): plan[dl[pos[x.iloc[-1]]+1]] = (tg_, bool(ok40.loc[wk_]))
    held, pb, ps, stopped = set(), set(), set(), set(); rets, expo = [0.0], [0.0]; W = {}; ENT = {}; PADD = set(); nadd = [0, 0]  # nadd[1] = so phien-ma dang giu < 1 suat
    for i in range(1, len(dl)):
        d, prev = dl[i], dl[i-1]; lo = lambda s: LIMD(s, d)
        if d in plan:
            tg_, ok = plan[d]; stopped = set(); ps = held - tg_; pb = tg_ - held
            if not ok: pb = set()
        for s in list(held):
            if LAST[s] is not None and d > LAST[s]: held.discard(s); ps.discard(s); PADD.discard(s)
        sold, bought, added = {}, {}, {}
        for s in list(ps):
            if s not in held: ps.discard(s); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or px <= ref*(1-lo(s))*1.003: continue
            sold[s] = px; held.discard(s); ps.discard(s); PADD.discard(s)
        for s in list(pb):
            if s in stopped: pb.discard(s); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or pd.isna(ref) or px >= ref*(1+lo(s))*0.997: continue
            bought[s] = px; pb.discard(s); W[s] = wfun(s, prev) if wfun else 1.0; ENT[s] = px
            if logbuy is not None: logbuy.append((d, s, W[s]))
        for s in list(PADD):
            if s not in held: PADD.discard(s); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or pd.isna(ref) or px >= ref*(1+lo(s))*0.997: continue
            added[s] = (px, 1.0 - W[s]); PADD.discard(s)
        den = max(N, sum(W[s] + (added[s][1] if s in added else 0.0) for s in held | set(sold) | set(bought)))
        r = 0.0
        for s in held:
            c, cp = Cl.at[d, s], Cf.at[prev, s]
            if not pd.isna(c) and not pd.isna(cp): r += (c/cp-1)*W[s]/den
        for s, (px, wa) in added.items():
            c = Cl.at[d, s]
            if not pd.isna(c): r += (c/px-1)*wa/den
            r -= cost*wa/den; W[s] = 1.0; nadd[0] += 1
        for s, px in sold.items(): r += (px/Cf.at[prev, s]-1)*W[s]/den - cost*W[s]/den
        for s, px in bought.items(): r += (Cl.at[d, s]/px-1)*W[s]/den - cost*W[s]/den; held.add(s)
        rets.append(r); expo.append(sum(W[s] for s in held)/max(N, sum(W[s] for s in held)) if held else 0.0)
        for s in list(held):
            c, cp = Cl.at[d, s], Cf.at[prev, s]
            if pd.isna(c) or pd.isna(cp): continue
            if c <= cp*(1-lo(s))*1.003: ps.add(s); stopped.add(s); pb.discard(s); PADD.discard(s); continue
            if W[s] < 1.0 and s not in PADD:
                nadd[1] += 1
                if addX is not None and c >= ENT[s]*(1+addX): PADD.add(s)
                elif addp is not None and rng.random() < addp: PADD.add(s)
    rr, e = pd.Series(rets, index=days), pd.Series(expo, index=days)
    out = rr + (1-e)*DR(0.04); out.attrs["expo"] = float(e["2013":].mean()); out.attrs["nadd"] = nadd[0]; out.attrs["halfdays"] = nadd[1]
    return out
def cg2(x, skip=None, a="2013", b="2026-12-31"):
    z = x[a:b]; y = (z.index[-1]-z.index[0]).days/365.25
    if skip: z = z[z.index.year != skip]; y -= 1
    eq = (1+z).cumprod(); return round((eq.iloc[-1]**(1/y)-1)*100, 2)
def per(x): return dict(cagr=cg(x)[0], bo2021=cg2(x, 2021), h1=cg(x, b="2019-12-31")[0], h2_bo2021=cg2(x, 2021, "2020-01-01"), sut=cg(x)[1],
                        von_dung=round(x.attrs.get("expo", np.nan)*100, 1))
A = OK["A"]; TG = tg2(sc52, A)
r = Cf.pct_change(fill_method=None)*100
DD60d = r.rolling(60, min_periods=50).std()
