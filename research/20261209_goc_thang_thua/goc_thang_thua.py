import numpy as np, pandas as pd
src = open("goc_b4.py").read().split("R, Y = {}, {}")[0]; exec(src)
B = trades(B4); B["i"] = [e - 1 for e in B.e]
S = pd.read_csv("/home/claude/er/s0a_lenh.csv", parse_dates=["ngay_mua", "ngay_ban"])
pos = {d: k for k, d in enumerate(days)}
S = S[S.ma.isin(syms) & S.ngay_mua.isin(pos.keys())].copy(); S["i"] = [pos[d] - 1 for d in S.ngay_mua]; S["ngay"] = days[S.i.values]
ar = np.arange(N)[:, None] * np.ones((1, len(syms)))
def cross_info(a, b):
    Es, El = EM[a], EM[b]; ab = Es > El; cr = ab & ~ab.shift(1, fill_value=False)
    g = (Es/Es.shift(5) - 1) - (El/El.shift(5) - 1)
    gc = g.where(cr).ffill().where(ab); lc = pd.DataFrame(np.where(cr.values, ar, np.nan), index=days, columns=syms).ffill()
    since = (pd.DataFrame(ar, index=days, columns=syms) - lc).where(ab)
    return gc.values, since.values
INFO = {"20/50": cross_info(20, 50), "10/20": cross_info(10, 20)}
tt = lambda a, b: (a.mean() - b.mean())/np.sqrt(a.var()/len(a) + b.var()/len(b))
out = []
for name, D, w, l in [("Ban 4", B, 0.15, -0.10), ("S0+A", S, 0.30, -0.15)]:
    J = [syms.get_loc(m) for m in D.ma]; D = D.copy(); D["nam"] = D.ngay.dt.year
    D["nhom"] = np.where(D.lai >= w, "thang_lon", np.where(D.lai <= l, "thua_lon", "giua"))
    print(f"\n######## {name}: {len(D)} lenh | thang lon {(D.nhom=='thang_lon').sum()} | thua lon {(D.nhom=='thua_lon').sum()}")
    for pn, (gc, si) in INFO.items():
        D[f"goc_{pn}"] = gc[D.i.values, J]; D[f"phien_{pn}"] = si[D.i.values, J]
        for ky, Z in [("ca ky bo 2021", D[D.nam != 2021]), ("2013-19", D[D.nam <= 2019]), ("2020-26 bo 2021", D[(D.nam >= 2020) & (D.nam != 2021)]), ("rieng 2021", D[D.nam == 2021])]:
            W, L = Z[Z.nhom == "thang_lon"], Z[Z.nhom == "thua_lon"]
            if len(W) < 3 or len(L) < 3: continue
            gw, gl = W[f"goc_{pn}"].dropna(), L[f"goc_{pn}"].dropna(); pw, pl = W[f"phien_{pn}"].dropna(), L[f"phien_{pn}"].dropna()
            r = dict(chien_luoc=name, cap=pn, ky=ky, n_thang=len(W), n_thua=len(L),
                     goc_TV_thang=round(gw.median()*100, 2), goc_TV_thua=round(gl.median()*100, 2), t_goc=round(tt(gw, gl), 2),
                     chua_cat_thang=round(W[f"goc_{pn}"].isna().mean()*100, 1), chua_cat_thua=round(L[f"goc_{pn}"].isna().mean()*100, 1),
                     phien_TV_thang=pw.median(), phien_TV_thua=pl.median(), t_phien=round(tt(pw, pl), 2))
            out.append(r); print(r)
        base = D[D.nam <= 2019][f"goc_{pn}"].dropna(); q = base.quantile([.2, .4, .6, .8]).values
        Z = D[D.nam != 2021]; g = np.where(Z[f"goc_{pn}"].isna(), 0, np.digitize(Z[f"goc_{pn}"], q) + 1)
        tb = pd.DataFrame({"nhom_goc": g, "thang_lon": Z.nhom == "thang_lon", "thua_lon": Z.nhom == "thua_lon", "lai": Z.lai})
        tb = tb.groupby("nhom_goc").agg(so_lenh=("lai", "size"), thang_lon=("thang_lon", "mean"), thua_lon=("thua_lon", "mean"), lai_TB=("lai", "mean"))
        tb[["thang_lon", "thua_lon", "lai_TB"]] *= 100
        print(f"  5 nhom goc {pn} (0 = chua cat; 1 thoai -> 5 doc; moc 2013-19: {np.round(q*100,2)}), bo 2021:"); print(tb.round(1).to_string())
        tb.round(2).to_csv(f"out17/goc_tt_{name.replace(' ','').replace('+','')}_{pn.replace('/','_')}.csv")
    D.to_csv(f"out17/goc_tt_lenh_{name.replace(' ','').replace('+','')}.csv", index=False)
pd.DataFrame(out).to_csv("out17/goc_thang_thua_tong.csv", index=False)
