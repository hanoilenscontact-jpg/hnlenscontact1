"""Phan E (ngay ETF co cau) va Phan D (do dong duc tin hieu 52 tuan) - theo LUAT_CHOT_TRUOC.md."""
import numpy as np, pandas as pd, os
from scipy.stats import spearmanr
BASE = "/home/claude/repo/research/20261129_t25_tran_san/code/run_t25.py"
exec(open(BASE).read().split("# ===================== PHAN M")[0].replace('open(os.path.join(OUT, "ket_qua.txt"), "w")', 'open(os.devnull, "w")'))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out")
log = open(os.path.join(OUT, "ket_qua.txt"), "w")
def P(*a):
    s = " ".join(str(x) for x in a); print(s); log.write(s + "\n")

# ---------- lich ngay co cau ----------
dset = pd.Series(np.arange(T), index=days)
def on_or_before(ts):
    i = days.searchsorted(ts, side="right") - 1
    return i if i >= 0 and (ts - days[i]).days <= 5 else None
R_foreign, R_dom = [], []
for y in range(2010, 2027):
    for m in (3, 6, 9, 12):
        fr = pd.date_range(f"{y}-{m:02d}-01", periods=31, freq="D")
        fr = [d for d in fr if d.month == m and d.weekday() == 4][2]
        i = on_or_before(fr)
        if i is not None and days[i] <= days[-1]: R_foreign.append(i)
    if y >= 2015:
        for m in (2, 8):
            mon = [d for d in pd.date_range(f"{y}-{m:02d}-01", periods=7, freq="D") if d.weekday() == 0][0]
            i = on_or_before(mon - pd.Timedelta(days=1))
            if i is not None: R_dom.append(i)
Rset = sorted(set(R_foreign + R_dom))
isR = np.zeros(T, bool); isR[Rset] = True
fri = np.array([d.weekday() == 4 for d in days])
# phien cuoi tuan (de placebo bao gom ca tuan nghi thu Sau)
wk = pd.Series(days).dt.to_period("W").values
lastwk = np.r_[wk[1:] != wk[:-1], True]
placebo_day = lastwk & ~isR & (yr >= 2010)
P(f"So ngay co cau: ngoai {len(R_foreign)}, noi {len(R_dom)}, tong {len(Rset)}; ngay placebo {placebo_day.sum()}")

hot = elig & (V >= 3 * avg20)
Em = hot & (r <= -0.01); Ep = hot & (r >= 0.01)
P(f"Ma E- ngay co cau: {int((Em & isR[:,None]).sum())}; E+: {int((Ep & isR[:,None]).sum())}")
O1 = sh(O, 1)
def exit_ret(k, fee):
    ex = np.full((T, S), np.nan); done = np.zeros((T, S), bool)
    for j in range(6):
        Cj = sh(C, 1 + k + j); Fj = sh(floor_, 1 + k + j) if j < 5 else np.zeros_like(done)
        ok = ~done & ~np.isnan(Cj) & ~Fj
        ex[ok] = Cj[ok]; done |= ok
    g = ex / O1 - 1
    net = (1 + g) * (1 - fee) / (1 + fee) - 1
    gc = sh(C, 1 + k) / O1 - 1
    mkt = np.nanmean(np.where(elig & ~np.isnan(gc), gc, np.nan), axis=1, keepdims=True)
    return net, mkt, gc - mkt
P("\nPHAN E: mua ma bi ETF ban (E-) o mo cua R+1, vuot ro sau phi; so voi placebo cung dieu kien")
res = {}
for fee in (0.0015, 0.0025):
    P(f"--- phi {fee*100:.2f}%/chieu ---")
    for k in (3, 5, 10):
        net, mkt, gex = exit_ret(k, fee)
        exc = net - mkt
        for lab, dm in [("ngay co cau", isR), ("placebo", placebo_day)]:
            me, te, nd, ne, s = clustered(exc, Em & dm[:, None])
            res[(lab, k, fee)] = s
            P(f"  E- {lab} k={k}: {me*100:+.2f}%/lenh (t {te:.1f}, {ne} lenh, {nd} ngay)")
        a, b = res[("ngay co cau", k, fee)], res[("placebo", k, fee)]
        P(f"     hon placebo: {(a.mean()-b.mean())*100:+.2f}%")
        if fee == 0.0015:
            mp, tp, _, npp, _ = clustered(gex, Ep & isR[:, None])
            P(f"  (mo ta) E+ ngay co cau k={k}: vuot ro truoc phi {mp*100:+.2f}% (t {tp:.1f}, {npp} ma)")
P("\nWalk-forward E- ngay co cau (phi 0,15%):")
allt = []; pos = ny = 0; rows = []
for y in range(2013, 2027):
    best, bk = -9, 5
    for k in (3, 5, 10):
        s = res[("ngay co cau", k, 0.0015)]; tr = s[(s.index.year >= y-3) & (s.index.year < y)]
        if len(tr) and tr.mean() > best: best, bk = tr.mean(), k
    te = res[("ngay co cau", bk, 0.0015)]; te = te[te.index.year == y]
    te2 = res[("ngay co cau", bk, 0.0025)]; te2 = te2[te2.index.year == y]
    if len(te): allt.append(te); ny += 1; pos += te.mean() > 0
    P(f"  {y}: k={bk} | {te.mean()*100 if len(te) else np.nan:+.2f}%/lenh ({len(te)} ngay) | phi 0,25%: {te2.mean()*100 if len(te2) else np.nan:+.2f}%")
    rows.append(dict(nam=y, k=bk, vuot=te.mean()*100 if len(te) else np.nan, so_ngay=len(te)))
a = pd.concat(allt)
P(f"  => 2013-2026 test: {a.mean()*100:+.2f}%/lenh (t {a.mean()/(a.std()/np.sqrt(len(a))):.1f}, {len(a)} ngay), nam duong {pos}/{ny}")
pd.DataFrame(rows).to_csv(os.path.join(OUT, "E_walkforward.csv"), index=False)

# ---------- PHAN D ----------
P("\nPHAN D: do dong duc tin hieu 52 tuan")
Hmax = pd.DataFrame(H).rolling(250, min_periods=250).max().values
sig = C / Hmax
v5 = pd.DataFrame(V).rolling(5, min_periods=4).mean().values
v20p = sh(pd.DataFrame(V).rolling(20, min_periods=15).mean().values, -5)
ratio = v5 / v20p
fwd = sh(C, 20) / C - 1
wk_idx = np.where(lastwk & (yr >= 2010))[0]
rows = []
for t in wk_idx:
    m = elig[t] & ~np.isnan(sig[t]) & np.isfinite(ratio[t])
    if m.sum() < 60 or np.isnan(fwd[t]).all(): continue
    s = np.where(m, sig[t], -np.inf); top = np.argsort(-s)[:20]
    cr = np.nanmedian(ratio[t][top]) - np.nanmedian(ratio[t][m])
    mf = m & ~np.isnan(fwd[t])
    if mf.sum() < 60 or np.isnan(fwd[t][top]).sum() > 5: continue
    out = np.nanmean(fwd[t][top]) - np.nanmean(fwd[t][mf])
    rows.append(dict(ngay=days[t], crowd=cr, vuot20=out))
D = pd.DataFrame(rows).set_index("ngay")
D["q80"] = D.crowd.rolling(156, min_periods=150).quantile(0.8).shift(1)  # 3 nam tuan truoc do
Ds = D.iloc[::4]
rho, p = spearmanr(Ds.crowd, Ds.vuot20)
P(f"  2010-2026, {len(Ds)} ky 4 tuan khong chong: Spearman {rho:+.3f} (p {p:.3f})")
for a_, b_ in [(2010, 2015), (2016, 2022), (2023, 2026)]:
    x = Ds[(Ds.index.year >= a_) & (Ds.index.year <= b_)]
    rr, pp = spearmanr(x.crowd, x.vuot20)
    P(f"  {a_}-{b_}: Spearman {rr:+.3f} (p {pp:.3f}, {len(x)} ky) | do dong duc TB {x.crowd.mean():+.3f}")
F = Ds.dropna(subset=["q80"]); flag = F.crowd > F.q80
P(f"  Co 'dong' (>p80 3 nam truoc), {F.index[0].year}-2026: vuot 20 phien khi dong {F.vuot20[flag].mean()*100:+.2f}% ({flag.sum()} ky) vs khong {F.vuot20[~flag].mean()*100:+.2f}% ({(~flag).sum()} ky)")
P("  Tung nam (TB vuot 20 phien %: dong | khong; do dong duc TB):")
for y, g in F.groupby(F.index.year):
    fl = g.crowd > g.q80
    P(f"    {y}: {g.vuot20[fl].mean()*100 if fl.any() else np.nan:+.2f} ({fl.sum()}) | {g.vuot20[~fl].mean()*100:+.2f} ({(~fl).sum()}) | {g.crowd.mean():+.3f}")
D.to_csv(os.path.join(OUT, "D_dong_duc_tuan.csv"))
log.close()
