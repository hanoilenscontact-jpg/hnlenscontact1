import numpy as np


def select(D, t):
    """Sut giam nho nhat: 20 ma co muc sut tu dinh (max drawdown) trong 60 phien nho nhat."""
    C = D["close"][: t + 1]
    w = C[max(0, t - 60): t + 1]
    with np.errstate(invalid="ignore", divide="ignore"):
        pk = np.fmax.accumulate(np.where(np.isfinite(w), w, -np.inf), axis=0)
        dd = np.where(np.isfinite(w), w / pk - 1, np.nan)
    mdd = np.nanmin(dd, axis=0) if w.shape[0] > 0 else np.full(C.shape[1], np.nan)
    n = np.sum(np.isfinite(w), axis=0)
    ok = np.where(D["elig"][t] & np.isfinite(mdd) & (n >= 20))[0]
    return ok[np.argsort(-mdd[ok])[:20]].tolist()
