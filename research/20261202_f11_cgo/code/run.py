"""F11 CGO (Grinblatt-Han 2005) — luat: ../LUAT_CHOT_TRUOC.md. Gia <= 2022."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path[:0] = [os.path.join(R, "lib"), os.path.join(R, "20261128_ssrn", "code"), os.path.join(R, "20261129_ssrn_dot2", "code")]
import khoa_va_so as K
os.environ["VN_DATA"] = K.DATA; os.environ["VN_CACHE"] = "/home/claude/cache/panel_long.npz"
import numpy as np, pandas as pd
import panel, engine as E, signals2 as G2, common2 as C2
np.seterr(all="ignore")
LUAT = os.path.join(HERE, "..", "LUAT_CHOT_TRUOC.md"); OUT = os.path.join(HERE, "..", "out"); os.makedirs(OUT, exist_ok=True)
COST = 0.0015; N = 20; NRAND = 30; A0 = 2011


def cut(P):
    k = pd.DatetimeIndex(P["days"]) <= pd.Timestamp(K.NGAY_KHOA)
    Q = {key: (v if key == "syms" else v[k]) for key, v in P.items()}
    assert pd.DatetimeIndex(Q["days"]).max() <= pd.Timestamp(K.NGAY_KHOA)
    return Q


P = cut(panel.get()); M = E.Mkt(P); c = G2.Ctx(M); ME = c.ME
T, S = M.C.shape; days = pd.DatetimeIndex(M.days); syms = list(P["syms"])
unit = np.where(np.nanmax(M.C, axis=0) < 1000, 1000.0, 1.0)
VOL = M.V / (M.C * unit)                                   # khoi luong co phieu ngay

# ---- so co phieu theo ngay hieu luc ----
F = os.path.join(K.DATA, "financials")
a = pd.read_csv(os.path.join(F, "bctc_nam_truoc2018.csv")).rename(columns={"ky": "nam"})
ci = pd.read_csv(os.path.join(F, "chi_so_nam.csv"))
bv = ci[ci.chi_so == "BV"][["ma", "nam", "gia_tri"]].rename(columns={"gia_tri": "bv"})
y = a.merge(bv, on=["ma", "nam"]); y["sh"] = y.von_chu_so_huu / y.bv
y = y[(y.sh > 0) & np.isfinite(y.sh)]
y["tu"] = pd.to_datetime(y.nam.astype(int).astype(str) + "-05-01") + pd.DateOffset(years=1)
q = pd.read_csv(os.path.join(F, "bctc_quy.csv"))
q["tu"] = pd.to_datetime(q.ngay_tao.fillna(q.ngay_cong_bo), errors="coerce")
q = q[(q.so_co_phieu > 0) & q.tu.notna()].rename(columns={"so_co_phieu": "sh"})
sh = pd.concat([y[["ma", "tu", "sh"]], q[["ma", "tu", "sh"]]]).sort_values(["ma", "tu"])
sh = sh[sh.tu <= K.NGAY_KHOA]
SH = np.full((T, S), np.nan); jx = {s: j for j, s in enumerate(syms)}
for m, g in sh.groupby("ma"):
    j = jx.get(m)
    if j is None: continue
    g = g.drop_duplicates("tu", keep="last")
    s_ = pd.Series(g.sh.values, index=g.tu.values).reindex(days.union(g.tu)).ffill().reindex(days)
    SH[:, j] = s_.values

# ---- du lieu tuan ----
wk = days.to_period("W-FRI")
dfV = pd.DataFrame(VOL, index=days).groupby(wk).sum(min_count=1)
dfP = pd.DataFrame(M.C, index=days).groupby(wk).last()
dfS = pd.DataFrame(SH, index=days).groupby(wk).last()
Vw = np.clip((dfV / dfS).values, 0, 0.5)                   # ty le quay vong tuan
Pw = dfP.values; W = len(dfP)
wend = np.array([np.where(wk == p)[0].max() for p in dfP.index])   # ngay cuoi cua moi tuan (chi so ngay)
CGO = np.full((W, S), np.nan)
for t in range(1, W):
    lo = max(0, t - 260)
    v = np.nan_to_num(Vw[lo:t][::-1]); p = Pw[lo:t][::-1]          # n = 1..: tuan t-1, t-2, ...
    ok = np.isfinite(Vw[lo:t][::-1]) & np.isfinite(p)
    surv = np.vstack([np.ones((1, S)), np.cumprod(1 - v, axis=0)[:-1]])   # prod_{tau<n}(1-V)
    w = v * surv * ok
    k = w.sum(0); nv = ok.sum(0)
    rp = np.nansum(w * np.nan_to_num(p), 0) / k
    pl = Pw[t - 1]
    g = (pl - rp) / pl
    g[(nv < 104) | (k <= 0) | ~np.isfinite(pl)] = np.nan
    CGO[t] = g
# gan CGO tuan vao ngay cuoi thang (tuan gan nhat <= ngay cuoi thang)
sc = np.full((T, S), np.nan)
for t in ME:
    i = np.searchsorted(wend, t, side="right") - 1
    if i >= 0: sc[t] = CGO[i]
hi52 = M.Cf / pd.DataFrame(M.H).rolling(250, min_periods=200).max().values

yr = lambda r: r.groupby(r.index.year).apply(lambda x: (1 + x).prod() - 1)
cg = lambda r: (1 + r).prod() ** (250 / len(r)) - 1
vni = pd.read_csv(os.path.join(K.DATA, "VNINDEX.csv"), parse_dates=["date"]).set_index("date")["close"]
vni = vni[vni.index <= K.NGAY_KHOA].pct_change().fillna(0)
L = []
plans = {"F11_CGO_top20": C2.plan_rank2(M, sc, ME, n=N, nmin=1), "MOTA_CGO_thap_nhat": C2.plan_rank2(M, -sc, ME, n=N, nmin=1)}
for name, pl in plans.items():
    r, ex, ntr, used = E.simulate(M, pl, cost=COST, n=N, full=True)
    r = r[str(A0):"2022"]; used = used[str(A0):"2022"]; Y = yr(r); YV = yr(vni[str(A0):"2022"])
    L.append(f"\n## {name} ({A0}–2022, phí 0,3% cả vòng)")
    if name.startswith("MOTA"):
        L.append("(mô tả) " + ", ".join(f"{y}: {Y[y]*100:.1f}%" for y in Y.index) + f" | cả giai đoạn {cg(r)*100:.1f}%/năm")
        continue
    rng = np.random.default_rng(20261202); RR = [E.simulate(M, C2.plan_random_matched(M, pl, rng, n=N), cost=COST, n=N)[0][str(A0):"2022"] for _ in range(NRAND)]
    RY = pd.concat(RR, axis=1).apply(yr); cr = [cg(x) for x in RR]
    z = (cg(r) - np.mean(cr)) / np.std(cr, ddof=1); win = sum(Y[y] > RY.loc[y].mean() for y in Y.index)
    L.append("| Năm | Chiến lược | Vốn dùng TB | TB ngẫu nhiên | VN-Index |\n|---|---|---|---|---|")
    for y in Y.index: L.append(f"| {y} | {Y[y]*100:.1f}% | {used[str(y)].mean()*100:.0f}% | {RY.loc[y].mean()*100:.1f}% | {(YV[y]*100 if y in YV.index else float('nan')):.1f}% |")
    ub = used.mean(); eq = (1 + r).cumprod(); mdd = (eq / eq.cummax() - 1).min()
    L.append(f"Cả giai đoạn: {cg(r)*100:.1f}%/năm trên tổng vốn = {cg(r)/ub*100:.1f}%/năm trên vốn thực dùng (TB {ub*100:.0f}%); TB ngẫu nhiên {np.mean(cr)*100:.1f}%/năm; z = {z:.2f}; thắng ngẫu nhiên {win}/{len(Y)} năm; VN-Index {cg(vni['2012':'2022'])*100:.1f}%/năm (2012–2022, dữ liệu VN-Index bắt đầu 2012); sụt vốn lớn nhất {mdd*100:.1f}%.")
    ok = cg(r) > np.mean(cr) and win > len(Y) / 2 and z >= 2
    L.append(f"**Vòng 1: {'ĐẠT' if ok else 'TRƯỢT'}**")
    K.ghi_so("F11", name, LUAT, {"so_bien_the": 1}, {"z": round(float(z), 2)}, f"du lieu <=2022, {A0}-2022")
# mo ta: trung ma voi top20 gan dinh 52 tuan
ov = []
for t in ME:
    if days[t].year < A0: continue
    e = M.elig[t]
    a_ = np.where(e & np.isfinite(sc[t]))[0]; b_ = np.where(e & np.isfinite(hi52[t]))[0]
    if len(a_) < 20 or len(b_) < 20: continue
    A = set(a_[np.argsort(-sc[t, a_])[:20]]); B = set(b_[np.argsort(-hi52[t, b_])[:20]])
    ov.append(len(A & B) / 20)
L.append(f"\n(mô tả) Trùng mã trung bình giữa 20 mã CGO cao nhất và 20 mã gần đỉnh 52 tuần nhất: {np.mean(ov)*100:.0f}% ({len(ov)} tháng)")
L.append(f"Số mã có CGO trung bình mỗi cuối tháng (rổ đủ điều kiện): {np.mean([np.isfinite(sc[t][M.elig[t]]).sum() for t in ME if days[t].year >= A0]):.0f}")
txt = "\n".join(L); print(txt); open(os.path.join(OUT, "bang.md"), "w").write(txt)
