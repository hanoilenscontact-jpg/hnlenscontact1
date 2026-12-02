"""B1 noi bo 'co hoi' + B3 thang co tuc (luat: ../LUAT_CHOT_TRUOC.md). Gia <= 2022."""
import os, sys, pickle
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
T, S = M.C.shape; days = pd.DatetimeIndex(M.days); sym = {s: i for i, s in enumerate(P["syms"])}
cv = np.vstack([np.zeros((1, S)), np.cumsum(np.nan_to_num(M.V), axis=0)])
liq = lambda t: (cv[t + 1] - cv[max(t + 1 - 20, 0)]) / 20
mon = lambda ts: ts.year * 12 + ts.month - 1                    # chi so thang
ME_mon = [mon(days[t]) for t in ME]

ev = pd.read_csv(os.path.join(K.DATA, "events_doanh_nghiep.csv"), low_memory=False)


def plan_from(sets):
    """sets: {k: tap ma} tin hieu tai ME[k] -> plan (top N theo thanh khoan)."""
    sc = np.full((T, S), np.nan)
    for k, st in sets.items():
        t = ME[k]; l = liq(t)
        for m in st:
            j = sym.get(m)
            if j is not None and M.elig[t, j]: sc[t, j] = l[j]
    return C2.plan_rank2(M, sc, ME, n=N, nmin=1)   # luat: co 1 ma la mua (engine mac dinh nmin=5 - sai luat)


# ---------- B1 ----------
g = ev[(ev.loai == "giao_dich_co_dong_lon") & (ev.event_code == "DDIND")].copy()
g["nguoi"] = g.tieu_de.str.split(" - ").str[0].str.strip()
g["chieu"] = np.where(g.tieu_de.str.contains("Đăng kí Mua"), "mua", np.where(g.tieu_de.str.contains("Đăng kí Bán"), "ban", ""))
g = g[g.chieu != ""]; g["d"] = pd.to_datetime(g.ngay_cong_bo); g = g[g.d <= K.NGAY_KHOA]
g["y"] = g.d.dt.year; g["m"] = g.d.dt.month; g["key"] = g.ma + "|" + g.nguoi
yrs_by = g.groupby("key").y.apply(set).to_dict()
ym_by = g.groupby("key").apply(lambda x: set(zip(x.y, x.m))).to_dict()


def loai(key, y):
    ys = yrs_by.get(key, set())
    if not all(y - i in ys for i in (1, 2, 3)): return None
    ym = ym_by[key]
    routine = any(all((y - i, mm) in ym for i in (1, 2, 3)) for mm in range(1, 13))
    return "dinh_ky" if routine else "co_hoi"


g["lop"] = [loai(k, y) for k, y in zip(g.key, g.y)]
buys = g[g.chieu == "mua"]
def sets_for(df):
    out = {}
    for k, mm in enumerate(ME_mon):
        x = df[(df.d.dt.year * 12 + df.d.dt.month - 1) == mm]
        if len(x): out[k] = set(x.ma)
    return out
B1 = {"B1_co_hoi": sets_for(buys[buys.lop == "co_hoi"]), "MOTA_tat_ca_mua": sets_for(buys), "MOTA_dinh_ky": sets_for(buys[buys.lop == "dinh_ky"])}

# ---------- B3 ----------
dv = ev[(ev.loai == "co_tuc_tien") & ev.ngay_GDKHQ.notna()].copy()
dv["d"] = pd.to_datetime(dv.ngay_GDKHQ, errors="coerce"); dv = dv[dv.d.notna()]
dv["mm"] = dv.d.dt.year * 12 + dv.d.dt.month - 1
paid = dv.groupby("mm").ma.apply(set).to_dict()
B3, CTRL = {}, {}
for k, mm in enumerate(ME_mon):
    tgt = mm + 1                                   # thang nam giu
    # chi dung thong tin <= thang tin hieu: tgt-3 <= mm  (luon dung vi tgt-3 = mm-2)
    pred = set().union(*[paid.get(tgt - L, set()) for L in (3, 6, 9, 12)])
    payers = set().union(*[paid.get(tgt - L, set()) for L in range(1, 13) if tgt - L <= mm])
    if pred: B3[k] = pred
    if payers - pred: CTRL[k] = payers - pred
SETS = {**B1, "B3_thang_co_tuc": B3, "MOTA_B3_doi_chung_khong_du_bao": CTRL}

yr = lambda r: r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1)
cg = lambda r: (1 + r).prod() ** (250 / len(r)) - 1
vni = pd.read_csv(os.path.join(K.DATA, "VNINDEX.csv"), parse_dates=["date"]).set_index("date")["close"]
vni = vni[vni.index <= K.NGAY_KHOA].pct_change().fillna(0)
res = {}
L = []
for name, st in SETS.items():
    a0 = 2012 if name.startswith(("B1", "MOTA_t", "MOTA_d")) else 2009
    pl = plan_from(st)
    r, ex, ntr, used = E.simulate(M, pl, cost=COST, n=N, full=True)
    r = r[str(a0):"2022"]; used = used[str(a0):"2022"]
    rng = np.random.default_rng(20261202); RR = []
    if not name.startswith("MOTA"):
        for i in range(NRAND):
            pr = C2.plan_random_matched(M, pl, rng, n=N)
            RR.append(E.simulate(M, pr, cost=COST, n=N)[0][str(a0):"2022"])
    res[name] = (r, used, RR)
    Y = yr(r); YV = yr(vni[str(a0):"2022"])
    L.append(f"\n## {name} ({a0}–2022, phí 0,3% cả vòng)")
    if RR:
        RY = pd.concat(RR, axis=1).apply(yr); cr = [cg(x) for x in RR]
        z = (cg(r) - np.mean(cr)) / np.std(cr, ddof=1); win = sum(Y[y] > RY.loc[y].mean() for y in Y.index)
        L.append("| Năm | Chiến lược | Vốn dùng TB | TB ngẫu nhiên | VN-Index |\n|---|---|---|---|---|")
        for y in Y.index: L.append(f"| {y} | {Y[y]*100:.1f}% | {used[str(y)].mean()*100:.0f}% | {RY.loc[y].mean()*100:.1f}% | {(YV[y]*100 if y in YV.index else float('nan')):.1f}% |")
        ub = used.mean(); eq = (1 + r).cumprod(); mdd = (eq / eq.cummax() - 1).min()
        L.append(f"Cả giai đoạn: {cg(r)*100:.1f}%/năm trên tổng vốn = {cg(r)/ub*100:.1f}%/năm trên vốn thực dùng (TB {ub*100:.0f}%); TB ngẫu nhiên {np.mean(cr)*100:.1f}%/năm; z = {z:.2f}; thắng ngẫu nhiên {win}/{len(Y)} năm; VN-Index {cg(vni['2012':'2022'])*100:.1f}%/năm (2012–2022); sụt vốn lớn nhất {mdd*100:.1f}%.")
        ok = cg(r) > np.mean(cr) and win > len(Y) / 2 and z >= 2
        L.append(f"**Vòng 1: {'ĐẠT' if ok else 'TRƯỢT'}**")
        K.ghi_so(name.split("_")[0], name, LUAT, {"so_bien_the": 1}, {"z": round(float(z), 2)}, "du lieu <=2022")
    else:
        L.append("(mô tả, không phải luật) " + ", ".join(f"{y}: {Y[y]*100:.1f}%" for y in Y.index) + f" | cả giai đoạn {cg(r)*100:.1f}%/năm, vốn dùng TB {used.mean()*100:.0f}%")
nsig = {k: sum(len(v) for v in st.values()) for k, st in SETS.items()}
L.insert(0, "Số tín hiệu (mã-tháng) trước lọc thanh khoản: " + str(nsig) + f"\nNgười được xếp loại B1: {g.lop.value_counts().to_dict()}")
txt = "\n".join(L); print(txt); open(os.path.join(OUT, "bang.md"), "w").write(txt)
