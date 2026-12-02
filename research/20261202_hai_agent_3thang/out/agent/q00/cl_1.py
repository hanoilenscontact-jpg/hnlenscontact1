import numpy as np


def select(D, t):
    """Da 'chat luong xu huong': lai 126 phien chia do bien dong 60 phien, chi lay ma tren MA50 va MA50 dang len."""
    C = D["close"]
    if t < 126:
        return []
    ok = D["elig"][t] & np.isfinite(C[t]) & np.isfinite(C[t - 126])
    with np.errstate(all="ignore"):
        r = C[t - 59:t + 1] / C[t - 60:t] - 1
        v = np.nanstd(r, 0)
        ma50 = np.nanmean(C[t - 49:t + 1], 0)
        ma50p = np.nanmean(C[t - 59:t - 9], 0)
        s = (C[t] / C[t - 126] - 1) / v
    i = np.where(ok & np.isfinite(s) & (v > 0))[0]
    j = i[(C[t, i] > ma50[i]) & (ma50[i] > ma50p[i])]
    if len(j) < 5:
        j = i
    return j[np.argsort(-s[j])[:20]].tolist()
