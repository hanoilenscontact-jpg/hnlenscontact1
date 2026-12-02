import numpy as np


def select(D, t):
    """Da 60 phien bo 5 phien gan nhat: lai tu t-60 den t-5, tranh nhip dao chieu ngan han."""
    C, E = D["close"], D["elig"]
    if t < 6:
        return []
    a, b = max(0, t - 60), t - 5
    with np.errstate(all="ignore"):
        x = C[b] / C[a] - 1
    ok = np.where(E[t] & np.isfinite(x))[0]
    return ok[np.argsort(-x[ok], kind="stable")[:20]].tolist()
