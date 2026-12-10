import os
D = "/home/claude/repo/research/20261210_dao_dong_so_dinh/"
exec(open("/home/claude/repo/research/20261209_RS10_Ban4/rs10_b4.py").read().split("_, _, yb, R0 = res(B4)")[0])
from scipy import stats as st
Hm = H.rolling(250, min_periods=200).max(); Lm = L.rolling(250, min_periods=200).min()
agoH = H.rolling(250, min_periods=200).apply(lambda x: len(x) - 1 - np.nanargmax(x), raw=True)
F = {"so_dinh52": C / Hm, "so_dinh60": C / H.rolling(60, min_periods=50).max(), "phien_tu_dinh52": agoH, "tang_tu_day52": (C / Lm - 1) * 100}
src = "/home/claude/repo/research/20261210_dao_dong_truoc/out/"; rows = []
for nm, f, hi, W, Ls in [("S0+A", "lenh_S0A.csv", 3.0, .30, -.15), ("Ban 4", "lenh_Ban4.csv", 2.5, .15, -.10)]:
    T0 = pd.read_csv(src + f, parse_dates=["sig"])
    for k, Fm in F.items(): T0[k] = [Fm.at[d, m] for d, m in zip(T0.sig, T0.ma)]
    T0.to_csv(D + f"lenh_{nm.replace(' ','').replace('+','')}.csv", index=False)
    for mau, T in [("dao dong manh", T0[T0.DD60 >= hi]), ("tat ca", T0)]:
        for k in F:
            for g, Z in [("ca ky", T), ("2013-19", T[T.nam <= 2019]), ("2020-26", T[T.nam >= 2020])]:
                for ss, a, b in [("thang/thua", Z[Z.lai > 0][k], Z[Z.lai <= 0][k]), ("thang lon/thua lon", Z[Z.lai >= W][k], Z[Z.lai <= Ls][k])]:
                    a, b = a.dropna(), b.dropna()
                    rows.append(dict(cl=nm, mau=mau, dd=k, gd=g, ss=ss, n_a=len(a), n_b=len(b), tv_a=round(a.median(), 3), tv_b=round(b.median(), 3),
                                     tb_a=round(a.mean(), 3), tb_b=round(b.mean(), 3), t=round(st.ttest_ind(a, b, equal_var=False).statistic, 2)))
R = pd.DataFrame(rows); R.to_csv(D + "bang.csv", index=False); pd.set_option("display.width", 250); print(R.to_string())
