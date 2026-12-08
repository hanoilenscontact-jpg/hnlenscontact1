"""
Bang chung 4 chien luoc, cung cach do (03/12/2026).
  V5      : V5-A2 dung lai, mua ATO phien sau, giu 15 phien
  V6      : V5 + em (15 phien truoc khong phien nao giam qua 2%)
  NT      : Khong cham + em, mua ATC ngay tin hieu, giu 15 phien, GTGD >= 10 ty
  V6+NT   : gop lenh V6 va NT vao 1 tai khoan
Ro: HOSE, gom ca ma da huy. Phi 0,3%. Bo nam khoa 2016/2018/2024.
Tai khoan: von 1, moi lenh 10% von, toi da 10 lenh cung luc, tien mat lai 0.
"Hon ro chia deu" = lai lenh tru lai TB moi ma HOSE (>=3 ty) mua cung ngay, giu cung 15 phien.
"""
import sys; sys.path.insert(0, "/home/claude/rr")
import runpy, io, contextlib, numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
import test1_rr as t1
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path("/home/claude/rr/test7_khongcham.py")
C, O, n, cal, COST = t1.C, t1.O, t1.n, t1.cal, t1.COST
Ca, Oa = C.ffill().values, t1.Oa
pos, col = t1.pos, t1.col
HELD = (2016, 2018, 2024)
R1 = C.pct_change(fill_method=None); em = (R1.shift(1).rolling(15).min() > -0.02)

def lst(tr, kieu):
    out = []
    for _, x in tr.iterrows():
        t, j = pos[x.ngay], col[x.ma]
        if kieu == "ATO": vi, gv, ri = t+1, Oa[t+1, j], t+16
        else: vi, gv, ri = t, Ca[t, j], t+15
        if ri >= n or np.isnan(gv): continue
        out.append(dict(ngay=x.ngay, ma=x.ma, vi=vi, ri=ri, j=j, gv=gv, r=Ca[ri, j]/gv-1-COST))
    d = pd.DataFrame(out); d["nam"] = d.ngay.dt.year
    return d[~d.nam.isin(HELD) & (d.nam >= 2013)]

# nen: moi ma HOSE >=3 ty, cung kieu vao
U3 = t1.U & t1.gapok
nen_ato = (C.ffill().shift(-16)/O.shift(-1)-1-COST).where(U3).mean(axis=1)
nen_atc = (C.ffill().shift(-15)/C-1-COST).where(U3).mean(axis=1)

v5 = lst(t1.pick(t1.cand), "ATO"); v6 = lst(t1.pick(t1.cand & em), "ATO")
U10 = (g["val20"] >= 10e9) & (g["nobs"] >= 60) & C.notna() & g["r15"].notna() & t1.ex.eq("HOSE").reindex(C.columns).values
nt_c = (t1.L > C.shift(1)) & (t1.RSI > 70) & (C/C.shift(1)-1 < 0.065) & U10 & g["em"]
nt = lst(g["pick"](nt_c), "ATC")
for d, nb in [(v5, nen_ato), (v6, nen_ato), (nt, nen_atc)]: d["nen"] = nb.reindex(d.ngay).values
gop = pd.concat([v6, nt]).sort_values(["vi"]).reset_index(drop=True)

def account(d):
    ev = {}
    for _, x in d.iterrows(): ev.setdefault(int(x.vi), []).append(x)
    eq = np.ones(n); cash = 1.0; op = []
    for i in range(n):
        keep = []
        for p in op:
            if i == p["ri"]: cash += p["amt"]*(1+p["r"])
            else: keep.append(p)
        op = keep
        for x in ev.get(i, []):
            if len(op) >= 10: continue
            tot = cash+sum(p["amt"]*Ca[i-1, p["j"]]/p["gv"] for p in op); amt = min(0.1*tot, cash)
            op.append(dict(amt=amt, j=int(x.j), gv=x.gv, ri=int(x.ri), r=x.r)); cash -= amt
        eq[i] = cash+sum(p["amt"]*Ca[i, p["j"]]/p["gv"] for p in op if i < p["ri"])
    s = pd.Series(eq, index=cal)
    y = s.resample("YE").last(); y = y.pct_change(); y.index = y.index.year
    dd = s.groupby(s.index.year).apply(lambda z: (z/z.cummax()-1).min())
    return y, dd

yrs = [y for y in range(2013, 2027) if y not in HELD]
vni = t1.idx["close"].resample("YE").last().pct_change(); vni.index = vni.index.year
res = {}
for nm, d in [("V5", v5), ("V6", v6), ("NT", nt), ("V6+NT", gop)]:
    ay, dd = account(d); g_ = d.groupby("nam")
    res[nm] = pd.DataFrame({"lenh": g_.size(), "lai_lenh": g_.r.mean()*100, "thang": g_.r.apply(lambda r: (r > 0).mean()*100),
                            "hon_ro": (g_.r.mean()-g_.nen.mean())*100, "tk_nam": ay*100, "sut_trong_nam": dd*100}).reindex(yrs)
    t_ = d.copy(); t_["x"] = t_.r-t_.nen
    pre = t_[t_.nam <= 2017]; post = t_[t_.nam >= 2019]
    res[nm].attrs = dict(lenh=len(d), lai=d.r.mean()*100, thang=(d.r > 0).mean()*100,
                         pre=(len(pre), pre.r.mean()*100, pre.x.mean()*100), post=(len(post), post.r.mean()*100, post.x.mean()*100))
pd.to_pickle((res, vni.reindex(yrs)*100), "bang_chung.pkl")
for nm, T in res.items():
    print("\n==", nm, T.attrs); print(T.round(1).to_string())
print("\nVNI:", (vni.reindex(yrs)*100).round(1).to_dict())
