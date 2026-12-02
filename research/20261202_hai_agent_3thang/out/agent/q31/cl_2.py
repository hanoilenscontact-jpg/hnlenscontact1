import numpy as np


def _rank(x, ok):
    r = np.full(x.shape, np.nan)
    o = ok[np.argsort(x[ok])]
    r[o] = np.arange(len(o)) / max(1, len(o) - 1)
    return r


def select(D, t):
    """Da tang it bien dong: trung binh hang (lai 21 phien) va (nghich bien dong 63 phien)."""
    C = D["close"]
    a = max(0, t - 21)
    m1 = C[t] / C[a] - 1
    b = max(0, t - 63)
    seg = C[b:t + 1]
    r = seg[1:] / seg[:-1] - 1
    vol = np.nanstd(r, axis=0) if len(r) > 1 else np.full(C.shape[1], np.nan)
    ok = np.where(D["elig"][t] & np.isfinite(m1) & np.isfinite(vol))[0]
    if len(ok) == 0:
        return []
    s = _rank(m1, ok) + _rank(-vol, ok)
    return ok[np.argsort(-s[ok])[:20]].tolist()
