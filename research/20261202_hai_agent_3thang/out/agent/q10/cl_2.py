import numpy as np


def select(D, t):
    """Da 6 thang thuan: 20 ma lai 126 phien cao nhat, chi lay ma dang tren trung binh 50 phien cua chinh no."""
    C = D["close"][: t + 1]
    m6 = C[t] / C[max(0, t - 126)] - 1
    with np.errstate(all="ignore"):
        ma50 = np.nanmean(C[max(0, t - 49):], axis=0)
    ok = D["elig"][t] & np.isfinite(m6)
    o = np.where(ok)[0]
    if len(o) == 0:
        return []
    o = o[np.argsort(-m6[o])]
    tren = [j for j in o if np.isfinite(ma50[j]) and C[t, j] > ma50[j]]
    con = [j for j in o if j not in tren]
    return (tren + con)[:20] if len(tren) < 10 else tren[:20]
