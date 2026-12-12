import time, json, sys; t0 = time.time()
exec(open("/home/claude/repo/research/20261211_4_huong_dao_dong/base_s0a.py").read())
sys.path.insert(0, "/home/claude/repo/research/20261212_trendline_3_diem")
from tl_v2 import gate_v2, daily_break_v2
exec(open("/home/claude/repo/research/20261212_ra_soat/dung_lai_gia_that.py").read().split('if __name__ == "__main__":')[0])
OUT5 = "/home/claude/repo/research/20261212_trendline_3_diem/out"
TOLS = (0.03, 0.02, 0.05)
G = {tl: {} for tl in TOLS}; NL = {tl: {} for tl in TOLS}; HId, LR, DDs = {}, {}, {}
for f in os.listdir(f"{data}/stocks_long"):
    s = f[:-4]
    if s not in C.columns: continue
    d = fl.load(f"{data}/stocks_long/{f}"); DDs[s] = d
    w = d.resample(rule).agg({"high": "max", "low": "min", "close": "last"}).dropna()
    for tl in TOLS:
        g, _, _ = gate_v2(w, tol=tl); G[tl][s] = g.state; NL[tl][s] = g.co_duong
    HId[s] = d["high"]
    Fs, unit = F_series(s, d); LR[s] = (d["value"] * Fs).rolling(20).mean().resample(rule).last()
RW = lambda X: pd.DataFrame(X).reindex(index=C.index, columns=C.columns)
TL3 = {tl: RW(G[tl]).fillna(0) for tl in TOLS}
NOL = {tl: (RW(NL[tl]).fillna(0) == 0).reindex(days, method="ffill").reindex(columns=Cl.columns).fillna(True) for tl in TOLS}
EL_cu = elig.copy(); EL_that = (RW(LR) >= 1e9) & C.notna()
HIg = pd.DataFrame(HId).reindex(index=days, columns=Cl.columns)
SCd = Cl / HIg.rolling(252, min_periods=250).max()
Ad = A.reindex(days, method="ffill").reindex(columns=Cl.columns).fillna(False).astype(bool)
OKd = ok40.reindex(days, method="ffill").fillna(True)
print("nap", round(time.time()-t0), flush=True)
dser = pd.Series(days, index=days); dl = list(days); pos = {d: i for i, d in enumerate(dl)}; PLAN = {}
for t in C.index:
    x = dser[(dser <= t) & (dser > t - pd.Timedelta(days=7))]
    if len(x) and pos[x.iloc[-1]]+1 < len(dl): PLAN[dl[pos[x.iloc[-1]]+1]] = t
DBC = {}
def DB(s, tl):
    k = (s, tl)
    if k not in DBC: DBC[k] = daily_break_v2(DDs[s], tol=0.02)[0].reindex(days).fillna(False).values
    return DBC[k]
def simd(TLm, EL, mode=None, tl=0.03, topk=20, rand_p=None, rng=None, cost=0.002):
    ELd = EL.reindex(days, method="ffill").reindex(columns=Cl.columns).fillna(False).astype(bool)
    TLd = TLm.reindex(days, method="ffill").reindex(columns=Cl.columns).fillna(0)
    nol = NOL[tl] if mode else None
    cur, prev_o = set(), set(); held, pb, ps, stopped = set(), set(), set(), set(); rets, expo = [0.0], [0.0]
    ST = dict(ban=0, thay=0, phien_xet=0)
    for i in range(1, len(dl)):
        d, prev = dl[i], dl[i-1]; lo = lambda s: LIMD(s, d)
        if d in PLAN:
            t = PLAN[d]; s_ = sc52.loc[t][EL.loc[t]].dropna()
            if len(s_) < 2 * N: cur = set()
            else:
                cur = {x for x in cur if x in s_.index}
                if cur: cur -= set(s_[list(cur)].nsmallest(2).index)
                if ok40.loc[t]:
                    for x in s_.sort_values(ascending=False).index:
                        if len(cur) >= N: break
                        if x in cur: continue
                        if not bool(A.loc[t].get(x, False)): continue
                        cur.add(x)
            tlw = TLm.loc[t]; o = {x for x in cur if tlw.get(x, 0) == 1}
            if not ok40.loc[t]: o &= prev_o
            prev_o = o; ok = bool(ok40.loc[t])
            stopped = set(); ps = held - o; pb = o - held
            if not ok: pb = set()
        for s in list(held):
            if LAST[s] is not None and d > LAST[s]: held.discard(s); ps.discard(s)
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
            bought[s] = px; pb.discard(s)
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
        if mode:
            top = None
            for s in list(held):
                if s in ps or not nol.at[d, s]: continue
                ST["phien_xet"] += 1
                if mode == "ngay3": trig = bool(DB(s, tl)[i])
                elif mode == "top":
                    if top is None:
                        row = SCd.loc[d][ELd.loc[d]].dropna(); top = set(row.nlargest(topk).index)
                    trig = s not in top
                else: trig = rng.random() < rand_p
                if not trig: continue
                ps.add(s); stopped.add(s); cur.discard(s); ST["ban"] += 1
                if mode in ("top", "pl_top") and bool(OKd.at[d]):
                    row = SCd.loc[d][ELd.loc[d]].dropna().sort_values(ascending=False)
                    for x in row.index:
                        if x in cur or x in held or x in stopped: continue
                        if not Ad.at[d, x] or TLd.at[d, x] != 1: continue
                        cur.add(x); pb.add(x); ST["thay"] += 1; break
    rr, e = pd.Series(rets, index=days), pd.Series(expo, index=days)
    out = rr + (1-e)*DR(0.04); out.attrs.update(expo=float(e["2013":].mean()), st=ST); return out

RES, YY = {}, {}
def rec(khung, nm, x, base):
    R = per(x); y = yr(x); R.update(x.attrs["st"]); RB, yb = base; dd = (y - yb).loc[2013:2026].drop(2021); R["nam_hon"] = f"{int((dd > 0).sum())}/13"
    R["a_dat"] = bool(R["bo2021"] > RB["bo2021"] and R["h1"] > RB["h1"] and R["h2_bo2021"] > RB["h2_bo2021"]); R["b_dat"] = bool(R["sut"] >= RB["sut"] - 2)
    RES[(khung, nm)] = R; YY[f"{khung} | {nm}"] = y; print(khung, "|", nm, R, round(time.time()-t0), flush=True); return x
for khung, EL in [("CHINH", EL_that), ("CU", EL_cu)]:
    elig = EL; xb = simd(TL, EL); base = (per(xb), yr(xb)); print(khung, "MOC", base[0], flush=True)
    for tl in TOLS: rec(khung, f"Ban 2 v2 nguong {int(tl*100)}%", simd(TL3[tl], EL), base)
    for tl in TOLS:
        x = rec(khung, f"Ban 1 v2 nguong {int(tl*100)}%", simd(TL3[tl], EL, "ngay3", tl), base)
        if khung == "CHINH" and tl == 0.03 and RES[(khung, f"Ban 1 v2 nguong 3%")]["a_dat"]:
            S = x.attrs["st"]; p = S["ban"] / max(1, S["phien_xet"]); pl = []
            for sd in range(50): pl.append(per(simd(TL3[tl], EL, "pl_ngay3", tl, rand_p=p, rng=np.random.default_rng(sd)))["bo2021"])
            pl = np.array(pl); RES[(khung, "Ban 1 v2 nguong 3%")].update(pl_tv=round(float(np.median(pl)), 2), hon_pl=f"{int((pl < RES[(khung, 'Ban 1 v2 nguong 3%')]['bo2021']).sum())}/50")
            print("placebo", RES[(khung, "Ban 1 v2 nguong 3%")], flush=True)
T = pd.DataFrame(RES).T; T.to_csv(OUT5 + "/tong_v2.csv"); pd.DataFrame(YY).loc[2013:2026].to_csv(OUT5 + "/nam_v2.csv")
pd.set_option("display.width", 320); pd.set_option("display.max_columns", 30); print(T.to_string())
