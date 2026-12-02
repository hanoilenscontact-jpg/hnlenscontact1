import numpy as np


def select(D, t):
    """Phong thu: 20 ma bien dong thap nhat 60 phien (trong cac ma du dieu kien, du 40 phien du lieu)."""
    C = D["close"][: t + 1]
    lr = np.diff(np.log(C[max(0, t - 60): t + 1]), axis=0)
    n = np.isfinite(lr).sum(0)
    with np.errstate(all="ignore"):
        vol = np.nanstd(lr, axis=0)
    ok = np.where(D["elig"][t] & np.isfinite(vol) & (n >= 40))[0]
    return ok[np.argsort(vol[ok])[:20]].tolist()
