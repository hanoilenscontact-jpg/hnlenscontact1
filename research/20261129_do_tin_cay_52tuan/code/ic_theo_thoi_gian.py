"""Mo ta: suc du bao cua Gan dinh 52 tuan (IC = tuong quan thu hang voi lai 20 phien toi) theo nam va theo nhom thanh khoan, 2012-2026.
Dau hieu 'dong nguoi dung': IC giam dan theo thoi gian, nhat la o nhom co phieu nho."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "20261129_ssrn_dot2", "code"))
import numpy as np, pandas as pd
from scipy.stats import linregress
import common2 as C, signals2 as G2
M, c = C.market()
sc = G2.SIGNALS["High52"](c)
fwd = pd.DataFrame(M.Cf).shift(-20).values / M.Cf - 1
rows = []
for t in c.ME:
    if M.days[t].year < 2012 or t + 20 >= len(M.days): continue
    e = M.elig[t] & np.isfinite(sc[t]) & np.isfinite(fwd[t])
    if e.sum() < 60: continue
    liq = M.liq20[t, e]; q = pd.qcut(pd.Series(liq).rank(method="first"), 3, labels=["nho", "vua", "lon"])
    s = pd.Series(sc[t, e]).rank(); f = pd.Series(fwd[t, e]).rank()
    r = dict(ngay=M.days[t], nam=M.days[t].year, IC=np.corrcoef(s, f)[0, 1], so_ma=int(e.sum()))
    for g in ["nho", "vua", "lon"]:
        m = (q == g).values
        r["IC_" + g] = pd.Series(sc[t, e][m]).rank().corr(pd.Series(fwd[t, e][m]).rank())
    rows.append(r)
D = pd.DataFrame(rows)
Y = D.groupby("nam")[["IC", "IC_nho", "IC_vua", "IC_lon", "so_ma"]].mean()
print("IC TB THEO NAM (Gan dinh 52 tuan vs lai 20 phien toi):"); print(Y.round(3).to_string())
for col in ["IC", "IC_nho", "IC_vua", "IC_lon"]:
    lr = linregress(D.index, D[col].values)
    print(f"  {col:7s} TB 2012–2026 {D[col].mean():+.3f} | 2012–2018 {D[D.nam<2019][col].mean():+.3f} | 2019–2026 {D[D.nam>=2019][col].mean():+.3f} | xu huong moi nam {lr.slope*12:+.4f} (p {lr.pvalue:.2f})")
D.to_csv(os.path.join(HERE, "..", "out", "ic_theo_thang.csv"), index=False)
