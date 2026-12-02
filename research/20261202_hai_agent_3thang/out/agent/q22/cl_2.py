import numpy as np


def select(D, t):
    """Sat dinh cao 1 nam: 20 ma co gia gan dinh 250 phien nhat."""
    C = D["close"]
    ok = np.asarray(D["elig"][t], dtype=bool) & np.isfinite(C[t])
    with np.errstate(all="ignore"):
        s = C[t] / np.nanmax(C[max(0, t - 250):t + 1], axis=0)
    j = np.where(ok & np.isfinite(s))[0]
    return j[np.argsort(-s[j], kind="stable")[:20]].tolist()
