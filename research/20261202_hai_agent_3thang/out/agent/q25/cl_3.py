import numpy as np


import warnings
warnings.filterwarnings("ignore", category=RuntimeWarning)


def select(D, t):
    """Dong luong 3 thang co dieu chinh rui ro: lai 3 thang / do bien dong ngay 60 phien; bo 1/4 bien dong cao nhat."""
    C = D["close"]
    L = min(63, t)
    if L < 5:
        return []
    mom = C[t] / C[t - L] - 1
    a = max(1, t - 59)
    with np.errstate(all="ignore"):
        r = C[a:t + 1] / C[a - 1:t] - 1
        vol = np.nanstd(r, axis=0)
    ok = D["elig"][t] & np.isfinite(mom) & np.isfinite(vol) & (vol > 0)
    if ok.sum() == 0:
        return []
    ok = ok & (vol <= np.quantile(vol[ok], 0.75))
    s = mom / vol
    idx = np.where(ok)[0]
    return idx[np.argsort(-s[idx])][:20].tolist()
