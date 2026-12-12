import numpy as np, pandas as pd
from scipy import stats as st
D = "/home/claude/repo/data/"; SRC = "/home/claude/repo/research/20261210_dao_dong_so_dinh/out/"
E = pd.read_csv(D + "events_doanh_nghiep.csv", low_memory=False, parse_dates=["ngay_cong_bo"])
G = pd.read_csv(D + "giao_dich_noi_bo.csv", low_memory=False, parse_dates=["ngay_cong_bo"])
B = pd.read_csv(D + "financials/bctc_quy.csv", parse_dates=["ngay_cong_bo", "ngay_tao"])
B["ngay"] = B.ngay_tao.fillna(B.ngay_cong_bo); B["y"] = B.ky.str[:4].astype(int); B["q"] = B.ky.str[-1]
prev = B.set_index(["ma", "y", "q"]).loi_nhuan_sau_thue
B["ln_truoc"] = [prev.get((m, y - 1, q), np.nan) for m, y, q in zip(B.ma, B.y, B.q)]
B["tot"] = (B.loi_nhuan_sau_thue > 0) & (B.loi_nhuan_sau_thue > B.ln_truoc)
B["xau"] = (B.loi_nhuan_sau_thue <= 0) | (B.loi_nhuan_sau_thue < B.ln_truoc)
TOT_E, XAU_E = {"co_tuc_tien", "co_tuc_co_phieu"}, {"phat_hanh_co_phieu", "phat_hanh_rieng_le", "quyen_mua", "niem_yet_bo_sung"}
ev = []
for r in E[["ma", "ngay_cong_bo", "loai"]].dropna().itertuples():
    ev.append((r.ma, r.ngay_cong_bo, "tot" if r.loai in TOT_E else "xau" if r.loai in XAU_E else "tt", "ev"))
for r in G[G.loai.isin(["mua", "ban"])][["ma", "ngay_cong_bo", "loai"]].dropna().itertuples():
    ev.append((r.ma, r.ngay_cong_bo, "tot" if r.loai == "mua" else "xau", "ev"))
for r in B.dropna(subset=["ngay"]).itertuples():
    if r.tot: ev.append((r.ma, r.ngay, "tot", "bctc"))
    elif r.xau: ev.append((r.ma, r.ngay, "xau", "bctc"))
    else: ev.append((r.ma, r.ngay, "tt", "bctc"))
EV = pd.DataFrame(ev, columns=["ma", "ngay", "loai", "nguon"]); EVg = {m: g for m, g in EV.groupby("ma")}
def nhom(ma, sig, W, dung_bctc):
    g = EVg.get(ma)
    if g is None: return "khong tin"
    z = g[(g.ngay < sig) & (g.ngay >= sig - pd.Timedelta(days=W))]
    if not dung_bctc: z = z[z.nguon == "ev"]
    t, x, n = (z.loai == "tot").any(), (z.loai == "xau").any(), len(z)
    return "ca hai" if t and x else "chi tot" if t else "chi xau" if x else "chi trung tinh" if n else "khong tin"
rows, cmp_ = [], []
for nm, f, hi, Wl, Ll in [("S0+A", "lenh_S0A.csv", 3.0, .30, -.15), ("Ban 4", "lenh_Ban4.csv", 2.5, .15, -.10)]:
    T = pd.read_csv(SRC + f, parse_dates=["sig"]); T = T[T.DD60 >= hi].copy()
    for cach, dung, nam0, gd in [("A su kien, 2013-26", False, 2013, [("2013-19", 2013, 2019), ("2020-26", 2020, 2026)]),
                                 ("B co BCTC, 2018-26", True, 2018, [("2018-19", 2018, 2019), ("2020-26", 2020, 2026)])]:
        for W in (30, 60):
            Z = T[T.nam >= nam0].copy(); Z["nhom"] = [nhom(m, s, W, dung) for m, s in zip(Z.ma, Z.sig)]
            for g in ["khong tin", "chi tot", "chi xau", "ca hai", "chi trung tinh"]:
                z = Z[Z.nhom == g]
                rows.append(dict(cl=nm, cach=cach, W=W, nhom=g, n=len(z), lai_TB=round(z.lai.mean()*100, 2), pct_thang_lon=round((z.lai >= Wl).mean()*100, 1), pct_thua_lon=round((z.lai <= Ll).mean()*100, 1)))
            for g in ["chi tot", "chi xau"]:
                o = dict(cl=nm, cach=cach, W=W, so_sanh=f"{g} - khong tin")
                for lab, a, b in [("ca ky", nam0, 2026)] + gd:
                    zz = Z[(Z.nam >= a) & (Z.nam <= b)]; x1, x0 = zz[zz.nhom == g].lai, zz[zz.nhom == "khong tin"].lai
                    o[lab] = f"{(x1.mean()-x0.mean())*100:+.2f} (t {st.ttest_ind(x1, x0, equal_var=False).statistic:.2f}; n {len(x1)}/{len(x0)})" if len(x1) > 2 and len(x0) > 2 else f"n {len(x1)}/{len(x0)}"
                cmp_.append(o)
pd.set_option("display.width", 300); pd.set_option("display.max_colwidth", 60)
R = pd.DataFrame(rows); C = pd.DataFrame(cmp_); R.to_csv("out/nhom.csv", index=False); C.to_csv("out/so_sanh.csv", index=False)
print(R[R.W == 30].to_string()); print(C.to_string())
