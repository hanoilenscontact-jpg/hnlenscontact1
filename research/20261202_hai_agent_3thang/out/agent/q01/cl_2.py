import warnings
import numpy as np


def _mom(C, t):
    if t >= 126:
        return C[t - 21] / C[t - 126] - 1
    if t >= 63:
        return C[t] / C[t - 63] - 1
    return None


def _rank(x):
    r = np.empty(len(x)); r[np.argsort(x)] = np.arange(len(x)); return r / max(1, len(x) - 1)


def select(D, t):
    """Da trung han + thanh khoan tuong doi thap (ma nho hon trong ro du dieu kien), trung binh hang, top 20."""
    C = D["close"]; el = D["elig"][t]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        liq = np.nanmean(D["liq"][max(0, t - 19): t + 1], axis=0)
    m = _mom(C, t)
    if m is None:
        ok = np.where(el & np.isfinite(liq))[0]
        return ok[np.argsort(-liq[ok])[:20]].tolist()
    ok = np.where(el & np.isfinite(m) & np.isfinite(liq))[0]
    if len(ok) == 0:
        return []
    s = _rank(m[ok]) + _rank(-liq[ok])
    return ok[np.argsort(-s)[:20]].tolist()
