import numpy as np, pandas as pd
# ---------- bao cao quy ----------
a = pd.read_csv("/home/claude/fin/bctc_quy.csv", usecols=["ma","ky","ngay_cong_bo","ngay_tao","loi_nhuan_sau_thue"])
a["avail"] = pd.to_datetime(a.ngay_tao).fillna(pd.to_datetime(a.ngay_cong_bo)); a["lnst"] = a.loi_nhuan_sau_thue
b = pd.read_csv("/home/claude/fin/bctc_quy_truoc2018.csv", usecols=["ma","ky","loi_nhuan_sau_thue"])
b["lnst"] = b.loi_nhuan_sau_thue * 1000
b["avail"] = pd.PeriodIndex(b.ky.str.replace("Q", "-Q"), freq="Q").end_time.normalize() + pd.Timedelta(days=60)
Qd = pd.concat([b[["ma","ky","lnst","avail"]], a[["ma","ky","lnst","avail"]]]).dropna(subset=["lnst","avail"])
Qd = Qd[Qd.ky.str.match(r"^\d{4}Q[1-4]$")].drop_duplicates(["ma","ky"], keep="last")
Qd["p"] = Qd.ky.str[:4].astype(int)*4 + Qd.ky.str[-1].astype(int) - 1
G = {m: g.set_index("p") for m, g in Qd.groupby("ma")}
T = pd.read_csv("out17/lenh_dac_diem.csv", parse_dates=["ngay"])
def judge(m, d):
    g = G.get(m)
    if g is None: return "thieu", np.nan
    k = g[g.avail <= d]
    if not len(k): return "thieu", np.nan
    p = k.index.max(); need = [p, p-1, p-2, p-3, p-4]
    if not all(q in g.index for q in need): return "thieu", np.nan
    l = g.lnst; yoy = (l[p] - l[p-4]) / abs(l[p-4]) if l[p-4] != 0 else np.nan
    good = (l[p] > l[p-4]) and (l[[p, p-1, p-2, p-3]].sum() > 0)
    return ("tot" if good else "dau_co"), yoy
J = [judge(m, d) for m, d in zip(T.ma, T.ngay)]
T["nhom"] = [x[0] for x in J]; T["lnst_yoy"] = [x[1] for x in J]
T["nam"] = T.ngay.dt.year; T["nua"] = np.where(T.nam <= 2019, "13-19", "20-26"); T["laic"] = T.lai.clip(upper=0.5)
T.to_csv("out17/co_ban_lenh.csv", index=False)
print(pd.crosstab(T.nam, T.nhom, margins=True).to_string())
