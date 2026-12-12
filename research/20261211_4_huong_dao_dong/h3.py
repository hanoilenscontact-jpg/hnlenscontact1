exec(open("/home/claude/repo/research/20261211_4_huong_dao_dong/base_b4.py").read())
from scipy import stats as st
up = r100.where(r100 > 0); dn = (-r100).where(r100 < 0)
TS = dn.rolling(60, min_periods=15).mean() / up.rolling(60, min_periods=15).mean()
SRC = "/home/claude/repo/research/20261210_dao_dong_so_dinh/out/"; rows, rowsW = [], []
for nm, f, hi, W, L in [("S0+A", "lenh_S0A.csv", 3.0, .30, -.15), ("Ban 4", "lenh_Ban4.csv", 2.5, .15, -.10)]:
    T = pd.read_csv(SRC + f, parse_dates=["sig"]); T["TS"] = [TS.at[d, m] if (d in TS.index and m in TS.columns) else np.nan for d, m in zip(T.sig, T.ma)]
    for mau, Z0 in [("dao dong manh", T[T.DD60 >= hi]), ("tat ca", T)]:
        Z0 = Z0.dropna(subset=["TS"]); q1, q2 = Z0[Z0.nam <= 2019].TS.quantile([1/3, 2/3]).values
        rowsW.append(dict(cl=nm, mau=mau, n=len(Z0), tuong_quan_TS_DD60=round(Z0.TS.corr(Z0.DD60), 2), TS_tv=round(Z0.TS.median(), 2), nguong=f"{q1:.2f} / {q2:.2f}",
                          TS_tv_thang_lon=round(Z0[Z0.lai >= W].TS.median(), 2), TS_tv_thua_lon=round(Z0[Z0.lai <= L].TS.median(), 2),
                          t_thang_lon_vs_thua_lon=round(st.ttest_ind(Z0[Z0.lai >= W].TS, Z0[Z0.lai <= L].TS, equal_var=False).statistic, 2)))
        for g, Z in [("ca ky", Z0), ("2013-19", Z0[Z0.nam <= 2019]), ("2020-26", Z0[Z0.nam >= 2020])]:
            lo, mid, hi_ = Z[Z.TS <= q1], Z[(Z.TS > q1) & (Z.TS <= q2)], Z[Z.TS > q2]
            rows.append(dict(cl=nm, mau=mau, gd=g, n_thap=len(lo), lai_thap=round(lo.lai.mean()*100, 2), lai_giua=round(mid.lai.mean()*100, 2), n_cao=len(hi_),
                             lai_cao=round(hi_.lai.mean()*100, 2), thua_lon_thap=round((lo.lai <= L).mean()*100, 1), thua_lon_cao=round((hi_.lai <= L).mean()*100, 1),
                             thang_lon_thap=round((lo.lai >= W).mean()*100, 1), thang_lon_cao=round((hi_.lai >= W).mean()*100, 1),
                             t_cao_tru_thap=round(st.ttest_ind(hi_.lai, lo.lai, equal_var=False).statistic, 2)))
pd.set_option("display.width", 300); pd.set_option("display.max_columns", 30)
A = pd.DataFrame(rows); B = pd.DataFrame(rowsW); A.to_csv(OUT + "/h3_nhom.csv", index=False); B.to_csv(OUT + "/h3_tong.csv", index=False); print(A.to_string()); print(B.to_string())
