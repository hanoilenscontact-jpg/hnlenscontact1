import numpy as np


def select(D, t):
    """Dong luong 3 thang: 20 ma tang manh nhat 63 phien, bo 5 phien gan nhat de tranh dao chieu ngan han."""
    C = D["close"][: t + 1]
    a = max(0, t - 63); b = max(0, t - 5)
    with np.errstate(all="ignore"):
        f = C[b] / C[a] - 1
    ok = np.where(D["elig"][t] & np.isfinite(f))[0]
    return ok[np.argsort(-f[ok])[:20]].tolist()
