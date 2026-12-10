import numpy as np, pandas as pd
from scipy import stats as st
from scipy.stats import fisher_exact
F = "/home/claude/data_gop/financials/"
a = pd.read_csv(F + "bctc_quy.csv", usecols=["ma","ky","ngay_cong_bo","ngay_tao","loi_nhuan_sau_thue"])
a["avail"] = pd.to_datetime(a.ngay_tao, errors="coerce").fillna(pd.to_datetime(a.ngay_cong_bo, errors="coerce")); a["lnst"] = a.loi_nhuan_sau_thue
b = pd.read_csv(F + "bctc_quy_truoc2018.csv", usecols=["ma","ky","loi_nhuan_sau_thue"]); b["lnst"] = b.loi_nhuan_sau_thue * 1000
b = b[b.ky.astype(str).str.match(r"^\d{4}Q[1-4]$")]
b["avail"] = pd.PeriodIndex(b.ky.str.replace("Q", "-Q"), freq="Q").end_time.normalize() + pd.Timedelta(days=60)
Qd = pd.concat([b[["ma","ky","lnst","avail"]], a[["ma","ky","lnst","avail"]]]).dropna(subset=["lnst","avail"])
Qd = Qd[Qd.ky.astype(str).str.match(r"^\d{4}Q[1-4]$")].drop_duplicates(["ma","ky"], keep="last")
Qd["p"] = Qd.ky.str[:4].astype(int)*4 + Qd.ky.str[-1].astype(int) - 1
G = {m: g.set_index("p") for m, g in Qd.groupby("ma")}
def judge(m, d):
    g = G.get(m)
    if g is None: return "thieu"
    k = g[g.avail <= d]
    if not len(k): return "thieu"
    p = k.index.max(); need = [p, p-1, p-2, p-3, p-4]
    if not all(q in g.index for q in need): return "thieu"
    l = g.lnst
    return "tot" if (l[p] > l[p-4]) and (l[[p, p-1, p-2, p-3]].sum() > 0) else "kem"
src = "/home/claude/repo/research/20261210_dao_dong_truoc/out/"
rows = []; HI = {"S0+A": 3.0, "Ban 4": 2.5}
nh = pd.read_csv(src + "nhom.csv")
for nm, f, W, Ls in [("S0+A", "lenh_S0A.csv", .30, -.15), ("Ban 4", "lenh_Ban4.csv", .15, -.10)]:
    T = pd.read_csv(src + f, parse_dates=["sig"]); T["cb"] = [judge(m, d) for m, d in zip(T.ma, T.sig)]
    z = nh[(nh.cl == nm) & (nh.dd == "DD60") & (nh.gd == "2013-19") & nh.nhom.isin(["3", "4"])].kc.tolist()
    lo4 = float(z[1].split("-")[0]); hi5 = HI[nm]; print(nm, "nguong nhom4 >=", lo4, "nhom5 >=", hi5, "| ty le cb:", T.cb.value_counts().to_dict())
    T["vol"] = np.where(T.DD60 >= hi5, "manh (nhom 5)", np.where(T.DD60 >= lo4, "nhom 4", "it (nhom 1-3)"))
    T.to_csv(f"out_{f}", index=False)
    for vol_nm, mask in [("manh (nhom 5)", T.vol == "manh (nhom 5)"), ("manh (nhom 4+5)", T.vol != "it (nhom 1-3)"), ("it (nhom 1-3)", T.vol == "it (nhom 1-3)")]:
        for g, Z in [("ca ky", T[mask]), ("2013-19", T[mask & (T.nam <= 2019)]), ("2020-26", T[mask & (T.nam >= 2020)])]:
            r = dict(cl=nm, dao_dong=vol_nm, gd=g)
            for c in ["tot", "kem"]:
                q = Z[Z.cb == c]; r[f"n_{c}"] = len(q); r[f"thang_lon_{c}"] = round((q.lai >= W).mean()*100, 1); r[f"thua_lon_{c}"] = round((q.lai <= Ls).mean()*100, 1)
                r[f"WR_{c}"] = round((q.lai > 0).mean()*100, 1); r[f"lai_tb_{c}"] = round(q.lai.mean()*100, 2)
            t_, k_ = Z[Z.cb == "tot"], Z[Z.cb == "kem"]
            r["p_thang_lon"] = round(fisher_exact([[(t_.lai >= W).sum(), (t_.lai < W).sum()], [(k_.lai >= W).sum(), (k_.lai < W).sum()]])[1], 3)
            r["p_thua_lon"] = round(fisher_exact([[(t_.lai <= Ls).sum(), (t_.lai > Ls).sum()], [(k_.lai <= Ls).sum(), (k_.lai > Ls).sum()]])[1], 3)
            r["t_lai"] = round(st.ttest_ind(t_.lai, k_.lai, equal_var=False).statistic, 2); r["n_thieu"] = int((Z.cb == "thieu").sum())
            rows.append(r)
R = pd.DataFrame(rows); R.to_csv("out_bang.csv", index=False); pd.set_option("display.width", 300); print(R.to_string())
