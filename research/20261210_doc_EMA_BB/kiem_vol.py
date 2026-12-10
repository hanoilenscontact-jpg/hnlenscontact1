import os
exec(open("/home/claude/repo/research/20261209_RS10_Ban4/rs10_b4.py").read().split("_, _, yb, R0 = res(B4)")[0])
from scipy import stats as st
Cf_ = C.ffill(); r = Cf_.pct_change(fill_method=None)
VOL = r.rolling(20).std() * 100; R20 = Cf_.pct_change(20, fill_method=None) * 100; MAXR = r.rolling(20).max() * 100
for nm, f, W, Ls in [("S0+A", "/home/claude/repo/research/20261210_doc_EMA_BB/out/lenh_S0A.csv", .30, -.15), ("Ban 4", "/home/claude/repo/research/20261210_doc_EMA_BB/out/lenh_Ban4.csv", .15, -.10)]:
    T = pd.read_csv(f, parse_dates=["sig"])
    T["vol20"] = [VOL.at[d, m] for d, m in zip(T.sig, T.ma)]; T["lai20"] = [R20.at[d, m] for d, m in zip(T.sig, T.ma)]; T["max1ngay"] = [MAXR.at[d, m] for d, m in zip(T.sig, T.ma)]
    print(f"== {nm}: tuong quan BBW voi dao dong ngay 20 phien = {T.BBW.corr(T.vol20):.2f}; voi lai 20 phien = {T.BBW.corr(T.lai20):.2f}")
    for k in ["BBW", "vol20", "lai20", "max1ngay"]:
        out = []
        for g, Z in [("ca ky", T), ("13-19", T[T.nam <= 2019]), ("20-26", T[T.nam >= 2020])]:
            w, l = Z[Z.lai >= W][k], Z[Z.lai <= Ls][k]
            out.append(f"{g}: thang {w.median():.2f} / thua {l.median():.2f} (t {st.ttest_ind(w, l, equal_var=False).statistic:.2f})")
        print(k, " | ".join(out))
