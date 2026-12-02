import numpy as np


def select(D, t):
    """Gan dinh 120 phien: 20 ma co gia dong cua gan dinh cao nhat 120 phien nhat."""
    C, H, E = D["close"], D["high"], D["elig"]
    a = max(0, t - 119)
    with np.errstate(all="ignore"):
        hi = np.nanmax(np.where(np.isfinite(H[a:t + 1]), H[a:t + 1], np.nan), axis=0)
        x = C[t] / hi
    ok = np.where(E[t] & np.isfinite(x))[0]
    return ok[np.argsort(-x[ok], kind="stable")[:20]].tolist()
