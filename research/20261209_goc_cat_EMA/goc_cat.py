import numpy as np, pandas as pd
src = open("f17.py").read(); exec(src.split("rows, placebo, port = [], {}, {}")[0])
exec("Cf = C.ffill().values" + src.split("Cf = C.ffill().values")[1].split("for pn in PAIRS:\n    for vn in")[0])
A = pd.read_csv("out17/lenh.csv", parse_dates=["ngay"]); A = A[A.cap == "20/50"].copy()
GOC = (EM[20]/EM[20].shift(5) - 1) - (EM[50]/EM[50].shift(5) - 1); VOL = r.rolling(20, min_periods=15).std()
J = [syms.get_loc(m) for m in A.ma]; A["goc"] = GOC.values[A.i.values, J]; A["goc_chuan"] = A.goc / VOL.values[A.i.values, J]
A["nam"] = A.ngay.dt.year; A["nua"] = np.where(A.nam <= 2019, "13-19", "20-26"); A["laic"] = A.lai.clip(upper=0.5)
A["bay"] = (A.lai < 0) & (A.so_phien <= 10)
A.to_csv("out17/goc_cat_lenh.csv", index=False)
def st(d): return dict(n=len(d), TB=round(d.laic.mean()*100,2), TV=round(d.lai.median()*100,2), thang=round((d.lai>0).mean()*100,1), bay=round(d.bay.mean()*100,1), giu=round(d.so_phien.mean(),1))
for vn in ["cat_len_thuan", "F17"]:
    D = A[A.bien_the == vn]; X = D[D.nam != 2021]; base = D[D.nua == "13-19"]
    print(f"\n===== {vn}  (bo 2021) =====")
    for col in ["goc", "goc_chuan"]:
        q = base[col].quantile([.2,.4,.6,.8]).values; med = base[col].median()
        print(f"-- {col}: trung vi 2013-19 = {med:.4f}; 5 nhom (1 = thoai nhat, 5 = doc nhat)")
        for h in ["13-19", "20-26"]:
            Z = X[X.nua == h]; g = np.digitize(Z[col], q) + 1
            print(" ", h, " | ".join(f"N{k}: {Z.laic[g==k].mean()*100:+.2f}% bay {Z.bay[g==k].mean()*100:.0f}% ({(g==k).sum()})" for k in range(1,6)))
        if col == "goc_chuan": continue
        X = X.assign(doc = X[col] > med)
        for h in ["13-19", "20-26"]:
            Z = X[X.nua == h]; print(" ", h, "DOC", st(Z[Z.doc]), "| THOAI", st(Z[~Z.doc]))
        print("  rieng 2021: DOC", st(D[(D.nam==2021)&(D[col]>med)]), "| THOAI", st(D[(D.nam==2021)&(D[col]<=med)]))
        yr = X.groupby(["nam","doc"]).laic.agg(["mean","size"]).unstack(); ok = yr[(yr["size"][True]>=5)&(yr["size"][False]>=5)]
        print("  tung nam DOC-THOAI (diem %):", ((ok["mean"][True]-ok["mean"][False])*100).round(2).to_dict(), "| nam doc hon:", int((ok["mean"][True]>ok["mean"][False]).sum()), "/", len(ok))
        Z = X[X.nua == "20-26"]; real = Z.laic[Z.doc].mean() - Z.laic[~Z.doc].mean(); rg = np.random.default_rng(5); n = int(Z.doc.sum()); pl = []
        for _ in range(500):
            m = np.zeros(len(Z), bool); m[rg.choice(len(Z), n, replace=False)] = True; pl.append(Z.laic[m].mean() - Z.laic[~m].mean())
        print(f"  placebo 2020-26: chenh {real*100:+.2f} diem, hon {(real>np.array(pl)).mean()*100:.1f}% so lan")
        def stats(eq, skip=None):
            rr = eq.pct_change().fillna(0)
            if skip: rr = rr[rr.index.year != skip]
            e = (1+rr).cumprod(); y = (e.index[-1]-e.index[0]).days/365.25 - (1 if skip else 0)
            return round((e.iloc[-1]**(1/y)-1)*100,2), round(((e/e.cummax())-1).min()*100,1)
        e0 = account(D); e1 = account(D[D[col] > med]); e2 = account(D[D[col] <= med])
        for nm, e in [("tat ca", e0), ("chi cat DOC", e1), ("chi cat THOAI", e2)]:
            yy = e.groupby(e.index.year).last(); yy = ((yy/yy.shift(1).fillna(1))-1)*100
            print(f"  TK {nm}: ca ky {stats(e)}, bo 2021 {stats(e,2021)} | 2020-26 {stats(e['2020':])}", "| nam:", yy.round(1).to_dict())
