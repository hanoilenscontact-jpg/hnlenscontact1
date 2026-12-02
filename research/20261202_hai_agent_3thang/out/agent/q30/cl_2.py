import warnings
import numpy as np
warnings.filterwarnings("ignore", category=RuntimeWarning)


def select(D, t):
    """Da 3 thang chia do bien dong 60 phien (dong luong da dieu chinh rui ro), 20 ma cao nhat."""
    C = D["close"][: t + 1]
    a = max(0, t - 63)
    with np.errstate(all="ignore"):
        m = C[t] / C[a] - 1
        r = C[max(1, t - 59): t + 1] / C[max(0, t - 60): t] - 1
        v = np.nanstd(r, axis=0)
        s = m / v
    ok = np.where(D["elig"][t] & np.isfinite(s) & (v > 0))[0]
    return ok[np.argsort(-s[ok], kind="stable")[:20]].tolist()
