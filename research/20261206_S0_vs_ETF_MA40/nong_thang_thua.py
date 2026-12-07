import pandas as pd, numpy as np
D = pd.read_csv("s0_lenh_dac_diem.csv", parse_dates=["vao", "ra"]).dropna(subset=["tang20"])
D["nong"] = D.tang20 > 0.30
D["nhom"] = np.select([D.r > 0.30, D.r > 0.10, D.lo_rieng, D.r <= -0.15], ["thang>30%", "thang10-30%", "lo_sau_rieng", "lo_sau_tt"], "giua")
print("== Ty le ma tang nong (>30%/20 phien) trong tung nhom lenh")
t = D.groupby("nhom").agg(n=("r", "size"), ty_le_nong=("nong", "mean")); t["ty_le_nong"] = (t.ty_le_nong*100).round(0); print(t.to_string())
B = D[D.r > 0.30]; print("Thang >30%%: %d lenh, %d nong; trong tong lai cua cac lenh thang>30%%, phan cua ma nong: %.0f%%" % (len(B), B.nong.sum(), B[B.nong].r.sum()/B.r.sum()*100))
print(D[D.r > 0.30].groupby("nam").agg(n=("r", "size"), nong=("nong", "sum")).T.to_string())
# dac diem nen + truoc khi tang nong
LIM = {"HOSE": .07, "HNX": .10, "UPCOM": .15}
ls = pd.read_csv("/home/claude/repo2/data/lich_su_san.csv", parse_dates=["tu_ngay", "den_ngay"]).dropna(subset=["symbol"])
g = pd.read_csv("/home/claude/vn/data/giao_dich_noi_bo.csv", usecols=["ma", "loai", "ngay_cong_bo"]); g["d"] = pd.to_datetime(g.ngay_cong_bo, errors="coerce")
e = pd.read_csv("/home/claude/vn/data/events_doanh_nghiep.csv", usecols=["ma", "loai", "ngay_cong_bo"], low_memory=False); e["d"] = pd.to_datetime(e.ngay_cong_bo, errors="coerce")
cache = {}
def px(m):
    if m not in cache: cache[m] = pd.read_csv(f"/home/claude/repo2/data/stocks_long/{m}.csv", parse_dates=["date"]).set_index("date")
    return cache[m]
rows = []
for x in D[D.nong].itertuples():
    p = px(x.ma); h = p[p.index < x.vao]
    if len(h) < 150: continue
    s = ls[(ls.symbol == x.ma) & (ls.tu_ngay <= x.vao) & (ls.den_ngay.isna() | (ls.den_ngay >= x.vao))]
    lim = LIM.get(s.exchange.iloc[0] if len(s) else "HOSE", .07)
    c, o, hi, lo, v = h.close, h.open, h.high, h.low, h.volume; r = c.pct_change()
    l5 = h.tail(5); rng_ = (l5.high-l5.low).replace(0, np.nan)
    d0 = h.index[-21]; d80 = h.index[-81]
    rows.append(dict(nhom=x.nhom, nam=x.nam, ma=x.ma, r=x.r,
        tran5=int((r.tail(5) >= lim-0.005).sum()), tran20=int((r.tail(20) >= lim-0.005).sum()),
        dong_tran_phien_cuoi=bool(r.iloc[-1] >= lim-0.005),
        bong_tren5=float(((l5.high-np.maximum(l5.open, l5.close))/rng_).mean()),
        clv_cuoi=float((c.iloc[-1]-lo.iloc[-1])/(hi.iloc[-1]-lo.iloc[-1])) if hi.iloc[-1] > lo.iloc[-1] else 1.0,
        vr5=float(v.tail(5).mean()/v.iloc[-25:-5].mean()), phien_tu_dinh=int(20-1-np.argmax(c.tail(20).values)),
        tang20=x.tang20,
        # truoc khi tang nong: phien -80..-21
        tang_truoc=float(c.iloc[-21]/c.iloc[-81]-1),
        nen_hep=float(r.iloc[-60:-20].std()/r.iloc[-140:-80].std()),
        kl_tang_truoc=float(v.iloc[-40:-20].mean()/v.iloc[-100:-40].mean()),
        cach_dinh52_truoc=float(c.iloc[-21]/hi.iloc[-271:-21].max()) if len(h) > 271 else np.nan,
        noi_bo_mua=bool(((g.ma == x.ma) & (g.loai == "mua") & (g.d > d80) & (g.d <= x.vao)).any()),
        noi_bo_ban=bool(((g.ma == x.ma) & (g.loai == "ban") & (g.d > d80) & (g.d <= x.vao)).any()),
        su_kien_von=bool(((e.ma == x.ma) & e.loai.isin(["quyen_mua", "phat_hanh_co_phieu", "phat_hanh_rieng_le", "co_tuc_co_phieu", "mua_ban_sap_nhap"]) & (e.d > d80) & (e.d <= x.vao)).any())))
F = pd.DataFrame(rows); F.to_csv("nong_dac_diem.csv", index=False)
F["kq"] = np.select([F.r > 0.10, F.r <= -0.15], ["thang>10%", "lo<=-15%"], "giua")
cols = ["tran5", "tran20", "dong_tran_phien_cuoi", "bong_tren5", "clv_cuoi", "vr5", "phien_tu_dinh", "tang20", "tang_truoc", "nen_hep", "kl_tang_truoc", "cach_dinh52_truoc", "noi_bo_mua", "noi_bo_ban", "su_kien_von"]
print("\n== Ma tang nong: dac diem (trung vi; ty le % voi cot dung/sai)")
agg = {c: ("mean" if F[c].dtype == bool else "median") for c in cols}
T = F.groupby("kq").agg(agg); T.loc[:, [c for c in cols if F[c].dtype == bool]] *= 100
T["n"] = F.groupby("kq").size(); print(T.round(2).T.to_string())
for c in cols:
    if F[c].dtype == bool: continue
    a, b = F[F.kq == "thang>10%"][c].dropna(), F[F.kq == "lo<=-15%"][c].dropna()
    from scipy.stats import mannwhitneyu
    print(c, "p=%.3f" % mannwhitneyu(a, b).pvalue)
