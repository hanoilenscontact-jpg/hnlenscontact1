import numpy as np


def _rank(x, ok):
    r = np.full(x.shape, np.nan)
    o = ok[np.argsort(x[ok])]
    r[o] = np.arange(len(o)) / max(1, len(o) - 1)
    return r


def select(D, t):
    """Tong hop: trung binh hang (sat dinh 1 nam) + (lai 21 phien) + (nghich bien dong 63 phien)."""
    C = D["close"]; H = D["high"]
    a = max(0, t - 249)
    hi = np.nanmax(np.where(np.isfinite(H[a:t + 1]), H[a:t + 1], -np.inf), axis=0)
    nh = C[t] / hi
    m1 = C[t] / C[max(0, t - 21)] - 1
    seg = C[max(0, t - 63):t + 1]
    r = seg[1:] / seg[:-1] - 1
    vol = np.nanstd(r, axis=0) if len(r) > 1 else np.full(C.shape[1], np.nan)
    ok = np.where(D["elig"][t] & np.isfinite(nh) & (hi > 0) & np.isfinite(m1) & np.isfinite(vol))[0]
    if len(ok) == 0:
        return []
    s = _rank(nh, ok) + _rank(m1, ok) + _rank(-vol, ok)
    return ok[np.argsort(-s[ok])[:20]].tolist()
