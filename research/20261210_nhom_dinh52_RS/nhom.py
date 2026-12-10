import os
OUT0 = os.path.abspath("out"); os.makedirs(OUT0, exist_ok=True)
exec(open("/home/claude/repo/research/20261209_RS10_Ban4/rs10_b4.py").read().split("_, _, yb, R0 = res(B4)")[0])
OUT = OUT0
from scipy import stats as st
Cff = C.ffill(); Oe = O.shift(-1); Ox = O.shift(-16).fillna(Cff.shift(-16))
ok_e = Oe.notna() & (Oe < C * 1.068)
F = (Ox * (1 - COST) / (Oe * (1 + COST)) - 1).where(ok_e)
SC = C / H.rolling(250, min_periods=200).max()
RSd = Cff.pct_change(30, fill_method=None).sub(vc.pct_change(30), axis=0)
wd = pd.Series(days, index=days).groupby(days.to_period("W-FRI")).max().values
wd = [d for d in wd if d >= pd.Timestamp("2013-01-01") and d <= days[-17]]
bins = [-np.inf, .70, .80, .88, .94, .98, np.inf]; lab = ["N1 <70", "N2 70-80", "N3 80-88", "N4 88-94", "N5 94-98", "N6 >=98"]
rows = []
for d in wd:
    m = ELIG.loc[d] & F.loc[d].notna() & SC.loc[d].notna()
    if m.sum() < 20: continue
    f = F.loc[d][m]; s = SC.loc[d][m]; r = RSd.loc[d][m]; ro = f.mean()
    df = pd.DataFrame({"ngay": d, "ma": f.index, "lai": f.values, "sc": s.values, "rs": r.values, "ro": ro})
    rows.append(df)
D = pd.concat(rows); D["nhom"] = pd.cut(D.sc, bins, labels=lab, right=False); D["hon_ro"] = D.lai - D.ro
D["nam"] = D.ngay.dt.year; D["gd"] = np.where(D.nam <= 2019, "2013-19", "2020-26"); D["rs_ok"] = D.rs > 0
D.to_pickle(f"{OUT}/mau.pkl")
X = D[D.nam != 2021]
def wt(series_by_week):
    s = series_by_week.dropna(); return round(st.ttest_1samp(s, 0).statistic, 2) if len(s) > 2 else np.nan
# bang tong theo nhom
T = []
for g, Z in [("ca ky", X), ("2013-19", X[X.gd == "2013-19"]), ("2020-26", X[X.gd == "2020-26"])]:
    for k in lab:
        z = Z[Z.nhom == k]; w = z.groupby("ngay").hon_ro.mean()
        T.append(dict(gd=g, nhom=k, so_lenh=len(z), WR=round((z.lai > 0).mean()*100, 1), lai_tb=round(z.lai.mean()*100, 2), hon_ro=round(w.mean()*100, 2), t=wt(w)))
T = pd.DataFrame(T); print(T.to_string()); T.to_csv(f"{OUT}/tong_nhom.csv", index=False)
# tung nam
Y = D.groupby(["nam", "nhom"], observed=False).agg(WR=("lai", lambda v: (v > 0).mean()*100), hon_ro=("hon_ro", "mean")).reset_index()
Y["hon_ro"] *= 100
P1 = Y.pivot(index="nam", columns="nhom", values="hon_ro").round(2); P2 = Y.pivot(index="nam", columns="nhom", values="WR").round(1)
P1["dau_hon_ro"] = P1[lab].idxmax(axis=1); P2["dau_WR"] = P2[lab].idxmax(axis=1)
print(P1.to_string()); print(P2.to_string()); P1.to_csv(f"{OUT}/nam_hon_ro.csv"); P2.to_csv(f"{OUT}/nam_WR.csv")
# RS trong tung nhom: chenh theo tuan
R = []
for g, Z in [("ca ky", X), ("2013-19", X[X.gd == "2013-19"]), ("2020-26", X[X.gd == "2020-26"])]:
    for k in lab:
        z = Z[Z.nhom == k]
        a = z[z.rs_ok].groupby("ngay").hon_ro.mean(); b = z[~z.rs_ok].groupby("ngay").hon_ro.mean()
        dd = (a - b).dropna()
        R.append(dict(gd=g, nhom=k, ty_le_rs_ok=round(z.rs_ok.mean()*100, 1), lenh_rs_ok=int(z.rs_ok.sum()), lenh_rs_khong=int((~z.rs_ok).sum()),
                      WR_rs_ok=round((z[z.rs_ok].lai > 0).mean()*100, 1), WR_rs_khong=round((z[~z.rs_ok].lai > 0).mean()*100, 1),
                      hon_ro_rs_ok=round(z[z.rs_ok].hon_ro.mean()*100, 2), hon_ro_rs_khong=round(z[~z.rs_ok].hon_ro.mean()*100, 2),
                      chenh_tuan=round(dd.mean()*100, 2), so_tuan=len(dd), t=wt(dd)))
R = pd.DataFrame(R); print(R.to_string()); R.to_csv(f"{OUT}/rs_trong_nhom.csv", index=False)
# RS tung nam, chenh
YR = []
for (y, k), z in D.groupby(["nam", "nhom"], observed=False):
    YR.append(dict(nam=y, nhom=k, chenh=round((z[z.rs_ok].hon_ro.mean() - z[~z.rs_ok].hon_ro.mean())*100, 2)))
YR = pd.DataFrame(YR).pivot(index="nam", columns="nhom", values="chenh"); print(YR.to_string()); YR.to_csv(f"{OUT}/rs_chenh_nam.csv")
