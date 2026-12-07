"""Top 20 gan dinh 52 tuan (S0, du dieu kien, VNI>=MA40): bao nhieu ma co RS20<=0, va lai 4 tuan sau."""
import io, contextlib, os
src = open("s0_20w_rs.py").read().split("\nR = {}")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
F = C.shift(-4) / C - 1
rows = []
for t in C.index:
    if not ok40.loc[t]: continue
    s = sc52.loc[t][elig.loc[t]].dropna()
    if len(s) < 40: continue
    for x in s.nlargest(20).index:
        rows.append((t.year, x, bool(RSok.loc[t].get(x, False)), F.at[t, x]))
D = pd.DataFrame(rows, columns=["nam", "ma", "rs_manh", "f4"]).dropna()
g = D.groupby(["nam", "rs_manh"]).f4.agg(n="size", tb=lambda x: x.mean()*100, tv=lambda x: x.median()*100, thang=lambda x: (x > 0).mean()*100).round(1).unstack()
g["pct_yeu"] = (D.groupby("nam").rs_manh.apply(lambda x: (~x).mean()*100)).round(0)
print(g.to_string())
a = D.groupby("rs_manh").f4.agg(n="size", tb=lambda x: x.mean()*100, tv=lambda x: x.median()*100, thang=lambda x: (x > 0).mean()*100).round(2)
print(a)
