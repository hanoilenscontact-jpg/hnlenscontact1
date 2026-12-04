import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('t7_thang_thua.py').read().split('rep = []')[0])
t = sets['A'].dropna(subset=['ex_r']).reset_index(drop=True)
X = feats(t); y = t.ex_r.values; yr = t.yr.values; mon = t.sig.dt.to_period('M').astype(str).values
for Y in range(2017, 2027):
    tr_m = yr < Y; te_m = yr == Y; sel=[]; sc_te=np.zeros(te_m.sum()); sc_tr=np.zeros(tr_m.sum())
    for j in range(X.shape[1]):
        m, tt, lo, hi = spread_t(X[:, j], y, mon, tr_m)
        if np.isnan(tt) or abs(tt) < 2: continue
        sel.append(f"{names[j]}{'+' if tt>0 else '-'}"); s=np.sign(tt)
        ref = np.sort(X[tr_m, j][~np.isnan(X[tr_m, j])])
        for msk, sc in ((te_m, sc_te), (tr_m, sc_tr)):
            v = X[msk, j]; sc += s*np.where(np.isnan(v), 0.5, np.searchsorted(ref, v)/len(ref))
    top = sc_te > np.median(sc_tr); yt=y[te_m]; rt=t.ret.values[te_m]
    print(Y, sel, 'tren', top.sum(), round(yt[top].mean()*100,2) if top.any() else None, 'lai', round(rt[top].mean()*100,2) if top.any() else None, '| duoi', (~top).sum(), round(yt[~top].mean()*100,2), 'lai', round(rt[~top].mean()*100,2))
