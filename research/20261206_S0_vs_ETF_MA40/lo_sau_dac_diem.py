import pandas as pd, numpy as np, glob, os
D = pd.read_csv("s0_lenh_tin.csv", parse_dates=["vao", "ra"])
P = pd.read_csv("lo_sau_phan_loai.csv"); bad = set(zip(P[P.loai == "nghi_loi_du_lieu"].ma, P[P.loai == "nghi_loi_du_lieu"].vao))
D = D[[ (m, str(v.date())) not in bad for m, v in zip(D.ma, D.vao)]].copy()
D["lo_rieng"] = (D.r <= -0.15) & (D.vuot_vni <= -0.10)
LIM = {"HOSE": .07, "HNX": .10, "UPCOM": .15}
ls = pd.read_csv("/home/claude/repo2/data/lich_su_san.csv", parse_dates=["tu_ngay", "den_ngay"]).dropna(subset=["symbol"])
q = pd.read_csv("/home/claude/vn/data/financials/bctc_quy.csv", usecols=["ma", "ngay_cong_bo", "so_co_phieu"]); q["d"] = pd.to_datetime(q.ngay_cong_bo, errors="coerce")
cache = {}
def px(m):
    if m not in cache: cache[m] = pd.read_csv(f"/home/claude/repo2/data/stocks_long/{m}.csv", parse_dates=["date"]).set_index("date")
    return cache[m]
feat = []
for x in D.itertuples():
    p = px(x.ma); h = p[p.index < x.vao].tail(60)
    if len(h) < 25: feat.append({}); continue
    c = h.close; r = c.pct_change()
    s = ls[(ls.symbol == x.ma) & (ls.tu_ngay <= x.vao) & (ls.den_ngay.isna() | (ls.den_ngay >= x.vao))]
    lim = LIM.get(s.exchange.iloc[0] if len(s) else "HOSE", .07)
    sh = q[(q.ma == x.ma) & (q.d <= x.vao)].so_co_phieu
    feat.append(dict(tang20=c.iloc[-1]/c.iloc[-21]-1, tang60=c.iloc[-1]/c.iloc[0]-1, tran20=int((r.tail(20) >= lim-0.005).sum()),
                     bien_dong20=r.tail(20).std(), gia=c.iloc[-1], gtgd20=(h.close*h.volume).tail(20).mean()/1e9,
                     von_hoa=(sh.iloc[-1]*c.iloc[-1]/1e9) if len(sh) else np.nan))
D = pd.concat([D.reset_index(drop=True), pd.DataFrame(feat)], axis=1)
D.to_csv("s0_lenh_dac_diem.csv", index=False)
print("lo rieng ma:", int(D.lo_rieng.sum()), "/", len(D))
for f in ["tang20", "tang60", "tran20", "bien_dong20", "gia", "gtgd20", "von_hoa"]:
    z = D.dropna(subset=[f]).copy(); z["nhom"] = pd.qcut(z[f].rank(method="first"), 5, labels=["1 thap", "2", "3", "4", "5 cao"])
    t = z.groupby("nhom").agg(ty_le_lo=("lo_rieng", "mean"), lai_tv=("r", "median"), n=("r", "size"), gia_tri=(f, "median"))
    t["ty_le_lo"] = (t.ty_le_lo*100).round(1); t["lai_tv"] = (t.lai_tv*100).round(1); t["gia_tri"] = t.gia_tri.round(3)
    print("==", f); print(t.T.to_string())
