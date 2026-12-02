import numpy as np


def select(D, t):
    """Da trung han bo thang gan nhat: lai tu phien t-126 den t-21, lay 20 ma cao nhat."""
    C = D["close"]
    if t < 126:
        return []
    with np.errstate(all="ignore"):
        r = C[t - 21] / C[t - 126] - 1
    i = np.where(D["elig"][t] & np.isfinite(r) & np.isfinite(C[t]))[0]
    return i[np.argsort(-r[i])[:20]].tolist()
