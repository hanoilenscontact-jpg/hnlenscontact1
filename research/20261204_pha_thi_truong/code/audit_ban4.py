"""Ra soat loi Ban 4 (LUAT_CHOT_TRUOC_ra_soat_Ban4.md, 04/12/2026)."""
from h_common import *
import re, os
D = "/home/claude/repo/data"
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
Cv = C.values

def acct(d, cost=COST, buy_first=False, no_dup=False):
    ev = {}
    for x in d.itertuples(): ev.setdefault(int(x.vi), []).append(x)
    eq = np.ones(n); cash = 1.0; op = []; inv = np.zeros(n); n_taken = 0
    for i in range(n):
        def do_close():
            nonlocal cash, op
            keep = []
            for p in op:
                if i == p["ri"]: cash += p["amt"]*(p["px"]/p["gv"]-cost)
                else: keep.append(p)
            op = keep
        def do_open():
            nonlocal cash, n_taken
            for x in ev.get(i, []):
                if len(op) >= 10: continue
                if no_dup and any(p["j"] == int(x.j) for p in op): continue
                tot = cash+sum(p["amt"]*Ca[i-1, p["j"]]/p["gv"] for p in op); amt = min(0.1*tot, cash)
                if amt <= 1e-12: continue
                op.append(dict(amt=amt, j=int(x.j), gv=x.gv, ri=int(x.ri), px=x.px)); cash -= amt; n_taken += 1
        if buy_first: do_open(); do_close()
        else: do_close(); do_open()
        mv = sum(p["amt"]*Ca[i, p["j"]]/p["gv"] for p in op if i < p["ri"])
        eq[i] = cash+mv; inv[i] = mv/eq[i] if eq[i] > 0 else 0
    s = pd.Series(eq, index=cal)
    y = s.resample("YE").last().pct_change(); y.index = y.index.year
    dd = s.groupby(s.index.year).apply(lambda z: (z/z.cummax()-1).min())
    iv = pd.Series(inv, index=cal).groupby(cal.year).mean()
    cagr = (s.iloc[-1]/s[s.index >= "2013-01-01"].iloc[0])**(1/((s.index[-1]-pd.Timestamp("2013-01-02")).days/365.25))-1
    return y.reindex(YRS)*100, dd.reindex(YRS)*100, iv.reindex(YRS)*100, cagr*100, n_taken

y0, dd0, iv0, cg0, nt0 = acct(d0 := trades(t1.pick(B4)))
print(f"Ban 4: {len(d0)} lenh, CAGR {cg0:.2f}%, lenh thuc hien {nt0}")
TAB = pd.DataFrame({"Ban4": y0}); SUT = pd.DataFrame({"Ban4": dd0}); NOTE = {}

def add(name, d, **kw):
    y, dd, iv, cg, nt = acct(d, **kw)
    TAB[name] = y; SUT[name] = dd
    diff = y - y0
    NOTE[name] = dict(lenh=len(d), lenh_thuc_hien=nt, CAGR=round(cg, 2), chenh_CAGR=round(cg-cg0, 2),
                      nam_lech_2diem=int((diff.abs() >= 2).sum()), nam_kem_hon=int((diff < -1e-9).sum()),
                      sut_te_nhat=round(float(dd.min()), 1))
    return y

# ---------- 1. ma chua len HOSE ----------
u = pd.read_csv(f"{D}/universe_history.csv")
h = u[u.exchange == "HOSE"].copy()
m = h.reason.fillna("").str.extract(r"Ngày\s*(\d{1,2}/\d{1,2}/\d{4}),\s*ngày hủy (niêm yết|ĐKGD)")
h["move"] = pd.to_datetime(m[0], dayfirst=True)
mv = h.dropna(subset=["move"]).set_index("symbol")["move"]
B4m = B4.copy(); pre = pd.DataFrame(False, index=cal, columns=C.columns)
for s, dt in mv.items():
    if s in B4m.columns: B4m.loc[B4m.index <= dt, s] = False; pre.loc[pre.index <= dt, s] = True
d0["truoc_HOSE"] = [bool(pre.at[x.ngay, x.ma]) for x in d0.itertuples()]
z = d0[d0.truoc_HOSE]
print(f"\n[1] {len(mv)} ma co ngay chuyen len HOSE. Lenh Ban 4 truoc ngay chuyen: {len(z)} "
      f"(TB {z.r.mean()*100:.2f}%, trung vi {z.r.median()*100:.2f}%, tong lai {z.r.sum()*100:.0f} / {d0.r.sum()*100:.0f} diem)")
print(z.groupby("ma").agg(lenh=("r", "size"), lai_tb=("r", "mean"), tu=("ngay", "min"), den=("ngay", "max")).assign(lai_tb=lambda q: (q.lai_tb*100).round(1)).to_string())
print("theo nam:", z.groupby("nam").size().to_dict())
d1 = trades(t1.pick(B4m)); add("1_bo_truoc_HOSE", d1)
# dem ma HOSE hien tai co >=3 phien vuot 7,5% tu 2013 (ngoai giai doan truoc chuyen san da biet)
R = C.pct_change(fill_method=None); big = (R.abs() > 0.075) & ~pre & (C.index >= "2013-01-01")[:, None]
hose_cols = [c for c in C.columns if t1.ex.get(c) == "HOSE"]
cnt = big[hose_cols].sum(); sus = cnt[cnt >= 3]
d0["ma_nghi_van"] = d0.ma.isin(sus.index)
print(f"    Ma HOSE (ngoai 47 ma tren) co >=3 phien vuot ±7,5% tu 2013: {len(sus)} ma; lenh Ban 4 tren cac ma nay: {int(d0.ma_nghi_van.sum())}")

# ---------- 2. du lieu bat thuong trong lenh ----------
flag, mx = [], []
for x in d0.itertuples():
    j, vi, ri = int(x.j), int(x.vi), int(x.ri)
    w = Cv[vi-1:ri+1, j]; w = w[~np.isnan(w)]
    r_ = np.abs(np.diff(w)/w[:-1]) if len(w) > 1 else np.array([0])
    gap = abs(Oa[vi, j]/Ca[vi-1, j]-1)
    mxx = max(r_.max() if len(r_) else 0, gap); mx.append(mxx); flag.append(mxx > 0.075)
d0["max_bien_dong"] = mx; d0["bat_thuong"] = flag
f = d0[d0.bat_thuong]
print(f"\n[2] Lenh co phien vuot ±7,5% trong luc giu: {len(f)} / {len(d0)}; trung vi {f.r.median()*100:.2f}% vs con lai {d0[~d0.bat_thuong].r.median()*100:.2f}%; "
      f"tong lai {f.r.sum()*100:.0f} / {d0.r.sum()*100:.0f} diem")
ca = pd.read_csv(f"{D}/corporate_actions.csv", parse_dates=["ex_date"]) if os.path.exists(f"{D}/corporate_actions.csv") else None
top = d0.sort_values("r", ascending=False).head(20).copy()
def ev_in(x):
    if ca is None: return ""
    q = ca[(ca.symbol == x.ma) & (ca.ex_date > x.ngay) & (ca.ex_date <= cal[int(x.ri)])] if "ma" not in ca.columns else ca[(ca.ma == x.ma) & (ca.ex_date > x.ngay) & (ca.ex_date <= cal[int(x.ri)])]
    return ";".join(f"{a.ex_date.date()} {a.type} {a.ratio}" for a in q.itertuples()) if len(q) else ""
top["su_kien_trong_lenh"] = [ev_in(x) for x in top.itertuples()]
top["r"] = (top.r*100).round(1); top["max_bien_dong"] = (top.max_bien_dong*100).round(1)
print("20 lenh lai lon nhat:"); print(top[["ngay", "ma", "r", "max_bien_dong", "bat_thuong", "truoc_HOSE", "su_kien_trong_lenh"]].to_string(index=False))
d2 = d0[~d0.bat_thuong]; add("2_bo_lenh_bat_thuong", d2)

# ---------- 3. tran luc mua, khong biet gia mo cua truoc ----------
U_real = (t1.val20 >= 3e9) & C.notna() & pd.DataFrame(np.repeat(np.array([t1.ex.get(c) == "HOSE" for c in C.columns])[None, :], n, 0), index=cal, columns=C.columns)
base_real = (clv >= .65)&(clv <= .85)&(C > C.shift(1))&(ma(5) > ma(20))&(t1.sc >= 2)&U_real&t1.VNIup
B4_real = base_real&(VR >= 1.0)&(pct >= .88)
pk = t1.pick(B4_real)
gap_next = (O.shift(-1)/C-1)
pk["gap"] = [gap_next.at[x.ngay, x.ma] for x in pk.itertuples()]
n_tran = int((pk.gap >= 0.068).sum()); n_nan = int(pk.gap.isna().sum())
pk3 = pk[(pk.gap < 0.068)][["ngay", "ma"]]
d3 = trades(pk3)
print(f"\n[3] Chon top 3 khong biet gia mo cua: {len(pk)} lenh dat; mo cua >= +6,8% (khong khop): {n_tran}; khong giao dich hom sau: {n_nan}; con {len(d3)} lenh")
add("3_tran_khong_thay_the", d3)

# ---------- 4. san luc ban ----------
def floor_exit(d):
    d = d.copy(); k_ = 0
    for k, x in enumerate(d.itertuples()):
        j, ri = int(x.j), int(x.ri)
        if ri >= n or np.isnan(Cv[ri, j]) or Cv[ri, j] > Ca[ri-1, j]*0.93*1.003: continue
        e = ri+1
        while e < n:
            if np.isnan(Oa[e, j]): e += 1; continue
            if Oa[e, j] <= Ca[e-1, j]*0.93*1.003: e += 1; continue
            break
        if e >= n: continue
        d.at[k, "ri"] = e; d.at[k, "px"] = Oa[e, j]; d.at[k, "r"] = Oa[e, j]/x.gv-1-COST; k_ += 1
    return d, k_
d4, nf = floor_exit(d0)
print(f"\n[4] Lenh dong cua o gia san dung phien ban: {nf}; lai TB cac lenh nay doi tu {d0.r[d4.r != d0.r].mean()*100:.2f}% thanh {d4.r[d4.r != d0.r].mean()*100:.2f}%")
add("4_san_khi_ban", d4)

# ---------- 5, 6, 7 ----------
add("5_mua_truoc_ban_sau", d0, buy_first=True)
dup = 0; held = {}
for x in d0.sort_values("vi").itertuples():
    if any(v[0] == x.ma and v[1] > x.vi for v in held.values()): dup += 1
    held[x.Index] = (x.ma, x.ri)
print(f"\n[6] Lenh mua lai ma dang giu (truoc khi gioi han 10 lenh): {dup}")
add("6_khong_mua_ma_dang_giu", d0, no_dup=True)
for c_ in (0.004, 0.005, 0.006): add(f"7_phi_{c_*100:.1f}%", d0, cost=c_)

# ---------- 8. ma huy niem yet chi co trong stocks_delisted ----------
sl = set(x[:-4] for x in os.listdir(f"{D}/stocks_long")); sd = set(x[:-4] for x in os.listdir(f"{D}/stocks_delisted"))
print(f"\n[8] Ma HOSE chi co gia trong stocks_delisted: {len(set(h.symbol) & (sd - sl))}; ma HOSE khong co gia nao: {len(set(h.symbol) - sl - sd)}")

# ---------- 9. gop ----------
B4c = B4_real.copy()
for s, dt in mv.items():
    if s in B4c.columns: B4c.loc[B4c.index <= dt, s] = False
pk9 = t1.pick(B4c); pk9["gap"] = [gap_next.at[x.ngay, x.ma] for x in pk9.itertuples()]
d9, _ = floor_exit(trades(pk9[pk9.gap < 0.068][["ngay", "ma"]]))
y9 = add("9_gop_thuc_te_phi_0.4%", d9, cost=0.004, buy_first=True, no_dup=True)
_, _, iv9, _, _ = acct(d9, cost=0.004, buy_first=True, no_dup=True)

# ---------- mo ta ----------
etf = pd.read_csv(f"{D}/stocks_long/E1VFVN30.csv", parse_dates=["date"]).set_index("date")["close"] if os.path.exists(f"{D}/stocks_long/E1VFVN30.csv") else None
TAB["VN-Index"] = (vni*100).reindex(YRS)
if etf is not None:
    ye = etf.resample("YE").last().pct_change(); ye.index = ye.index.year; TAB["ETF_VN30"] = (ye*100).reindex(YRS)
TAB["von_nam_im_B4_%"] = 100-iv0
print("\n=== Lai tai khoan moi nam (%) ==="); print(TAB.round(1).to_string())
print("\n=== Sut von lon nhat trong nam (%) ==="); print(SUT.round(1).to_string())
N = pd.DataFrame(NOTE).T; print("\n=== Tom tat ==="); print(N.to_string())
TAB.to_csv("audit_tung_nam.csv"); SUT.to_csv("audit_sut.csv"); N.to_csv("audit_tom_tat.csv")
d0.to_csv("audit_lenh_ban4.csv", index=False); d9.to_csv("audit_lenh_gop.csv", index=False)
