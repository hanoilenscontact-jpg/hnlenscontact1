import numpy as np


def _mom(C, t):
    if t >= 126:
        return C[t - 21] / C[t - 126] - 1
    if t >= 63:
        return C[t] / C[t - 63] - 1
    return None


def select(D, t):
    """Mua nhip chinh trong xu huong: trong nua tren theo da trung han, chon 20 ma giam manh nhat 5 phien."""
    C = D["close"]; el = D["elig"][t]
    m = _mom(C, t)
    if m is None or t < 5:
        liq = np.nanmean(D["liq"][max(0, t - 19): t + 1], axis=0)
        ok = np.where(el & np.isfinite(liq))[0]
        return ok[np.argsort(-liq[ok])[:20]].tolist()
    r5 = C[t] / C[t - 5] - 1
    ok = np.where(el & np.isfinite(m) & np.isfinite(r5))[0]
    if len(ok) == 0:
        return []
    top = ok[np.argsort(-m[ok])[: max(20, len(ok) // 2)]]
    return top[np.argsort(r5[top])[:20]].tolist()
