"""F16: EMA ngan cat len EMA dai + VR + Higher high + khong rung lac/keo xa. LUAT_CHOT_TRUOC_EMA_cat_len.md"""
import os, sys, pickle
import numpy as np, pandas as pd
REPO = "/home/claude/hanoilenscontact-jpg/hnlenscontact1"
sys.path.insert(0, f"{REPO}/research/lib")
import factor_lab as fl
DATA = f"{REPO}/data"; HD = "/home/claude/hdata/data"; OUT = "/home/claude/kiem/out17"; os.makedirs(OUT, exist_ok=True)
END = "2026-11-26"; COST = 0.0015; LIQ_MIN = 3e9; rng = np.random.default_rng(20261208)

idx = pd.read_csv(f"{DATA}/VNINDEX.csv", parse_dates=["date"]).set_index("date").sort_index()
days = idx["2012-01-01":END].index
files = {}
for d0 in (f"{HD}/stocks_delisted", f"{DATA}/stocks_long"):
    for f in os.listdir(d0):
        if f.endswith(".csv"): files[f[:-4]] = os.path.join(d0, f)
P = {k: {} for k in "OHLCVQ"}
for s, p in files.items():
    try: d = fl.load(p)
    except Exception: continue
    if len(d) < 250: continue
    for k, c in zip("OHLCVQ", ["open", "high", "low", "close", "value", "volume"]): P[k][s] = d[c]
O, H, L, C, V, Q = [pd.DataFrame(P[k]).reindex(days) for k in "OHLCVQ"]; syms = C.columns
ls = pd.read_csv(f"{HD}/lich_su_san.csv").dropna(subset=["symbol"])
HOSE = pd.DataFrame(False, index=days, columns=syms)
for r in ls.itertuples():
    if r.symbol in HOSE.columns and str(r.exchange).upper() == "HOSE":
        b = pd.Timestamp(r.den_ngay) if isinstance(r.den_ngay, str) else days[-1]
        HOSE.loc[pd.Timestamp(r.tu_ngay):b, r.symbol] = True
n_obs = C.notna().cumsum(); LIQ = V.rolling(20, min_periods=15).mean()
ELIG = HOSE & (LIQ >= LIQ_MIN) & C.notna() & (n_obs >= 220)
ema = lambda n: C.ewm(span=n, adjust=False, ignore_na=True).mean()
EM = {n: ema(n) for n in (10, 20, 30, 50)}
dl_ = C.diff(); RSI = 100 - 100/(1 + dl_.clip(lower=0).ewm(alpha=1/14, adjust=False, ignore_na=True).mean() / (-dl_).clip(lower=0).ewm(alpha=1/14, adjust=False, ignore_na=True).mean())
MACD = ema(12) - ema(26)
VR = Q / Q.rolling(20, min_periods=15).mean()
Pf = C.ffill(); r = Pf.pct_change(fill_method=None)
BD = r.shift(21).rolling(40, min_periods=30).std() / r.shift(81).rolling(60, min_periods=45).std()
CALM = (BD <= 1.1).fillna(True)
up = Pf / Pf.shift(20) >= 1.30
dropa = Pf[::-1].rolling(10, min_periods=1).min()[::-1].shift(-1) <= 0.8 * Pf
KX = ((up & dropa).astype(float).shift(31).rolling(110, min_periods=1).max() > 0)
wk = idx["close"].resample("W-FRI").last(); g40 = (wk >= wk.rolling(40).mean())
G = pd.Series(g40.reindex(days, method="ffill").values, index=days).fillna(True).astype(bool)

def hh(h):
    n = len(h); out = np.zeros(n, bool); lh = h; piv = []
    for i in range(n):
        t = i - 3
        if t >= 3:
            w = lh[t-3:t+4]
            if np.all(np.isfinite(w)) and lh[t] >= w.max(): piv.append(t)
        rec = [p for p in piv[-3:] if p >= i - 60]
        if len(rec) >= 2 and lh[rec[-1]] > lh[rec[-2]]: out[i] = True
    return out
cache = "/home/claude/kiem/out16/hh.pkl"
if os.path.exists(cache): HH = pickle.load(open(cache, "rb"))
else:
    HH = pd.DataFrame({s: hh(H[s].values) for s in syms}, index=days); pickle.dump(HH, open(cache, "wb"))
print("chi bao xong", flush=True)

PAIRS = {"20/50": (20, 50), "10/30": (10, 30)}
Ov, Hv, Lv, Cv = O.values, H.values, L.values, C.values; N = len(days)
start_i = days.searchsorted(pd.Timestamp("2013-01-01")); ELv = ELIG.values; Gv = G.values[:, None]

def run_trade(i, j, Elong):
    e = i + 1
    if e >= N or not np.isfinite(Ov[e, j]) or not np.isfinite(Cv[i, j]): return None
    if Ov[e, j] >= Cv[i, j] * 1.07 * 0.997: return None
    for k in range(e, N - 1):
        c = Cv[k, j]
        if np.isfinite(c) and c < Elong[k, j]:
            x = k + 1; px = Ov[x, j]
            if not np.isfinite(px):
                kk = x
                while kk > 0 and not np.isfinite(Cv[kk, j]): kk -= 1
                px, x = Cv[kk, j], kk
            return Ov[e, j], px, e, x
    return None   # chua co tin hieu ban den cuoi du lieu
net = lambda a, b: b * (1 - COST) / (a * (1 + COST)) - 1
def basket(i, e, x):
    m = ELv[i]; a = Ov[e, m]; b = Ov[x, m]; b = np.where(np.isfinite(b), b, Cv[x, m]); ok = np.isfinite(a) & np.isfinite(b)
    return np.mean(b[ok] / a[ok] - 1) - 2 * COST if ok.any() else np.nan

def make_signals(M, Elong):
    A = M.values.copy(); A[:start_i] = False; out = []
    for j in range(A.shape[1]):
        busy = -1
        for i in np.where(A[:, j])[0]:
            if i <= busy: continue
            t = run_trade(i, j, Elong)
            if t is None: continue
            out.append((i, j, t)); busy = t[3]
    return sorted(out)

rows, placebo, port = [], {}, {}
for pn, (a, b) in PAIRS.items():
    Es, El = EM[a], EM[b]; Elv = El.values
    CROSS = (Es > El) & (Es.shift(1) <= El.shift(1))
    base = ELIG & CROSS & pd.DataFrame(np.repeat(Gv, len(syms), 1), index=days, columns=syms)
    VAR = {"cat_len_thuan": base, "F17": base & (RSI > 50) & (MACD > 0) & CALM & ~KX}
    UPv = (ELIG & (Es > El)).values
    for vn, M in VAR.items():
        sg = make_signals(M, Elv); tr = []
        for i, j, (pin, px, e, x) in sg:
            rr = net(pin, px); bb = basket(i, e, x)
            tr.append((days[i], syms[j], pn, vn, rr, bb, rr - bb, x - e, i, e, x, pin, px))
        df = pd.DataFrame(tr, columns=["ngay", "ma", "cap", "bien_the", "lai", "ro", "hon_ro", "so_phien", "i", "e", "x", "gia_vao", "gia_ra"])
        rows.append(df); print(pn, vn, "lenh:", len(df), flush=True)
        if vn == "F17" and len(df):
            pm = []
            for rep in range(50):
                ex = []
                for i in df["i"].values:
                    pool = np.where(UPv[i])[0]
                    for _ in range(5):
                        t = run_trade(i, rng.choice(pool), Elv) if len(pool) else None
                        if t is not None: break
                    if t is None: continue
                    ex.append(net(t[0], t[1]) - basket(i, t[2], t[3]))
                pm.append(np.nanmean(ex))
            placebo[pn] = np.array(pm)
ALL = pd.concat(rows); ALL.to_csv(f"{OUT}/lenh.csv", index=False); pickle.dump(placebo, open(f"{OUT}/placebo.pkl", "wb"))

# tai khoan: toi da 10 ma, moi ma 10% von luc mua
Cf = C.ffill().values
def account(df):
    df = df.sort_values(["e", "ma"]); ev = {}
    for t in df.itertuples(): ev.setdefault(t.e, []).append(t)
    cash, pos, eq = 1.0, {}, []
    exits = {}
    for k in range(start_i, N):
        # ban o gia mo cua
        for key in list(pos):
            j, x, px, val = pos[key]
            if x == k:
                ref = Cf[k-1, j]; cash += val * (px / ref) * (1 - COST); pos.pop(key)
        for t in ev.get(k, []):
            if len(pos) >= 10: continue
            tot = cash + sum(v[3] for v in pos.values()); amt = min(tot / 10, cash)
            if amt <= 0: continue
            j = syms.get_loc(t.ma); cash -= amt
            pos[(t.ma, k)] = [j, t.x, t.gia_ra, amt * (1 - COST) * Cf[k, j] / t.gia_vao]
        # cap nhat gia tri cuoi ngay cho vi the cu
        for key, v in pos.items():
            j = v[0]
            if key[1] != k: v[3] *= Cf[k, j] / Cf[k-1, j] if np.isfinite(Cf[k-1, j]) and np.isfinite(Cf[k, j]) else 1
        eq.append(cash + sum(v[3] for v in pos.values()))
    return pd.Series(eq, index=days[start_i:])
for pn in PAIRS:
    for vn in ("cat_len_thuan", "F17"):
        d = ALL[(ALL.cap == pn) & (ALL.bien_the == vn)]
        port[(pn, vn)] = account(d)
port["VNI"] = idx["close"].reindex(days[start_i:]) / idx["close"].reindex(days[start_i:]).iloc[0]
pickle.dump(port, open(f"{OUT}/tai_khoan.pkl", "wb"))
print("xong", flush=True)
