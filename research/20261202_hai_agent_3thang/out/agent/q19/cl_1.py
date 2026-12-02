import numpy as np


def _near_high(D, t, look=250):
    C = D["close"][: t + 1]
    a = max(0, t - look + 1)
    hi = np.nanmax(np.where(np.isfinite(C[a:]), C[a:], -np.inf), axis=0)
    return C[t] / hi


def select(D, t):
    """Gan dinh 1 nam: 20 ma du dieu kien co gia hien tai sat dinh cao nhat 250 phien nhat (can >= 60 phien lich su)."""
    C = D["close"][: t + 1]
    nh = _near_high(D, t)
    hist = np.isfinite(C).sum(axis=0)
    ok = np.where(D["elig"][t] & np.isfinite(nh) & (hist >= 60))[0]
    return ok[np.argsort(-nh[ok], kind="stable")[:20]].tolist()
