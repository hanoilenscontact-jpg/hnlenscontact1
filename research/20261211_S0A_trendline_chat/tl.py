import time; t0 = time.time()
exec(open("/home/claude/repo/research/20261211_4_huong_dao_dong/base_s0a.py").read())
HERE2 = "/home/claude/repo/research/20261211_S0A_trendline_chat/"; OUT2 = HERE2 + "out"
from vn_gate import line
def gate2(w, ko=2, kc=1):
    H, L, Cc = np.log(w["high"].values), np.log(w["low"].values), np.log(w["close"].values); n = len(Cc)
    highs, lows, st_, s = [], [], np.zeros(n), 0
    for i in range(n):
        t = i - ko
        if t - ko >= 0 and H[t] >= H[t-ko:t+ko+1].max(): highs.append((t, H[t]))
        t = i - kc
        if t - kc >= 0 and L[t] <= L[t-kc:t+kc+1].min(): lows.append((t, L[t]))
        if s == 0 and highs and Cc[i] > line(highs, i, "down"): s = 1
        elif s == 1 and lows and Cc[i] < line(lows, i, "up"): s = 0
        st_[i] = s
    return pd.Series(st_, index=w.index)
def dsup(d, k):   # gia tri duong ho tro (log) cho phien i, chi tu day da xac nhan den phien i-1
    L = np.log(d["low"].values); lows, out = [], np.full(len(d), np.nan)
    for i in range(len(d)):
        t = i - 1 - k
        if t - k >= 0 and L[t] <= L[t-k:t+k+1].min(): lows.append((t, L[t]))
        if lows: out[i] = line(lows, i, "up")
    return pd.Series(out, index=d.index)
T1, T1b, BRK = {}, {}, {1: {}, 2: {}, 3: {}}
for f in os.listdir(f"{data}/stocks_long"):
    s = f[:-4]
    if s not in C.columns: continue
    d = fl.load(f"{data}/stocks_long/{f}"); w = d.resample(rule).agg({"high": "max", "low": "min", "close": "last"}).dropna()
    T1[s], T1b[s] = gate2(w, 2, 1), gate2(w, 1, 1)
    for k in (1, 2, 3): BRK[k][s] = np.log(d["close"]) < dsup(d, k)
R_ = lambda D: pd.DataFrame(D).reindex(index=C.index, columns=C.columns)
T1, T1b = R_(T1), R_(T1b); BRK = {k: pd.DataFrame(v).reindex(index=days, columns=Cl.columns).fillna(False) for k, v in BRK.items()}
print("nap xong", round(time.time()-t0), flush=True)
HVw = (DD60d.resample(rule).last().reindex(index=C.index, columns=C.columns) >= 3.0).fillna(False); HVd = (DD60d >= 3.0)
def tg3(score, buyok, TLm):
    cur, out, prev = set(), {}, set()
    for t in C.index:
        s = score.loc[t][elig.loc[t]].dropna()
        if len(s) < 2 * N: cur = set()
        else:
            cur = {x for x in cur if x in s.index}
            if cur: cur -= set(s[list(cur)].nsmallest(2).index)
            if ok40.loc[t]:
                for x in s.sort_values(ascending=False).index:
                    if len(cur) >= N: break
                    if x in cur: continue
                    if buyok is not None and not bool(buyok.loc[t].get(x, False)): continue
                    cur.add(x)
        tl = TLm.loc[t]; o = {x for x in cur if tl.get(x, 0) == 1}
        if not ok40.loc[t]: o &= prev
        out[t] = o; prev = o
    return out
# kiem: tg3 voi TL goc = TG
assert tg3(sc52, A, TL) == TG, "tg3 khac tg2"
# simw them ban theo ngay
src = open("/home/claude/repo/research/20261211_4_huong_dao_dong/base_s0a.py").read()
fsrc = "def simw" + src.split("def simw")[1].split("def cg2")[0]
fsrc = fsrc.replace("addp=None, rng=None):", "addp=None, rng=None, dexit=None, pexit=None, prng=None):")
fsrc = fsrc.replace("            if c <= cp*(1-lo(s))*1.003: ps.add(s); stopped.add(s); pb.discard(s); PADD.discard(s); continue",
 "            if c <= cp*(1-lo(s))*1.003: ps.add(s); stopped.add(s); pb.discard(s); PADD.discard(s); continue\n"
 "            if dexit is not None and dexit.at[d, s]: ps.add(s); stopped.add(s); pb.discard(s); nadd[0] += 1; continue\n"
 "            if pexit is not None and HVd.at[d, s] and prng.random() < pexit: ps.add(s); stopped.add(s); pb.discard(s); nadd[0] += 1; continue\n"
 "            if (dexit is not None or pexit is not None) and HVd.at[d, s]: nadd[1] += 1")
exec(fsrc)
RES, YY = {}, {}
base = simw(TG); RB = per(base); yb = yr(base); RES["MOC"] = RB; YY["MOC"] = yb; print("MOC", RB, flush=True)
def chk(nm, x):
    R = per(x); y = yr(x); dd = (y - yb).loc[2013:2026].drop(2021); R["nam_hon"] = f"{int((dd > 0).sum())}/13"; R["hon_moc_bo2021"] = bool(R["bo2021"] > RB["bo2021"])
    R["a_dat"] = bool(R["bo2021"] > RB["bo2021"] and R["h1"] > RB["h1"] and R["h2_bo2021"] > RB["h2_bo2021"]); R["ban_them"] = x.attrs.get("nadd")
    RES[nm] = R; YY[nm] = y; print(nm, R, round(time.time()-t0), flush=True); return x
mix = lambda TLx, hv=True: TLx.where(HVw, TL) if hv else TLx
chk("T1 tuan, day xac nhan 1 tuan (dao dong manh)", simw(tg3(sc52, A, mix(T1))))
chk("T1 do nhay: mo+dong cong k=1 (dao dong manh)", simw(tg3(sc52, A, mix(T1b))))
chk("T1 tham khao: moi ma", simw(tg3(sc52, A, T1)))
xs = {}
for k in (2, 1, 3):
    xs[k] = chk(f"T2 ngay k={k} (dao dong manh)", simw(TG, dexit=BRK[k] & HVd))
chk("T2 tham khao: ngay k=2 moi ma", simw(TG, dexit=BRK[2]))
for nm, x in [("T2 ngay k=2 (dao dong manh)", xs[2])]:
    if RES[nm]["a_dat"]:
        h = x.attrs["nadd"] / max(1, x.attrs["halfdays"]); pl = [cg2(simw(TG, pexit=h, prng=np.random.default_rng(sd)), 2021) for sd in range(50)]
        pl = np.array(pl); RES[nm].update(pl_tv=round(float(np.median(pl)), 2), hon_pl=f"{int((pl < RES[nm]['bo2021']).sum())}/50")
T = pd.DataFrame(RES).T; T.to_csv(OUT2 + "/tong.csv"); Y = pd.DataFrame(YY).loc[2013:2026]; Y.to_csv(OUT2 + "/nam.csv")
pd.set_option("display.width", 300); pd.set_option("display.max_columns", 30); print(T.to_string()); print(Y.round(1).to_string())
