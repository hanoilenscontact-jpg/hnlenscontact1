"""
PHEP THU 10 (ghi truoc khi chay, 03/12/2026): chi bao ky thuat / mau nen nao phan biet lenh V5 thang va thua?
Lenh: V5 du 2013-2026 (1.715 lenh). Thang = lai giu 15 phien sau phi > 0. Chi dung du lieu den het ngay tin hieu.
Chi bao (co dinh truoc, 22 cai):
  Mau nen ngay tin hieu: than_nen, bong_tren, bong_duoi (so voi bien do nen), gap_mo_cua, tang_trong_ngay
  Mau nen nhi phan: nhan_chim_tang, inside_bar_hom_truoc, ba_nen_tang, doji_hom_truoc
  Ky thuat: vuot_dinh_20_phien (nhi phan), cach_khang_cu (dinh swing gan nhat phia tren / gia - 1),
            ADX14, MACD_hist/gia, vi_tri_Bollinger (0 = day, 1 = dinh), tren_may_Ichimoku (nhi phan),
            MA20>MA50>MA200 (nhi phan), ATR14 %, cach_MA20, RSI14, VR, tang_5_phien, VNI_cach_MA50
Cach do: chi bao so -> 5 nhom bang nhau; chi bao nhi phan -> co / khong. Chenh ty le thang (nhom cao - nhom thap,
hoac co - khong) o 3 giai doan 2013-18, 2019-22, 2023-26. "Dat" khi cung dau ca 3 giai doan VA chenh nho nhat
lon hon muc ngau nhien 95% (xao tron nhan 500 lan).
"""
import sys; sys.path.insert(0, "/home/claude/rr")
import runpy, io, contextlib, numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path("/home/claude/rr/test8_full.py")
t1 = g["t1"]; C, O, H, L, P = t1.C, t1.O, t1.H, t1.L, t1.P
v5 = g["v5"].copy()
rg = (H-L).replace(0, np.nan); body = (C-O).abs()
F = {}
F["than_nen"] = body/rg; F["bong_tren"] = (H-np.maximum(O, C))/rg; F["bong_duoi"] = (np.minimum(O, C)-L)/rg
F["gap_mo_cua"] = O/C.shift(1)-1; F["tang_trong_ngay"] = C/C.shift(1)-1
F["nhan_chim_tang"] = ((C > O) & (C.shift(1) < O.shift(1)) & (C >= O.shift(1)) & (O <= C.shift(1))).astype(float)
F["inside_bar_hom_truoc"] = ((H.shift(1) < H.shift(2)) & (L.shift(1) > L.shift(2))).astype(float)
up = C > C.shift(1); F["ba_nen_tang"] = (up & up.shift(1) & up.shift(2)).astype(float)
F["doji_hom_truoc"] = ((body/rg).shift(1) < 0.1).astype(float)
F["vuot_dinh_20_phien"] = (C > H.shift(1).rolling(20).max()).astype(float)
tr = np.maximum(H-L, np.maximum((H-C.shift(1)).abs(), (L-C.shift(1)).abs()))
atr = tr.ewm(alpha=1/14, adjust=False).mean(); F["ATR14_pct"] = atr/C
pdm = (H-H.shift(1)).clip(lower=0); mdm = (L.shift(1)-L).clip(lower=0)
pdm, mdm = pdm.where(pdm > mdm, 0), mdm.where(mdm > pdm, 0)
pdi = 100*pdm.ewm(alpha=1/14, adjust=False).mean()/atr; mdi = 100*mdm.ewm(alpha=1/14, adjust=False).mean()/atr
F["ADX14"] = (100*(pdi-mdi).abs()/(pdi+mdi)).ewm(alpha=1/14, adjust=False).mean()
e12, e26 = C.ewm(span=12, adjust=False).mean(), C.ewm(span=26, adjust=False).mean(); m = e12-e26
F["MACD_hist_pct"] = (m-m.ewm(span=9, adjust=False).mean())/C
mid, sd = C.rolling(20).mean(), C.rolling(20).std(); F["vi_tri_Bollinger"] = (C-(mid-2*sd))/(4*sd)
tenkan = (H.rolling(9).max()+L.rolling(9).min())/2; kijun = (H.rolling(26).max()+L.rolling(26).min())/2
sa = ((tenkan+kijun)/2).shift(26); sb = ((H.rolling(52).max()+L.rolling(52).min())/2).shift(26)
F["tren_may_Ichimoku"] = (C > np.maximum(sa, sb)).astype(float)
ma = lambda k: C.rolling(k).mean()
F["MA20>MA50>MA200"] = ((ma(20) > ma(50)) & (ma(50) > ma(200))).astype(float)
F["cach_MA20"] = C/ma(20)-1; F["RSI14"] = t1.RSI; F["VR"] = t1.VR; F["tang_5_phien"] = C/C.shift(5)-1
vni = t1.idx["close"]; vg = (vni/vni.rolling(50).mean()-1).values

def resist(t, j):
    c = t1.Ca[t, j]; r = t1.resistance(j, t, c)
    return 1.0 if np.isnan(r) else r/c-1          # khong co khang cu phia tren (dinh moi) -> gan 100%

ti = np.array([t1.pos[d] for d in v5.ngay]); ji = v5.j.values.astype(int)
for k, X in F.items(): v5[k] = X.values[ti, ji]
v5["cach_khang_cu"] = [resist(t, j) for t, j in zip(ti, ji)]
v5["VNI_cach_MA50"] = vg[ti]
v5["thang"] = (v5.r > 0).astype(int)
v5["gd"] = np.where(v5.nam <= 2018, "2013-18", np.where(v5.nam <= 2022, "2019-22", "2023-26"))
FE = list(F)+["cach_khang_cu", "VNI_cach_MA50"]
BIN = [k for k in FE if set(v5[k].dropna().unique()) <= {0.0, 1.0}]
GD = ["2013-18", "2019-22", "2023-26"]

def grp(S, f):
    if f in BIN: return S[f]
    return pd.qcut(S[f].rank(method="first"), 5, labels=False)

def spread(S, lab):
    out = {}
    for f in FE:
        q = grp(S, f); d = {}
        for gd in GD:
            mk = S.gd == gd; w = S.loc[mk, lab].groupby(q[mk]).mean()
            hi, lo = (1, 0) if f in BIN else (4, 0)
            d[gd] = w.get(hi, np.nan)-w.get(lo, np.nan)
        out[f] = d
    return pd.DataFrame(out).T

S = v5.dropna(subset=FE).reset_index(drop=True)
sp = spread(S, "thang")*100; sr = spread(S, "r")*100
rng = np.random.default_rng(1); mx = []
for _ in range(500):
    T = S.copy(); T["thang"] = T.groupby("gd").thang.transform(lambda x: rng.permutation(x.values))
    mx.append((spread(T, "thang")*100).abs().min(axis=1).max())
thr = np.percentile(mx, 95)
res = pd.DataFrame({"chenh_thang_13_18": sp["2013-18"], "chenh_thang_19_22": sp["2019-22"], "chenh_thang_23_26": sp["2023-26"],
                    "chenh_lai_13_18": sr["2013-18"], "chenh_lai_19_22": sr["2019-22"], "chenh_lai_23_26": sr["2023-26"]})
res["cung_dau"] = np.sign(sp).nunique(axis=1) == 1
res["chenh_nho_nhat"] = sp.abs().min(axis=1)
res["DAT"] = res.cung_dau & (res.chenh_nho_nhat > thr)
res["loai"] = ["co/khong" if f in BIN else "nhom 5 - nhom 1" for f in res.index]
pd.set_option("display.width", 250)
print(f"{len(S)} lenh, thang {S.thang.mean()*100:.1f}%. Muc ngau nhien 95%: {thr:.1f} diem %")
print(res.round(1).sort_values("chenh_nho_nhat", ascending=False).to_string())
for f in BIN: print(f, "ty le lenh co dac diem nay: %.0f%%" % (S[f].mean()*100))
S.to_pickle("t10_v5.pkl"); res.to_csv("t10_ket_qua.csv")
