import numpy as np


def select(D, t):
    """Phong thu: 20 ma dao dong 60 phien thap nhat trong cac ma du dieu kien."""
    C = D["close"][: t + 1]
    b = max(1, t - 59)
    r = C[b:] / C[b - 1:-1] - 1
    vol = np.nanstd(r, axis=0)
    ok = np.where(D["elig"][t] & np.isfinite(vol) & (np.sum(np.isfinite(r), 0) >= 20))[0]
    return ok[np.argsort(vol[ok])[:20]].tolist()
