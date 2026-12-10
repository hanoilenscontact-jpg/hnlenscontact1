import os
D = "/home/claude/repo/research/20261210_KL_phien_giam/"
exec(open("/home/claude/repo/research/20261209_RS10_Ban4/rs10_b4.py").read().split("_, _, yb, R0 = res(B4)")[0])
from scipy import stats as st
Cf_ = C.ffill(); r = Cf_.pct_change(fill_method=None); Qv = Q.where(Q > 0)
dn = (r < 0); up = (r > 0)
Qdn = Qv.where(dn, 0).rolling(30, min_periods=25).sum(); Qup = Qv.where(up, 0).rolling(30, min_periods=25).sum()
ndn = dn.astype(float).rolling(30, min_periods=25).sum()
avg60 = Qv.rolling(60, min_periods=45).mean(); avg20p = Qv.rolling(20, min_periods=15).mean().shift(1)
xa = (r <= -0.02) & (Qv >= 1.5 * avg20p)
F = {"ty_le_giam_tang": Qdn / Qup, "KL_phien_giam": (Qdn / ndn) / avg60, "so_phien_xa": xa.astype(float).where(r.notna()).rolling(30, min_periods=25).sum()}
src = "/home/claude/repo/research/20261210_dao_dong_truoc/out/"; rows = []
for nm, f, hi, W, Ls in [("S0+A", "lenh_S0A.csv", 3.0, .30, -.15), ("Ban 4", "lenh_Ban4.csv", 2.5, .15, -.10)]:
    T0 = pd.read_csv(src + f, parse_dates=["sig"])
    for k, Fm in F.items(): T0[k] = [Fm.at[d, m] for d, m in zip(T0.sig, T0.ma)]
    T0.to_csv(D + f"lenh_{nm.replace(' ','').replace('+','')}.csv", index=False)
    for mau, T in [("tat ca", T0), ("dao dong manh", T0[T0.DD60 >= hi])]:
        for k in F:
            for g, Z in [("ca ky", T), ("2013-19", T[T.nam <= 2019]), ("2020-26", T[T.nam >= 2020])]:
                for ss, a, b in [("thang/thua", Z[Z.lai > 0][k], Z[Z.lai <= 0][k]), ("thang lon/thua lon", Z[Z.lai >= W][k], Z[Z.lai <= Ls][k])]:
                    a, b = a.replace([np.inf, -np.inf], np.nan).dropna(), b.replace([np.inf, -np.inf], np.nan).dropna()
                    rows.append(dict(cl=nm, mau=mau, dd=k, gd=g, ss=ss, n_a=len(a), n_b=len(b), tv_a=round(a.median(), 2), tv_b=round(b.median(), 2),
                                     tb_a=round(a.mean(), 2), tb_b=round(b.mean(), 2), t=round(st.ttest_ind(a, b, equal_var=False).statistic, 2)))
R = pd.DataFrame(rows); R.to_csv(D + "bang.csv", index=False); pd.set_option("display.width", 250); print(R.to_string())
