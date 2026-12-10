import os
OUT = os.path.abspath("out"); os.makedirs(OUT, exist_ok=True)
exec(open("/home/claude/repo/research/20261209_RS10_Ban4/rs10_b4.py").read().split("_, _, yb, R0 = res(B4)")[0].replace('OUT = os.path.abspath("out"); os.makedirs(OUT, exist_ok=True)\n', ''))
from scipy import stats as st
P = C.ffill(); E5 = P.ewm(span=5, adjust=False, ignore_na=True).mean(); E20 = P.ewm(span=20, adjust=False, ignore_na=True).mean()
DK = (E5 > E20) & (RS[30] > 0)
d = trades(B4); d["dk"] = [bool(DK.at[t.ngay, t.ma]) for t in d.itertuples()]; d["nam"] = pd.to_datetime(d.ngay).dt.year
d.to_csv(f"{OUT}/b4_lenh_dk.csv", index=False)
X = d[d.nam != 2021]; rows = []
for g, D in [("ca ky", X), ("2013-19", X[X.nam <= 2019]), ("2020-26", X[X.nam >= 2020])]:
    a, b = D[D.dk].lai, D[~D.dk].lai
    rows.append(dict(gd=g, dat_n=len(a), dat_tb=round(a.mean()*100, 2), dat_tv=round(a.median()*100, 2), dat_colai=round((a > 0).mean()*100, 1),
                     khong_n=len(b), khong_tb=round(b.mean()*100, 2), khong_tv=round(b.median()*100, 2), khong_colai=round((b > 0).mean()*100, 1),
                     t=round(st.ttest_ind(a, b, equal_var=False).statistic, 2) if len(b) > 1 else None))
R = pd.DataFrame(rows); print("Ban 4 ty le dat DK:", round(d.dk.mean()*100, 1)); print(R.to_string()); R.to_csv(f"{OUT}/p1_b4.csv", index=False)
_, _, yb, R0 = res(B4); _, _, y1, R1 = res(B4 & DK)
print("Ban 4", R0); print("Ban 4 + DK", R1)
Y = pd.DataFrame({"Ban 4": yb, "Ban 4 + DK": y1}).loc[2013:2026]; dd = (Y["Ban 4 + DK"] - Y["Ban 4"]).drop(2021)
print("thang nam", int((dd > 0).sum()), "/13"); print(Y.round(1).to_string()); Y.to_csv(f"{OUT}/p2_b4_nam.csv")
