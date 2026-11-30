"""Ty le thang tung lenh (phan A): mua mo cua phien sau ngay vao muc tieu, ban mo cua phien sau ngay roi muc tieu; tru phi 0,3% ca vong."""
import sys; sys.path.insert(0, '../../20261129_ssrn_dot2/code'); sys.path.insert(0, '../../20261129_stochrsi/code')
import numpy as np, pandas as pd, common2 as C, ind3
from phan_a3 import target_path
M, c = C.market(); Hf = pd.DataFrame(M.H).ffill().values; Lf = pd.DataFrame(M.L).ffill().values
S8, S14, R, sig = ind3.all_ind(Hf, Lf, M.Cf)
O = pd.DataFrame(M.O).ffill().values; T = len(O)
for mode in ('B1', 'B2'):
    tgt = target_path(M, sig, S14, R, mode); rets, yrs = [], []
    for j in range(tgt.shape[1]):
        x = np.diff(np.r_[0, tgt[:, j].astype(int), 0]); s = np.where(x == 1)[0]; e = np.where(x == -1)[0]
        for a, b in zip(s, e):
            if b + 1 >= T: continue
            pi, po = O[a + 1, j], O[b + 1, j]
            if np.isfinite(pi) and np.isfinite(po) and pi > 0: rets.append(po / pi - 1 - 0.003); yrs.append(M.days[a].year)
    r = pd.Series(rets, index=yrs); r = r[r.index >= 2012]
    print(f"{mode} 2012-2026: so lenh {len(r)} | ty le thang {(r>0).mean()*100:.1f}% | lai TB lenh thang {r[r>0].mean()*100:.1f}% | lo TB lenh thua {r[r<=0].mean()*100:.1f}% | TB moi lenh {r.mean()*100:.2f}%")
