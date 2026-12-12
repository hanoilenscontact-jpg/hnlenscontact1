import time; t0 = time.time()
exec(open("/home/claude/repo/research/20261211_4_huong_dao_dong/base_s0a.py").read())
OUT4 = "/home/claude/repo/research/20261212_S0A_cho_tang_manh/out"
VO = {}
for f in os.listdir(f"{data}/stocks_long"):
    s = f[:-4]
    if s in Cl.columns: VO[s] = fl.load(f"{data}/stocks_long/{f}")["volume"]
VO = pd.DataFrame(VO).reindex(index=days, columns=Cl.columns)
HVd = DD60d >= 3.0; ret = Cl.pct_change(fill_method=None)*100; v20 = VO.rolling(20, min_periods=15).mean().shift(1); dds = DD60d.shift(1)
TRG = {"T1": (ret >= dds) & (VO >= v20), "T2": (ret >= 2*dds) & (VO >= v20), "T3": Cl > Cf.rolling(20, min_periods=15).max().shift(1)}
TRG = {k: v.fillna(False) for k, v in TRG.items()}
print("nap", round(time.time()-t0), flush=True)
def simb(tgt, trig=None, pr=None, rng=None, cost=0.002):
    dser = pd.Series(days, index=days); dl = list(days); pos = {d: i for i, d in enumerate(dl)}; plan = {}
    for wk_, tg_ in tgt.items():
        x = dser[(dser <= wk_) & (dser > wk_ - pd.Timedelta(days=7))]
        if len(x) and pos[x.iloc[-1]]+1 < len(dl): plan[dl[pos[x.iloc[-1]]+1]] = (tg_, bool(ok40.loc[wk_]))
    held, pb, ps, stopped = set(), set(), set(), set(); rets, expo = [0.0], [0.0]
    WAIT, RBY, ST = {}, set(), dict(cho=0, mua=0, phien=[])
    for i in range(1, len(dl)):
        d, prev = dl[i], dl[i-1]; lo = lambda s: LIMD(s, d)
        if d in plan:
            tg_, ok = plan[d]; stopped = set(); ps = held - tg_
            for s in list(WAIT):
                if s not in tg_: WAIT.pop(s); RBY.discard(s)
            pb = tg_ - held - set(WAIT)
            if not ok: pb = set()
            if trig is not None or pr is not None:
                for s in list(pb):
                    if HVd.at[prev, s]: pb.discard(s); WAIT[s] = i; ST["cho"] += 1
        for s in list(held):
            if LAST[s] is not None and d > LAST[s]: held.discard(s); ps.discard(s)
        sold, bought = {}, {}
        for s in list(ps):
            if s not in held: ps.discard(s); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or px <= ref*(1-lo(s))*1.003: continue
            sold[s] = px; held.discard(s); ps.discard(s)
        for s in list(pb) + list(RBY):
            if s in stopped and s not in RBY: pb.discard(s); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or pd.isna(ref) or px >= ref*(1+lo(s))*0.997: continue
            bought[s] = px
            if s in RBY: RBY.discard(s); ST["mua"] += 1; ST["phien"].append(i - WAIT.pop(s))
            else: pb.discard(s)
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
            if c <= cp*(1-lo(s))*1.003: ps.add(s); stopped.add(s); pb.discard(s)
        for s in WAIT:
            if s in RBY: continue
            if (trig is not None and trig.at[d, s]) or (pr is not None and rng.random() < pr): RBY.add(s)
    rr, e = pd.Series(rets, index=days), pd.Series(expo, index=days)
    out = rr + (1-e)*DR(0.04); out.attrs.update(expo=float(e["2013":].mean()), st=ST); return out
base = simb(TG); RB = per(base); yb = yr(base); print("MOC", RB, flush=True); RES, YY = {"MOC": RB}, {"MOC": yb}
waitdays = None
for k in ("T1", "T2", "T3"):
    x = simb(TG, TRG[k]); R = per(x); y = yr(x); dd = (y - yb).loc[2013:2026].drop(2021); S = x.attrs["st"]
    R.update(nam_hon=f"{int((dd > 0).sum())}/13", a_dat=bool(R["bo2021"] > RB["bo2021"] and R["h1"] > RB["h1"] and R["h2_bo2021"] > RB["h2_bo2021"]),
             so_lan_cho=S["cho"], so_lan_mua=S["mua"], phien_cho_TB=round(float(np.mean(S["phien"])), 1) if S["phien"] else None)
    RES[k] = R; YY[k] = y; print(k, R, round(time.time()-t0), flush=True)
    if k == "T1": waitdays = S
if RES["T1"]["a_dat"]:
    tot_wait = sum(S for S in waitdays["phien"]) + 0; p = waitdays["mua"] / max(1, waitdays["cho"]*np.mean(waitdays["phien"]))
    pl = np.array([cg2(simb(TG, None, pr=p, rng=np.random.default_rng(sd)), 2021) for sd in range(50)])
    RES["T1"].update(pl_tv=round(float(np.median(pl)), 2), hon_pl=f"{int((pl < RES['T1']['bo2021']).sum())}/50"); print("placebo", RES["T1"], flush=True)
pd.set_option("display.width", 300); pd.set_option("display.max_columns", 30)
T = pd.DataFrame(RES).T; T.to_csv(OUT4 + "/tong.csv"); Y = pd.DataFrame(YY).loc[2013:2026]; Y.to_csv(OUT4 + "/nam.csv"); print(T.to_string()); print(Y.round(1).to_string())
