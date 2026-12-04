"""Ban 4 + ne tin xau (LUAT_CHOT_TRUOC_Ban4_ne_tin_xau.md, 04/12/2026)."""
import sys; sys.path.insert(0, "/home/claude/rr")
import runpy, io, contextlib, numpy as np, pandas as pd
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path("/home/claude/rr/test8_full.py")
t1 = g["t1"]; C, H, L = t1.C, t1.H, t1.L
DATA = "/home/claude/repo/data"

# ---- su kien tin xau: chep nguyen C1b (run_c1b.py dong 13-42), khong cat 2022 ----
d = pd.read_csv(f"{DATA}/financials/bctc_quy.csv")
d["qi"] = d.ky.str[:4].astype(int)*4 + d.ky.str[-1].astype(int) - 1
qe = pd.to_datetime(d.ky.str[:4] + "-" + (d.ky.str[-1].astype(int)*3).astype(str) + "-01") + pd.offsets.MonthEnd(0)
dt_ = pd.to_datetime(d.ngay_tao, errors="coerce").fillna(pd.to_datetime(d.ngay_cong_bo, errors="coerce"))
d["ngay"] = dt_.where((dt_ - qe).dt.days >= 10)
d["eps"] = d.loi_nhuan_sau_thue
FY = set(pd.read_csv(f"{DATA}/financials/nam_tai_chinh_khac.csv").ma)
b = pd.read_csv(f"{DATA}/financials/bctc_quy_truoc2018.csv")
b["qi"] = b.ky.str[:4].astype(int)*4 + b.ky.str[-1].astype(int) - 1
b["eps"] = b.loi_nhuan_sau_thue*1000
HIST = {m: dict(zip(gg.qi, gg.eps)) for m, gg in b.groupby("ma")}
d = d[~d.ma.isin(FY)]
ev = []
for m, gg in d.groupby("ma"):
    e = dict(HIST.get(m, {})); e.update(dict(zip(gg.qi, gg.eps))); nd = dict(zip(gg.qi, gg.ngay))
    for q in gg.qi:
        diffs = np.array([e.get(k, np.nan) - e.get(k-4, np.nan) for k in range(q-8, q)])
        cur = e.get(q, np.nan) - e.get(q-4, np.nan)
        if np.isfinite(diffs).all() and np.isfinite(cur) and pd.notna(nd[q]):
            sd = diffs.std(ddof=1)
            if sd > 0: ev.append((m, q, nd[q], cur/sd))
ev = pd.DataFrame(ev, columns=["ma", "qi", "ngay", "sue"])
thr1 = ev.groupby("qi").sue.quantile(0.1)
ev["cut_lo"] = ev.qi.map(lambda q: thr1.get(q-1, np.nan))
bad = ev[ev.sue <= ev.cut_lo]
print("su kien:", len(ev), "tin xau:", len(bad), "nam:", bad.ngay.dt.year.value_counts().sort_index().to_dict())

# ---- co "co tin xau trong 60 phien gan nhat, tinh ca ngay t" ----
cal = C.index
B = pd.DataFrame(0.0, index=cal, columns=C.columns)
for x in bad.itertuples():
    if x.ma not in B.columns: continue
    p = cal.searchsorted(x.ngay)          # phien dau tien >= ngay cong bo
    if p < len(cal): B.iat[p, B.columns.get_loc(x.ma)] = 1.0
BADW = B.rolling(60, min_periods=1).max() > 0

pct = C/H.rolling(250, min_periods=200).max()
VR = t1.VR; clv = (C-L)/(H-L); ma = lambda k: C.rolling(k).mean()
base = (clv >= .65)&(clv <= .85)&(C > C.shift(1))&(ma(5) > ma(20))&(t1.sc >= 2)&t1.U&t1.VNIup&t1.gapok
b4 = base&(VR >= 1.0)&(pct >= .88)

def run(cand):
    x = g["lst"](t1.pick(cand), "ATO"); x["nen"] = g["nen_ato"].reindex(x.ngay).values; x["x"] = x.r - x.nen
    ay, dd = g["account"](x); return x, ay, dd

A, ayA, ddA = run(b4)
Bn, ayB, ddB = run(b4 & ~BADW)
A["dinh_tin_xau"] = [bool(BADW.at[r.ngay, r.ma]) for r in A.itertuples()]
yrs = range(2018, 2027)
def tab(x, ay, dd):
    gr = x.groupby("nam")
    return pd.DataFrame({"lenh": gr.size(), "lai_lenh": gr.r.mean()*100, "thang": gr.r.apply(lambda r: (r > 0).mean()*100),
                         "hon_ro": gr.x.mean()*100, "tk_nam": ay*100, "sut": dd*100}).reindex(yrs)
TA, TB = tab(A, ayA, ddA), tab(Bn, ayB, ddB)
bl = A[A.dinh_tin_xau].groupby("nam"); kl = A[~A.dinh_tin_xau].groupby("nam")
TL = pd.DataFrame({"lenh_bi_loc": bl.size(), "lai_lenh_bi_loc": bl.r.mean()*100, "hon_ro_bi_loc": bl.x.mean()*100,
                   "hon_ro_con_lai": kl.x.mean()*100}).reindex(yrs)
vni = t1.idx["close"].resample("YE").last().pct_change(); vni.index = vni.index.year
out = pd.concat({"Ban4": TA, "Ban4_ne": TB, "lenh_bi_loc": TL}, axis=1); out["VNI"] = (vni*100).reindex(yrs)
pd.set_option("display.width", 250)
print(out.round(2).to_string())
diff = TB.tk_nam - TA.tk_nam
print("\nnam Ban4_ne >= Ban4:", int((diff >= -1e-9).sum()), "/ 9 ; trung vi chenh:", round(diff.median(), 2))
v = TL.dropna(subset=["hon_ro_bi_loc"])
print("nam co lenh bi loc:", len(v), "; nam bi loc kem hon con lai:", int((v.hon_ro_bi_loc < v.hon_ro_con_lai).sum()),
      "; tong lenh bi loc 2018-26:", int(TL.lenh_bi_loc.sum()))
print("2013-2017 (chua co du lieu tin, hai ban giong nhau):", int(A[A.nam < 2018].shape[0]), int(Bn[Bn.nam < 2018].shape[0]))
out.to_csv("t17_tung_nam.csv"); A.to_csv("t17_lenh_ban4.csv", index=False); Bn.to_csv("t17_lenh_ban4_ne.csv", index=False)
