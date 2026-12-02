import numpy as np


def select(D, t):
    """Bien dong thap: 20 ma du dieu kien co do lech chuan lai ngay 60 phien thap nhat."""
    C = D["close"][: t + 1]
    w = C[max(0, t - 60): t + 1]
    r = w[1:] / w[:-1] - 1
    n = np.sum(np.isfinite(r), axis=0)
    vol = np.nanstd(np.where(np.isfinite(r), r, np.nan), axis=0) if r.shape[0] > 1 else np.full(C.shape[1], np.nan)
    ok = np.where(D["elig"][t] & np.isfinite(vol) & (n >= 20))[0]
    return ok[np.argsort(vol[ok])[:20]].tolist()
