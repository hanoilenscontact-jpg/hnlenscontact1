import numpy as np


def select(D, t):
    """Gan dinh + it dao dong: xep hang tong hop (gia so voi dinh 120 phien cao, dao dong 60 phien thap)."""
    C = D["close"][: t + 1]
    elig = D["elig"][t]
    a = max(0, t - 119)
    hi = np.nanmax(C[a:], axis=0)
    near = C[t] / hi
    b = max(1, t - 59)
    r = C[b:] / C[b - 1:-1] - 1
    vol = np.nanstd(r, axis=0)
    ok = np.where(elig & np.isfinite(near) & np.isfinite(vol) & (np.sum(np.isfinite(r), 0) >= 20))[0]
    if len(ok) == 0:
        return []
    rk_near = np.argsort(np.argsort(-near[ok]))
    rk_vol = np.argsort(np.argsort(vol[ok]))
    score = rk_near + rk_vol
    return ok[np.argsort(score)[:20]].tolist()
