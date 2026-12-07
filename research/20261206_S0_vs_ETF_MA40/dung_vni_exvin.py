"""Dung lai chi so von hoa san HOSE tu du lieu (so CP quy x gia dieu chinh), so voi VN-Index; roi ban bo ho Vin."""
import sys, os; sys.path.insert(0, "/home/claude/s0")
import pandas as pd, numpy as np, factor_lab as fl, daily_exec as de
D = "/home/claude/repo2/data"; F = "/home/claude/vn/data/financials"
VIN = ["VIC", "VHM", "VRE", "VPL"]
idx = pd.read_csv(f"{D}/VNINDEX.csv", parse_dates=["date"]).set_index("date")["close"]
days = idx["2012-01-01":].index
O, Cl = de.daily_panels([f"{D}/stocks_long"], days)
q = pd.read_csv(f"{F}/bctc_quy.csv", usecols=["ma", "ky", "ngay_cong_bo", "so_co_phieu"])
q["ngay"] = pd.to_datetime(q.ngay_cong_bo, errors="coerce"); q = q.dropna(subset=["ngay", "so_co_phieu"])
q = q[q.so_co_phieu > 0].sort_values("ngay").drop_duplicates(["ma", "ngay"], keep="last")
SH = q.pivot(index="ngay", columns="ma", values="so_co_phieu").reindex(days.union(q.ngay.unique())).ffill().reindex(days)
SH = SH.bfill()  # truoc bao cao dau tien: lay so CP bao cao dau tien (xap xi)
ls = pd.read_csv(f"{D}/lich_su_san.csv", parse_dates=["tu_ngay", "den_ngay"]).dropna(subset=["symbol"])
H = pd.DataFrame(False, index=days, columns=Cl.columns)
for r in ls[ls.exchange == "HOSE"].itertuples():
    if r.symbol in H.columns:
        H.loc[(days >= r.tu_ngay) & ((days <= r.den_ngay) if pd.notna(r.den_ngay) else True), r.symbol] = True
cols = [c for c in Cl.columns if c in SH.columns]
P = Cl[cols].ffill(); R = P.pct_change()
MC = (P * SH[cols]).where(H[cols]).shift(1)          # von hoa hom truoc, chi ma dang o HOSE
R = R.where(MC.notna() & (R.abs() < 0.2))
def build(ex):
    m = MC.drop(columns=[c for c in ex if c in MC.columns])
    rr = R[m.columns]; w = m.where(rr.notna())
    return (w * rr).sum(1) / w.sum(1)
r_all, r_ex = build([]), build(VIN)
vni = idx.reindex(days).pct_change()
yr = lambda r: ((1 + r.fillna(0)).groupby(r.index.year).prod() - 1) * 100
T = pd.DataFrame({"VNI_that": yr(vni), "dung_lai_full": yr(r_all), "bo_ho_Vin": yr(r_ex)}).round(1)
wv = (MC[[c for c in VIN if c in MC.columns]].sum(1) / MC.sum(1)).groupby(days.year).last() * 100
T["ty_trong_Vin%"] = wv.round(1); T["so_ma"] = MC.notna().sum(1).groupby(days.year).last()
print(T.to_string()); print("tuong quan ngay:", round(vni.corr(r_all), 3))
pd.DataFrame({"r_all": r_all, "r_exvin": r_ex}).to_csv("vni_exvin_daily.csv")
