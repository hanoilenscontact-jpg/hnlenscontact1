"""A4 ne phat hanh them, C3 da tang nganh, A3 het room ngoai (luat: ../LUAT_CHOT_TRUOC.md). Gia <= 2022."""
import os, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path[:0] = [os.path.join(R, "lib"), os.path.join(R, "20261128_ssrn", "code"), os.path.join(R, "20261129_ssrn_dot2", "code")]
import khoa_va_so as K
os.environ["VN_DATA"] = K.DATA; os.environ["VN_CACHE"] = "/home/claude/cache/panel_long.npz"
import numpy as np, pandas as pd
import panel, engine as E, signals2 as G2, common2 as C2
np.seterr(all="ignore")
LUAT = os.path.join(HERE, "..", "LUAT_CHOT_TRUOC.md"); OUT = os.path.join(HERE, "..", "out"); os.makedirs(OUT, exist_ok=True)
COST = 0.0015; N = 20; NRAND = 30


def cut(P):
    k = pd.DatetimeIndex(P["days"]) <= pd.Timestamp(K.NGAY_KHOA)
    Q = {key: (v if key == "syms" else v[k]) for key, v in P.items()}
    assert pd.DatetimeIndex(Q["days"]).max() <= pd.Timestamp(K.NGAY_KHOA)
    return Q


P = cut(panel.get()); M = E.Mkt(P); c = G2.Ctx(M); ME = c.ME
T, S = M.C.shape; days = pd.DatetimeIndex(M.days); syms = list(P["syms"]); jx = {s: j for j, s in enumerate(syms)}


def score_liq(sets):
    """sets: {t (chi so ngay cuoi thang): tap ma} -> diem = GTGD TB20 (top 20 thanh khoan)."""
    sc = np.full((T, S), np.nan)
    for t, st in sets.items():
        for m in st:
            j = jx.get(m)
            if j is not None and M.elig[t, j]: sc[t, j] = M.liq20[t, j]
    return sc


# ---------- A4 ----------
ev = pd.read_csv(os.path.join(K.DATA, "events_doanh_nghiep.csv"), low_memory=False)
seo = ev[(ev.loai.isin(["quyen_mua", "phat_hanh_rieng_le"])) |
         ((ev.loai == "phat_hanh_co_phieu") & ev.tieu_de.str.contains("rộng rãi|công chúng", case=False, na=False))].copy()
seo["d"] = pd.to_datetime(seo.ngay_cong_bo, errors="coerce"); seo = seo[seo.d.notna() & (seo.d <= K.NGAY_KHOA)]
A4 = {}
for t in ME:
    d = days[t]; lo = (d.to_period("M") - 11).start_time
    st = set(seo[(seo.d >= lo) & (seo.d <= d)].ma)
    if st: A4[t] = st

# ---------- C3 ----------
pn = pd.read_csv(os.path.join(K.DATA, "phan_nganh.csv"), dtype=str)
ind = {r.ma: r.nganh_c2 for r in pn.itertuples() if isinstance(r.nganh_c2, str)}
r6 = M.Cf / np.vstack([np.full((126, S), np.nan), M.Cf[:-126]]) - 1
C3 = {}
for t in ME:
    e = np.where(M.elig[t] & np.isfinite(r6[t]))[0]
    df = pd.DataFrame({"ma": [syms[j] for j in e], "r": r6[t, e]}); df["ng"] = df.ma.map(ind); df = df.dropna(subset=["ng"])
    g = df.groupby("ng").r.agg(["mean", "size"]); g = g[g["size"] >= 3]
    if len(g) < 3: continue
    top = g["mean"].nlargest(3).index
    C3[t] = set(df[df.ng.isin(top)].ma)

# ---------- A3 ----------
kn = pd.concat([pd.read_csv(f, usecols=["ngay", "ma", "room_con_lai", "room_tong"]) for f in sorted(glob.glob(os.path.join(K.DATA, "khoi_ngoai", "khoi_ngoai_20*.csv")))])
kn["ngay"] = pd.to_datetime(kn.ngay); kn = kn[kn.ngay <= K.NGAY_KHOA].sort_values("ngay")
kn["het"] = (kn.room_tong > 0) & (kn.room_con_lai <= 0.01 * kn.room_tong)
A3 = {}
last = None
for t in ME:
    d = days[t]
    if d < pd.Timestamp("2018-09-01"): continue
    x = kn[(kn.ngay <= d) & (kn.ngay > d - pd.Timedelta(days=10))].groupby("ma").tail(1)
    st = set(x[x.het].ma)
    if st: A3[t] = st

yr = lambda r: r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1)
cg = lambda r: (1 + r).prod() ** (250 / len(r)) - 1
vni = pd.read_csv(os.path.join(K.DATA, "VNINDEX.csv"), parse_dates=["date"]).set_index("date")["close"]
vni = vni[vni.index <= K.NGAY_KHOA].pct_change().fillna(0)
L = []
for name, sets, a0, kieu in [("A4_ne_phat_hanh_them", A4, 2010, "ne"), ("C3_da_tang_nganh", C3, 2010, "mua"), ("A3_het_room_ngoai", A3, 2019, "hai_chieu")]:
    pl = C2.plan_rank2(M, score_liq(sets), ME, n=N, nmin=1)
    r, ex, ntr, used = E.simulate(M, pl, cost=COST, n=N, full=True)
    r = r[str(a0):"2022"]; used = used[str(a0):"2022"]; Y = yr(r); YV = yr(vni[str(a0):"2022"])
    rng = np.random.default_rng(20261202); RR = [E.simulate(M, C2.plan_random_matched(M, pl, rng, n=N), cost=COST, n=N)[0][str(a0):"2022"] for _ in range(NRAND)]
    RY = pd.concat(RR, axis=1).apply(yr); cr = [cg(x) for x in RR]
    z = (cg(r) - np.mean(cr)) / np.std(cr, ddof=1); win = sum(Y[y] > RY.loc[y].mean() for y in Y.index); lose = len(Y) - win
    nsig = np.mean([len(v) for k, v in sets.items() if days[k].year >= a0])
    L.append(f"\n## {name} ({a0}–2022, phí 0,3% cả vòng) — TB {nsig:.0f} mã tín hiệu/tháng trước lọc thanh khoản")
    L.append("| Năm | Chiến lược | Vốn dùng TB | TB ngẫu nhiên | VN-Index |\n|---|---|---|---|---|")
    for y in Y.index: L.append(f"| {y} | {Y[y]*100:.1f}% | {used[str(y)].mean()*100:.0f}% | {RY.loc[y].mean()*100:.1f}% | {(YV[y]*100 if y in YV.index else float('nan')):.1f}% |")
    ub = used.mean(); eq = (1 + r).cumprod(); mdd = (eq / eq.cummax() - 1).min()
    L.append(f"Cả giai đoạn: {cg(r)*100:.1f}%/năm trên tổng vốn = {cg(r)/ub*100:.1f}%/năm trên vốn thực dùng (TB {ub*100:.0f}%); TB ngẫu nhiên {np.mean(cr)*100:.1f}%/năm; z = {z:.2f}; thắng ngẫu nhiên {win}/{len(Y)} năm; VN-Index {cg(vni[str(max(a0, 2012)):'2022'])*100:.1f}%/năm ({max(a0, 2012)}–2022); sụt vốn lớn nhất {mdd*100:.1f}%.")
    mua = cg(r) > np.mean(cr) and win > len(Y) / 2 and z >= 2
    ne = z <= -2 and lose > len(Y) / 2
    kq = {"mua": "ĐẠT (mua)" if mua else "TRƯỢT", "ne": "ĐẠT (luật né)" if ne else "TRƯỢT (không phải luật né)",
          "hai_chieu": "ĐẠT (mua)" if mua else ("ĐẠT (né)" if ne else "Không có lợi thế")}[kieu]
    L.append(f"**Vòng 1: {kq}**")
    K.ghi_so(name.split("_")[0], name, LUAT, {"so_bien_the": 1}, {"z": round(float(z), 2)}, f"du lieu <=2022, {a0}-2022")
txt = "\n".join(L); print(txt); open(os.path.join(OUT, "bang.md"), "w").write(txt)
