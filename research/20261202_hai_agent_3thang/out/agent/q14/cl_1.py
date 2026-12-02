import numpy as np


def select(D, t):
    """Gan dinh 1 nam: 20 ma du dieu kien co gia dong cua sat dinh cao nhat 250 phien nhat."""
    C = D["close"][: t + 1]
    hi = np.nanmax(np.where(np.isfinite(C[-250:]), C[-250:], -np.inf), axis=0)
    s = C[-1] / hi
    ok = np.where(D["elig"][t] & np.isfinite(s) & (hi > 0))[0]
    return ok[np.argsort(-s[ok])[:20]].tolist()
