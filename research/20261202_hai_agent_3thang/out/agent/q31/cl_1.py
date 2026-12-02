import numpy as np


def select(D, t):
    """Gan dinh 1 nam: 20 ma du dieu kien co gia hien tai sat dinh cao nhat ~250 phien nhat."""
    C = D["close"]; H = D["high"]
    a = max(0, t - 249)
    hi = np.nanmax(np.where(np.isfinite(H[a:t + 1]), H[a:t + 1], -np.inf), axis=0)
    x = C[t] / hi
    ok = np.where(D["elig"][t] & np.isfinite(x) & (hi > 0))[0]
    return ok[np.argsort(-x[ok])[:20]].tolist()
