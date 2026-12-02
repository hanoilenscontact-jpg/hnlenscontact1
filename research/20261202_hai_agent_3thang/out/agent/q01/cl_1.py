import numpy as np


def _mom(C, t):
    if t >= 126:
        return C[t - 21] / C[t - 126] - 1
    if t >= 63:
        return C[t] / C[t - 63] - 1
    return None


def select(D, t):
    """Da trung han: loi nhuan 126 phien bo 21 phien gan nhat, top 20."""
    C = D["close"]; el = D["elig"][t]
    m = _mom(C, t)
    if m is None:
        liq = np.nanmean(D["liq"][max(0, t - 19): t + 1], axis=0)
        ok = np.where(el & np.isfinite(liq))[0]
        return ok[np.argsort(-liq[ok])[:20]].tolist()
    ok = np.where(el & np.isfinite(m))[0]
    return ok[np.argsort(-m[ok])[:20]].tolist()
