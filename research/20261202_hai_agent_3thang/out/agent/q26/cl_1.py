import numpy as np


def select(D, t):
    """CL1 - Gan dinh 1 nam: 20 ma co gia gan dinh cao 250 phien nhat (gia dong cua / dinh cao nhat)."""
    C, H, E = D["close"][: t + 1], D["high"][: t + 1], D["elig"][t]
    if t < 60:
        return []
    with np.errstate(all="ignore"):
        hi = np.nanmax(H[max(0, t - 249): t + 1], axis=0)
        s = C[t] / hi
    ok = np.where(E & np.isfinite(s))[0]
    return ok[np.argsort(-s[ok])[:20]].tolist()
