"""V1/V2/V3 so voi S0 sua (+lai 4%). LUAT_CHOT_TRUOC_S0_20tuan_RS.md"""
import io, contextlib
src = open("s0_upgrade.py").read().split("R = {}")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
sc52 = sc.copy()
sc20 = C / HI.rolling(20, min_periods=20).max() + 1e-6 * sc52.fillna(0)
vni_d = idx.reindex(days)
rs = Cl.ffill().pct_change(int(os.environ.get("RSN", 20))).sub(vni_d.pct_change(int(os.environ.get("RSN", 20))), axis=0)
RSw = rs.resample(rule).last().reindex(weeks)
RSok = (RSw > 0)

def tg2(score, buyok=None):
    cur, out, prev = set(), {}, set()
    for t in C.index:
        s = score.loc[t][elig.loc[t]].dropna()
        if len(s) < 2 * N: cur = set()
        else:
            cur = {x for x in cur if x in s.index}
            if cur: cur -= set(s[list(cur)].nsmallest(2).index)
            if ok40.loc[t]:
                for x in s.sort_values(ascending=False).index:
                    if len(cur) >= N: break
                    if x in cur: continue
                    if buyok is not None and not bool(buyok.loc[t].get(x, False)): continue
                    cur.add(x)
        tl = TL.loc[t]; o = {x for x in cur if tl.get(x, 0) == 1}
        if not ok40.loc[t]: o &= prev
        out[t] = o; prev = o
    return out

R = {}
for nm, score, bo in [("S0", sc52, None), ("V1_20tuan", sc20, None), ("V2_RS", sc52, RSok), ("V3_ca_hai", sc20, RSok)]:
    r, e = simulate(tg2(score, bo), 0.002, fix=True)
    R[nm] = (r + (1-e)*DR(0.04), e)
def yr(r): return ((1+r).groupby(r.index.year).prod()-1)*100
def cg(r, a, b):
    x = r[(r.index >= a) & (r.index <= b)]; eq = (1+x).cumprod(); yrs = (x.index[-1]-x.index[0]).days/365.25
    return round((eq.iloc[-1]**(1/yrs)-1)*100, 1), round(((eq/eq.cummax())-1).min()*100, 1)
Y = pd.DataFrame({k: yr(r) for k, (r, e) in R.items()}).loc[2013:2026]
Y["VNI"] = yr(idx.pct_change().fillna(0)).loc[2013:2026]
print(Y.round(1).to_string())
for k in ["V1_20tuan", "V2_RS", "V3_ca_hai"]:
    d = Y[k] - Y.S0
    print(k, "thang S0", (d > 0).sum(), "/14, trung vi chenh", round(d.median(), 1),
          {p: cg(R[k][0], a, b) for p, a, b in [("13-19", "2013-01-01", "2019-12-31"), ("20-26", "2020-01-01", "2026-12-31"), ("13-26", "2013-01-01", "2026-12-31")]})
print("S0", {p: cg(R["S0"][0], a, b) for p, a, b in [("13-19", "2013-01-01", "2019-12-31"), ("20-26", "2020-01-01", "2026-12-31"), ("13-26", "2013-01-01", "2026-12-31")]})
print("von dung TB %:", {k: round(e.mean()*100) for k, (r, e) in R.items()})
Y.to_csv("lai_nam_20w_rs.csv")
