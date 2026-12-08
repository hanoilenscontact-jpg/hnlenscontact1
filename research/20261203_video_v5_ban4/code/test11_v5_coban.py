"""
PHEP THU 11 (ghi truoc khi chay, 03/12/2026): thong tin co ban / su kien / khoi ngoai co phan biet lenh V5 thang - thua?
Lenh V5 du 2013-2026. Thang = lai giu 15 phien sau phi > 0. Moi thong tin chi lay neu da cong bo den het ngay tin hieu.
Nhom A (co tu 2004, xet 2013-2026, 3 giai doan 2013-18 / 2019-22 / 2023-26):
  noi_bo_mua_30     co nguoi noi bo/co dong lon DANG KY MUA cong bo trong 30 ngay truoc
  noi_bo_ban_30     co dang ky BAN trong 30 ngay truoc
  phat_hanh_60      co tin phat hanh them / rieng le / quyen mua trong 60 ngay truoc
  co_tuc_tien_trong_ky  ngay GDKHQ co tuc tien roi vao 15 phien giu lenh (da cong bo truoc ngay tin hieu)
  co_tuc_cp_trong_ky    ngay GDKHQ co tuc cp / thuong cp roi vao 15 phien giu lenh
Nhom B (BCTC tu 2018, khoi ngoai tu 08/2018; xet 2019-2026, 3 giai doan 2019-21 / 2022-24 / 2025-26):
  LN_tang_cung_ky   LNST quy gan nhat so cung quy nam truoc (%)        [5 nhom]
  LN_quy_am         LNST quy gan nhat < 0                               [co/khong]
  BCTC_moi_20       BCTC quy moi cong bo trong 20 ngay truoc            [co/khong]
  EP                LNST 4 quy / von hoa (nghich dao P/E)              [5 nhom]
  BP                von chu so huu / von hoa (nghich dao P/B)          [5 nhom]
  no_tren_VCSH      no phai tra / von chu so huu                        [5 nhom]
  NN_rong_20        khoi ngoai mua rong 20 phien / GTGD 20 phien        [5 nhom]
  NN_mua_rong_ngay  khoi ngoai mua rong ngay tin hieu > 0               [co/khong]
  room_con_lai      room ngoai con lai / room tong                      [5 nhom]
Ngay cong bo BCTC: dung ngay_tao (sat thuc te hon), thieu thi dung ngay_cong_bo.
Dat: chenh ty le thang cung dau ca 3 giai doan VA chenh nho nhat > muc ngau nhien 95% (xao tron 500 lan, tinh rieng tung nhom A/B).
"""
import sys; sys.path.insert(0, "/home/claude/rr")
import runpy, io, contextlib, glob, numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path("/home/claude/rr/test8_full.py")
t1 = g["t1"]; C, cal, n = t1.C, t1.cal, t1.n
D = "/home/claude/repo/data"
v5 = g["v5"].copy().reset_index(drop=True)
v5["t"] = [t1.pos[d] for d in v5.ngay]
v5["ngay_ra"] = cal[np.minimum(v5.t.values+16, n-1)]
v5["thang"] = (v5.r > 0).astype(int)

# ---------- Nhom A ----------
ins = pd.read_csv(f"{D}/giao_dich_noi_bo.csv", usecols=["ma", "loai", "ngay_cong_bo"], parse_dates=["ngay_cong_bo"])
ev = pd.read_csv(f"{D}/events_doanh_nghiep.csv", usecols=["ma", "loai", "ngay_cong_bo", "ngay_GDKHQ"], parse_dates=["ngay_cong_bo", "ngay_GDKHQ"])
def any_between(tab, ma, a, b, col="ngay_cong_bo"):
    x = tab.get(ma)
    if x is None: return 0.0
    return float(((x[col] > a) & (x[col] <= b)).any())
grp = lambda df: {k: v for k, v in df.groupby("ma")}
mua, ban = grp(ins[ins.loai == "mua"]), grp(ins[ins.loai == "ban"])
ph = grp(ev[ev.loai.isin(["phat_hanh_co_phieu", "phat_hanh_rieng_le", "quyen_mua"])])
ct = grp(ev[ev.loai == "co_tuc_tien"]); cp = grp(ev[ev.loai.isin(["co_tuc_co_phieu"])])
A = {"noi_bo_mua_30": [], "noi_bo_ban_30": [], "phat_hanh_60": [], "co_tuc_tien_trong_ky": [], "co_tuc_cp_trong_ky": []}
for _, x in v5.iterrows():
    d = x.ngay
    A["noi_bo_mua_30"].append(any_between(mua, x.ma, d-pd.Timedelta(days=30), d))
    A["noi_bo_ban_30"].append(any_between(ban, x.ma, d-pd.Timedelta(days=30), d))
    A["phat_hanh_60"].append(any_between(ph, x.ma, d-pd.Timedelta(days=60), d))
    for k, tab in [("co_tuc_tien_trong_ky", ct), ("co_tuc_cp_trong_ky", cp)]:
        y = tab.get(x.ma)
        A[k].append(0.0 if y is None else float(((y.ngay_cong_bo <= d) & (y.ngay_GDKHQ > d) & (y.ngay_GDKHQ <= x.ngay_ra)).any()))
for k, v in A.items(): v5[k] = v

# ---------- Nhom B ----------
bq = pd.read_csv(f"{D}/financials/bctc_quy.csv", parse_dates=["ngay_cong_bo", "ngay_tao"])
bq["ngay"] = bq.ngay_tao.fillna(bq.ngay_cong_bo)
bq = bq[bq.ky.str.contains("Q")].copy()
bq["nam"] = bq.ky.str[:4].astype(int); bq["q"] = bq.ky.str[-1].astype(int)
bq = bq.sort_values(["ma", "nam", "q"])
bq["LN_cung_ky_truoc"] = bq.groupby(["ma", "q"]).loi_nhuan_sau_thue.shift(1)
bq["LN_4q"] = bq.groupby("ma").loi_nhuan_sau_thue.transform(lambda s: s.rolling(4).sum())
BQ = grp(bq)
unit = (C.max() < 1000).map({True: 1000, False: 1})
kn = pd.concat([pd.read_csv(f, usecols=["ngay", "ma", "gt_rong", "room_con_lai", "room_tong"], parse_dates=["ngay"])
                for f in sorted(glob.glob(f"{D}/khoi_ngoai/khoi_ngoai_*.csv"))])
NR = kn.pivot_table(index="ngay", columns="ma", values="gt_rong").reindex(cal)
RM = (kn.assign(x=kn.room_con_lai/kn.room_tong.replace(0, np.nan))).pivot_table(index="ngay", columns="ma", values="x").reindex(cal)
nr20 = NR.rolling(20, min_periods=15).sum()/t1.P["value"].rolling(20).sum().reindex(columns=NR.columns)
B = {k: [] for k in ["LN_tang_cung_ky", "LN_quy_am", "BCTC_moi_20", "EP", "BP", "no_tren_VCSH", "NN_rong_20", "NN_mua_rong_ngay", "room_con_lai"]}
for _, x in v5.iterrows():
    d, ma = x.ngay, x.ma; y = BQ.get(ma); row = None
    if y is not None:
        z = y[y.ngay <= d]
        if len(z): row = z.iloc[-1]
    if row is None or d.year < 2019:
        for k in ["LN_tang_cung_ky", "LN_quy_am", "BCTC_moi_20", "EP", "BP", "no_tren_VCSH"]: B[k].append(np.nan)
    else:
        ln, ln0 = row.loi_nhuan_sau_thue, row.LN_cung_ky_truoc
        B["LN_tang_cung_ky"].append((ln-ln0)/abs(ln0) if pd.notna(ln0) and ln0 != 0 else np.nan)
        B["LN_quy_am"].append(float(ln < 0) if pd.notna(ln) else np.nan)
        B["BCTC_moi_20"].append(float((d-row.ngay).days <= 20))
        mc = t1.Ca[x.t, x.j]*unit[ma]*row.so_co_phieu if pd.notna(row.so_co_phieu) else np.nan
        B["EP"].append(row.LN_4q/mc if mc and pd.notna(mc) else np.nan)
        B["BP"].append(row.von_chu_so_huu/mc if mc and pd.notna(mc) else np.nan)
        B["no_tren_VCSH"].append(row.no_phai_tra/row.von_chu_so_huu if row.von_chu_so_huu and row.von_chu_so_huu > 0 else np.nan)
    if ma in NR.columns and d.year >= 2019:
        B["NN_rong_20"].append(nr20.at[d, ma] if ma in nr20.columns else np.nan); v = NR.at[d, ma]
        B["NN_mua_rong_ngay"].append(float(v > 0) if pd.notna(v) else np.nan); B["room_con_lai"].append(RM.at[d, ma] if ma in RM.columns else np.nan)
    else:
        for k in ["NN_rong_20", "NN_mua_rong_ngay", "room_con_lai"]: B[k].append(np.nan)
for k, v in B.items(): v5[k] = v

def analyse(S, feats, periods, label, rng):
    BIN = [f for f in feats if set(S[f].dropna().unique()) <= {0.0, 1.0}]
    def sp(T, lab):
        out = {}
        for f in feats:
            Z = T.dropna(subset=[f])
            q = Z[f] if f in BIN else pd.qcut(Z[f].rank(method="first"), 5, labels=False)
            hi = 1 if f in BIN else 4
            out[f] = {p: (Z.loc[Z.gd == p, lab].groupby(q[Z.gd == p]).mean().get(hi, np.nan)
                          - Z.loc[Z.gd == p, lab].groupby(q[Z.gd == p]).mean().get(0, np.nan)) for p in periods}
        return pd.DataFrame(out).T
    s = sp(S, "thang")*100; sr = sp(S, "r")*100
    mx = []
    for _ in range(500):
        T = S.copy(); T["thang"] = T.groupby("gd").thang.transform(lambda x: rng.permutation(x.values))
        mx.append((sp(T, "thang")*100).abs().min(axis=1).max())
    thr = np.percentile(mx, 95)
    R = s.add_prefix("thang_").join(sr.add_prefix("lai_"))
    R["cung_dau"] = np.sign(s).nunique(axis=1) == 1; R["chenh_nho_nhat"] = s.abs().min(axis=1)
    R["DAT"] = R.cung_dau & (R.chenh_nho_nhat > thr)
    R["so_lenh_co_du_lieu"] = [S[f].notna().sum() for f in feats]
    R["ty_le_co"] = [S[f].mean()*100 if f in BIN else np.nan for f in feats]
    print(f"\n===== {label}: {len(S)} lenh, muc ngau nhien 95% = {thr:.1f} diem %")
    print(R.round(1).sort_values("chenh_nho_nhat", ascending=False).to_string())
    return R

rng = np.random.default_rng(3); pd.set_option("display.width", 260)
SA = v5.copy(); SA["gd"] = np.where(SA.nam <= 2018, "2013-18", np.where(SA.nam <= 2022, "2019-22", "2023-26"))
RA = analyse(SA, list(A), ["2013-18", "2019-22", "2023-26"], "NHOM A: noi bo, phat hanh, co tuc", rng)
SB = v5[v5.nam >= 2019].copy(); SB["gd"] = np.where(SB.nam <= 2021, "2019-21", np.where(SB.nam <= 2024, "2022-24", "2025-26"))
RB = analyse(SB, list(B), ["2019-21", "2022-24", "2025-26"], "NHOM B: BCTC, khoi ngoai", rng)
v5.to_pickle("t11_v5.pkl"); pd.concat([RA, RB]).to_csv("t11_ket_qua.csv")
