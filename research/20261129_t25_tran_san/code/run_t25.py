"""Phan M (hang ve T+2) va Phan L (tran/san) - theo LUAT_CHOT_TRUOC.md."""
import numpy as np, pandas as pd, sys, os
OUT = os.path.join(os.path.dirname(__file__), "..", "out"); os.makedirs(OUT, exist_ok=True)
z = np.load("/home/claude/cache/panel_ssrn.npz", allow_pickle=True)
O, H, L, C, V, LIM = (z[k].astype(float) for k in ["O", "H", "L", "C", "V", "LIM"])
days = pd.DatetimeIndex(z["days"]); syms = z["syms"]
T, S = C.shape
yr = days.year.values
etf = np.array([s.startswith(("E1VF", "FUE", "FUC")) for s in syms])

def sh(A, k):  # A[t+k]
    B = np.full_like(A, np.nan)
    if k > 0: B[:-k] = A[k:]
    elif k < 0: B[-k:] = A[:k]
    else: B = A.copy()
    return B

r = C / sh(C, -1) - 1
avg20 = pd.DataFrame(V).rolling(20, min_periods=15).mean().shift(1).values
hist = np.cumsum(~np.isnan(C), axis=0)
elig = (avg20 >= 1e9) & (hist >= 250) & ~np.isnan(C) & ~etf[None, :]
elig &= (yr >= 2009)[:, None]
post = days >= "2016-01-04"
ceil_ = (r >= LIM - 0.006) & (C >= H * 0.999)
floor_ = (r <= -(LIM - 0.006)) & (C <= L * 1.001)
f = 0.0015
log = open(os.path.join(OUT, "ket_qua.txt"), "w")
def P(*a):
    s = " ".join(str(x) for x in a); print(s); log.write(s + "\n")

def xs_excess(Y, mask=elig):
    """tru TB cat ngang cung ngay (doi chung = chon ma ngau nhien)"""
    Ym = np.where(mask & ~np.isnan(Y), Y, np.nan)
    mu = np.nanmean(Ym, axis=1, keepdims=True)
    return Y - mu

def clustered(X, ev):
    """TB theo ngay roi t tren cac ngay. tra (mean, t, so ngay, so su kien, series theo ngay)"""
    Xe = np.where(ev & ~np.isnan(X), X, np.nan)
    n = (~np.isnan(Xe)).sum(1)
    dm = np.where(n > 0, np.nansum(np.nan_to_num(Xe), 1) / np.maximum(n, 1), np.nan)
    dm = pd.Series(dm, index=days).dropna()
    if len(dm) < 3: return np.nan, np.nan, len(dm), int(n.sum()), dm
    return dm.mean(), dm.mean() / (dm.std() / np.sqrt(len(dm))), len(dm), int(n.sum()), dm

# ===================== PHAN M =====================
P("=" * 70); P("PHAN M: mua phien T (soi dong), T+1 va T+2 tang -> phien T+3 ?")
r1, r2 = sh(r, 1), sh(r, 2)
base = elig & (r > 0) & (r1 > 0) & (r2 > 0) & ~np.isnan(sh(C, 3))
E = base & (V >= 1.5 * avg20)
C1 = base & (V < 1.0 * avg20)
Y = {
    "Y1 lai phien T+3": sh(C, 3) / sh(C, 2) - 1,
    "Y2 rut chan cuoi T+2 (dong/cao)": sh(C, 2) / sh(H, 2) - 1,
    "Y3 mo cua T+3 so dong T+2": sh(O, 3) / sh(C, 2) - 1,
    "Y4 dong T+2 -> dong T+5": sh(C, 5) / sh(C, 2) - 1,
}
Mrows = []
for name, Yv in Y.items():
    # tru TB cung ngay cua chinh dai luong do (Y2: dung ngay T+2 cua moi ma -> cung hang t)
    X = xs_excess(Yv)
    P("\n" + name + " (da tru TB ca ro cung ngay, %)")
    for lab, per in [("2009-2015 (T+3)", ~post), ("2016-2026 (T+2)", post)]:
        pm = per[:, None]
        me, te, nde, ne, de = clustered(X, E & pm)
        mc, tc, ndc, nc, dc = clustered(X, C1 & pm)
        both = pd.concat([de, dc], axis=1, keys=["e", "c"]).dropna()
        d = both.e - both.c
        td = d.mean() / (d.std() / np.sqrt(len(d)))
        raw_e = np.nanmean(np.where(E & pm, Yv, np.nan)) * 100
        P(f"  {lab}: E {me*100:+.3f}% (t {te:.1f}, {ne} su kien) | C1 {mc*100:+.3f}% (t {tc:.1f}, {nc}) | E-C1 {d.mean()*100:+.3f}% (t {td:.1f}, {len(d)} ngay chung) | E tho {raw_e:+.3f}%")
        Mrows.append(dict(do=name, ky=lab, E=me * 100, tE=te, nE=ne, C1=mc * 100, nC1=nc, E_C1=d.mean() * 100, t_E_C1=td))
pd.DataFrame(Mrows).to_csv(os.path.join(OUT, "phanM_tong.csv"), index=False)

# tung nam, Y1
X1 = xs_excess(Y["Y1 lai phien T+3"])
P("\nY1 tung nam (E da tru ro, %; E-C1 %; ty le phien T+3 giam o E vs C1):")
yrows = []
Y1raw = Y["Y1 lai phien T+3"]
for y in range(2009, 2027):
    pm = (yr == y)[:, None]
    me, te, _, ne, de = clustered(X1, E & pm)
    mc, _, _, nc, dc = clustered(X1, C1 & pm)
    both = pd.concat([de, dc], axis=1, keys=["e", "c"]).dropna()
    pe = np.nanmean(np.where(E & pm, Y1raw < 0, np.nan) .astype(float)[E & pm]) * 100 if ne else np.nan
    pc = np.nanmean((Y1raw < 0)[C1 & pm]) * 100 if nc else np.nan
    P(f"  {y}: E {me*100:+.2f}% (n {ne}) | C1 {mc*100:+.2f}% (n {nc}) | E-C1 {(both.e-both.c).mean()*100:+.2f}% | %giam E {pe:.0f} vs C1 {pc:.0f}")
    yrows.append(dict(nam=y, E=me * 100, nE=ne, C1=mc * 100, nC1=nc, E_C1=(both.e - both.c).mean() * 100, giam_E=pe, giam_C1=pc))
pd.DataFrame(yrows).to_csv(os.path.join(OUT, "phanM_tung_nam.csv"), index=False)

# Fama-MacBeth
P("\nHoi quy Fama-MacBeth: lai d+1 theo GTGD bat thuong (log V/TB20) o d, d-1, d-2 + lai d, d-1, d-2")
abv = np.log(np.where(V > 0, V, np.nan) / avg20)
Xs = [abv, sh(abv, -1), sh(abv, -2), r, sh(r, -1), sh(r, -2)]
names = ["GT d", "GT d-1", "GT d-2", "lai d", "lai d-1", "lai d-2"]
yy = sh(r, 1)
coefs = []
for t in range(T):
    m = elig[t] & ~np.isnan(yy[t])
    for A in Xs: m &= ~np.isnan(A[t]) & np.isfinite(A[t])
    if m.sum() < 30: coefs.append([np.nan] * 7); continue
    Xm = np.column_stack([np.ones(m.sum())] + [A[t][m] for A in Xs])
    b, *_ = np.linalg.lstsq(Xm, yy[t][m], rcond=None)
    coefs.append(b)
B = pd.DataFrame(coefs, index=days, columns=["c"] + names).dropna()
for lab, per in [("2009-2015 (T+3)", B.index < "2016-01-04"), ("2016-2026 (T+2)", B.index >= "2016-01-04")]:
    b = B[per]
    s = " | ".join(f"{n} {b[n].mean()*1e4:+.1f}bp (t {b[n].mean()/(b[n].std()/np.sqrt(len(b))):.1f})" for n in names[:3])
    P(f"  {lab} ({len(b)} ngay): {s}")
P("  (bp = 1/100 cua 1%; he so = lai ngay d+1 thay doi khi GTGD gap e~2,7 lan binh thuong)")

# ===================== PHAN L =====================
P("\n" + "=" * 70); P("PHAN L: tran / san. Lai rong sau phi tru lai ca ro cung ky (khong phi)")
O1 = sh(O, 1)
cant_buy_ceiling = (O1 / C - 1 >= LIM - 0.006)  # mo cua T+1 van tran
fl_next = {k: sh(floor_, k) for k in range(1, 18)}

def exit_ret(k, fee):
    """lai vao mo cua t+1, ra dong cua t+1+k, doi neu san (toi da 5 phien)."""
    ex = np.full((T, S), np.nan)
    done = np.zeros((T, S), bool)
    for j in range(6):
        Cj = sh(C, 1 + k + j)
        ok = ~done & ~np.isnan(Cj) & ~(fl_next[1 + k + j] if j < 5 else np.zeros_like(done))
        ex[ok] = Cj[ok]; done |= ok
    g = ex / O1 - 1
    net = (1 + g) * (1 - fee) / (1 + fee) - 1
    gc = sh(C, 1 + k) / O1 - 1  # doi chung: ca ro, ra dung ngay
    mkt = np.nanmean(np.where(elig & ~np.isnan(gc), gc, np.nan), axis=1, keepdims=True)
    return net, mkt

share_floor = np.where(elig, floor_, False).sum(1) / np.maximum(elig.sum(1), 1)
L3day = share_floor >= 0.10
ev_defs = {
    "L1 tran": elig & ceil_ & ~cant_buy_ceiling & ~np.isnan(O1),
    "L2 san (GTGD>=TB20)": elig & floor_ & (V >= avg20) & ~np.isnan(O1),
}
P(f"  Ngay tran trong ro: {int((elig&ceil_).sum())}, trong do mo cua T+1 van tran (khong mua duoc): {int((elig&ceil_&cant_buy_ceiling).sum())} ({(elig&ceil_&cant_buy_ceiling).sum()/(elig&ceil_).sum()*100:.0f}%)")
P(f"  Ngay L3 (>=10% ro dong cua san): {int(L3day.sum())} ngay")
results = {}
for fee, flab in [(0.0015, "phi 0,15%/chieu"), (0.0025, "phi 0,25%/chieu")]:
    P(f"\n--- {flab} ---")
    for k in (3, 5, 10):
        net, mkt = exit_ret(k, fee)
        exc = net - mkt
        for name, ev in ev_defs.items():
            me, te, nd, ne, dm = clustered(exc, ev)
            ab = np.nanmean(np.where(ev, net, np.nan)) * 100
            wr = np.nanmean((net > 0)[ev & ~np.isnan(net)]) * 100
            results[(name, k, fee)] = dm
            P(f"  {name} k={k}: vuot ro {me*100:+.2f}%/lenh (t {te:.1f}, {ne} lenh, {nd} ngay) | lai rong tuyet doi {ab:+.2f}%/lenh | thang {wr:.0f}%")
        # L3: ca ro
        bas = np.where(elig, net, np.nan)
        bret = pd.Series(np.nanmean(bas, 1), index=days)
        allm = pd.Series(mkt[:, 0], index=days)
        ev3 = pd.Series(L3day, index=days) & bret.notna()
        # doi chung L3: TB lai ca ro k phien (khong phi) cua moi ngay trong cung nam
        ym = allm.groupby(days.year).transform("mean")
        d3 = (bret - ym)[ev3]
        results[("L3 ban thao ca ro", k, fee)] = d3
        t3 = d3.mean() / (d3.std() / np.sqrt(len(d3))) if len(d3) > 2 else np.nan
        P(f"  L3 ban thao ca ro k={k}: vuot TB nam {d3.mean()*100:+.2f}%/lan (t {t3:.1f}, {len(d3)} lan) | lai rong tuyet doi {bret[ev3].mean()*100:+.2f}%")

# walk-forward chon k
P("\nWALK-FORWARD (train 3 nam -> chon k -> test 1 nam), phi 0,15%/chieu; vuot ro %/lenh TB theo ngay")
wf_rows = []
for name in list(ev_defs) + ["L3 ban thao ca ro"]:
    P(f"  {name}:")
    allt = []
    pos = 0; ny = 0
    for y in range(2012, 2027):
        best, bk = -9, 5
        for k in (3, 5, 10):
            s = results[(name, k, 0.0015)]
            tr = s[(s.index.year >= y - 3) & (s.index.year < y)]
            if len(tr) and tr.mean() > best: best, bk = tr.mean(), k
        s = results[(name, bk, 0.0015)]; te = s[s.index.year == y]
        s2 = results[(name, bk, 0.0025)]; te2 = s2[s2.index.year == y]
        if len(te):
            allt.append(te); ny += 1; pos += te.mean() > 0
        P(f"    {y}: chon k={bk} | test {te.mean()*100 if len(te) else float('nan'):+.2f}%/lenh ({len(te)} ngay) | phi 0,25%: {te2.mean()*100 if len(te2) else float('nan'):+.2f}%")
        wf_rows.append(dict(chien_luoc=name, nam=y, k=bk, vuot=te.mean() * 100 if len(te) else np.nan, so_ngay=len(te), vuot_phi025=te2.mean() * 100 if len(te2) else np.nan))
    a = pd.concat(allt)
    tt = a.mean() / (a.std() / np.sqrt(len(a)))
    P(f"    => 2012-2026 test: {a.mean()*100:+.2f}%/lenh (t {tt:.1f}), nam duong {pos}/{ny}")
pd.DataFrame(wf_rows).to_csv(os.path.join(OUT, "phanL_walkforward.csv"), index=False)
log.close()
