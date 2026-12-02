import numpy as np
import warnings


def _rank(x, ok):
    r = np.full(x.shape, np.nan)
    r[ok] = np.argsort(np.argsort(x[ok])) / max(1, ok.size - 1)
    return r


def select(D, t):
    """Đà phòng thủ: trung bình thứ hạng của (lãi 6-1 tháng) và (biến động 60 phiên thấp), lấy 20 mã điểm cao nhất."""
    C = D["close"]
    a, b = max(0, t - 120), max(0, t - 20)
    m = C[b] / C[a] - 1
    n = min(60, t)
    if n < 2:
        return []
    with np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        r = C[t - n + 1: t + 1] / C[t - n: t] - 1
        v = np.nanstd(r, axis=0)
    ok = np.where(D["elig"][t] & np.isfinite(m) & np.isfinite(v) & (v > 0))[0]
    s = _rank(m, ok) + _rank(-v, ok)
    return ok[np.argsort(-s[ok])[:20]].tolist()
