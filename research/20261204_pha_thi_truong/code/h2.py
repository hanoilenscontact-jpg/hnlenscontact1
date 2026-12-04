"""Huong 2: dau hieu cu lon (LUAT_CHOT_TRUOC_huong2_cu_lon.md)."""
from h_common import *
import glob
DATA = "/home/claude/repo/data"
d0 = trades(t1.pick(B4)); d0["cu_lon"] = d0.r >= 0.15
print("lenh:", len(d0), "cu lon:", int(d0.cu_lon.sum()))
hose = t1.ex.reindex(C.columns).eq("HOSE").values
ELIG = (t1.val20 >= 3e9) & C.notna() & hose          # thanh khoan >= 3 ty, khong dung du lieu ngay sau
NEAR = (pct >= .88) & ELIG

# ---------- F1 song nganh ----------
pn = pd.read_csv(f"{DATA}/phan_nganh.csv", dtype={"ma": str}).drop_duplicates("ma").set_index("ma")["nganh_c3"]
sec = pd.Series(C.columns, index=C.columns).map(pn)
share_all = NEAR.sum(axis=1) / ELIG.sum(axis=1)
cntE = ELIG.T.groupby(sec).sum().T; cntN = NEAR.T.groupby(sec).sum().T     # ngay x nganh
def f1(ngay, ma):
    s = sec.get(ma)
    if pd.isna(s): return np.nan
    e, k = cntE.at[ngay, s], cntN.at[ngay, s]
    self_e, self_n = bool(ELIG.at[ngay, ma]), bool(NEAR.at[ngay, ma])
    e2, k2 = e - self_e, k - self_n
    if e2 < 4: return 0.0
    return float(k2/e2 >= 2*share_all.at[ngay])

# ---------- F2 tin tot (SUE cach C1b) ----------
d = pd.read_csv(f"{DATA}/financials/bctc_quy.csv")
d["qi"] = d.ky.str[:4].astype(int)*4 + d.ky.str[-1].astype(int) - 1
qe = pd.to_datetime(d.ky.str[:4] + "-" + (d.ky.str[-1].astype(int)*3).astype(str) + "-01") + pd.offsets.MonthEnd(0)
dt_ = pd.to_datetime(d.ngay_tao, errors="coerce").fillna(pd.to_datetime(d.ngay_cong_bo, errors="coerce"))
d["ngay"] = dt_.where((dt_ - qe).dt.days >= 10); d["eps"] = d.loi_nhuan_sau_thue
FY = set(pd.read_csv(f"{DATA}/financials/nam_tai_chinh_khac.csv").ma)
b = pd.read_csv(f"{DATA}/financials/bctc_quy_truoc2018.csv")
b["qi"] = b.ky.str[:4].astype(int)*4 + b.ky.str[-1].astype(int) - 1; b["eps"] = b.loi_nhuan_sau_thue*1000
HIST = {m: dict(zip(gg.qi, gg.eps)) for m, gg in b.groupby("ma")}
d = d[~d.ma.isin(FY)]; ev = []
for m, gg in d.groupby("ma"):
    e = dict(HIST.get(m, {})); e.update(dict(zip(gg.qi, gg.eps))); nd = dict(zip(gg.qi, gg.ngay))
    for q in gg.qi:
        diffs = np.array([e.get(k, np.nan) - e.get(k-4, np.nan) for k in range(q-8, q)]); cur = e.get(q, np.nan) - e.get(q-4, np.nan)
        if np.isfinite(diffs).all() and np.isfinite(cur) and pd.notna(nd[q]):
            sd = diffs.std(ddof=1)
            if sd > 0: ev.append((m, q, nd[q], cur/sd))
ev = pd.DataFrame(ev, columns=["ma", "qi", "ngay", "sue"])
thr = ev.groupby("qi").sue.quantile(0.9); ev["cut_hi"] = ev.qi.map(lambda q: thr.get(q-1, np.nan))
good = ev[ev.sue >= ev.cut_hi]
G = pd.DataFrame(0.0, index=cal, columns=C.columns)
for x in good.itertuples():
    if x.ma in G.columns:
        p = cal.searchsorted(x.ngay)
        if p < len(cal): G.iat[p, G.columns.get_loc(x.ma)] = 1.0
GOODW = G.rolling(60, min_periods=1).max() > 0
print("su kien tin tot:", len(good))

# ---------- F3 khoi ngoai ----------
kn = pd.concat([pd.read_csv(f, usecols=["ngay", "ma", "gt_rong"], parse_dates=["ngay"]) for f in sorted(glob.glob(f"{DATA}/khoi_ngoai/khoi_ngoai_*.csv"))])
kn = kn.drop_duplicates(["ngay", "ma"]).pivot(index="ngay", columns="ma", values="gt_rong").reindex(cal)
has_kn = set(kn.columns[kn.notna().any()])
start_kn = kn.notna().any(axis=1).idxmax()
kn20 = kn.fillna(0).rolling(20).sum()
val20s = t1.P["value"].rolling(20).sum() if hasattr(t1, "P") else None
if val20s is None:
    import pickle; val20s = pickle.load(open("/home/claude/rr/panel.pkl", "rb"))["P"]["value"].rolling(20).sum()
ok_kn = cal >= cal[cal.searchsorted(start_kn) + 19]
def f3(ngay, ma):
    if ma not in has_kn or not ok_kn[pos[ngay]]: return np.nan
    return float(kn20.at[ngay, ma] >= 0.02*val20s.at[ngay, ma])

d0["F1"] = [f1(x.ngay, x.ma) for x in d0.itertuples()]
d0["F2"] = [float(GOODW.at[x.ngay, x.ma]) if x.nam >= 2018 else np.nan for x in d0.itertuples()]
d0["F3"] = [f3(x.ngay, x.ma) for x in d0.itertuples()]

def diag(F, years):
    rows = []
    for y in years:
        z = d0[(d0.nam == y) & d0[F].notna()]
        co, kh = z[z[F] == 1], z[z[F] == 0]
        rows.append(dict(nam=y, lenh_co=len(co), lenh_khong=len(kh),
                         cu_lon_co=co.cu_lon.mean()*100 if len(co) else np.nan, cu_lon_khong=kh.cu_lon.mean()*100 if len(kh) else np.nan,
                         tv_co=co.r.median()*100 if len(co) else np.nan, tv_khong=kh.r.median()*100 if len(kh) else np.nan,
                         tb_co=co.r.mean()*100 if len(co) else np.nan, tb_khong=kh.r.mean()*100 if len(kh) else np.nan,
                         hon_ro_co=co.x.mean()*100 if len(co) else np.nan, hon_ro_khong=kh.x.mean()*100 if len(kh) else np.nan))
    T = pd.DataFrame(rows).set_index("nam")
    Q = T[T.lenh_co >= 5]
    up = (Q.cu_lon_co > Q.cu_lon_khong); med = (Q.tv_co >= Q.tv_khong)
    c = dict(dau_hieu=F, tong_lenh_co=int(T.lenh_co.sum()), nam_du_5=len(Q),
             nam_cu_lon_cao_hon=int(up.sum()), nam_tv_khong_thap_hon=int(med.sum()),
             lenh_khong_tinh=int(d0[d0.nam.isin(years)][F].isna().sum()))
    ok = c["tong_lenh_co"] >= 50 and len(Q) > 0 and up.sum() >= np.ceil(2*len(Q)/3) and med.sum() > len(Q)/2
    if F == "F1":
        q1, q2 = Q[Q.index <= 2019], Q[Q.index >= 2020]
        c["nua1"] = f"{int((q1.cu_lon_co > q1.cu_lon_khong).sum())}/{len(q1)}"; c["nua2"] = f"{int((q2.cu_lon_co > q2.cu_lon_khong).sum())}/{len(q2)}"
        ok = ok and (q1.cu_lon_co > q1.cu_lon_khong).sum() > len(q1)/2 and (q2.cu_lon_co > q2.cu_lon_khong).sum() > len(q2)/2
    c["DAT"] = bool(ok)
    return T, c

pd.set_option("display.width", 260); pd.set_option("display.max_columns", 30)
out, summ = {}, []
for F, yrs in [("F1", YRS), ("F2", list(range(2018, 2027))), ("F3", list(range(2019, 2027)))]:
    T, c = diag(F, yrs); out[F] = T; summ.append(c)
    print("\n==", F, c); print(T.round(2).to_string())
S = pd.DataFrame(summ); S.to_csv("h2_tieu_chi.csv", index=False)
pd.concat(out).to_csv("h2_tung_nam.csv"); d0.to_csv("h2_lenh.csv", index=False)
print("\nty le lenh co nganh:", round(d0.F1.notna().mean()*100, 1), "%")

# ---------- buoc 2 cho dau hieu dat ----------
def pick_uu_tien(cand, FLAG):
    st = cand.stack(); st = st[st].reset_index(); st.columns = ["ngay", "ma", "x"]
    kk = pd.MultiIndex.from_arrays([st.ngay, st.ma])
    for nm, X in [("sc", t1.sc), ("rsi", t1.RSI), ("vr", t1.VR)]: st[nm] = X.stack().reindex(kk).values
    st["fl"] = FLAG.stack().reindex(kk).fillna(0).values
    st = st.sort_values(["ngay", "fl", "sc", "rsi", "vr"], ascending=[True, False, False, False, False])
    res, last, nhieu = [], {}, {}
    for dd_, gg in st.groupby("ngay"):
        nhieu[dd_] = len(gg) > 3; m = 0
        for _, x in gg.iterrows():
            if m >= 3: break
            if x.ma in last and (dd_-last[x.ma]).days < 15: continue
            last[x.ma] = dd_; m += 1; res.append((dd_, x.ma))
    return pd.DataFrame(res, columns=["ngay", "ma"]), pd.Series(nhieu)

y0, dd0, _ = account(d0)
for c in summ:
    if not c["DAT"]: continue
    F = c["dau_hieu"]; print("\n### Buoc 2 cho", F)
    if F == "F2": FLAG = GOODW.astype(float)
    elif F == "F3":
        FLAG = (kn20.reindex(columns=C.columns) >= 0.02*val20s).astype(float)
    else:
        FLAG = pd.DataFrame(0.0, index=cal, columns=C.columns)
        st = B4.stack(); st = st[st]
        for (dd_, ma_) in st.index: FLAG.at[dd_, ma_] = f1(dd_, ma_) if not pd.isna(f1(dd_, ma_)) else 0.0
    pk, nhieu = pick_uu_tien(B4, FLAG); d2 = trades(pk)
    y, dd, _ = account(d2); T = year_stats(d2); T["tk_nam"] = y; T["B4"] = y0; T["chenh"] = y-y0
    T["ngay_hon_3_ung_vien"] = nhieu.groupby(nhieu.index.year).sum().reindex(YRS)
    print(T.round(2).to_string()); diff = y-y0
    print("nam >= B4:", int((diff >= -1e-9).sum()), "/14 ; trung vi chenh:", round(diff.median(), 2))
    T.to_csv(f"h2_buoc2_{F}.csv")
