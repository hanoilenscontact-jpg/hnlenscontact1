import warnings
import numpy as np


def select(D, t):
    """Gan dinh cu: 20 ma elig co gia dong cua gan dinh cao nhat 250 phien nhat."""
    C = D["close"]; H = D["high"]
    a = max(0, t - 249)
    with np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        hi = np.nanmax(np.where(np.isfinite(H[a:t + 1]), H[a:t + 1], np.nan), axis=0)
        s = C[t] / hi
    ok = np.where(D["elig"][t] & np.isfinite(s))[0]
    return ok[np.argsort(-s[ok])[:20]].tolist()
