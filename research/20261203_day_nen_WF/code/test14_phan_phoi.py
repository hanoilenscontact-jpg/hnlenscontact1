import sys; sys.path.insert(0, "/home/claude/rr")
import runpy, io, contextlib, numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path("/home/claude/rr/test8_full.py")
from test6_tstat import tm
t1 = g["t1"]; C, H, L, O = t1.C, t1.H, t1.L, t1.O
pct = C / H.rolling(250, min_periods=200).max()
VR = t1.VR; clv = (C - L) / (H - L); ma = lambda k: C.rolling(k).mean()
base = (clv >= .65) & (clv <= .85) & (C > C.shift(1)) & (ma(5) > ma(20)) & (t1.sc >= 2) & t1.U & t1.VNIup & t1.gapok
cand = base & (VR >= 1.0) & (pct >= .88)
d = g["lst"](t1.pick(cand), "ATO"); d["nen"] = g["nen_ato"].reindex(d.ngay).values; d["x"] = d.r - d.nen
print("Ban 4 lenh:", len(d))
Ha, La, Ca, Oa = H.values, L.values, C.ffill().values, O.values
VRa = VR.values; HI250 = H.rolling(250, min_periods=200).max().values
Cp = C.shift(1).values
pos = t1.pos; n = t1.n; COST = t1.COST

def nhip(t, j):
    n1 = False; n2 = False
    for k in range(t - 3, t - 41, -1):          # nến hưng phấn gần nhất
        h, l, c, pc = Ha[k, j], La[k, j], Ca[k, j], Cp[k, j]
        if np.isnan(h) or np.isnan(pc) or h <= l: continue
        if VRa[k, j] >= 2.5 and c / pc - 1 >= 0.03 and (h - max(c, Oa[k, j])) / (h - l) >= 0.3 and h >= 0.95 * HI250[k, j]:
            n1 = True; lid = h
            hh = Ha[k + 1:t + 1, j]; cc = Ca[k + 1:t + 1, j]
            if np.nanmax(hh) <= lid:
                touch = ((hh >= 0.97 * lid) & (cc < 0.97 * lid)).sum()
                n2 = touch >= 2
            break
    return n1, n2

f = np.array([nhip(pos[x.ngay], x.j) for x in d.itertuples()])
d["n1"], d["n2"] = f[:, 0], f[:, 1]

def compare(mask, lab):
    out = []
    for nm, z in [("2013-26", d), ("2013-19", d[d.nam <= 2019]), ("2020-26", d[d.nam >= 2020])]:
        m = mask.loc[z.index]; a, b = z[m], z[~m]
        diff = a.x.values.mean() - b.x.values.mean() if len(a) else np.nan
        # t: chênh theo tháng (bỏ - giữ)
        ma_ = a.groupby(a.ngay.dt.to_period("M")).x.mean(); mb = b.groupby(b.ngay.dt.to_period("M")).x.mean()
        dd = (ma_ - mb).dropna(); tt = dd.mean() / dd.std() * np.sqrt(len(dd)) if len(dd) > 3 else np.nan
        out.append((lab, nm, len(a), a.r.mean() * 100, a.x.mean() * 100, len(b), b.r.mean() * 100, b.x.mean() * 100, tt))
    return out

R = compare(d.n1, "L1 bo neu nhip 1") + compare(d.n1 & d.n2, "L2 bo neu nhip 1+2")
pd.set_option("display.width", 250)
print(pd.DataFrame(R, columns=["loc", "gd", "lenh_bo", "lai_bo", "hr_bo", "lenh_giu", "lai_giu", "hr_giu", "t_bo_vs_giu"]).round(2).to_string(index=False))

def yearly(dd):
    ay, _ = g["account"](dd); return ay.reindex(range(2013, 2027)).fillna(0)
cg = lambda s: ((1 + s).prod() ** (1 / len(s)) - 1) * 100
ACC = {"Ban 4 goc": yearly(d), "L1": yearly(d[~d.n1]), "L2": yearly(d[~(d.n1 & d.n2)])}

# ---- Thử 2: thoát sớm ----
def early(x, rule):
    t = pos[x.ngay]; j = x.j; e = t + 1
    lid = np.nanmax(Ha[t - 19:t + 1, j]); flo = np.nanmin(La[t - 19:t + 1, j]); hmax = lid
    for i in range(e, x.ri):
        h, c = Ha[i, j], Ca[i, j]
        if np.isnan(h): continue
        f1 = (h > hmax) and (h > lid) and (c < lid)
        f2 = c < flo
        hmax = max(hmax, h)
        if (rule in ("T1", "T3") and f1) or (rule in ("T2", "T3") and f2):
            k = i + 1
            if i + 1 >= n: return None
            px = Oa[k, j] if not np.isnan(Oa[k, j]) else Ca[k, j]
            return k, px / x.gv - 1 - COST, "som"
    return x.ri, x.r, "het_han"

nen_any = (C.ffill().values)
U3 = (t1.U & t1.gapok).values
def basket(t, e, k):
    m = U3[t] & ~np.isnan(Oa[e])
    return np.nanmean(nen_any[k, m] / Oa[e, m] - 1 - COST)

E = {}
for rule in ("T1", "T2", "T3"):
    rows = []
    for x in d.itertuples():
        o = early(x, rule)
        if o is None: continue
        k, r, why = o
        bk = x.nen if why == "het_han" else basket(pos[x.ngay], x.vi, k)
        rows.append(dict(ngay=x.ngay, ma=x.ma, vi=x.vi, ri=k, j=x.j, gv=x.gv, r=r, nam=x.nam, x=r - bk, why=why))
    z = pd.DataFrame(rows); E[rule] = z; ACC[rule] = yearly(z)
    print(rule, "so lenh thoat som:", (z.why == "som").sum(), "/", len(z), "lai TB", round(z.r.mean() * 100, 2), "hon ro", round(z.x.mean() * 100, 2),
          "| 13-19", round(z[z.nam <= 2019].x.mean() * 100, 2), "20-26", round(z[z.nam >= 2020].x.mean() * 100, 2))
A = pd.DataFrame(ACC) * 100
vni = pd.read_pickle("bang_chung_full.pkl")[1]; A["VNI"] = vni
print(A.round(1).to_string())
for c in ACC: print(c, "2013-26 %.1f  2013-19 %.1f  2020-26 %.1f" % (cg(A[c].loc[2013:2026] / 100), cg(A[c].loc[2013:2019] / 100), cg(A[c].loc[2020:2026] / 100)))
pd.to_pickle((d, R, A, E), "t14.pkl")
