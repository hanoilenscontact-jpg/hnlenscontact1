import pandas as pd, numpy as np
src = "/home/claude/repo/research/20261210_dao_dong_truoc/out/"
out = []
for nm, f, hi in [("S0+A", "lenh_S0A.csv", 3.0), ("Ban 4", "lenh_Ban4.csv", 2.5)]:
    T = pd.read_csv(src + f); T["manh"] = T.DD60 >= hi; T["l"] = T.lai * 100
    rows = []
    def agg(Z, lab):
        M = Z[Z.manh]
        lai_d = Z.l.clip(lower=0).sum(); lo_d = Z.l.clip(upper=0).sum()
        return dict(cl=nm, nam=lab, tong_lenh=len(Z), lenh_manh=len(M), pct_lenh_manh=round(len(M)/len(Z)*100, 1),
                    manh_thang=int((M.l > 0).sum()), manh_thua=int((M.l <= 0).sum()),
                    tong_lai_ca_CL=round(Z.l.sum(), 1), tong_lai_manh=round(M.l.sum(), 1),
                    pct_dong_gop_rong=round(M.l.sum()/Z.l.sum()*100, 1) if Z.l.sum() != 0 else np.nan,
                    pct_trong_tong_lai=round(M.l.clip(lower=0).sum()/lai_d*100, 1), pct_trong_tong_lo=round(M.l.clip(upper=0).sum()/lo_d*100, 1))
    for y, Z in T.groupby("nam"): rows.append(agg(Z, str(y)))
    rows.append(agg(T[T.nam != 2021], "Tong bo 2021")); rows.append(agg(T, "Tong ca 2021"))
    rows.append(agg(T[(T.nam <= 2019)], "2013-19")); rows.append(agg(T[(T.nam >= 2020) & (T.nam != 2021)], "2020-26 bo 2021"))
    out += rows
R = pd.DataFrame(out); R.to_csv("bang.csv", index=False); pd.set_option("display.width", 250); print(R.to_string())
