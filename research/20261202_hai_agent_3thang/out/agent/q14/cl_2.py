import numpy as np


def select(D, t):
    """Dong luong trung han: lai 60 phien, bo 20 phien gan nhat (tu t-80 den t-20). 20 ma cao nhat."""
    C = D["close"][: t + 1]
    if C.shape[0] < 81:
        a, b = C[0], C[-1]
    else:
        a, b = C[-81], C[-21]
    s = b / a - 1
    ok = np.where(D["elig"][t] & np.isfinite(s))[0]
    return ok[np.argsort(-s[ok])[:20]].tolist()
