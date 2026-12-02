import numpy as np


def _rank(x, ok):
    r = np.full(x.shape, np.nan)
    v = x[ok]
    r[ok] = np.argsort(np.argsort(v)) / max(len(v) - 1, 1)
    return r


import warnings
warnings.filterwarnings("ignore", category=RuntimeWarning)


def select(D, t):
    """Dong luong 6 thang + gan dinh 1 nam (diem tong hop xep hang), lay 20 ma cao nhat."""
    C = D["close"]
    L = min(126, t)
    W = min(250, t + 1)
    mom = C[t] / C[t - L] - 1 if L > 0 else np.zeros(C.shape[1])
    with np.errstate(all="ignore"):
        hi = C[t] / np.nanmax(C[t - W + 1:t + 1], axis=0)
    ok = D["elig"][t] & np.isfinite(mom) & np.isfinite(hi)
    if ok.sum() == 0:
        return []
    s = _rank(mom, ok) + _rank(hi, ok)
    idx = np.where(ok)[0]
    return idx[np.argsort(-s[idx])][:20].tolist()
