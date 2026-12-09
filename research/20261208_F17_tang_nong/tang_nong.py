import numpy as np, pandas as pd
src = open("f17.py").read(); exec(src.split("rows, placebo, port = [], {}, {}")[0])
T = pd.read_csv("out17/lenh_dac_diem.csv", parse_dates=["ngay"]); S = T[T.tang_5p > 0.10].copy()
E200 = ema(200); Of = O; up = C / C.shift(1) - 1
lim_up = (up >= 0.065).astype(float)
gap = (O > C.shift(1) * 1.005).astype(float)
rng_ = (H - L).replace(0, np.nan)
ushadow = (H - np.maximum(O, C)) / rng_; clpos = (C - L) / rng_
KL5 = Q.rolling(5).mean() / Q.shift(5).rolling(60, min_periods=40).mean()
base = (H.shift(5).rolling(60, min_periods=40).max() / L.shift(5).rolling(60, min_periods=40).min() - 1)
up30 = Pf / Pf.shift(20) >= 1.30; dropa = Pf[::-1].rolling(10, min_periods=1).min()[::-1].shift(-1) <= 0.8 * Pf
kx2 = (up30 & dropa).astype(float).shift(11).rolling(500, min_periods=1).sum()
dd1 = (Pf / Pf.rolling(250, min_periods=100).max() - 1).rolling(250, min_periods=100).min()
hi52 = H.rolling(250, min_periods=200).max(); vg = (wk / wk.rolling(40).mean() - 1).reindex(days, method="ffill")
F = {"cach_EMA50": C/EM[50]-1, "cach_EMA200": C/E200-1, "tang_20p": Pf/Pf.shift(20)-1, "tang_60p": Pf/Pf.shift(60)-1,
     "gia_dinh52": C/hi52, "RSI": RSI, "MACD_gia": MACD/C, "so_phien_tran_5p": lim_up.rolling(5).sum(), "phien_tang_max_5p": up.rolling(5).max(),
     "so_gap_tang_5p": gap.rolling(5).sum(), "bong_tren": ushadow, "vi_tri_dong_cua": clpos, "VR": VR, "KL5_vs_KL60": KL5,
     "do_rong_nen_60p": base, "bien_dong_20p": r.rolling(20, min_periods=15).std(), "so_lan_keo_xa_2nam": kx2,
     "giam_max_1nam": dd1, "VNI_cach_MA40": None, "thanh_khoan_ty": V.rolling(20).mean()/1e9}
J = [syms.get_loc(m) for m in S.ma]
for k, X in F.items(): S[k] = vg.values[S.i.values] if X is None else X.values[S.i.values, J]
L_ = S[S.ky == "18-22"]; K = S[S.ky != "18-22"]
print("so lenh:", S.ky.value_counts().to_dict())
print(S.groupby("ky").lai.describe()[["count","mean","50%","min","max"]].mul([1,100,100,100,100]).round(1))
tt = lambda a, b: (a.mean()-b.mean())/np.sqrt(a.var()/len(a)+b.var()/len(b))
res = []
for k in F:
    m = L_[k].median(); hi = L_[k] > m
    a, b = L_.lai[hi], L_.lai[~hi]; t = tt(a, b)
    hk = K[k] > m; t2 = tt(K.lai[hk], K.lai[~hk])
    d1 = [ (X.lai[X[k] > m].mean() - X.lai[X[k] <= m].mean())*100 for X in (S[S.ky=="13-17"], S[S.ky=="23-26"]) ]
    res.append(dict(dac_diem=k, trung_vi=m, lai_tren=a.mean()*100, lai_duoi=b.mean()*100, t_hoc=t, chenh_13_17=d1[0], chenh_23_26=d1[1], t_kiem=t2))
R = pd.DataFrame(res).sort_values("t_hoc", key=abs, ascending=False); pd.set_option("display.width", 250)
print(R.round(3).to_string(index=False)); R.round(3).to_csv("out17/tang_nong_dac_diem.csv", index=False); S.to_csv("out17/tang_nong_lenh.csv", index=False)
print("\nTOP thang/thua 2018-22:"); print(pd.concat([L_.nlargest(6,"lai"), L_.nsmallest(6,"lai")])[["ngay","ma","lai","so_phien","so_phien_tran_5p","do_rong_nen_60p","so_lan_keo_xa_2nam","KL5_vs_KL60","VNI_cach_MA40"]].round(3).to_string(index=False))
