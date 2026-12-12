import time, json; t0 = time.time()
exec(open("/home/claude/repo/research/20261211_4_huong_dao_dong/base_b4.py").read())
exec(open(HERE + "ev.py").read())
from scipy import stats as st
d0 = trades(B4); J = np.array([syms.get_loc(m) for m in d0.ma]); I = d0.e.values - 1
d0["hv"] = DD60.values[I, J] >= 2.5; d0["nam"] = pd.to_datetime(d0.ngay).dt.year
Ov_, Cv_ = Ov, Cv
yb, RB = summ(accx(prep(d0))); RES = {"MOC Ban 4": RB}; YY = {"MOC Ban 4": yb}
def chk(nm, y, R):
    dd = (y - yb).loc[2013:2026].drop(2021, errors="ignore"); R["nam_hon"] = f"{int((dd > 0).sum())}/{len(dd)}"
    R["hon_moc_bo2021"] = R["bo2021"] > RB["bo2021"]; RES[nm] = R; YY[nm] = y; print(nm, R, flush=True)
def lst(d, col="lai"):
    z = d[d.nam != 2021]; return {g: round(zz[col].mean()*100, 2) for g, zz in [("ca ky", z), ("13-19", z[z.nam <= 2019]), ("20-26", z[z.nam >= 2020])]}
# ---------------- HUONG 1: mua 2 lan ----------------
def add_plan(d, X, sel):
    d = prep(d); d.loc[sel, "w"] = 0.5
    for r in d[sel].itertuples():
        j = syms.get_loc(r.ma); k = r.e; ka = -1
        while k < r.x - 1:
            if np.isfinite(Cv_[k, j]) and Cv_[k, j] >= r.gia_vao*(1+X):
                m = k + 1
                while m < r.x and not (np.isfinite(Ov_[m, j]) and Ov_[m, j] < Cv_[m-1, j]*1.068 if np.isfinite(Cv_[m-1, j]) else False): m += 1
                if m < r.x: ka = m
                break
            k += 1
        if ka > 0: d.at[r.Index, "ka"] = ka; d.at[r.Index, "pa"] = Ov_[ka, j]
    return d
H1 = {}
for X in (.05, .03, .07, .10):
    dp = add_plan(d0, X, d0.hv.values); y, R = summ(accx(dp)); R["so_lenh_ap"] = int(d0.hv.sum()); R["so_lan_mua_them"] = int((dp.ka > 0).sum())
    chk(f"H1 mua 2 lan X={int(X*100)}% (dao dong manh)", y, R); H1[X] = dp
dpa = add_plan(d0, .05, np.ones(len(d0), bool)); y, R = summ(accx(dpa)); chk("H1 tham khao: X=5% moi lenh", y, R)
# danh sach lenh: lai theo von bo ra (1 = 1 suat)
dp = H1[.05]; z = dp[dp.hv & (dp.nam != 2021)].copy()
z["lai2"] = np.where(z.ka > 0, 0.5*z.lai + 0.5*(z.gia_ra*(1-COST)/(z.pa*(1+COST)) - 1), 0.5*z.lai)
z["von"] = np.where(z.ka > 0, 1.0, 0.5)
H1L = {g: dict(n=len(zz), lai_cu=round(zz.lai.mean()*100, 2), lai_moi=round(zz.lai2.mean()*100, 2), von_TB=round(zz.von.mean(), 2), pct_mua_them=round((zz.ka > 0).mean()*100, 1))
       for g, zz in [("ca ky", z), ("13-19", z[z.nam <= 2019]), ("20-26", z[z.nam >= 2020])]}
print("H1 danh sach lenh dao dong manh", H1L, flush=True)
# placebo H1
nadd = int((dp.ka > 0).sum()); hv_idx = np.where(d0.hv.values)[0]; pl = []
for sd in range(50):
    rng = np.random.default_rng(sd); q = prep(d0); q.loc[d0.hv.values, "w"] = 0.5
    for ii in rng.choice(hv_idx, size=nadd, replace=False):
        r = q.loc[ii]; j = syms.get_loc(r.ma); cand = [m for m in range(r.e + 1, r.x) if np.isfinite(Ov_[m, j])]
        if cand: m = int(rng.choice(cand)); q.at[ii, "ka"] = m; q.at[ii, "pa"] = Ov_[m, j]
    pl.append(summ(accx(q))[1]["bo2021"])
pl = np.array(pl); RES["H1 mua 2 lan X=5% (dao dong manh)"].update(pl_tv=round(float(np.median(pl)), 2), hon_pl=f"{int((pl < RES['H1 mua 2 lan X=5% (dao dong manh)']['bo2021']).sum())}/50")
print("H1 placebo", RES["H1 mua 2 lan X=5% (dao dong manh)"], round(time.time()-t0), flush=True)
# ---------------- HUONG 2: thong bao ban noi bo ----------------
HVd = DD60 >= 2.5
SF = {w: sell_flags(days, syms, w).values for w in (15, 30, 60)}
d0["ban30"] = SF[30][I, J]
z = d0[d0.hv & (d0.nam != 2021)]
H2L = {}
for g, zz in [("ca ky", z), ("13-19", z[z.nam <= 2019]), ("20-26", z[z.nam >= 2020])]:
    a, b = zz[zz.ban30].lai, zz[~zz.ban30].lai
    H2L[g] = dict(n_co=len(a), lai_co=round(a.mean()*100, 2), n_khong=len(b), lai_khong=round(b.mean()*100, 2), t=round(st.ttest_ind(a, b, equal_var=False).statistic, 2))
print("H2 buoc 1 danh sach lenh", H2L, flush=True)
def blk(w, only_hv=True): return pd.DataFrame(SF[w] & (HVd.values if only_hv else True), index=days, columns=syms)
for w in (30, 15, 60):
    y, R = summ(accx(prep(trades(B4 & ~blk(w))))); chk(f"H2 chan ban{w} (dao dong manh)", y, R)
q = prep(d0); q.loc[d0.hv.values & d0.ban30.values, "w"] = 0.5; y, R = summ(accx(q)); chk("H2 phu: 50% von ban30", y, R)
y, R = summ(accx(prep(trades(B4 & ~blk(30, False))))); chk("H2 tham khao: chan ban30 moi lenh", y, R)
# placebo H2: moi ngay chan ngau nhien dung so ma B4 & HV bi chan, trong B4 & HV cung ngay
B4v_, HVv, BLv = B4.values, HVd.values, blk(30).values
pool = B4v_ & HVv; kday = (pool & BLv).sum(1); pl = []
for sd in range(50):
    rng = np.random.default_rng(sd); Bm = np.zeros_like(B4v_)
    for i in np.where(kday > 0)[0]:
        js = np.where(pool[i])[0]; Bm[i, rng.choice(js, size=kday[i], replace=False)] = True
    pl.append(summ(accx(prep(trades(B4 & ~pd.DataFrame(Bm, index=days, columns=syms)))))[1]["bo2021"])
pl = np.array(pl); k2 = "H2 chan ban30 (dao dong manh)"; RES[k2].update(pl_tv=round(float(np.median(pl)), 2), hon_pl=f"{int((pl < RES[k2]['bo2021']).sum())}/50")
print("H2 placebo", RES[k2], round(time.time()-t0), flush=True)
# ---------------- HUONG 4: ban khi VN-Index gay ----------------
vni = idx["close"].reindex(days).ffill().values
def exit_plan(d, n, sel):
    d = prep(d); ma = pd.Series(vni).rolling(n).mean().values; ch = np.zeros(len(d), bool)
    for r in d[sel].itertuples():
        j = syms.get_loc(r.ma)
        for k in range(r.e, r.x - 1):
            if vni[k] < ma[k]:
                m = k + 1
                while m < r.x and not np.isfinite(Ov_[m, j]): m += 1
                if m < r.x: d.at[r.Index, "x"] = m; d.at[r.Index, "gia_ra"] = Ov_[m, j]; ch[d.index.get_loc(r.Index)] = True
                break
    d["lai_moi"] = d.gia_ra*(1-COST)/(d.gia_vao*(1+COST)) - 1; d["ban_som"] = ch; return d
H4 = {}
for n in (50, 20, 100):
    de_ = exit_plan(d0, n, d0.hv.values); y, R = summ(accx(de_)); R["so_lenh_ban_som"] = int(de_.ban_som.sum()); chk(f"H4 ban khi VNI < MA{n} (dao dong manh)", y, R); H4[n] = de_
de_ = exit_plan(d0, 50, np.ones(len(d0), bool)); y, R = summ(accx(de_)); chk("H4 tham khao: MA50 moi lenh", y, R)
z = H4[50]; z = z[d0.hv.values & (d0.nam.values != 2021)]; H4L = {}
W_, L_ = .15, -.10
for g, zz in [("ca ky", z), ("13-19", z[pd.to_datetime(z.ngay).dt.year <= 2019]), ("20-26", z[pd.to_datetime(z.ngay).dt.year >= 2020])]:
    dl = zz.lai_moi - zz.lai; H4L[g] = dict(n=len(zz), pct_ban_som=round(zz.ban_som.mean()*100, 1), lai_cu=round(zz.lai.mean()*100, 2), lai_moi=round(zz.lai_moi.mean()*100, 2), t=round(st.ttest_1samp(dl, 0).statistic, 2))
    for gg, mm in [("thua_lon", zz.lai <= L_), ("thang_lon", zz.lai >= W_), ("khac", (zz.lai > L_) & (zz.lai < W_))]:
        h = mm & zz.ban_som; H4L[g][gg] = f"{int(h.sum())}/{int(mm.sum())}: {zz.lai[h].mean()*100:.1f}->{zz.lai_moi[h].mean()*100:.1f}" if h.any() else f"0/{int(mm.sum())}"
print("H4 danh sach lenh", H4L, flush=True)
nb = int(H4[50].ban_som.sum()); pl = []
for sd in range(50):
    rng = np.random.default_rng(sd); q = prep(d0)
    for ii in rng.choice(hv_idx, size=nb, replace=False):
        r = q.loc[ii]; j = syms.get_loc(r.ma); cand = [m for m in range(r.e + 1, r.x) if np.isfinite(Ov_[m, j])]
        if cand: m = int(rng.choice(cand)); q.at[ii, "x"] = m; q.at[ii, "gia_ra"] = Ov_[m, j]
    pl.append(summ(accx(q))[1]["bo2021"])
pl = np.array(pl); k4 = "H4 ban khi VNI < MA50 (dao dong manh)"; RES[k4].update(pl_tv=round(float(np.median(pl)), 2), hon_pl=f"{int((pl < RES[k4]['bo2021']).sum())}/50")
print("H4 placebo", RES[k4], round(time.time()-t0), flush=True)
T = pd.DataFrame(RES).T; T.to_csv(OUT + "/b4_tong.csv"); Y = pd.DataFrame(YY).loc[2013:2026]; Y.to_csv(OUT + "/b4_nam.csv")
json.dump({"H1_danh_sach": H1L, "H2_buoc1": H2L, "H4_danh_sach": H4L}, open(OUT + "/b4_danh_sach.json", "w"), ensure_ascii=False, indent=1, default=str)
pd.set_option("display.width", 300); pd.set_option("display.max_columns", 30); print(T.to_string()); print(Y.round(1).to_string())
