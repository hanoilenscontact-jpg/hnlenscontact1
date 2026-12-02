"""Chay lai B1, A3 voi moc 'ngau nhien cung thanh khoan' (luat: ../LUAT_CHOT_TRUOC.md). Gia <= 2022.
Tin hieu chep NGUYEN tu 20261202_d5_noibo_cotuc/code/run.py (B1) va 20261202_a4_c3_a3/code/run.py (A3)."""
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
COST = 0.0015; N = 20; NRAND = 30; TK = 0.06


def cut(P):
    k = pd.DatetimeIndex(P["days"]) <= pd.Timestamp(K.NGAY_KHOA)
    Q = {key: (v if key == "syms" else v[k]) for key, v in P.items()}
    assert pd.DatetimeIndex(Q["days"]).max() <= pd.Timestamp(K.NGAY_KHOA)
    return Q


P = cut(panel.get()); M = E.Mkt(P); c = G2.Ctx(M); ME = c.ME
T, S = M.C.shape; days = pd.DatetimeIndex(M.days); syms = list(P["syms"]); jx = {s: j for j, s in enumerate(syms)}
cv = np.vstack([np.zeros((1, S)), np.cumsum(np.nan_to_num(M.V), axis=0)])
liq = lambda t: (cv[t + 1] - cv[max(t + 1 - 20, 0)]) / 20


def score_liq(sets, f):
    sc = np.full((T, S), np.nan)
    for t, st in sets.items():
        l = f(t)
        for m in st:
            j = jx.get(m)
            if j is not None and M.elig[t, j]: sc[t, j] = l[j]
    return sc


# ---------- B1 (chep nguyen) ----------
ev = pd.read_csv(os.path.join(K.DATA, "events_doanh_nghiep.csv"), low_memory=False)
mon = lambda ts: ts.year * 12 + ts.month - 1
ME_mon = [mon(days[t]) for t in ME]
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
buys = g[(g.chieu == "mua") & (g.lop == "co_hoi")]
B1 = {}
for k, mm in enumerate(ME_mon):
    x = buys[(buys.d.dt.year * 12 + buys.d.dt.month - 1) == mm]
    if len(x): B1[ME[k]] = set(x.ma)

# ---------- A3 (chep nguyen) ----------
kn = pd.concat([pd.read_csv(f, usecols=["ngay", "ma", "room_con_lai", "room_tong"]) for f in sorted(glob.glob(os.path.join(K.DATA, "khoi_ngoai", "khoi_ngoai_20*.csv")))])
kn["ngay"] = pd.to_datetime(kn.ngay); kn = kn[kn.ngay <= K.NGAY_KHOA].sort_values("ngay")
kn["het"] = (kn.room_tong > 0) & (kn.room_con_lai <= 0.01 * kn.room_tong)
A3 = {}
for t in ME:
    d = days[t]
    if d < pd.Timestamp("2018-09-01"): continue
    x = kn[(kn.ngay <= d) & (kn.ngay > d - pd.Timedelta(days=10))].groupby("ma").tail(1)
    st = set(x[x.het].ma)
    if st: A3[t] = st


# ---------- moc moi ----------
def decile(t):
    e = np.where(M.elig[t] & np.isfinite(M.liq20[t]))[0]
    q = np.full(S, -1)
    rk = pd.Series(M.liq20[t, e]).rank(pct=True).values
    q[e] = np.minimum((rk * 10).astype(int), 9)
    return q


DEC = {}
def plan_random_liq(plan, rng):
    out = {}; proxy = {}                          # ma chien luoc -> ma the cho
    for e_ in sorted(plan):
        t = e_ - 1
        if t not in DEC: DEC[t] = decile(t)
        q = DEC[t]; tg = np.where(plan[e_])[0]
        new = {}
        used = set()
        for j in tg:                              # giu the cho cu neu con du dieu kien
            p = proxy.get(j)
            if p is not None and M.elig[t, p] and p not in used:
                new[j] = p; used.add(p)
        for j in tg:
            if j in new: continue
            pool = np.where((q == q[j]) & (q >= 0))[0]
            pool = pool[~np.isin(pool, list(used))]
            if len(pool) == 0: continue
            p = int(rng.choice(pool)); new[j] = p; used.add(p)
        proxy = new
        R_ = np.zeros(S, bool); R_[list(used)] = True; out[e_] = R_
    return out


yr = lambda r: r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1)
cg = lambda r: (1 + r).prod() ** (250 / len(r)) - 1
vni = pd.read_csv(os.path.join(K.DATA, "VNINDEX.csv"), parse_dates=["date"]).set_index("date")["close"]
vni = vni[vni.index <= K.NGAY_KHOA].pct_change().fillna(0)
ALL = {t: set(syms[j] for j in np.where(M.elig[t])[0]) for t in ME}
L = []
for name, sets, f, a0, kieu, so in [("KIEMTRA_top20_thanh_khoan_khong_tin_hieu", ALL, lambda t: M.liq20[t], 2012, "kiem", False),
                                     ("B1_co_hoi_moc_thanh_khoan", B1, liq, 2012, "mua", True),
                                     ("A3_het_room_moc_thanh_khoan", A3, lambda t: M.liq20[t], 2019, "hai_chieu", True)]:
    pl = C2.plan_rank2(M, score_liq(sets, f), ME, n=N, nmin=1)
    r, ex, ntr, used = E.simulate(M, pl, cost=COST, n=N, full=True)
    r = r[str(a0):"2022"]; used = used[str(a0):"2022"]; Y = yr(r); YV = yr(vni[str(a0):"2022"])
    rng = np.random.default_rng(20261202)
    RL = [E.simulate(M, plan_random_liq(pl, rng), cost=COST, n=N)[0][str(a0):"2022"] for _ in range(NRAND)]
    rng = np.random.default_rng(20261202)
    RO = [E.simulate(M, C2.plan_random_matched(M, pl, rng, n=N), cost=COST, n=N)[0][str(a0):"2022"] for _ in range(NRAND)]
    RY = pd.concat(RL, axis=1).apply(yr); cl = [cg(x) for x in RL]; co = [cg(x) for x in RO]
    z = (cg(r) - np.mean(cl)) / np.std(cl, ddof=1); z0 = (cg(r) - np.mean(co)) / np.std(co, ddof=1)
    win = sum(Y[y] > RY.loc[y].mean() for y in Y.index); lose = len(Y) - win
    L.append(f"\n## {name} ({a0}–2022, phí 0,3% cả vòng)")
    L.append("| Năm | Chiến lược | Vốn dùng TB | TB ngẫu nhiên cùng thanh khoản | VN-Index |\n|---|---|---|---|---|")
    for y in Y.index: L.append(f"| {y} | {Y[y]*100:.1f}% | {used[str(y)].mean()*100:.0f}% | {RY.loc[y].mean()*100:.1f}% | {YV[y]*100:.1f}% |")
    ub = used.mean(); eq = (1 + r).cumprod(); mdd = (eq / eq.cummax() - 1).min()
    L.append(f"Cả giai đoạn: {cg(r)*100:.1f}%/năm trên tổng vốn = {cg(r)/ub*100:.1f}%/năm trên vốn thực dùng (TB {ub*100:.0f}%); "
             f"ngẫu nhiên cùng thanh khoản {np.mean(cl)*100:.1f}%/năm → **z = {z:.2f}**, thắng {win}/{len(Y)} năm; "
             f"(mốc cũ ngẫu nhiên toàn rổ {np.mean(co)*100:.1f}%/năm, z cũ {z0:.2f}); VN-Index {cg(vni[str(a0):'2022'])*100:.1f}%/năm; "
             f"gửi tiết kiệm ~{TK*100:.0f}%/năm (mô tả); sụt vốn lớn nhất {mdd*100:.1f}%.")
    mua = cg(r) > np.mean(cl) and win > len(Y) / 2 and z >= 2
    ne = z <= -2 and lose > len(Y) / 2
    kq = {"kiem": "(kiểm tra mốc: z phải gần 0)", "mua": "ĐẠT" if mua else "TRƯỢT",
          "hai_chieu": "ĐẠT (mua)" if mua else ("ĐẠT (né)" if ne else "Không có lợi thế")}[kieu]
    L.append(f"**Vòng 1: {kq}**")
    if so: K.ghi_so(name.split("_")[0], name, LUAT, {"so_bien_the": 1}, {"z": round(float(z), 2), "z_moc_cu": round(float(z0), 2)}, f"moc ngau nhien cung thanh khoan, du lieu <=2022, {a0}-2022")
txt = "\n".join(L); print(txt); open(os.path.join(OUT, "bang.md"), "w").write(txt)
