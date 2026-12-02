import numpy as np


def _rank(x, ok):
    r = np.full(x.shape, np.nan)
    v = x[ok]; o = np.argsort(np.argsort(v))
    r[ok] = o / max(1, len(v) - 1)
    return r


def select(D, t):
    """Da da: 12-1 thang (bo thang gan nhat) + bien dong thap, chia hang deu, lay 20 ma tong hang cao nhat."""
    C = D["close"][: t + 1]
    me = np.where(D["month_end"][: t + 1])[0]
    me = me[me < t] if len(me) and me[-1] == t else me
    a = me[-1] if len(me) else max(0, t - 21)          # cuoi thang truoc (bo 1 thang gan nhat)
    b = max(0, t - 250)
    with np.errstate(all="ignore"):
        base = np.where(np.isfinite(C[b]), C[b], np.nan)
        first = np.array([C[b:a + 1, j][np.isfinite(C[b:a + 1, j])][0] if np.isfinite(C[b:a + 1, j]).any() else np.nan for j in range(C.shape[1])])
        mom = C[a] / first - 1
        lr = np.diff(np.log(C[max(0, t - 60): t + 1]), axis=0)
        vol = np.nanstd(lr, 0)
    ok = D["elig"][t] & np.isfinite(mom) & np.isfinite(vol) & np.isfinite(C[t])
    s = _rank(mom, ok) + _rank(-vol, ok)
    idx = np.where(ok)[0]
    return idx[np.argsort(-s[idx])[:20]].tolist()
