"""
PHEP THU 7 (ghi truoc khi chay, 03/12/2026): Khong cham (NT) co bi overfit khong?
Dinh nghia (theo note Hermes 26/11): gia thap nhat hom nay > dong cua hom qua; RSI Wilder 14 > 70;
  tang trong ngay < +6,5%; GTGD TB 20 phien >= 10 ty; >= 60 phien du lieu.
  "Em": 15 phien truoc ngay tin hieu khong phien nao giam qua 2% (tinh den het hom qua).
  Xep hang theo VR, toi da 3 ma/ngay, cooldown 15 ngay lich. Mua ATC ngay tin hieu, ban ATC phien t+15. Phi 0,3%.
NT duoc thiet ke tren 2019-2026 -> 2013-17 la giai doan ngoai thiet ke. Nam khoa 2016/2018/2024 bo.
Ro: (a) HOSE nhu V5; (b) ca 3 san. Nen = moi ma trong ro mua ATC cung ngay, giu 15 phien.
"""
import sys; sys.path.insert(0, "/home/claude/rr")
import numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
import test1_rr as t1
from test6_tstat import tm
C, H, L, P, ex, cal = t1.C, t1.H, t1.L, t1.P, t1.ex, t1.cal
R1 = C.pct_change(fill_method=None)
val20 = P["value"].rolling(20, min_periods=20).mean()
nobs = C.notna().cumsum()
em = (R1.shift(1).rolling(15).min() > -0.02)
V = P["value"]/C; VR = V/V.rolling(20).mean()
r15 = C.ffill().shift(-15)/C-1-t1.COST
per = lambda y: "2013-17" if y <= 2017 else ("2019-22" if y <= 2022 else "2023-26")
HELD = (2016, 2018, 2024)

def pick(cand):
    st = cand.stack(); st = st[st].reset_index(); st.columns = ["ngay", "ma", "x"]
    st["vr"] = VR.stack().reindex(pd.MultiIndex.from_arrays([st.ngay, st.ma])).values
    st = st.sort_values(["ngay", "vr"], ascending=[True, False]); out, last = [], {}
    for d, g in st.groupby("ngay"):
        m = 0
        for _, x in g.iterrows():
            if m >= 3: break
            if x.ma in last and (d-last[x.ma]).days < 15: continue
            last[x.ma] = d; m += 1; out.append((d, x.ma))
    return pd.DataFrame(out, columns=["ngay", "ma"])

rows = []
for san, mask in [("HOSE", ex.eq("HOSE")), ("3 san", ex.isin(["HOSE", "HNX", "UPCOM"]))]:
    U = (val20 >= 10e9) & (nobs >= 60) & C.notna() & r15.notna() & mask.reindex(C.columns).values
    bm = r15.where(U).mean(axis=1)
    base = (L > C.shift(1)) & (t1.RSI > 70) & (C/C.shift(1)-1 < 0.065) & U
    for nm, cand in [("NT khong em", base), ("NT + em", base & em)]:
        tr = pick(cand); tr["nam"] = tr.ngay.dt.year
        tr = tr[~tr.nam.isin(HELD) & (tr.ngay >= "2013-01-01")]
        kk = pd.MultiIndex.from_arrays([tr.ngay, tr.ma])
        tr["r"] = r15.stack().reindex(kk).values; tr["bm"] = bm.reindex(tr.ngay).values
        tr = tr.dropna(subset=["r"]); tr["x"] = tr.r-tr.bm; tr["gd"] = tr.nam.map(per)
        for g, y in list(tr.groupby("gd"))+[("TAT CA", tr)]:
            tx, mth = tm(y.x, y.ngay)
            rows.append(dict(ro=san, he=nm, gd=g, lenh=len(y), lai_lenh=y.r.mean()*100, nen=y.bm.mean()*100,
                             hon_nen=y.x.mean()*100, t_hon_nen=tx, thang=(y.r > 0).mean()*100))
pd.set_option("display.width", 200)
print(pd.DataFrame(rows).round(2).to_string(index=False))
