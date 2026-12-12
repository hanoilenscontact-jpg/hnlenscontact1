import time, json, sys; t0 = time.time()
exec(open("/home/claude/repo/research/20261211_4_huong_dao_dong/base_s0a.py").read())
sys.path.insert(0, "/home/claude/repo/research/20261212_trendline_3_diem")
from tl3_lib import gate3, daily_break3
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
        g = gate3(w, tol=tl); G[tl][s] = g.state; NL[tl][s] = g.co_duong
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
    if k not in DBC: DBC[k] = daily_break3(DDs[s], tol=tl).reindex(days).fillna(False).values
    return DBC[k]
def simd(TLm, EL, mode=None, tl=0.03, topk=20, rand_p=None, rng=None, cost=0.002):
    ELd = EL.reindex(days, method="ffill").reindex(columns=Cl.columns).fillna(False).astype(bool)
    TLd = TLm.reindex(days, method="ffill").reindex(columns=Cl.columns).fillna(0)
    nol = NOL[tl] if mode else None
    cur, prev_o = set(), set(); held, pb, ps, stopped = set(), set(), set(), set(); rets, expo = [0.0], [0.0]; OPEN, TR, WHY = {}, [], {}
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
            for s in ps: WHY.setdefault(s, 'gay trendline tuan' if TLm.at[t, s] != 1 else 'xoay vong tuan')
            if not ok: pb = set()
        for s in list(held):
            if LAST[s] is not None and d > LAST[s]: held.discard(s); ps.discard(s)
        sold, bought = {}, {}
        for s in list(ps):
            if s not in held: ps.discard(s); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or px <= ref*(1-lo(s))*1.003: continue
            sold[s] = px; held.discard(s); ps.discard(s); b_ = OPEN.pop(s); TR.append((s, b_[0], b_[1], d, px, WHY.pop(s, 'khac')))
        for s in list(pb):
            if s in stopped: pb.discard(s); continue
            px, ref = O.at[d, s], Cf.at[prev, s]
            if pd.isna(px) or pd.isna(ref) or px >= ref*(1+lo(s))*0.997: continue
            bought[s] = px; pb.discard(s)
        for s, px in bought.items(): OPEN[s] = (d, px); WHY.pop(s, None)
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
            if c <= cp*(1-lo(s))*1.003: ps.add(s); stopped.add(s); pb.discard(s); WHY[s] = 'nam san'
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
                ps.add(s); stopped.add(s); cur.discard(s); ST["ban"] += 1; WHY[s] = 'thung duong ngay'
                if mode in ("top", "pl_top") and bool(OKd.at[d]):
                    row = SCd.loc[d][ELd.loc[d]].dropna().sort_values(ascending=False)
                    for x in row.index:
                        if x in cur or x in held or x in stopped: continue
                        if not Ad.at[d, x] or TLd.at[d, x] != 1: continue
                        cur.add(x); pb.add(x); ST["thay"] += 1; break
    rr, e = pd.Series(rets, index=days), pd.Series(expo, index=days)
    out = rr + (1-e)*DR(0.04); out.attrs.update(expo=float(e["2013":].mean()), st=ST, tr=TR); return out

elig = EL_that; L = {}
for nm, x in [("moc", simd(TL, EL_that)), ("ban2", simd(TL3[0.03], EL_that)), ("ban1", simd(TL3[0.03], EL_that, "ngay3", 0.03))]:
    print(nm, per(x)["bo2021"], flush=True)
    z = pd.DataFrame(x.attrs["tr"], columns=["ma", "ngay_mua", "gia_mua", "ngay_ban", "gia_ban", "ly_do"])
    z["lai"] = z.gia_ban*(1-.002)/(z.gia_mua*(1+.002)) - 1; z["nam"] = z.ngay_mua.dt.year; z["phien"] = [days.get_loc(b) - days.get_loc(a) for a, b in zip(z.ngay_mua, z.ngay_ban)]
    z.to_csv(OUT5 + f"/lenh_{nm}.csv", index=False); L[nm] = z
rows = []
for nm, z in L.items():
    z = z[z.nam != 2021]
    for g, m in [("tat ca", z.lai > -9), ("thang lon >=30%", z.lai >= .30), ("thua lon <=-15%", z.lai <= -.15)]:
        zz = z[m]; rows.append(dict(ban=nm, nhom=g, so_lenh=len(zz), lai_TB=round(zz.lai.mean()*100, 2), tong_lai=round(zz.lai.sum()*100, 0), phien_giu_TV=zz.phien.median()))
    for r_, zz in z.groupby("ly_do"): rows.append(dict(ban=nm, nhom="ban vi: " + r_, so_lenh=len(zz), lai_TB=round(zz.lai.mean()*100, 2), tong_lai=round(zz.lai.sum()*100, 0), phien_giu_TV=zz.phien.median()))
D = pd.DataFrame(rows); D.to_csv(OUT5 + "/so_lenh.csv", index=False); pd.set_option("display.width", 250); print(D.to_string())
