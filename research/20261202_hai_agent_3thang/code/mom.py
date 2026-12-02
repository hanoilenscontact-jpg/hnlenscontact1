import numpy as np


def select(D, t):
    """Moc: 20 ma tang manh nhat 63 phien (khoang 3 thang)."""
    C = D["close"]
    if t < 63: return []
    r = C[t] / C[t - 63] - 1
    ok = np.where(D["elig"][t] & np.isfinite(r))[0]
    return ok[np.argsort(-r[ok])[:20]].tolist()
