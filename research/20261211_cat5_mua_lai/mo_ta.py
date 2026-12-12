import os, numpy as np, pandas as pd
exec(open("/home/claude/repo/research/20261211_RSI_BB_sau_mua/ema_cat.py").read().split("PA = [")[0])
rows = []
for nm, f, cm, cb, cs, hi, W, Lm in [("S0+A", "lenh_S0A.csv", "ngay_mua", "ngay_ban", "gia_mua", 3.0, .30, -.15), ("Ban 4", "lenh_Ban4.csv", None, None, "gia_vao", 2.5, .15, -.10)]:
    T = pd.read_csv(SRC + f)
    if nm == "Ban 4": T["b"] = [V[e] for e in T.e]; T["s"] = [V[x] for x in T.x]
    else: T["b"] = pd.to_datetime(T[cm]); T["s"] = pd.to_datetime(T[cb])
    T = T[T.DD60 >= hi]; R = []
    for _, t in T.iterrows():
        d = px(t.ma); c = d.close[(d.index >= t.b) & (d.index < t.s)].values / t[cs] - 1
        i5 = np.where(c <= -.05)[0]
        if not len(i5): R.append((t.lai, 0, 0, 0, np.nan)); continue
        a = i5[0]; ih = np.where(c[a:] >= .02)[0]
        if not len(ih): R.append((t.lai, 1, 0, 0, c[a:].min())); continue
        b = a + ih[0]; again = bool((c[b:] <= -.05).any()); R.append((t.lai, 1, 1, int(again), c[a:].min()))
    Z = pd.DataFrame(R, columns=["lai", "cham5", "hoi2", "giam_lai", "day_sau"])
    for g, m in [("thang", Z.lai > 0), ("thua", Z.lai <= 0), ("thang lon", Z.lai >= W), ("thua lon", Z.lai <= Lm)]:
        z = Z[m]; c5 = z[z.cham5 == 1]; h2 = c5[c5.hoi2 == 1]
        rows.append(dict(cl=nm, nhom=g, n=len(z), pct_cham_tru5=round(c5.shape[0]/max(1, len(z))*100, 1), trong_do_hoi_cong2=round(h2.shape[0]/max(1, len(c5))*100, 1),
                         hoi_roi_lai_xuong_tru5=round(h2.giam_lai.mean()*100, 1) if len(h2) else np.nan, n_cham=len(c5)))
pd.set_option("display.width", 250); D = pd.DataFrame(rows); print(D.to_string()); D.to_csv("/home/claude/repo/research/20261211_cat5_mua_lai/out/mo_ta.csv", index=False)
