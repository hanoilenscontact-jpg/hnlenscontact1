import time, json; t0 = time.time()
exec(open("/home/claude/repo/research/20261211_4_huong_dao_dong/base_s0a.py").read())
OUT3 = "/home/claude/repo/research/20261211_cat5_mua_lai/out"; HVd = (DD60d >= 3.0)
def simc(tgt, cut=None, reb=None, cost=0.002):
    dser = pd.Series(days, index=days); dl = list(days); pos = {d: i for i, d in enumerate(dl)}; plan = {}
    for wk_, tg_ in tgt.items():
        x = dser[(dser <= wk_) & (dser > wk_ - pd.Timedelta(days=7))]
        if len(x) and pos[x.iloc[-1]]+1 < len(dl): plan[dl[pos[x.iloc[-1]]+1]] = (tg_, bool(ok40.loc[wk_]))
    held, pb, ps, stopped = set(), set(), set(), set(); rets, expo = [0.0], [0.0]
    ENT, BI, HVB, CUT, WAIT, RBY = {}, {}, {}, set(), {}, set(); cur = set(); ncut = [0, 0]
    for i in range(1, len(dl)):
        d, prev = dl[i], dl[i-1]; lo = lambda s: LIMD(s, d)
        if d in plan:
            tg_, ok = plan[d]; cur = tg_; stopped = set(); ps = held - tg_
            for s in list(WAIT):
                if s not in tg_: WAIT.pop(s); RBY.discard(s)
            pb = tg_ - held - set(WAIT)
            if not ok: pb = set()
        for s in list(held):
            if LAST[s] is not None and d > LAST[s]: held.discard(s); ps.discard(s)
        sold, bought = {}, {}
        for s in list(ps):
            if s not in held: ps.discard(s); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or px <= ref*(1-lo(s))*1.003: continue
            sold[s] = px; held.discard(s); ps.discard(s)
            if s in CUT: CUT.discard(s); WAIT[s] = ENT[s]
        for s in list(pb) + list(RBY):
            if s in stopped and s not in RBY: pb.discard(s); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or pd.isna(ref) or px >= ref*(1+lo(s))*0.997: continue
            bought[s] = px; BI[s] = i
            if s in RBY: RBY.discard(s); ENT[s] = WAIT.pop(s); ncut[1] += 1
            else: pb.discard(s); ENT[s] = px; HVB[s] = bool(HVd.at[prev, s])
        den = max(N, len(held | set(sold) | set(bought))); r = 0.0
        for s in held:
            c, cp = Cl.at[d, s], Cf.at[prev, s]
            if not pd.isna(c) and not pd.isna(cp): r += (c/cp-1)/den
        for s, px in sold.items(): r += (px/Cf.at[prev, s]-1)/den - cost/den
        for s, px in bought.items(): r += (Cl.at[d, s]/px-1)/den - cost/den; held.add(s)
        rets.append(r); expo.append(len(held)/max(N, len(held)) if held else 0.0)
        for s in list(held):
            c, cp = Cl.at[d, s], Cf.at[prev, s]
            if pd.isna(c) or pd.isna(cp): continue
            if c <= cp*(1-lo(s))*1.003: ps.add(s); stopped.add(s); pb.discard(s); continue
            if cut is not None and HVB.get(s) and s not in ps and i - BI[s] >= 2 and c <= ENT[s]*(1-cut): ps.add(s); CUT.add(s); ncut[0] += 1
        for s, e0 in WAIT.items():
            c = Cl.at[d, s]
            if s not in RBY and not pd.isna(c) and c >= e0*(1+reb): RBY.add(s)
    rr, e = pd.Series(rets, index=days), pd.Series(expo, index=days)
    out = rr + (1-e)*DR(0.04); out.attrs["expo"] = float(e["2013":].mean()); out.attrs["ncut"] = ncut; return out
base = simc(TG); RB = per(base); yb = yr(base); print("MOC (simc)", RB, flush=True)
RES, YY = {"MOC": RB}, {"MOC": yb}
for cut, reb in [(.05, .02), (.07, .02), (.10, .02), (.05, .05)]:
    x = simc(TG, cut, reb); R = per(x); y = yr(x); dd = (y - yb).loc[2013:2026].drop(2021); R["nam_hon"] = f"{int((dd > 0).sum())}/13"
    R["a_dat"] = bool(R["bo2021"] > RB["bo2021"] and R["h1"] > RB["h1"] and R["h2_bo2021"] > RB["h2_bo2021"]); R["so_lan_cat/mua_lai"] = x.attrs["ncut"]
    k = f"cat {int(cut*100)}% mua lai +{int(reb*100)}%"; RES[k] = R; YY[k] = y; print(k, R, round(time.time()-t0), flush=True)
pd.DataFrame(RES).T.to_csv(OUT3 + "/s0a_tong.csv"); pd.DataFrame(YY).loc[2013:2026].to_csv(OUT3 + "/s0a_nam.csv")
