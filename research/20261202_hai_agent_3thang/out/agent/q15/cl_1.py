import warnings
import numpy as np
warnings.filterwarnings("ignore", category=RuntimeWarning)


def _liq_surge(D, t):
    L = D["liq"][: t + 1]
    a = max(0, t - 19); b = max(0, t - 119)
    with np.errstate(all="ignore"):
        now = np.nanmean(L[a: t + 1], axis=0)
        base = np.nanmean(L[b: a], axis=0) if a > b else np.full(L.shape[1], np.nan)
        return now / base


def select(D, t):
    """Dong tien do vao: thanh khoan 20 phien / thanh khoan 100 phien truoc do cao nhat, chi lay ma dang tren MA50."""
    C = D["close"][: t + 1]
    f = _liq_surge(D, t)
    with np.errstate(all="ignore"):
        ma = np.nanmean(C[max(0, t - 49): t + 1], axis=0)
        up = C[t] > ma
    ok = np.where(D["elig"][t] & np.isfinite(f) & up)[0]
    return ok[np.argsort(-f[ok])[:20]].tolist()
