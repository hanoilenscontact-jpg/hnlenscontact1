"""S0 sua + lai 4% vs ETF VN30+MA40 (+lai 4%) vs mua giu ETF. LUAT_CHOT_TRUOC_S0_vs_ETF_MA40.md"""
import io, contextlib
src = open("s0_upgrade.py").read().split("R = {}")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
E = "E1VFVN30"
r0, e0 = simulate(tg(False), 0.002, fix=True)
S0 = r0 + (1-e0)*DR(0.04)
N = 1
start = Cl[E].first_valid_index()
tgtB = {t: ({E} if bool(ok40.loc[t]) else set()) for t in C.index if t >= start}
rB, eB = simulate(tgtB, 0.002, fix=True)
B = rB + (1-eB)*DR(0.04)
px = Cl[E].ffill(); A = px.pct_change().fillna(0); A[A.index <= start] = 0; A.loc[start] = -0.002
def yr(r): return ((1+r).groupby(r.index.year).prod()-1)*100
Y = pd.DataFrame({"S0": yr(S0), "B_ETF_MA40": yr(B), "A_giu_ETF": yr(A), "S0_von_dung": e0.groupby(e0.index.year).mean()*100, "B_von_dung": eB.groupby(eB.index.year).mean()*100}).loc[2016:2026]
Y["S0_tru_B"] = Y.S0 - Y.B_ETF_MA40
print(Y.round(1).to_string())
def cg(r, a, b):
    x = r[(r.index >= a) & (r.index <= b)]; eq = (1+x).cumprod(); yrs = (x.index[-1]-x.index[0]).days/365.25
    return round((eq.iloc[-1]**(1/yrs)-1)*100, 1), round(((eq/eq.cummax())-1).min()*100, 1)
for a, b in [("2016-01-07", "2022-12-31"), ("2023-01-01", "2026-12-31"), ("2016-01-07", "2026-12-31")]:
    print(a, b, {k: cg(v, a, b) for k, v in [("S0", S0), ("B", B), ("A", A)]})
c = Y.loc[2016:2022]
print("2016-22: S0 thang B", (c.S0_tru_B > 0).sum(), "/7; trung vi chenh", round(c.S0_tru_B.median(), 1))
print("kiem: S0 sua+4% 2016..", yr(S0).loc[2016:2018].round(1).tolist(), "(04/12: 17.2, 59.3, 2.4)")
Y.to_csv("lai_nam.csv")
print("S0 sua (khong lai) 2013-2026:", cg(r0, "2013-01-01", "2026-12-31"), " ky vong 18.0 / -28.2")
print("S0 sua+4% 2013-2026:", cg(S0, "2013-01-01", "2026-12-31"), " ky vong 20.0 / -24.1")
print(yr(r0).loc[2013:2026].round(1).tolist())
