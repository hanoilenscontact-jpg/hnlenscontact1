import numpy as np


def _rank(x, ok):
    r = np.full(x.shape, np.nan)
    v = x[ok]; o = np.argsort(np.argsort(v))
    r[ok] = o / max(1, len(v) - 1)
    return r


def select(D, t):
    """Phong thu + dao chieu ngan: bien dong thap, gan dinh 250 phien, va giam nhieu nhat 20 phien qua (dao chieu)."""
    C = D["close"][: t + 1]
    with np.errstate(all="ignore"):
        lr = np.diff(np.log(C[max(0, t - 60): t + 1]), axis=0)
        vol = np.nanstd(lr, 0)
        hi = np.nanmax(C[max(0, t - 250): t + 1], 0)
        near = C[t] / hi
        r20 = C[t] / C[max(0, t - 20)] - 1
    ok = D["elig"][t] & np.isfinite(vol) & np.isfinite(near) & np.isfinite(r20)
    s = _rank(-vol, ok) + _rank(near, ok) + _rank(-r20, ok)
    idx = np.where(ok)[0]
    return idx[np.argsort(-s[idx])[:20]].tolist()
