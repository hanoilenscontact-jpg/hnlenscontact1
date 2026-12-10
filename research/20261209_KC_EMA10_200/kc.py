import os, io, contextlib
OUT = os.path.abspath("out"); os.makedirs(OUT, exist_ok=True)
os.chdir("/home/claude/repo/research/20261206_S0_vs_ETF_MA40")
src = open("nen_yen.py").read().split("\nr0 = run(None)")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
from scipy import stats as st
P = Cl.ffill()
E10 = P.ewm(span=10, adjust=False, ignore_na=True).mean(); E200 = P.ewm(span=200, adjust=False, ignore_na=True, min_periods=200).mean()
KC = (E10 / E200 - 1) * 100
dl = list(days); pos = {d: i for i, d in enumerate(dl)}
D = "/home/claude/repo/research/20261209_EMA5_RS30/out/"
S = pd.read_csv(D + "s0a_lenh_dk.csv", parse_dates=["ngay_mua"]); S["sig"] = [dl[pos[d]-1] for d in S.ngay_mua]; S["nam"] = S.ngay_mua.dt.year
B = pd.read_csv(D + "b4_lenh_dk.csv", parse_dates=["ngay"]); B["sig"] = B.ngay
lab = ["1 gan", "2", "3", "4", "5 xa"]; rows = []
for nm, T, W, Lo in [("S0+A", S, .30, -.15), ("Ban 4", B, .15, -.10)]:
    T["kc"] = [KC.at[d, m] if m in KC.columns else np.nan for d, m in zip(T.sig, T.ma)]
    X = T[(T.nam != 2021) & T.kc.notna()].copy()
    q = X[X.nam <= 2019].kc.quantile([.2, .4, .6, .8]).values
    X["nhom"] = pd.cut(X.kc, [-np.inf, *q, np.inf], labels=lab)
    print(f"\n=== {nm}: thieu KC {int(T[T.nam!=2021].kc.isna().sum())} lenh; ranh gioi nhom (%): {np.round(q,1)}")
    for g, Dd in [("ca ky", X), ("2013-19", X[X.nam <= 2019]), ("2020-26", X[X.nam >= 2020])]:
        for k in lab:
            a = Dd[Dd.nhom == k]
            rows.append(dict(cl=nm, gd=g, nhom=k, so_lenh=len(a), kc_tv=round(a.kc.median(), 1), lai_tb=round(a.lai.mean()*100, 2), trung_vi=round(a.lai.median()*100, 2),
                             co_lai=round((a.lai > 0).mean()*100, 1), thang_lon=round((a.lai >= W).mean()*100, 1), thua_lon=round((a.lai <= Lo).mean()*100, 1)))
        t = st.ttest_ind(Dd[Dd.nhom == "5 xa"].lai, Dd[Dd.nhom == "1 gan"].lai, equal_var=False).statistic
        rows.append(dict(cl=nm, gd=g, nhom="t(5-1)", lai_tb=round(t, 2)))
    X.to_csv(f"{OUT}/lenh_{nm.replace(' ','').replace('+','')}.csv", index=False)
R = pd.DataFrame(rows); print(R.to_string()); R.to_csv(f"{OUT}/bang.csv", index=False)
