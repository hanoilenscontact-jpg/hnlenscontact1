import numpy as np


def _rank(x):
    r = np.empty(len(x)); r[np.argsort(x)] = np.arange(len(x)); return r / max(1, len(x) - 1)


def select(D, t):
    """Gan dinh 1 nam + bien dong thap 60 phien (phong thu trong thi truong di ngang-giam)."""
    C = D["close"][: t + 1]; H = D["high"][: t + 1]
    w = H[max(0, t - 251):]
    hi = np.nanmax(np.where(np.isfinite(w), w, -np.inf), axis=0)
    nh = C[t] / hi
    lr = np.diff(np.log(C[max(0, t - 60):]), axis=0)
    n = np.isfinite(lr).sum(0)
    vol = np.where(n >= 20, np.nanstd(np.where(np.isfinite(lr), lr, np.nan), axis=0) if lr.shape[0] > 1 else np.nan, np.nan)
    ok = np.where(D["elig"][t] & np.isfinite(nh) & np.isfinite(vol) & (hi > 0))[0]
    if len(ok) == 0:
        return []
    s = _rank(nh[ok]) + _rank(-vol[ok])
    return ok[np.argsort(-s)[:20]].tolist()
