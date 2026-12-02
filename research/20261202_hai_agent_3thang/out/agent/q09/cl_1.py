import numpy as np


def select(D, t):
    """Bien dong thap: 20 ma du dieu kien co do lech chuan lai ngay 60 phien thap nhat."""
    C = D["close"][: t + 1]
    w = C[max(0, t - 60): t + 1]
    lr = np.diff(np.log(w), axis=0)
    n = np.isfinite(lr).sum(0)
    with np.errstate(all="ignore"):
        vol = np.nanstd(lr, 0)
    ok = np.where(D["elig"][t] & np.isfinite(vol) & (n >= 20) & np.isfinite(C[t]))[0]
    return ok[np.argsort(vol[ok])[:20]].tolist()
