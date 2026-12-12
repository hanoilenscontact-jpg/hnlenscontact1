# Do anh huong cua viec trang chi giu du lieu tu 2012 va lam tron gia 0,01 dong: so trendline (Python) tren du lieu goc day du vs du lieu cua trang
import sys, numpy as np, pandas as pd
sys.path.insert(0, "/home/claude/s0"); import factor_lab as fl
exec(open("tl_ref.py").read().split("def segs_out")[0])
def seg_dates(d, segs): ix = d.index; return {(str(ix[g["a"]].date()), str(ix[g["b"]].date()), str(ix[g["c"]].date()), str(ix[g["start"]].date()), None if g["end"] is None else str(ix[g["end"]].date())) for g in segs}
YR = {}
tot = {"ngay": [0, 0, 0], "tuan": [0, 0, 0]}; ex = []
for s, d in stocks():
    unit = None; g = fl.load("/home/claude/data_gop/stocks_long/" + s + ".csv"); unit = 1000 if g.close.max() < 1000 else 1; g = g[["high", "low", "close"]] * unit
    for kh, dd, gg, args in (("ngay", d, g, (0.02, 2, 2, 20, 120)), ("tuan", d.resample("W-FRI").agg({"high": "max", "low": "min", "close": "last"}).dropna(), g.resample("W-FRI").agg({"high": "max", "low": "min", "close": "last"}).dropna(), (0.03, 1, 2, 10, 52))):
        A = seg_dates(dd, support_v2(np.log(dd.low.values), np.log(dd.close.values), args[0], args[1], args[2], min_span=args[3], stale=args[4])[3])
        B = seg_dates(gg, support_v2(np.log(gg.low.values), np.log(gg.close.values), args[0], args[1], args[2], min_span=args[3], stale=args[4])[3])
        A = {x for x in A if x[3] >= "2013-07-01"}; B = {x for x in B if x[3] >= "2013-07-01"}
        tot[kh][0] += len(B); tot[kh][1] += len(A ^ B); tot[kh][2] += (len(A ^ B) > 0)
        for x in A ^ B: YR[(kh, x[3][:4])] = YR.get((kh, x[3][:4]), 0) + 1
        if A ^ B and len(ex) < 6: ex.append((s, kh, sorted(A - B)[:1], sorted(B - A)[:1]))
for kh, (n, dif, nm) in tot.items(): print(kh, "doan tu 7/2013 (du lieu goc):", n, "| doan khac nhau:", dif, "| so ma co khac:", nm)
print(ex)
print(sorted(YR.items()))
