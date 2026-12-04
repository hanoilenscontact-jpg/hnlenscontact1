"""Bang pha thi truong x pha co phieu. Luat: LUAT_CHOT_TRUOC_pha.md (sua lan 1, 04/12/2026).
Chay: python3 -I pha.py <data_dir> <out_dir> [hi52_incl_today=0|1]"""
import sys, os
import numpy as np, pandas as pd

DATA, OUT = sys.argv[1], sys.argv[2]
INCL = len(sys.argv) > 3 and sys.argv[3] == "1"
os.makedirs(OUT, exist_ok=True)
TAG = "_incl" if INCL else ""

vni = pd.read_csv(f"{DATA}/VNINDEX.csv", parse_dates=["date"]).drop_duplicates("date").set_index("date").sort_index()
days = vni.index
vc, vo = vni["close"], vni["open"]

# ---------- pha thi truong ----------
ma200, ma50 = vc.rolling(200).mean(), vc.rolling(50).mean()
up200 = ma200 > ma200.shift(20)
hi_v = vc.shift(1).rolling(252).max()
dd = vc / hi_v - 1
hoi = (dd.rolling(120).min() <= -0.20) & (vc > ma50)
mkt = pd.Series("Di ngang", index=days)
mkt[(vc < ma200) & ~up200 & (ma200 < ma200.shift(20))] = "Giam"
mkt[(vc > ma200) & up200] = "Tang"
mkt[hoi] = "Hoi sau giam manh"
mkt[ma200.isna()] = None

# ---------- ma HOSE ----------
u = pd.read_csv(f"{DATA}/universe_history.csv")
hose = set(u[u.exchange == "HOSE"].symbol)
hose = {s for s in hose if not str(s).startswith(("E1VF", "FUE", "FUC"))}

def load(path):
    d = pd.read_csv(path, parse_dates=["date"]).sort_values("date").drop_duplicates("date").set_index("date")
    d = d[(d[["open", "high", "low", "close"]] > 0).all(axis=1)]
    unit = 1000 if d["close"].max() < 1000 else 1
    d["value"] = d["close"] * unit * d["volume"]
    return d

P = {k: {} for k in ["c", "o", "liq", "ph", "bad", "first"]}
for s in sorted(hose):
    f = f"{DATA}/stocks_long/{s}.csv"
    if not os.path.exists(f):
        f = f"{DATA}/stocks_delisted/{s}.csv"
        if not os.path.exists(f): continue
    d = load(f)
    if len(d) < 260: continue
    c = d["close"]
    m200, m50 = c.rolling(200).mean(), c.rolling(50).mean()
    hi = (c.rolling(252).max() if INCL else c.shift(1).rolling(252).max())
    rng40 = c.rolling(40).max() / c.rolling(40).min() - 1
    u2 = m200 > m200.shift(20)
    ph = pd.Series("Khong ro", index=c.index)
    ph[(c < m200) & (m200 < m200.shift(20))] = "Giam"
    ph[(rng40 <= 0.20) & (c <= 0.70 * hi)] = "Tich luy"
    ph[(c > m200) & u2 & (c >= 0.75 * hi)] = "Tang"
    ph[(c >= 0.85 * hi) & (rng40 <= 0.20) & (m50 <= m50.shift(20))] = "Ngang gan dinh"
    ph[hi.isna() | m200.isna()] = None
    prev = c.shift(1)
    bad = ((c / prev - 1).abs() > 0.075) | ((d["open"] / prev - 1).abs() > 0.075)
    bad.iloc[:5] = False
    P["c"][s], P["o"][s], P["liq"][s], P["ph"][s], P["bad"][s] = c, d["open"], d["value"].rolling(20).mean(), ph, bad.astype(float)
    P["first"][s] = c.index[0]

C = pd.DataFrame(P["c"]).reindex(days)
traded = C.notna()
Cf = C.ffill()                       # ma huy niem yet: dung gia giao dich cuoi
O = pd.DataFrame(P["o"]).reindex(days)
LIQ = pd.DataFrame(P["liq"]).reindex(days)
PH = pd.DataFrame(P["ph"]).reindex(days)
BAD = pd.DataFrame(P["bad"]).reindex(days).fillna(0)
print("ma:", C.shape[1], flush=True)

def fwd(H):
    r = Cf.shift(-H) / O.shift(-1) - 1
    # cua so t+1..t+H co phien loi?
    b = BAD[::-1].rolling(H, min_periods=1).max()[::-1].shift(-1)
    r[b > 0] = np.nan
    # can co du lieu ngay t+H trong lich VNI
    r.iloc[len(days) - H:] = np.nan
    return r, (b > 0)

r15, b15 = fwd(15)
r60, b60 = fwd(60)
v60 = vc.shift(-60) / vo.shift(-1) - 1

base_el = traded & (LIQ >= 3e9) & PH.notna() & O.shift(-1).notna()
base_el &= pd.DataFrame(np.repeat(mkt.notna().values[:, None], C.shape[1], 1), index=days, columns=C.columns)
base_el &= (days >= "2013-01-01")[:, None]
n_bad15 = int((base_el & b15).sum().sum()); n_all = int(base_el.sum().sum())

elA = base_el & r15.notna()
elB = base_el & r60.notna()
basket = r15.where(elA).mean(axis=1)
exA = r15.sub(basket, axis=0)
strong = ((r60 >= 0.20) & (r60.sub(v60, axis=0) >= 0.15)).astype(float).where(elB)
base_strong = strong.mean(axis=1)

MK = ["Tang", "Giam", "Hoi sau giam manh", "Di ngang"]
SK = ["Tang", "Ngang gan dinh", "Tich luy", "Giam", "Khong ro"]
HALF = {"2013-19": (days >= "2013-01-01") & (days <= "2019-12-31"), "2020-26": days >= "2020-01-01"}

# dot thi truong: chuoi ngay cung pha, gop cac chuoi cach nhau < 60 phien
def episodes(m, mask_days):
    pos = np.where(mask_days)[0]
    if len(pos) == 0: return 0
    return 1 + int((np.diff(pos) >= 60).sum())

def tstat_nonoverlap(daily, H):
    """daily: Series theo ngay (NaN = khong co). t tren cac ngay cach nhau H phien, trung vi qua cac diem bat dau."""
    v = daily.values; ts = []
    for k in range(H):
        x = v[k::H]; x = x[~np.isnan(x)]
        if len(x) > 5 and x.std(ddof=1) > 0: ts.append(x.mean() / (x.std(ddof=1) / np.sqrt(len(x))))
    return float(np.median(ts)) if ts else np.nan

rows = []
for h, hm in HALF.items():
    hm_s = pd.Series(hm, index=days)
    for m in MK:
        mday = (mkt == m) & hm_s
        for sk in SK:
            cellA = elA & (PH == sk) & mday.values[:, None]
            cellB = elB & (PH == sk) & mday.values[:, None]
            dA = exA.where(cellA).mean(axis=1)            # hon ro TB moi ngay
            dC = (r15 - 0.003).where(cellA).mean(axis=1)  # lai tuyet doi sau phi
            dB = strong.where(cellB).mean(axis=1) - base_strong
            nA = int(cellA.sum().sum()); nB = int(cellB.sum().sum())
            rateB = float(strong.where(cellB).stack().mean()) if nB else np.nan
            baseB = float(strong[hm].stack().mean())
            used = cellA.any(axis=1).values
            rows.append(dict(nua=h, thi_truong=m, co_phieu=sk, ma_ngay=nA, so_ngay=int(used.sum()),
                             dot=episodes(mkt, used), nam=int(pd.Series(days[used].year).nunique()),
                             A_hon_ro=dA.mean(), A_t=tstat_nonoverlap(dA, 15),
                             C_lai_sau_phi=dC.mean(), C_t=tstat_nonoverlap(dC, 15),
                             B_ty_le=rateB, B_chung=baseB, B_lan=rateB / baseB if baseB else np.nan,
                             B_t=tstat_nonoverlap(dB, 60), ma_ngay_B=nB))
res = pd.DataFrame(rows)
res.to_csv(f"{OUT}/bang_pha{TAG}.csv", index=False)

# tieu chi
k = ["thi_truong", "co_phieu"]
a = res[res.nua == "2013-19"].set_index(k); b = res[res.nua == "2020-26"].set_index(k)
ev = pd.DataFrame(index=a.index)
ev["A_dat"] = (a.A_hon_ro >= 0.005) & (a.A_t >= 2) & (b.A_hon_ro >= 0.003) & ((a["dot"] + b["dot"]) >= 3)
ev["C_duong_ca_2_nua"] = (a.C_lai_sau_phi > 0) & (b.C_lai_sau_phi > 0)
ev["B_dat"] = (a.B_lan >= 1.5) & (b.B_lan >= 1.5) & (a.B_t >= 2)
ev["dot_tong"] = a["dot"] + b["dot"]
ev.to_csv(f"{OUT}/danh_gia{TAG}.csv")

# tung nam cho moi o
yr = []
for m in MK:
    for sk in SK:
        cellA = elA & (PH == sk) & (mkt == m).values[:, None]
        cellB = elB & (PH == sk) & (mkt == m).values[:, None]
        for y in range(2013, 2027):
            ym = (days.year == y)
            n = int(cellA[ym].sum().sum())
            if n == 0: continue
            yr.append(dict(thi_truong=m, co_phieu=sk, nam=y, ma_ngay=n,
                           A_hon_ro=float(exA.where(cellA)[ym].stack().mean()),
                           C_lai_sau_phi=float((r15 - 0.003).where(cellA)[ym].stack().mean()),
                           B_ty_le=float(strong.where(cellB)[ym].stack().mean()) if cellB[ym].values.any() else np.nan,
                           B_chung=float(strong[ym].stack().mean())))
pd.DataFrame(yr).to_csv(f"{OUT}/tung_nam{TAG}.csv", index=False)

# mo ta pha thi truong
ms = mkt["2013":].value_counts()
with open(f"{OUT}/thong_tin{TAG}.txt", "w") as f:
    f.write(f"so ma HOSE dung: {C.shape[1]}\nma-ngay hop le (truoc loc loi): {n_all}\nbi bo do loi gia (cua so 15 phien): {n_bad15}\n")
    f.write("so ngay moi pha thi truong 2013-2026:\n" + ms.to_string() + "\n")
    runs = (mkt != mkt.shift()).cumsum()
    seg = pd.DataFrame({"m": mkt, "r": runs})["2013":].groupby("r").agg(m=("m", "first"), tu=("m", lambda x: x.index[0].date()), den=("m", lambda x: x.index[-1].date()), n=("m", "size"))
    f.write("\ncac doan >= 20 phien:\n" + seg[seg.n >= 20].to_string() + "\n")
print("xong", flush=True)
