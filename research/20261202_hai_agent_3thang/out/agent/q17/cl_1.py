import numpy as np


def select(D, t):
    """Bien dong thap: 20 ma du dieu kien co do lech chuan lai ngay 60 phien thap nhat."""
    C = D["close"][: t + 1]
    a = max(1, t - 59)
    r = C[a: t + 1] / C[a - 1: t] - 1
    n = np.sum(np.isfinite(r), 0)
    with np.errstate(all="ignore"):
        v = np.nanstd(r, 0)
    ok = np.where(D["elig"][t] & (n >= 20) & np.isfinite(v))[0]
    return ok[np.argsort(v[ok])[:20]].tolist()
