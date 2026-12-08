"""
PHEP THU 4 (ghi truoc khi chay, 03/12/2026): chi tieu nao trong 20 phien truoc lenh tach duoc lenh thang/thua?
Bo lenh: phep thu 2 (pha khang cu roi test lai, t2_rows) va phep thu 3 ban da sua (trendline, t3b_rows).
Nhan: thang = lai giu 15 phien (sau phi) > 0. Chi dung du lieu den het ngay tin hieu (khong nhin tuong lai).
Chi tieu (12, co dinh truoc):
  tang20, tang60     lai 20 / 60 phien truoc
  bien_dong20        do lech chuan lai ngay 20 phien
  VR_ngay            khoi luong ngay tin hieu / TB 20 phien
  VR5_20             khoi luong TB 5 phien / TB 20 phien (can cung luc pullback?)
  thanh_khoan        GTGD TB 20 phien (ty dong, lay log)
  cach_dinh52        gia / dinh 52 tuan
  RSI14              RSI Wilder
  cach_MA50          gia / MA50 - 1
  so_phien_tang20    so phien tang trong 20 phien
  khoang_cat_lo      (gia dong cua - cat lo)/gia dong cua
  VNI_tang20         VN-Index tang 20 phien
Cach do: chia moi chi tieu thanh 5 nhom bang nhau (nhom 1 thap nhat); xem ty le thang va lai TB tung nhom
o tung giai doan 2013-17, 2019-22, 2023-26. Chi tieu "dat" khi chenh lech nhom 5 - nhom 1 CUNG DAU o ca 3 giai doan
va lon hon muc ngau nhien (xao tron nhan 500 lan, lay muc 95%).
"""
import sys; sys.path.insert(0, "/home/claude/rr")
import numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
import test1_rr as t1
C, P, cal = t1.C, t1.P, t1.cal
R1 = C.pct_change(fill_method=None)
V = P["value"]/C
F = {
 "tang20": C/C.shift(20)-1, "tang60": C/C.shift(60)-1,
 "bien_dong20": R1.rolling(20).std(),
 "VR_ngay": V/V.rolling(20).mean(), "VR5_20": V.rolling(5).mean()/V.rolling(20).mean(),
 "thanh_khoan": np.log(P["value"].rolling(20).mean()),
 "cach_dinh52": C/P["high"].rolling(250, min_periods=200).max(),
 "RSI14": t1.RSI, "cach_MA50": C/C.rolling(50).mean()-1,
 "so_phien_tang20": (R1 > 0).astype(float).where(C.notna()).rolling(20).sum(),
}
vni = t1.idx["close"]; vni20 = (vni/vni.shift(20)-1).values
Fv = {k: v.values for k, v in F.items()}
per = lambda y: "2013-17" if y <= 2017 else ("2019-22" if y <= 2022 else "2023-26")

def build(path):
    S = pd.read_pickle(path).copy()
    for k, v in Fv.items(): S[k] = v[S.t.values, S.j.values]
    S["khoang_cat_lo"] = (t1.Ca[S.t.values, S.j.values]-S.stop)/t1.Ca[S.t.values, S.j.values]
    S["VNI_tang20"] = vni20[S.t.values]
    S["thang"] = (S.r15 > 0).astype(int); S["gd"] = S.nam.map(per)
    return S

FEATS = list(F) + ["khoang_cat_lo", "VNI_tang20"]
def spread(S, lab):
    out = {}
    for f in FEATS:
        q = pd.qcut(S[f].rank(method="first"), 5, labels=False)   # nhom tinh tren toan bo, giong nhau moi giai doan
        d = {}
        for g in ("2013-17", "2019-22", "2023-26"):
            m = S.gd == g
            w = S.loc[m, lab].groupby(q[m]).mean()
            d[g] = w.get(4, np.nan) - w.get(0, np.nan)
        out[f] = d
    return pd.DataFrame(out).T

def analyse(name, S, rng):
    S = S.dropna(subset=FEATS + ["r15"]).reset_index(drop=True)
    print(f"\n===== {name}: {len(S)} lenh, ty le thang {S.thang.mean()*100:.1f}% =====")
    sp = spread(S, "thang")*100; spr = spread(S, "r15")*100
    # muc ngau nhien: xao tron nhan thang trong tung giai doan
    mx = []
    for _ in range(500):
        T = S.copy(); T["thang"] = T.groupby("gd").thang.transform(lambda x: rng.permutation(x.values))
        s = spread(T, "thang")*100
        mx.append(s.abs().min(axis=1).max())     # chi tieu "tot nhat" theo tieu chi: chenh it nhat trong 3 giai doan
    thr = np.percentile(mx, 95)
    same = (np.sign(sp).nunique(axis=1) == 1)
    res = pd.DataFrame({"chenh_thang_13_17": sp["2013-17"], "chenh_thang_19_22": sp["2019-22"], "chenh_thang_23_26": sp["2023-26"],
                        "cung_dau_3_gd": same, "chenh_nho_nhat": sp.abs().min(axis=1),
                        "chenh_lai_TB_ca_ky": [(S.r15.groupby(pd.qcut(S[f].rank(method='first'),5,labels=False)).mean().iloc[[0,4]].diff().iloc[-1])*100 for f in FEATS]})
    res["DAT"] = res.cung_dau_3_gd & (res.chenh_nho_nhat > thr)
    print(res.round(1).sort_values("chenh_nho_nhat", ascending=False).to_string())
    print(f"muc ngau nhien 95% (chenh nho nhat cua chi tieu tot nhat khi xao tron): {thr:.1f} diem %")
    return S, res

def paths(S, name):
    """Duong gia va khoi luong 20 phien truoc ngay tin hieu, chuan hoa = 1 tai ngay tin hieu."""
    Ca, Vv = t1.Ca, V.values
    rows = []
    for _, x in S.iterrows():
        t, j = int(x.t), int(x.j)
        if t < 20: continue
        p = Ca[t-20:t+1, j]/Ca[t, j]; v = Vv[t-20:t+1, j]/np.nanmean(Vv[t-20:t, j])
        rows.append(np.r_[p, v, x.thang])
    A = pd.DataFrame(rows); W, L = A[A.iloc[:, -1] == 1], A[A.iloc[:, -1] == 0]
    lagi = [-20, -15, -10, -5, -3, -1, 0]
    pw = W.iloc[:, :21].median(); pl = L.iloc[:, :21].median()
    vw = W.iloc[:, 21:42].median(); vl = L.iloc[:, 21:42].median()
    T = pd.DataFrame({"phien": lagi,
        "gia_thang": [pw.iloc[20+k] for k in lagi], "gia_thua": [pl.iloc[20+k] for k in lagi],
        "KL_thang": [vw.iloc[20+k] for k in lagi], "KL_thua": [vl.iloc[20+k] for k in lagi]})
    print(f"\n{name}: trung vi gia (so voi gia ngay tin hieu = 1) va khoi luong (so voi TB 20 phien truoc)")
    print(T.round(3).to_string(index=False))

if __name__ == "__main__":
    rng = np.random.default_rng(0)
    out = {}
    for nm, p in [("PHA KHANG CU ROI TEST LAI", "t2_rows.pkl"), ("TRENDLINE PULLBACK (ban sua)", "t3b_rows.pkl")]:
        S = build(p); S, res = analyse(nm, S, rng); paths(S, nm); out[nm] = (S, res)
        print("thanh khoan: GTGD TB 20 phien (ty) trung vi %.1f, 10%% thap nhat %.1f, 10%% cao nhat %.1f"
              % tuple(np.exp(S.thanh_khoan.quantile([.5, .1, .9]))/1e9))
    pd.to_pickle(out, "t4_out.pkl")
