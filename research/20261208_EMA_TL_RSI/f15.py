"""F15: Keo ve EMA50 + pha trendline + RSI cat len 40/50. Xem LUAT_CHOT_TRUOC_TL_RSI.md"""
import os, sys, pickle
import numpy as np, pandas as pd
REPO = "/home/claude/hanoilenscontact-jpg/hnlenscontact1"
sys.path.insert(0, f"{REPO}/research/lib")
import factor_lab as fl

DATA = f"{REPO}/data"; HD = "/home/claude/hdata/data"
OUT = "/home/claude/kiem/out"; os.makedirs(OUT, exist_ok=True)
END = "2026-11-26"; COST = 0.0015; LIQ_MIN = 3e9
rng = np.random.default_rng(20261208)

# ---------- du lieu ----------
idx = pd.read_csv(f"{DATA}/VNINDEX.csv", parse_dates=["date"]).set_index("date").sort_index()
days = idx["2012-01-01":END].index
files = {}
for d0 in (f"{HD}/stocks_delisted", f"{DATA}/stocks_long"):   # stocks_long ghi de neu trung
    for f in os.listdir(d0):
        if f.endswith(".csv"): files[f[:-4]] = os.path.join(d0, f)
P = {k: {} for k in "OHLCV"}
for s, p in files.items():
    try: d = fl.load(p)
    except Exception: continue
    if len(d) < 250: continue
    for k, c in zip("OHLCV", ["open", "high", "low", "close", "value"]): P[k][s] = d[c]
O, H, L, C, V = [pd.DataFrame(P[k]).reindex(days) for k in "OHLCV"]
syms = C.columns; print("ma:", len(syms), flush=True)

# san HOSE theo ngay
ls = pd.read_csv(f"{HD}/lich_su_san.csv").dropna(subset=["symbol"])
HOSE = pd.DataFrame(False, index=days, columns=syms)
for r in ls.itertuples():
    if r.symbol in HOSE.columns and str(r.exchange).upper() == "HOSE":
        a = pd.Timestamp(r.tu_ngay); b = pd.Timestamp(r.den_ngay) if isinstance(r.den_ngay, str) else days[-1]
        HOSE.loc[a:b, r.symbol] = True
print("ma tung o HOSE:", int(HOSE.any().sum()), flush=True)

# ---------- chi bao ----------
Cf = C.ffill(limit=5)
E50 = C.ewm(span=50, adjust=False, ignore_na=True).mean()
E200 = C.ewm(span=200, adjust=False, ignore_na=True).mean()
n_obs = C.notna().cumsum()
dl = C.diff(); g = dl.clip(lower=0); ls_ = (-dl).clip(lower=0)
ag = g.ewm(alpha=1/14, adjust=False, ignore_na=True).mean(); al = ls_.ewm(alpha=1/14, adjust=False, ignore_na=True).mean()
RSI = 100 - 100 / (1 + ag / al)
LIQ = V.rolling(20, min_periods=15).mean()
ELIG = HOSE & (LIQ >= LIQ_MIN) & C.notna() & (n_obs >= 220)
UP = (C > E200) & (E50 > E200)
PULL = (L <= E50).astype(float).rolling(10, min_periods=1).max() > 0
BOUNCE = (C > E50) & (C > O)

def rsi_cross(lv):
    x = (RSI.shift(1) < lv) & (RSI >= lv)
    return (x.astype(float).rolling(3, min_periods=1).max() > 0) & (RSI >= lv)

# trendline: vong lap tung ma
def tl_break(h, c):
    n = len(c); out = np.zeros(n, bool)
    lh, lc = np.log(h), np.log(c)
    piv = []
    for i in range(n):
        t = i - 3
        if t >= 3 and np.isfinite(lh[t]):
            w = lh[t-3:t+4]
            if np.all(np.isfinite(w)) and lh[t] >= w.max(): piv.append(t)
        rec = [p for p in piv[-4:] if p >= i - 40]
        if len(rec) < 2 or i < 1 or not (np.isfinite(lc[i]) and np.isfinite(lc[i-1])): continue
        t1, t2 = rec[-2], rec[-1]; y1, y2 = lh[t1], lh[t2]
        if y2 >= y1: continue
        m = (y2 - y1) / (t2 - t1)
        if lc[i] > y2 + m*(i-t2) and lc[i-1] <= y2 + m*(i-1-t2): out[i] = True
    return out
cache = f"{OUT}/tl.pkl"
if os.path.exists(cache): TLB = pickle.load(open(cache, "rb"))
else:
    TLB = pd.DataFrame({s: tl_break(H[s].values, C[s].values) for s in syms}, index=days)
    pickle.dump(TLB, open(cache, "wb"))
TL3 = TLB.astype(float).rolling(3, min_periods=1).max() > 0
print("trendline xong", flush=True)

BASE = ELIG & UP & PULL & BOUNCE
VAR = {"B0": BASE, "B0+TL": BASE & TL3, "B0+RSI40": BASE & rsi_cross(40),
       "R40": BASE & TL3 & rsi_cross(40), "R50": BASE & TL3 & rsi_cross(50)}

# ---------- lenh ----------
Ov, Hv, Lv, Cv = O.values, H.values, L.values, C.values
LOW10 = L.rolling(10, min_periods=5).min().values
col = {s: j for j, s in enumerate(syms)}
start_i = days.searchsorted(pd.Timestamp("2013-01-01")); N = len(days)

def last_px(j, k):            # gia gan nhat tai/ truoc k (ma ngung GD)
    k = min(k, N-1)
    while k > 0 and not np.isfinite(Cv[k, j]): k -= 1
    return Cv[k, j], k

def trade(i, j, how):
    e = i + 1
    if e >= N or not np.isfinite(Ov[e, j]) or not np.isfinite(Cv[i, j]): return None
    if Ov[e, j] >= Cv[i, j] * 1.07 * 0.997: return None
    pin = Ov[e, j]
    if how in ("X15", "X30"):
        x = e + int(how[1:])
        if x >= N: return None
        px = Ov[x, j]
        if not np.isfinite(px): px, x = last_px(j, x)
        return pin, px, e, x
    stop = LOW10[i, j]
    if not np.isfinite(stop) or stop >= pin: return None
    tp = pin + 3 * (pin - stop)
    for k in range(e, min(e + 60, N)):
        o, h, l, c = Ov[k, j], Hv[k, j], Lv[k, j], Cv[k, j]
        if not np.isfinite(c): continue
        if k > e and o <= stop: return pin, o, e, k
        if k > e and o >= tp: return pin, o, e, k
        if l <= stop: return pin, stop, e, k
        if h >= tp: return pin, tp, e, k
    if e + 60 >= N: return None
    px, k = last_px(j, e + 59); return pin, px, e, k

def net(pin, px): return (px * (1 - COST)) / (pin * (1 + COST)) - 1

ELv = ELIG.values; UPv = (ELIG & UP).values
def basket(i, e, x):
    m = ELv[i]; a = Ov[e, m]; b = Cv[x, m]
    ok = np.isfinite(a) & np.isfinite(b)
    return np.mean(b[ok] / a[ok] - 1) - 2 * COST if ok.any() else np.nan

def signals(M):
    A = M.values.copy(); A[:start_i] = False
    first = A & ~np.vstack([np.zeros((1, A.shape[1]), bool), A[:-1]])
    out = []
    for j in range(A.shape[1]):
        last = -99
        for i in np.where(first[:, j])[0]:
            if i - last >= 15: out.append((i, j)); last = i
    return sorted(out)

EXITS = ["X15", "X30", "XSL"]
rows = []; placebo = {}
for name, M in VAR.items():
    sg = signals(M); print(name, "tin hieu:", len(sg), flush=True)
    for how in EXITS:
        tr = []
        for i, j in sg:
            t = trade(i, j, how)
            if t is None: continue
            pin, px, e, x = t; r = net(pin, px); b = basket(i, e, x)
            tr.append((days[i], syms[j], how, r, b, r - b, x - e, i))
        df = pd.DataFrame(tr, columns=["ngay", "ma", "thoat", "lai", "ro", "hon_ro", "so_phien", "i"])
        df["bien_the"] = name; rows.append(df)
        if name in ("R40", "R50") and len(df):
            pm = []
            for rep in range(50):
                ex = []
                for i in df["i"].values:
                    pool = np.where(UPv[i])[0]
                    if not len(pool): continue
                    for _ in range(5):
                        jj = rng.choice(pool); t = trade(i, jj, how)
                        if t is not None: break
                    if t is None: continue
                    pin, px, e, x = t; ex.append(net(pin, px) - basket(i, e, x))
                pm.append(np.nanmean(ex))
            placebo[(name, how)] = np.array(pm)
ALL = pd.concat(rows); ALL.to_csv(f"{OUT}/lenh.csv", index=False)
pickle.dump(placebo, open(f"{OUT}/placebo.pkl", "wb"))
print("xong", flush=True)
