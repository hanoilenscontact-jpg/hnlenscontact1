import numpy as np


def select(D, t):
    """Phong thu: trong nua thanh khoan cao hon, chon 20 ma bien dong 60 phien thap nhat."""
    C = D["close"][: t + 1]; E = D["elig"][t]
    w = min(60, t)
    if w < 20:
        return []
    r = C[t - w + 1:] / C[t - w: t] - 1
    with np.errstate(all="ignore"):
        vol = np.nanstd(r, axis=0)
        liq = np.nanmean(D["liq"][max(0, t - 19): t + 1], axis=0)
    ok = np.where(E & np.isfinite(vol) & np.isfinite(liq) & (np.sum(np.isfinite(r), 0) >= 0.8 * w))[0]
    if len(ok) == 0:
        return []
    ok = ok[liq[ok] >= np.median(liq[ok])]
    return ok[np.argsort(vol[ok])[:20]].tolist()
