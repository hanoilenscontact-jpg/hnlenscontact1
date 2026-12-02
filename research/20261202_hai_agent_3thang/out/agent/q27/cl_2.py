import numpy as np


def _rank(x):
    o = np.argsort(np.argsort(x))
    return o / max(len(x) - 1, 1)


def select(D, t):
    """Phong thu: xep hang ket hop bien dong 60 phien thap + gia gan dinh 250 phien (it bi ban thao)."""
    C = D["close"][: t + 1]
    w = C[max(0, t - 60): t + 1]
    r = w[1:] / w[:-1] - 1
    n = np.sum(np.isfinite(r), axis=0)
    vol = np.nanstd(r, axis=0) if r.shape[0] > 1 else np.full(C.shape[1], np.nan)
    hi = C[t] / np.nanmax(C[max(0, t - 250): t + 1], axis=0)
    ok = np.where(D["elig"][t] & np.isfinite(vol) & np.isfinite(hi) & (n >= 20))[0]
    if len(ok) == 0:
        return []
    s = _rank(-vol[ok]) + _rank(hi[ok])
    return ok[np.argsort(-s)[:20]].tolist()
