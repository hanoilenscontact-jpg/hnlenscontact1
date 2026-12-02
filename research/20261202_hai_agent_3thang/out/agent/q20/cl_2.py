import numpy as np
import warnings


def select(D, t):
    """Gần đỉnh 120 phiên: giá hiện tại / giá cao nhất 120 phiên gần nhất, lấy 20 mã sát đỉnh nhất."""
    C, H = D["close"], D["high"]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        hi = np.nanmax(H[max(0, t - 119): t + 1], axis=0)
    s = C[t] / hi
    ok = np.where(D["elig"][t] & np.isfinite(s))[0]
    return ok[np.argsort(-s[ok])[:20]].tolist()
