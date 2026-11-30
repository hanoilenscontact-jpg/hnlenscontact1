"""Kiem tra bat buoc (LUAT muc 7):
(1) khong nhin truoc: cat du lieu o 3 cuoi thang, tinh lai, so voi ban toan bo;
(2) tinh lai doc lap (cach cham, tung ma) mot so tin hieu o ngay/ma ngau nhien."""
import numpy as np, pandas as pd
import common2 as C, signals2 as G2, panel

P = panel.get()
M, c = C.market(P)
full = {k: f(c) for k, f in G2.SIGNALS.items()}
days = M.days

print("(1) KIEM TRA NHIN TRUOC")
bad_total = 0
for cut_date in ["2015-06-30", "2019-10-31", "2024-03-29"]:
    cut = int(np.searchsorted(days, pd.Timestamp(cut_date), side="right")) - 1
    Pt = {k: (v[:cut + 1] if (hasattr(v, "shape") and v.ndim >= 1 and v.shape[0] == len(days)) else v) for k, v in P.items()}
    Mt, ct = C.market(Pt)
    G2._PD.clear()
    me_true = [t for t in c.ME if t < cut]
    worst = []
    for k, f in G2.SIGNALS.items():
        a = f(ct)[me_true]; b = full[k][me_true]
        both = np.isfinite(a) & np.isfinite(b)
        diff = np.nanmax(np.abs(a[both] - b[both])) if both.any() else 0.0
        nan_mis = int((np.isfinite(a) != np.isfinite(b)).sum())
        if diff > 1e-9 or nan_mis > 0:
            bad_total += 1
            worst.append(f"{k}: lech max {diff:.2e}, khac NaN {nan_mis}")
    print(f"  cat o {days[cut].date()}: {'KHONG LECH' if not worst else 'LECH -> ' + '; '.join(worst)}")
print("  => tong so cap (diem cat, tin hieu) bi lech:", bad_total)

print("\n(2) TINH LAI DOC LAP (cach cham)")
rng = np.random.default_rng(7)
mk = pd.Series(c.mkt_d, index=days)
r = pd.DataFrame(M.r, index=days, columns=M.syms)
fails = 0
checks = 0
for _ in range(30):
    k = rng.integers(70, c.K - 1)
    t = c.ME[k]
    cand = np.where(M.elig[t])[0]
    j = rng.choice(cand); s = M.syms[j]
    # Mom12m
    cm = pd.Series(c.Cm[:, j])
    v = cm.iloc[k - 1] / cm.iloc[k - 12] - 1
    got = full["Mom12m"][t, j]
    # IdioVolAHT: hoi quy 250 phien
    w = pd.DataFrame({"y": r[s].iloc[t - 249:t + 1], "x": mk.iloc[t - 249:t + 1]}).dropna()
    X = np.column_stack([np.ones(len(w)), w.x]); bb = np.linalg.lstsq(X, w.y, rcond=None)[0]
    e = w.y - X @ bb; v2 = -np.sqrt((e ** 2).mean())
    got2 = full["IdioVolAHT"][t, j]
    # CoskewACX
    lw = np.log1p(w); xd = lw.y - lw.y.mean(); yd = lw.x - lw.x.mean()
    v3 = -((xd * yd ** 2).mean() / (xd.std(ddof=0) * yd.var(ddof=0)))
    got3 = full["CoskewACX"][t, j]
    # Beta 60 thang
    ym = pd.Series(c.RM[k - 59:k + 1, j]); xm = pd.Series(c.mkt_m[k - 59:k + 1])
    ok = ym.notna() & xm.notna()
    v4 = np.cov(ym[ok], xm[ok], ddof=0)[0, 1] / xm[ok].var(ddof=0) if ok.sum() >= 20 else np.nan
    got4 = full["Beta"][t, j]
    # MaxRet trong thang
    a0 = c.ME[k - 1] + 1
    v5 = -np.nanmax(M.r[a0:t + 1, j]); got5 = full["MaxRet"][t, j]
    for nm, v_, g_ in [("Mom12m", v, got), ("IdioVolAHT", v2, got2), ("CoskewACX", v3, got3), ("Beta", v4, got4), ("MaxRet", v5, got5)]:
        if not (np.isfinite(v_) and np.isfinite(g_)): continue
        checks += 1
        if abs(v_ - g_) > 1e-6 * max(1, abs(v_)):
            fails += 1; print(f"  LECH {nm} {s} {days[t].date()}: cham={v_:.6g} nhanh={g_:.6g}")
print(f"  so phep so: {checks}, so lech: {fails}")

# (3) Corwin-Schultz 1 ma 1 thang, tinh tay
k = c.K - 30; t = c.ME[k]; j = np.where(M.elig[t])[0][0]; a0 = c.ME[k - 1] + 1
H, L = M.H[a0:t + 1, j], M.L[a0:t + 1, j]
vals = []
for i in range(1, len(H)):
    b = np.log(H[i] / L[i]) ** 2 + np.log(H[i - 1] / L[i - 1]) ** 2
    g = np.log(max(H[i], H[i - 1]) / min(L[i], L[i - 1])) ** 2
    kk = 3 - 2 * np.sqrt(2); al = (np.sqrt(2 * b) - np.sqrt(b)) / kk - np.sqrt(g / kk)
    vals.append(max(2 * (np.exp(al) - 1) / (1 + np.exp(al)), 0))
print(f"\n(3) Corwin-Schultz {M.syms[j]} {days[t].date()}: cham={np.mean(vals):.6g} nhanh={full['BidAskSpread'][t, j]:.6g}")
