import numpy as np


def select(D, t):
    """Dong luong 6-1: lai tu t-126 den t-21 (bo thang gan nhat), chi xet ma bien dong 60 phien duoi trung vi."""
    C = D["close"][: t + 1]
    a, b = max(0, t - 126), max(0, t - 21)
    with np.errstate(all="ignore"):
        mom = C[b] / C[a] - 1
        lr = np.diff(np.log(C[max(0, t - 60): t + 1]), axis=0)
        vol = np.nanstd(lr, axis=0)
    n = np.isfinite(lr).sum(0)
    ok = np.where(D["elig"][t] & np.isfinite(mom) & np.isfinite(vol) & (n >= 40))[0]
    if len(ok) == 0:
        return []
    ok = ok[vol[ok] <= np.median(vol[ok])]
    return ok[np.argsort(-mom[ok])[:20]].tolist()
