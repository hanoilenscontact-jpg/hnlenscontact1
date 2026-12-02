import numpy as np


def select(D, t):
    """Da 1 thang, loc bo bien dong cao: trong nua bien dong thap hon, lay 20 ma tang manh nhat 21 phien."""
    C = D["close"]
    ok = np.asarray(D["elig"][t], dtype=bool) & np.isfinite(C[t])
    a = max(0, t - 21)
    with np.errstate(all="ignore"):
        m1 = C[t] / C[a] - 1
        n = min(60, t)
        vol = np.nanstd(C[t - n + 1:t + 1] / C[t - n:t] - 1, axis=0) if n >= 5 else np.zeros(C.shape[1])
    j = np.where(ok & np.isfinite(m1) & np.isfinite(vol))[0]
    if len(j) == 0:
        return []
    j = j[vol[j] <= np.median(vol[j])]
    return j[np.argsort(-m1[j], kind="stable")[:20]].tolist()
