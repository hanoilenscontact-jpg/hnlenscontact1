import numpy as np


def select(D, t):
    """Gan dinh 1 nam: 20 ma co gia dong cua sat dinh cao nhat 252 phien nhat."""
    C = D["close"][: t + 1]; H = D["high"][: t + 1]
    hi = np.nanmax(np.where(np.isfinite(H[max(0, t - 251):]), H[max(0, t - 251):], -np.inf), axis=0)
    f = C[t] / hi
    ok = np.where(D["elig"][t] & np.isfinite(f) & (hi > 0))[0]
    return ok[np.argsort(-f[ok])[:20]].tolist()
