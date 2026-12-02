import numpy as np


def select(D, t):
    """Xu huong em: trong nua ma bien dong thap (60 phien), lay 20 ma gan dinh 250 phien nhat."""
    C, E = D["close"], D["elig"][t]
    a = max(1, t - 59)
    r = C[a: t + 1] / C[a - 1: t] - 1
    v = np.nanstd(r, axis=0)
    hi = np.nanmax(C[max(0, t - 249): t + 1], axis=0)
    nh = C[t] / hi
    ok = np.where(E & np.isfinite(v) & np.isfinite(nh) & (v > 0))[0]
    if len(ok) == 0:
        return []
    calm = ok[v[ok] <= np.median(v[ok])]
    return calm[np.argsort(-nh[calm])[:20]].tolist()
