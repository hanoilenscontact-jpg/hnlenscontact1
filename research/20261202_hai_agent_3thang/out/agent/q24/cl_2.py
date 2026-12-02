import numpy as np


def _rank(x):
    r = np.empty(len(x)); r[np.argsort(x)] = np.arange(len(x)); return r / max(1, len(x) - 1)


def select(D, t):
    """Da da 6 thang + gan dinh 1 nam (trung binh hang)."""
    C = D["close"][: t + 1]; H = D["high"][: t + 1]
    a = max(0, t - 126)
    m6 = C[t] / C[a] - 1
    w = H[max(0, t - 251):]
    hi = np.nanmax(np.where(np.isfinite(w), w, -np.inf), axis=0)
    nh = C[t] / hi
    ok = np.where(D["elig"][t] & np.isfinite(m6) & np.isfinite(nh) & (hi > 0))[0]
    if len(ok) == 0:
        return []
    s = _rank(m6[ok]) + _rank(nh[ok])
    return ok[np.argsort(-s)[:20]].tolist()
