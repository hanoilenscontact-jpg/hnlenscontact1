import numpy as np, pandas as pd
src = open("f17.py").read(); exec(src.split("rows, placebo, port = [], {}, {}")[0])
exec("Cf = C.ffill().values" + src.split("Cf = C.ffill().values")[1].split("for pn in PAIRS:\n    for vn in")[0])
T = pd.read_csv("out17/co_ban_lenh.csv", parse_dates=["ngay"]); X = T[T.nam != 2021]
def st(d): return dict(n=len(d), TB_chan=round(d.laic.mean()*100, 2), TV=round(d.lai.median()*100, 2), thang=round((d.lai>0).mean()*100,1), thua_sau=round((d.lai<=-0.1).mean()*100,1))
print("== Bo 2021, theo nua")
for h in ["13-19", "20-26"]:
    for g in ["tot", "dau_co", "thieu"]: print(h, g, st(X[(X.nua == h) & (X.nhom == g)]))
print("== Rieng 2021"); [print(g, st(T[(T.nam == 2021) & (T.nhom == g)])) for g in ["tot", "dau_co"]]
print("== Nhom tang >10%/5p (bo 2021)"); [print(g, st(X[(X.tang_5p > 0.10) & (X.nhom == g)])) for g in ["tot", "dau_co"]]
yr = X[X.nhom != "thieu"].groupby(["nam", "nhom"]).laic.agg(["mean", "size"]).unstack()
ok = yr[(yr["size"]["tot"] >= 5) & (yr["size"]["dau_co"] >= 5)]
print("== Tung nam (TB chan, so lenh)"); print((yr["mean"]*100).round(2).join(yr["size"], rsuffix="_n").to_string())
print("nam tot hon:", int((ok["mean"]["tot"] > ok["mean"]["dau_co"]).sum()), "/", len(ok))
Z = X[X.nhom != "thieu"]; real = Z.laic[Z.nhom == "tot"].mean() - Z.laic[Z.nhom == "dau_co"].mean()
rg = np.random.default_rng(3); n = int((Z.nhom == "tot").sum()); pl = []
for _ in range(500):
    m = np.zeros(len(Z), bool); m[rg.choice(len(Z), n, replace=False)] = True; pl.append(Z.laic[m].mean() - Z.laic[~m].mean())
print(f"placebo: chenh {real*100:.2f} diem, hon {(real > np.array(pl)).mean()*100:.1f}% so lan")
def stats(eq, skip=None):
    rr = eq.pct_change().fillna(0)
    if skip: rr = rr[rr.index.year != skip]
    e = (1 + rr).cumprod(); y = (e.index[-1] - e.index[0]).days/365.25 - (1 if skip else 0)
    return round((e.iloc[-1]**(1/y) - 1)*100, 2), round(((e/e.cummax()) - 1).min()*100, 1)
eq0, eq1 = account(T), account(T[T.nhom == "tot"])
for nm, eq in [("F17 goc", eq0), ("F17 chi ma tot", eq1)]:
    yy = eq.groupby(eq.index.year).last(); yy = ((yy/yy.shift(1).fillna(1)) - 1)*100
    print(nm, "ca ky", stats(eq), "bo 2021", stats(eq, 2021), "| nam:", yy.round(1).to_dict())
