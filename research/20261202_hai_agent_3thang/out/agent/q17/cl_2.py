import numpy as np


def select(D, t):
    """Chiu don tot: 20 ma du dieu kien gan dinh 250 phien nhat (sut tu dinh it nhat)."""
    C = D["close"][: t + 1]
    with np.errstate(all="ignore"):
        hi = np.nanmax(C[max(0, t - 249): t + 1], 0)
        dd = C[t] / hi - 1
    ok = np.where(D["elig"][t] & np.isfinite(dd))[0]
    return ok[np.argsort(-dd[ok])[:20]].tolist()
