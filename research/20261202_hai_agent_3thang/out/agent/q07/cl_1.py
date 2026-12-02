import numpy as np


def select(D, t):
    """Phong thu: 10 ma it bien dong nhat 63 phien (do lech chuan lai ngay thap nhat)."""
    C = D["close"]
    w = 63
    if t < 21:
        return []
    lr = np.diff(np.log(C[max(0, t - w):t + 1]), axis=0)
    n = np.isfinite(lr).sum(0)
    with np.errstate(all="ignore"):
        vol = np.nanstd(lr, 0)
    ok = np.where(D["elig"][t] & np.isfinite(vol) & (n >= min(40, t // 2)))[0]
    return ok[np.argsort(vol[ok])[:10]].tolist()
