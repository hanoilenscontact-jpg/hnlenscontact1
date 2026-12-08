"""
PHEP THU 5 (ghi truoc khi chay, 03/12/2026): cho them 1-2 nen xac nhan roi moi vao lenh.
Bo lenh: phep thu 2 (t2_rows) va phep thu 3 ban sua (t3b_rows). Ngay tin hieu goc = s.
Nen xac nhan them = nen tang (C > O) VA dong cua cao hon phien truoc (C > C[-1]).
  W0: vao nhu cu (mo cua phien s+1)
  W1: phien s+1 la nen xac nhan -> mua mo cua phien s+2; khong dat thi BO lenh
  W2: ca s+1 va s+2 deu la nen xac nhan -> mua mo cua phien s+3; khong dat thi BO
Khong mua neu mo cua sat tran (+6,8%). Giu 15 phien, phi 0,3%. So voi nen = moi ma trong ro mua cung ngay.
Them: voi cac lenh qua duoc W1/W2, so luon ket qua neu van vao o ngay goc (de biet cho them co giup
hay chi la loc bot lenh). Thoat theo video: cat lo giu nguyen, khang cu tinh lai theo gia mua moi, R:R>=2.
"""
import sys; sys.path.insert(0, "/home/claude/rr")
import numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
import test1_rr as t1
from test2_retest import exit_video
Oa, Ca, n, COST = t1.Oa, t1.Ca, t1.n, t1.COST
r15 = (t1.C.ffill().shift(-16)/t1.O.shift(-1)-1-COST).where(t1.U & t1.gapok)
bm = r15.mean(axis=1).values
per = lambda y: "2013-17" if y <= 2017 else ("2019-22" if y <= 2022 else "2023-26")
pf = lambda r: r[r > 0].sum()/-r[r < 0].sum()

def hold(t, j):
    if t+16 >= n: return np.nan
    e = Oa[t+1, j]
    if np.isnan(e) or e >= Ca[t, j]*1.068: return np.nan
    return pd.Series(Ca[t+1:t+17, j]).ffill().iloc[-1]/e-1-COST

def conf(i, j):
    return Ca[i, j] > Oa[i, j] and Ca[i, j] > Ca[i-1, j]

def tstat(x, d):
    m = pd.Series(x.values, index=d.values).groupby(lambda q: q.to_period("M")).mean()
    return m.mean()/m.std()*np.sqrt(len(m))

for nm, p in [("PHA KHANG CU ROI TEST LAI", "t2_rows.pkl"), ("TRENDLINE PULLBACK (ban sua)", "t3b_rows.pkl")]:
    S = pd.read_pickle(p)[["t", "j", "stop", "ngay", "nam"]].copy(); S = S[S.t+20 < n]
    rows = []
    for w in (0, 1, 2):
        ok = np.array([all(conf(t+k, j) for k in range(1, w+1)) for t, j in zip(S.t, S.j)])
        X = S[ok].copy(); X["te"] = X.t+w                       # ngay chot tin hieu moi
        X["r"] = [hold(t, j) for t, j in zip(X.te, X.j)]
        X["r_goc"] = [hold(t, j) for t, j in zip(X.t, X.j)]     # cung lenh nhung vao o ngay goc
        X["bm"] = bm[X.te.values]; X = X.dropna(subset=["r", "r_goc"])
        X["gd"] = X.nam.map(per)
        for g, y in list(X.groupby("gd"))+[("TAT CA", X)]:
            rows.append(dict(cach=f"W{w}", gd=g, lenh=len(y), lai=y.r.mean()*100, PF=pf(y.r), thang=(y.r > 0).mean()*100,
                             hon_nen=(y.r-y.bm).mean()*100, t=tstat(y.r-y.bm, y.ngay),
                             neu_vao_ngay_goc=y.r_goc.mean()*100))
        if w:
            V = pd.DataFrame([exit_video(t, j, st) for t, j, st in zip(X.te, X.j, X.stop)])
            v = V[V.r.notna()]
            print(f"{nm} W{w} thoat theo video: giu {len(v)} lenh, lai/lenh {v.r.mean()*100:.2f}%, PF {pf(v.r):.2f}, thang {(v.r>0).mean()*100:.0f}%")
    pd.set_option("display.width", 200)
    print(f"\n== {nm} (giu 15 phien)\n" + pd.DataFrame(rows).round(2).to_string(index=False) + "\n")
