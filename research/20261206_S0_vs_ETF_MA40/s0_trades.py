"""Danh sach lenh S0 (du lieu moi): vao mo cua phien dau sau tuan ma xuat hien, ra mo cua phien dau sau tuan ma bien mat."""
import io, contextlib, os
src = open("s0_20w_rs.py").read().split("\nR = {}")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np, pandas as pd
T = tg2(sc52, None)
wl = list(C.index)
def nxt(t):  # phien dau sau ngay t
    k = days.searchsorted(t, side="right"); return days[k] if k < len(days) else None
Oc = O; Cc = Cl.ffill(); vni = idx.reindex(days).ffill()
rows = []; cur = {}
for i, t in enumerate(wl):
    s = T[t]
    for x in list(cur):
        if x not in s:
            rows.append((x, cur.pop(x), t))
    for x in s:
        if x not in cur: cur[x] = t
for x, a in cur.items(): rows.append((x, a, None))
out = []
for x, a, b in rows:
    d1 = nxt(a); d2 = nxt(b) if b is not None else days[-1]
    if d1 is None or d2 is None: continue
    p1 = Oc.at[d1, x] if pd.notna(Oc.at[d1, x]) else Cc.at[d1, x]
    p2 = (Oc.at[d2, x] if b is not None and pd.notna(Oc.at[d2, x]) else Cc.loc[:d2, x].dropna().iloc[-1])
    seg = Cc.loc[d1:d2, x]
    out.append(dict(ma=x, vao=d1, ra=d2, r=p2/p1-1-0.004, vni=vni[d2]/vni[d1]-1,
                    min_trong_lenh=seg.min()/p1-1, tuan=(d2-d1).days//7, mo=b is None))
D = pd.DataFrame(out); D["nam"] = D.vao.dt.year; D["vuot_vni"] = D.r - D.vni
D.to_csv("s0_lenh.csv", index=False)
print(len(D), "lenh;", "lai TB %.2f%%, trung vi %.2f%%" % (D.r.mean()*100, D.r.median()*100))
print(pd.cut(D.r, [-1, -.3, -.2, -.15, -.1, 0, .1, .3, 10]).value_counts().sort_index().to_string())
