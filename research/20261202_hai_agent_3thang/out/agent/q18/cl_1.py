import numpy as np


def select(D, t):
    """Dong luong 3 thang trong nhom thanh khoan cao: loc nua tren theo thanh khoan 20 phien,
    xep theo lai 63 phien (bo 5 phien gan nhat de tranh nhieu dao chieu ngan han), lay 20 ma."""
    C = D["close"]; E = D["elig"][t]
    if t < 10:
        return []
    a = max(0, t - 63); b = t - 5
    mom = C[b] / C[a] - 1
    liq = np.nanmean(D["liq"][max(0, t - 19): t + 1], axis=0)
    ok = np.where(E & np.isfinite(mom) & np.isfinite(liq))[0]
    if len(ok) == 0:
        return []
    ok = ok[liq[ok] >= np.median(liq[ok])]
    return ok[np.argsort(-mom[ok])[:20]].tolist()
