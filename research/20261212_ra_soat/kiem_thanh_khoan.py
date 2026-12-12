import os, sys, numpy as np, pandas as pd
sys.path.insert(0, "/home/claude/s0"); import factor_lab as fl
D = "/home/claude/data_gop/stocks_long/"; V = {}
for f in os.listdir(D):
    d = fl.load(D + f); V[f[:-4]] = d["value"]
V = pd.DataFrame(V); V = V[V.index >= "2012-01-01"]
tong = V.sum(1).groupby(V.index.year).mean() / 1e9
liq20 = V.rolling(20, min_periods=15).mean()
n1 = (liq20 >= 1e9).sum(1).groupby(V.index.year).mean(); n3 = (liq20 >= 3e9).sum(1).groupby(V.index.year).mean()
print(pd.DataFrame({"tong_gia_tri_tinh_ra_ty_moi_phien": tong.round(0), "so_ma_>=1ty": n1.round(0), "so_ma_>=3ty": n3.round(0)}).to_string())
for m in ["X77", "DKC", "PXC", "VDB", "CPH"]:
    if m in V: print(m, "so phien gia tri >= 1 ty:", int((liq20[m] >= 1e9).sum()))
