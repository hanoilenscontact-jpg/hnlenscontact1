import numpy as np, pandas as pd, pickle
src = open("f17.py").read()
head = src.split("rows, placebo, port = [], {}, {}")[0]
acc = "Cf = C.ffill().values" + src.split("Cf = C.ffill().values")[1].split("for pn in PAIRS:\n    for vn in")[0]
exec(head); exec(acc)
T = pd.read_csv("out17/lenh.csv", parse_dates=["ngay"]); T = T[(T.cap == "20/50") & (T.bien_the == "F17")].copy()
E20, E50 = EM[20], EM[50]; E200 = ema(200)
sg = np.sign(E20 - E50); nc = (sg != sg.shift(1)).astype(float).rolling(120, min_periods=60).sum().shift(1)
vol20 = r.rolling(20, min_periods=15).std()
hi52 = H.rolling(250, min_periods=200).max()
vg = (wk / wk.rolling(40).mean() - 1).reindex(days, method="ffill")
F = {"cach_EMA50": C/E50-1, "cach_EMA200": C/E200-1, "tang_5p": Pf/Pf.shift(5)-1, "tang_20p": Pf/Pf.shift(20)-1,
     "tang_60p": Pf/Pf.shift(60)-1, "RSI": RSI, "MACD_gia": MACD/C, "VR": VR, "bien_dong_20p": vol20, "gia_dinh52": C/hi52,
     "so_lan_cat_120p": nc, "than_nen": C/O-1, "VNI_cach_MA40": None, "thanh_khoan_ty": V.rolling(20).mean()/1e9}
for k, X in F.items():
    T[k] = vg.values[T.i.values] if X is None else X.values[T.i.values, [syms.get_loc(m) for m in T.ma]]
T["nam"] = T.ngay.dt.year; T["ky"] = np.where(T.nam <= 2017, "13-17", np.where(T.nam <= 2022, "18-22", "23-26"))
T["sau"] = T.lai <= -0.10
L = T[T.ky == "18-22"]
print("so lenh:", T.ky.value_counts().to_dict(), "thua sau:", T.groupby("ky").sau.mean().round(3).to_dict())
print("\n10 lenh thua sau nhat 2018-22:")
print(L.nsmallest(12, "lai")[["ngay","ma","lai","so_phien","cach_EMA50","tang_20p","RSI","VR","so_lan_cat_120p","gia_dinh52","VNI_cach_MA40"]].round(3).to_string(index=False))
res = []
for k in F:
    q = L[k].dropna().quantile([.2,.4,.6,.8]).values
    for end, grp in (("thap", 1), ("cao", 5)):
        g = np.digitize(L[k], q) + 1
        a, b = L.lai[g == grp], L.lai[(g != grp) & L[k].notna()]
        t = (b.mean()-a.mean())/np.sqrt(a.var()/len(a)+b.var()/len(b))
        rs = L.sau[g == grp].mean(); ro = L.sau[(g != grp) & L[k].notna()].mean()
        res.append(dict(dac_diem=k, nhom=end, moc=(q[0] if grp == 1 else q[3]), lai_nhom=a.mean()*100, lai_con_lai=b.mean()*100, t=t,
                        sau_nhom=rs*100, sau_con_lai=ro*100, ti_le=rs/ro if ro else np.nan))
R = pd.DataFrame(res).sort_values("t", ascending=False); print("\n", R.round(2).to_string(index=False))
R.round(3).to_csv("out17/lo_sau_dac_diem.csv", index=False); T.to_csv("out17/lenh_dac_diem.csv", index=False)
OKR = R[(R.t >= 3) & (R.ti_le >= 1.5)].head(2); print("\nBAI HOC:", OKR[["dac_diem","nhom","moc","t"]].to_dict("records"))
pickle.dump(OKR, open("out17/bai_hoc.pkl", "wb"))
if len(OKR):
    drop = np.zeros(len(T), bool)
    for x in OKR.itertuples():
        drop |= (T[x.dac_diem] <= x.moc).values if x.nhom == "thap" else (T[x.dac_diem] > x.moc).values
    T["bo"] = drop
    def cgw(eq, a, b):
        z = eq[a:b]; y = (z.index[-1]-z.index[0]).days/365.25; return round(((z.iloc[-1]/z.iloc[0])**(1/y)-1)*100, 2), round(((z/z.cummax())-1).min()*100, 1)
    eq0, eq1 = account(T), account(T[~T.bo])
    out = []
    for ky, a, b in (("13-17", "2013", "2017"), ("18-22 (hoc)", "2018", "2022"), ("23-26", "2023", "2026")):
        X = T[T.ky == ky[:5]]; k_, d_ = X[~X.bo], X[X.bo]
        out.append(dict(ky=ky, lenh=len(X), bo=len(d_), lai_giu=k_.lai.mean()*100, lai_bo=d_.lai.mean()*100, sau_goc=X.sau.mean()*100, sau_giu=k_.sau.mean()*100,
                        TK_goc=cgw(eq0, a, b)[0], TK_moi=cgw(eq1, a, b)[0], sut_goc=cgw(eq0, a, b)[1], sut_moi=cgw(eq1, a, b)[1]))
    O_ = pd.DataFrame(out); print("\n", O_.round(2).to_string(index=False)); O_.round(2).to_csv("out17/lo_sau_kiem.csv", index=False)
    Tk = T[T.ky != "18-22"]; real = Tk.lai[~Tk.bo].mean(); nb = int(Tk.bo.sum()); rg = np.random.default_rng(7); pl = []
    for _ in range(50):
        m = np.zeros(len(Tk), bool); m[rg.choice(len(Tk), nb, replace=False)] = True; pl.append(Tk.lai[~m].mean())
    print("placebo: luat", round(real*100,2), "trung vi ngau nhien", round(np.median(pl)*100,2), "hon", int((real > np.array(pl)).sum()), "/50")
    yy = pd.DataFrame({"goc": eq0.groupby(eq0.index.year).last(), "moi": eq1.groupby(eq1.index.year).last()})
    yy = ((yy / yy.shift(1).fillna(1)) - 1).mul(100).round(1); print(yy.to_string()); yy.to_csv("out17/lo_sau_theo_nam.csv")
