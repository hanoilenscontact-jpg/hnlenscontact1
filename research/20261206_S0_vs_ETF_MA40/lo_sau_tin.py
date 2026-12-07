import pandas as pd, numpy as np
V = "/home/claude/vn/data"
D = pd.read_csv("s0_lenh.csv", parse_dates=["vao", "ra"])
P = pd.read_csv("lo_sau_phan_loai.csv")
D["nhom"] = np.where(D.r > 0.10, "thang>10%", np.where(D.r > -0.15, "giua", "lo<=-15%"))
lk = dict(zip(zip(P.ma, P.vao.astype(str)), P.loai))
D["loai_lo"] = [lk.get((m, str(v.date()))) for m, v in zip(D.ma, D.vao)]
g = pd.read_csv(f"{V}/giao_dich_noi_bo.csv", usecols=["ma", "loai", "ngay_cong_bo"]); g["d"] = pd.to_datetime(g.ngay_cong_bo, errors="coerce")
g = g[g.loai == "ban"].dropna(subset=["d"])
e = pd.read_csv(f"{V}/events_doanh_nghiep.csv", usecols=["ma", "loai", "ngay_cong_bo"], low_memory=False); e["d"] = pd.to_datetime(e.ngay_cong_bo, errors="coerce")
q = pd.read_csv(f"{V}/financials/bctc_quy.csv", usecols=["ma", "ky", "ngay_cong_bo", "loi_nhuan_sau_thue"]); q["d"] = pd.to_datetime(q.ngay_cong_bo, errors="coerce")
q = q.dropna(subset=["d"]).sort_values(["ma", "ky"]); q["yoy"] = q.groupby("ma").loi_nhuan_sau_thue.shift(4)
q["xau"] = (q.loi_nhuan_sau_thue < 0) | (q.loi_nhuan_sau_thue < 0.7*q.yoy.abs()) & q.yoy.notna()
def idx(df): return {m: x.d.values for m, x in df.groupby("ma")}
G = idx(g); PH = idx(e[e.loai.isin(["phat_hanh_co_phieu", "phat_hanh_rieng_le", "quyen_mua"])])
DC = idx(e[e.loai.isin(["huy_dinh_chi_giao_dich", "giam_niem_yet", "chuyen_san"])])
NB = idx(e[e.loai == "niem_yet_bo_sung"]); QX = idx(q[q.xau]); QA = idx(q)
def hit(Dct, m, a, b):
    v = Dct.get(m); 
    return bool(v is not None and ((v >= np.datetime64(a)) & (v <= np.datetime64(b))).any())
for nm, Dct in [("noi_bo_ban", G), ("phat_hanh", PH), ("dinh_chi_huy", DC), ("niem_yet_bo_sung", NB), ("LN_quy_xau", QX), ("co_BCTC_quy", QA)]:
    D[nm] = [hit(Dct, m, a - pd.Timedelta(days=10), b) for m, a, b in zip(D.ma, D.vao, D.ra)]
D["tin_xau"] = D[["noi_bo_ban", "phat_hanh", "dinh_chi_huy", "LN_quy_xau"]].any(axis=1)
D.to_csv("s0_lenh_tin.csv", index=False)
cols = ["noi_bo_ban", "phat_hanh", "dinh_chi_huy", "niem_yet_bo_sung", "LN_quy_xau", "tin_xau"]
for lab, sub in [("tat ca nam", D), ("tu 2018 (co BCTC quy)", D[D.vao >= "2018-04-01"])]:
    T = sub.groupby("nhom")[cols].mean().mul(100).round(0); T["so_lenh"] = sub.groupby("nhom").size()
    print("==", lab); print(T.to_string())
# tuan giu de so cong bang: tin trong cua so dai hon thi de trung hon
print(D.groupby("nhom").tuan.median())
