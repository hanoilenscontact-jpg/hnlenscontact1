import numpy as np


def select(D, t):
    """Giu dinh: xep hang tong (gan dinh 250 phien) + (bien dong thap 60 phien), lay 20 ma tot nhat."""
    C = D["close"][: t + 1]
    with np.errstate(all="ignore"):
        hi = C[t] / np.nanmax(C[max(0, t - 249): t + 1], axis=0)
        lr = np.diff(np.log(C[max(0, t - 60): t + 1]), axis=0)
        vol = np.nanstd(lr, axis=0)
    n = np.isfinite(lr).sum(0)
    ok = np.where(D["elig"][t] & np.isfinite(hi) & np.isfinite(vol) & (n >= 40))[0]
    if len(ok) == 0:
        return []
    r1 = np.argsort(np.argsort(-hi[ok]))
    r2 = np.argsort(np.argsort(vol[ok]))
    return ok[np.argsort(r1 + r2)[:20]].tolist()
