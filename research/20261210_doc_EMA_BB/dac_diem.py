import os
OUT0 = os.path.abspath("out"); os.makedirs(OUT0, exist_ok=True)
exec(open("/home/claude/repo/research/20261209_RS10_Ban4/rs10_b4.py").read().split("_, _, yb, R0 = res(B4)")[0])
OUT = OUT0
from scipy import stats as st
Cf_ = C.ffill(); dpos = {d: i for i, d in enumerate(days)}
em = lambda n: Cf_.ewm(span=n, adjust=False, ignore_na=True).mean()
E10, E20, E50 = em(10), em(20), em(50)
sl = lambda E: (E / E.shift(5) - 1) * 100
MA = Cf_.rolling(20).mean(); SD = Cf_.rolling(20).std(); UP, LO = MA + 2*SD, MA - 2*SD
F = {"doc_20_50": sl(E20) - sl(E50), "doc_10_20": sl(E10) - sl(E20), "pctB": (Cf_ - LO) / (UP - LO), "BBW": (UP - LO) / MA * 100}
F["that_BB"] = F["BBW"].rolling(121, min_periods=60).rank(pct=True)
F["vuot_dai_tren"] = (Cf_ > UP).astype(float).where(UP.notna())
D = "/home/claude/repo/research/20261209_EMA5_RS30/out/"
S = pd.read_csv(D + "s0a_lenh_dk.csv", parse_dates=["ngay_mua"]); S["sig"] = [days[dpos[d]-1] if d in dpos else pd.NaT for d in S.ngay_mua]
B = pd.read_csv(D + "b4_lenh_dk.csv", parse_dates=["ngay"]); B["sig"] = B.ngay
A_rows, B_rows = [], []
for nm, T, W, Ls in [("S0+A", S, .30, -.15), ("Ban 4", B, .15, -.10)]:
    T = T.dropna(subset=["sig"]).copy()
    for k, Fm in F.items():
        T[k] = [Fm.at[d, m] if m in Fm.columns else np.nan for d, m in zip(T.sig, T.ma)]
    X = T[T.nam != 2021]; X.to_csv(f"{OUT}/lenh_{nm.replace(' ','').replace('+','')}.csv", index=False)
    for k in F:
        for g, Z in [("ca ky", X), ("2013-19", X[X.nam <= 2019]), ("2020-26", X[X.nam >= 2020])]:
            w, l = Z[Z.lai >= W][k].dropna(), Z[Z.lai <= Ls][k].dropna()
            A_rows.append(dict(cl=nm, dac_diem=k, gd=g, n_thang=len(w), n_thua=len(l), tv_thang=round(w.median(), 3), tv_thua=round(l.median(), 3),
                               tb_thang=round(w.mean(), 3), tb_thua=round(l.mean(), 3), t=round(st.ttest_ind(w, l, equal_var=False).statistic, 2)))
            if k == "vuot_dai_tren":
                for v in (0, 1):
                    z = Z[Z[k] == v]
                    B_rows.append(dict(cl=nm, dac_diem=k, gd=g, nhom=f"{'co' if v else 'khong'}", so_lenh=len(z), lai_tb=round(z.lai.mean()*100, 2), WR=round((z.lai > 0).mean()*100, 1)))
                a, b = Z[Z[k] == 1].lai, Z[Z[k] == 0].lai
                B_rows.append(dict(cl=nm, dac_diem=k, gd=g, nhom="t(co-khong)", lai_tb=round(st.ttest_ind(a, b, equal_var=False).statistic, 2)))
            else:
                q = X[X.nam <= 2019][k].quantile([.2, .4, .6, .8]).values
                nh = pd.cut(Z[k], [-np.inf, *q, np.inf], labels=["1", "2", "3", "4", "5"])
                for j in "12345":
                    z = Z[nh == j]
                    B_rows.append(dict(cl=nm, dac_diem=k, gd=g, nhom=j, so_lenh=len(z), lai_tb=round(z.lai.mean()*100, 2), WR=round((z.lai > 0).mean()*100, 1)))
                B_rows.append(dict(cl=nm, dac_diem=k, gd=g, nhom="t(5-1)", lai_tb=round(st.ttest_ind(Z[nh == "5"].lai, Z[nh == "1"].lai, equal_var=False).statistic, 2)))
A = pd.DataFrame(A_rows); Bq = pd.DataFrame(B_rows); A.to_csv(f"{OUT}/thang_thua.csv", index=False); Bq.to_csv(f"{OUT}/nhom.csv", index=False)
pd.set_option("display.width", 250); print(A.to_string()); print(Bq.to_string())
