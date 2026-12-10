import os, io, contextlib
OUT = os.path.abspath("out"); os.makedirs(OUT, exist_ok=True)
os.chdir("/home/claude/repo/research/20261206_S0_vs_ETF_MA40")
src = open("nen_yen.py").read().split("\nr0 = run(None)")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
from scipy import stats as st
P = Cl.ffill(); E5 = P.ewm(span=5, adjust=False, ignore_na=True).mean(); E20 = P.ewm(span=20, adjust=False, ignore_na=True).mean()
RS30 = P.pct_change(30, fill_method=None).sub(vni_d.pct_change(30), axis=0)
DK = (E5 > E20) & (RS30 > 0)
T = pd.read_csv("/home/claude/repo/research/20261209_goc_thang_thua/out/s0a_lenh.csv", parse_dates=["ngay_mua"])
dl = list(days); pos = {d: i for i, d in enumerate(dl)}
T["dk"] = [bool(DK.at[dl[pos[t.ngay_mua]-1], t.ma]) for t in T.itertuples()]
T["nam"] = T.ngay_mua.dt.year; T.to_csv(f"{OUT}/s0a_lenh_dk.csv", index=False)
def show(T, nm):
    X = T[T.nam != 2021]; rows = []
    for g, D in [("ca ky", X), ("2013-19", X[X.nam <= 2019]), ("2020-26", X[X.nam >= 2020])]:
        a, b = D[D.dk].lai, D[~D.dk].lai
        rows.append(dict(gd=g, dat_n=len(a), dat_tb=round(a.mean()*100, 2), dat_tv=round(a.median()*100, 2), dat_colai=round((a > 0).mean()*100, 1),
                         khong_n=len(b), khong_tb=round(b.mean()*100, 2), khong_tv=round(b.median()*100, 2), khong_colai=round((b > 0).mean()*100, 1),
                         t=round(st.ttest_ind(a, b, equal_var=False).statistic, 2)))
    R = pd.DataFrame(rows); print(nm, "ty le dat DK:", round(T.dk.mean()*100, 1)); print(R.to_string()); return R
show(T, "S0+A").to_csv(f"{OUT}/p1_s0a.csv", index=False)
# phan 2: loc mua
def cg2(x, skip=None):
    z = x["2013":]
    if skip: z = z[z.index.year != skip]
    eq = (1+z).cumprod(); y = (x["2013":].index[-1]-x["2013":].index[0]).days/365.25 - (1 if skip else 0)
    return round((eq.iloc[-1]**(1/y)-1)*100, 2)
DKw = DK.resample(rule).last().reindex(index=C.index, columns=C.columns).fillna(False).astype(bool)
b = run(OK["A"]); x = run(OK["A"] & DKw)
Y = pd.DataFrame({"S0+A": yr(b), "S0+A + DK": yr(x)}).loc[2013:2026]
for nm, z in [("S0+A", b), ("S0+A + DK", x)]:
    print(nm, dict(cagr=cg(z)[0], bo2021=cg2(z, 2021), h1=cg(z, b="2019-12-31")[0], h2=cg(z, "2020-01-01")[0], sut=cg(z)[1]))
d = (Y["S0+A + DK"] - Y["S0+A"]).drop(2021); print("thang nam", int((d > 0).sum()), "/13"); print(Y.round(1).to_string()); Y.to_csv(f"{OUT}/p2_s0a_nam.csv")
