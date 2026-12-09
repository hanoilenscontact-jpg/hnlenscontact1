import numpy as np, pandas as pd
src = open("f17.py").read()
exec(src.split("rows, placebo, port = [], {}, {}")[0]); exec("Cf = C.ffill().values" + src.split("Cf = C.ffill().values")[1].split("for pn in PAIRS:\n    for vn in")[0])
T = pd.read_csv("out17/lenh_dac_diem.csv", parse_dates=["ngay"])
def cgw(eq, a, b):
    z = eq[a:b]; y = (z.index[-1]-z.index[0]).days/365.25; return round(((z.iloc[-1]/z.iloc[0])**(1/y)-1)*100, 2), round(((z/z.cummax())-1).min()*100, 1)
eq0 = account(T); out = []; YY = {"F17 goc": eq0}
for nm, m in [("bo tang_20p>15%", T.tang_20p > 0.15), ("bo cach_EMA50>8%", T.cach_EMA50 > 0.08), ("bo tang_5p>10%", T.tang_5p > 0.10)]:
    eq1 = account(T[~m]); YY[nm] = eq1
    for ky, a, b in (("13-17", "2013", "2017"), ("18-22", "2018", "2022"), ("23-26", "2023", "2026")):
        X = T[T.ky == ky]; mm = m[X.index]
        out.append(dict(luat=nm, ky=ky, lenh=len(X), bo=int(mm.sum()), lai_giu=X.lai[~mm].mean()*100, lai_bo=X.lai[mm].mean()*100,
                        sau_goc=X.sau.mean()*100, sau_giu=X.sau[~mm].mean()*100, TK_goc=cgw(eq0,a,b)[0], TK_moi=cgw(eq1,a,b)[0],
                        sut_goc=cgw(eq0,a,b)[1], sut_moi=cgw(eq1,a,b)[1]))
O_ = pd.DataFrame(out); pd.set_option("display.width", 250); print(O_.round(2).to_string(index=False)); O_.round(2).to_csv("out17/lo_sau_thamkhao.csv", index=False)
yy = pd.DataFrame({k: v.groupby(v.index.year).last() for k, v in YY.items()}); yy = ((yy/yy.shift(1).fillna(1))-1).mul(100).round(1)
print(yy.to_string()); yy.to_csv("out17/lo_sau_thamkhao_theo_nam.csv")
for k, v in YY.items(): print(k, "13-26", cgw(v, "2013", "2026"))
