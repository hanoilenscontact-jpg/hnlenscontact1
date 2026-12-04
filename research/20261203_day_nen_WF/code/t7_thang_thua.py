import sys, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import t6_thoat as T6
from engine import *
from t6_thoat import run, SIGS, BH, BL, HI250, MA20, Hf, Lf, Vf, VR
rng = np.random.default_rng(0)

# ---------- chỉ tiêu ----------
rngd = (Hh - L).replace(0, np.nan)
MA50 = Cf.rolling(50).mean(); MA200s = Cf.rolling(200).mean()
LO250 = Lf.rolling(250, min_periods=250).min(); HI250t = Hf.rolling(250, min_periods=250).max()
r1 = Cf.pct_change()
ATR = pd.concat({}) if False else None
tr = pd.DataFrame(np.maximum.reduce([(Hh - L).values, (Hh - Cf.shift(1)).abs().values, (L - Cf.shift(1)).abs().values]), index=days, columns=C.columns)
mabove = (Cf > MA50).where(LIQ).mean(1)
F = {
    'than_nen': (C - O) / rngd, 'bong_tren': (Hh - np.maximum(C, O)) / rngd, 'vi_tri_dong_cua': (C - L) / rngd,
    'gap_mo_cua': O / Cf.shift(1) - 1, 'tang_trong_ngay': C / Cf.shift(1) - 1,
    'lai_5': Cf / Cf.shift(5) - 1, 'lai_20': Cf / Cf.shift(20) - 1, 'lai_60': Cf / Cf.shift(60) - 1, 'lai_120': Cf / Cf.shift(120) - 1,
    'RSI14': RSI14, 'RSI2': RSI2, 'cach_MA20': C / MA20 - 1, 'cach_MA50': C / MA50 - 1, 'cach_MA200': C / MA200s - 1,
    'gia_dinh52': C / HI250t, 'gia_day52': C / LO250,
    'bien_dong_20': r1.rolling(20).std(), 'ATR_pct': tr.rolling(14).mean() / Cf,
    'KL_ty_le': VR, 'KL5_KL60': Vf.rolling(5).mean() / Vf.rolling(60).mean(), 'gia_tri_GD_log': np.log(VAL),
}
FM = {'VNI_lai_20': vni / vni.shift(20) - 1, 'VNI_cach_MA50': vni / vni.rolling(50).mean() - 1, 'do_rong_MA50': mabove,
      'thang_trong_nam': pd.Series(days.month, index=days)}
names = list(F) + list(FM)

def feats(t):
    ri = days.get_indexer(t.sig); ci = C.columns.get_indexer(t.sym)
    X = np.column_stack([F[k].values[ri, ci] for k in F] +
                        [FM[k].reindex(t.sig).values for k in FM])
    return X.astype(float)

def spread_t(x, y, mon, mask):
    """hơn rổ nhóm 20% cao nhất − 20% thấp nhất của chỉ tiêu x; t theo tháng"""
    xm, ym, mm = x[mask], y[mask], mon[mask]
    ok = ~np.isnan(xm); xm, ym, mm = xm[ok], ym[ok], mm[ok]
    if len(xm) < 50: return np.nan, np.nan, np.nan, np.nan
    lo, hi = np.quantile(xm, [0.2, 0.8])
    a = pd.DataFrame({'m': mm, 'y': ym, 'g': np.where(xm >= hi, 1, np.where(xm <= lo, -1, 0))})
    p = a[a.g != 0].groupby(['m', 'g']).y.mean().unstack()
    d = (p[1] - p[-1]).dropna()
    if len(d) < 6: return np.nan, np.nan, lo, hi
    return d.mean() * 100, d.mean() / d.std() * np.sqrt(len(d)), lo, hi

def walk(X, y, yr, mon, years=range(2017, 2027)):
    """mỗi năm: chọn chỉ tiêu |t|>=2 trên dữ liệu trước năm đó, chấm điểm lệnh năm đó"""
    out = []
    for Y in years:
        tr_m = yr < Y; te_m = yr == Y
        if te_m.sum() < 10: continue
        score_te = np.zeros(te_m.sum()); score_tr = np.zeros(tr_m.sum()); nsel = 0
        for j in range(X.shape[1]):
            m, t, lo, hi = spread_t(X[:, j], y, mon, tr_m)
            if np.isnan(t) or abs(t) < 2: continue
            nsel += 1; s = np.sign(t)
            ref = np.sort(X[tr_m, j][~np.isnan(X[tr_m, j])])
            for msk, sc in ((te_m, score_te), (tr_m, score_tr)):
                v = X[msk, j]; pr = np.searchsorted(ref, v) / len(ref)
                sc += s * np.where(np.isnan(v), 0.5, pr)
        if nsel == 0:
            out.append((Y, 0, np.nan, np.nan, y[te_m].mean())); continue
        thr = np.median(score_tr)
        yt = y[te_m]; top = score_te > thr
        out.append((Y, nsel, yt[top].mean() if top.any() else np.nan, yt[~top].mean() if (~top).any() else np.nan, yt.mean()))
    return pd.DataFrame(out, columns=['nam', 'so_chi_tieu', 'nua_tren', 'nua_duoi', 'tat_ca'])

def gap(w):
    w = w.dropna(); return (w.nua_tren - w.nua_duoi).mean() * 100

sets = {}
for key, nm in (('C doi chung gan dinh 88%', 'C'), ('A nen gan dinh VNI>MA50', 'A')):
    sig, k, asc, flo = SIGS[key]
    sets[nm] = run(sig, k, asc, flo, 'G15')
s = (DIST <= 1.05).mul(pd.Series(days >= pd.Timestamp('2013-01-01'), index=days), axis=0).astype(bool)
t = pick(s, DIST, 15); bm, _ = basket(15); t['ex_r'] = t.ret - bm.reindex(t.sig).values; t['yr'] = t.sig.dt.year
sets['D1'] = t

rep = []
for nm, t in sets.items():
    t = t.dropna(subset=['ex_r']).reset_index(drop=True)
    X = feats(t); y = t.ex_r.values; yr = t.yr.values; mon = t.sig.dt.to_period('M').astype(str).values
    # 1) chia đôi
    tr_m, te_m = yr <= 2019, yr >= 2020
    rows = []
    for j, n in enumerate(names):
        a = spread_t(X[:, j], y, mon, tr_m); b = spread_t(X[:, j], y, mon, te_m)
        rows.append((n, a[0], a[1], b[0], b[1]))
    D = pd.DataFrame(rows, columns=['chi_tieu', 'train_chenh', 'train_t', 'test_chenh', 'test_t'])
    D['chon'] = D.train_t.abs() >= 2
    D['dat_test'] = D.chon & (np.sign(D.train_t) == np.sign(D.test_t)) & (D.test_t.abs() >= 2)
    # 2) walk-forward
    W = walk(X, y, yr, mon)
    g0 = gap(W)
    # 3) xáo trộn trong tháng
    G = []
    df = pd.DataFrame({'m': mon, 'y': y})
    for b in range(200):
        ys = df.groupby('m').y.transform(lambda s: rng.permutation(s.values)).values
        G.append(gap(walk(X, ys, yr, mon)))
    G = np.array(G)
    pct = (G < g0).mean() * 100
    print(f'\n===== {nm}: {len(t)} lenh, thang (hon ro>0) {100*(y>0).mean():.1f}%')
    print(D.round(2).to_string())
    print(W.assign(nua_tren=W.nua_tren*100, nua_duoi=W.nua_duoi*100, tat_ca=W.tat_ca*100).round(2).to_string())
    print(f'walk-forward chenh nua tren - nua duoi: {g0:.2f}%/lenh; vuot {pct:.0f}% lan xao tron; xao tron 95%: {np.nanpercentile(G,95):.2f}')
    rep.append((nm, D, W, g0, pct, np.nanpercentile(G, 95)))
pd.to_pickle(rep, 'out_t7.pkl')
