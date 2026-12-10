import os
exec(open("/home/claude/repo/research/20261209_RS10_Ban4/rs10_b4.py").read().split("_, _, yb, R0 = res(B4)")[0])
from scipy import stats as st
Cf_ = C.ffill(); em = lambda n: Cf_.ewm(span=n, adjust=False, ignore_na=True).mean()
E10, E20, E50 = em(10), em(20), em(50); E200 = Cf_.ewm(span=200, adjust=False, ignore_na=True, min_periods=200).mean()
sl = lambda E: (E/E.shift(5) - 1)*100
RSd = Cf_.pct_change(fill_method=None).sub(vc.pct_change(), axis=0)*100
F = {"doc_20_50": sl(E20) - sl(E50), "KC20_50": (E20/E50 - 1)*100, "KC10_200": (E10/E200 - 1)*100,
     "xep_chong": ((E10 > E20) & (E20 > E50) & (E50 > E200)).astype(float).where(E200.notna()),
     "phien_yeu_nhat30": RSd.rolling(30, min_periods=25).min(), "so_phien_yeu30": (RSd <= -3).astype(float).where(RSd.notna()).rolling(30, min_periods=25).sum(),
     "RS30_tb": Cf_.pct_change(30, fill_method=None).sub(vc.pct_change(30), axis=0)*100}
src = "/home/claude/repo/research/20261210_dao_dong_truoc/out/"; rows = []
for nm, f, hi, W, Ls in [("S0+A", "lenh_S0A.csv", 3.0, .30, -.15), ("Ban 4", "lenh_Ban4.csv", 2.5, .15, -.10)]:
    T = pd.read_csv(src + f, parse_dates=["sig"]); T = T[T.DD60 >= hi].copy()
    for k, Fm in F.items(): T[k] = [Fm.at[d, m] for d, m in zip(T.sig, T.ma)]
    T.to_csv(f"lenh_{nm.replace(' ','').replace('+','')}.csv", index=False)
    for k in F:
        for g, Z in [("ca ky", T), ("2013-19", T[T.nam <= 2019]), ("2020-26", T[T.nam >= 2020])]:
            for ss, a, b in [("thang/thua", Z[Z.lai > 0][k], Z[Z.lai <= 0][k]), ("thang lon/thua lon", Z[Z.lai >= W][k], Z[Z.lai <= Ls][k])]:
                a, b = a.dropna(), b.dropna()
                rows.append(dict(cl=nm, dd=k, gd=g, ss=ss, n_a=len(a), n_b=len(b), tv_a=round(a.median(), 2), tv_b=round(b.median(), 2), tb_a=round(a.mean(), 2), tb_b=round(b.mean(), 2),
                                 t=round(st.ttest_ind(a, b, equal_var=False).statistic, 2) if len(a) > 2 and len(b) > 2 else np.nan))
R = pd.DataFrame(rows); R.to_csv("bang.csv", index=False); pd.set_option("display.width", 250); print(R.to_string())
