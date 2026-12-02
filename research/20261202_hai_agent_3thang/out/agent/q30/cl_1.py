import warnings
import numpy as np
warnings.filterwarnings("ignore", category=RuntimeWarning)


def select(D, t):
    """Gan dinh 1 nam: 20 ma du dieu kien co gia gan dinh cao nhat 250 phien nhat (George-Hwang)."""
    C = D["close"][: t + 1]
    hi = np.nanmax(C[max(0, t - 249): t + 1], axis=0)
    with np.errstate(all="ignore"):
        s = C[t] / hi
    ok = np.where(D["elig"][t] & np.isfinite(s))[0]
    return ok[np.argsort(-s[ok], kind="stable")[:20]].tolist()
