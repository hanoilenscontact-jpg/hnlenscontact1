"""Dung chung cho huong 1 va huong 2 (04/12/2026). Nap Ban 4 goc tu code tren repo."""
import sys; sys.path.insert(0, "/home/claude/rr")
import runpy, io, contextlib, numpy as np, pandas as pd
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path("/home/claude/rr/test8_full.py")
t1 = g["t1"]; C, H, L, O = t1.C, t1.H, t1.L, t1.O
cal, n, COST = t1.cal, t1.n, t1.COST
Ca, Oa = C.ffill().values, t1.Oa
Craw = C.values
pos, col = t1.pos, t1.col
pct = C/H.rolling(250, min_periods=200).max()
VR = t1.VR; clv = (C-L)/(H-L); ma = lambda k: C.rolling(k).mean()
base = (clv >= .65)&(clv <= .85)&(C > C.shift(1))&(ma(5) > ma(20))&(t1.sc >= 2)&t1.U&t1.VNIup&t1.gapok
B4 = base&(VR >= 1.0)&(pct >= .88)
YRS = list(range(2013, 2027))
vni = t1.idx["close"].resample("YE").last().pct_change(); vni.index = vni.index.year

def trades(picks):
    """Lenh Ban 4 theo dung quy uoc lst(): mua mo cua t+1, ban dong cua t+16."""
    d = g["lst"](picks, "ATO")
    d["nen"] = g["nen_ato"].reindex(d.ngay).values; d["x"] = d.r - d.nen
    d["px"] = [Ca[int(r.ri), int(r.j)] for r in d.itertuples()]   # gia ban
    return d.reset_index(drop=True)

def account(d, addons=None):
    """Chep logic account() cua test8_full; them phan mua them (addons) 5% von, khong tinh vao gioi han 10 lenh.
    d: cot vi, ri, j, gv, px (gia ban). addons: dict chi so lenh -> (ngay mua them a, gia mua them ga)."""
    ev = {}
    for k, x in enumerate(d.itertuples()): ev.setdefault(int(x.vi), []).append((k, x))
    adds = {}
    if addons:
        for k, (a, ga) in addons.items(): adds.setdefault(int(a), []).append((k, ga))
    eq = np.ones(n); cash = 1.0; op = []; opened = set(); n_add = 0
    for i in range(n):
        keep = []
        for p in op:
            if i == p["ri"]: cash += p["amt"]*(p["px"]/p["gv"]-COST)   # = amt*(1+r), r = px/gv-1-phi
            else: keep.append(p)
        op = keep
        for k, x in ev.get(i, []):
            if sum(1 for p in op if not p["add"]) >= 10: continue
            tot = cash+sum(p["amt"]*Ca[i-1, p["j"]]/p["gv"] for p in op); amt = min(0.1*tot, cash)
            op.append(dict(amt=amt, j=int(x.j), gv=x.gv, ri=int(x.ri), px=x.px, add=False, k=k)); cash -= amt; opened.add(k)
        for k, ga in adds.get(i, []):
            if k not in opened: continue
            par = d.iloc[k]
            if i >= par.ri: continue
            tot = cash+sum(p["amt"]*Ca[i-1, p["j"]]/p["gv"] for p in op); amt = min(0.05*tot, cash)
            if amt <= 0: continue
            op.append(dict(amt=amt, j=int(par.j), gv=ga, ri=int(par.ri), px=par.px, add=True, k=k)); cash -= amt; n_add += 1
        eq[i] = cash+sum(p["amt"]*Ca[i, p["j"]]/p["gv"] for p in op if i < p["ri"])
    s = pd.Series(eq, index=cal)
    y = s.resample("YE").last().pct_change(); y.index = y.index.year
    dd = s.groupby(s.index.year).apply(lambda z: (z/z.cummax()-1).min())
    return y.reindex(YRS)*100, dd.reindex(YRS)*100, n_add

def year_stats(d, rcol="r"):
    gr = d.groupby("nam")[rcol]
    return pd.DataFrame({"lenh": gr.size(), "lai_tb": gr.mean()*100, "lai_tv": gr.median()*100,
                         "thang": gr.apply(lambda r: (r > 0).mean()*100)}).reindex(YRS)

def criteria(y, y0, dd, dd0):
    diff = y - y0
    h1 = int((diff[[a for a in YRS if a <= 2019]] >= -1e-9).sum()); h2 = int((diff[[a for a in YRS if a >= 2020]] >= -1e-9).sum())
    tot = int((diff >= -1e-9).sum())
    c = {"nam_tot_hon": f"{tot}/14", "nua1": f"{h1}/7", "nua2": f"{h2}/7", "tv_chenh": round(float(diff.median()), 2),
         "sut_te_nhat": round(float(dd.min()), 1), "sut_te_nhat_B4": round(float(dd0.min()), 1)}
    c["DAT"] = bool(tot >= 9 and h1 >= 4 and h2 >= 4 and diff.median() > 0 and dd.min() >= dd0.min()-5)
    return c
