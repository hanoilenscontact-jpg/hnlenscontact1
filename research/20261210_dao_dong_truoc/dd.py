import os
OUT0 = os.path.abspath("out"); os.makedirs(OUT0, exist_ok=True)
exec(open("/home/claude/repo/research/20261209_RS10_Ban4/rs10_b4.py").read().split("_, _, yb, R0 = res(B4)")[0])
OUT = OUT0
from scipy import stats as st
r = C.ffill().pct_change(fill_method=None)*100; big = (r.abs() >= 5).astype(float).where(r.notna())
F = {"SL60": big.rolling(60, min_periods=50).sum(), "SL90": big.rolling(90, min_periods=75).sum(),
     "DD30": r.rolling(30, min_periods=25).std(), "DD60": r.rolling(60, min_periods=50).std()}
src = "/home/claude/repo/research/20261210_doc_EMA_BB/out/"
A_rows, B_rows = [], []
for nm, f, W, Ls in [("S0+A", src + "lenh_S0A.csv", .30, -.15), ("Ban 4", src + "lenh_Ban4.csv", .15, -.10)]:
    T = pd.read_csv(f, parse_dates=["sig"])
    for k, Fm in F.items(): T[k] = [Fm.at[d, m] for d, m in zip(T.sig, T.ma)]
    T.to_csv(f"{OUT}/lenh_{nm.replace(' ','').replace('+','')}.csv", index=False)
    for k in F:
        q = T[T.nam <= 2019][k].quantile([.2, .4, .6, .8]).values
        q = np.unique(q)
        for g, Z in [("ca ky", T), ("2013-19", T[T.nam <= 2019]), ("2020-26", T[T.nam >= 2020])]:
            w, l = Z[Z.lai >= W][k].dropna(), Z[Z.lai <= Ls][k].dropna()
            A_rows.append(dict(cl=nm, dd=k, gd=g, n_thang=len(w), n_thua=len(l), tv_thang=round(w.median(), 2), tv_thua=round(l.median(), 2),
                               tb_thang=round(w.mean(), 2), tb_thua=round(l.mean(), 2), t=round(st.ttest_ind(w, l, equal_var=False).statistic, 2)))
            nh = pd.cut(Z[k], [-np.inf, *q, np.inf], labels=[str(i+1) for i in range(len(q)+1)], right=True)
            labs = list(nh.cat.categories)
            for j in labs:
                z = Z[nh == j]
                B_rows.append(dict(cl=nm, dd=k, gd=g, nhom=j, kc=f"{z[k].min():.1f}-{z[k].max():.1f}" if len(z) else "", so_lenh=len(z), lai_tb=round(z.lai.mean()*100, 2),
                                   WR=round((z.lai > 0).mean()*100, 1), thang_lon=round((z.lai >= W).mean()*100, 1), thua_lon=round((z.lai <= Ls).mean()*100, 1)))
            B_rows.append(dict(cl=nm, dd=k, gd=g, nhom="t(cao-thap)", lai_tb=round(st.ttest_ind(Z[nh == labs[-1]].lai, Z[nh == labs[0]].lai, equal_var=False).statistic, 2)))
A = pd.DataFrame(A_rows); B = pd.DataFrame(B_rows); A.to_csv(f"{OUT}/thang_thua.csv", index=False); B.to_csv(f"{OUT}/nhom.csv", index=False)
pd.set_option("display.width", 250); print(A.to_string()); print(B.to_string())
