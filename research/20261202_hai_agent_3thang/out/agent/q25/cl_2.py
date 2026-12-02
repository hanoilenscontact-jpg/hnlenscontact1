import numpy as np


import warnings
warnings.filterwarnings("ignore", category=RuntimeWarning)


def select(D, t):
    """Dong luong 6 thang trong nua thanh khoan THAP hon cua ro du dieu kien (ma vua/nho dang dan dat)."""
    C = D["close"]
    L = min(126, t)
    mom = C[t] / C[t - L] - 1 if L > 0 else np.zeros(C.shape[1])
    with np.errstate(all="ignore"):
        liq = np.nanmean(D["liq"][max(0, t - 19):t + 1], axis=0)
    ok = D["elig"][t] & np.isfinite(mom) & np.isfinite(liq)
    if ok.sum() == 0:
        return []
    med = np.median(liq[ok])
    ok2 = ok & (liq <= med)
    if ok2.sum() < 20:
        ok2 = ok
    idx = np.where(ok2)[0]
    return idx[np.argsort(-mom[idx])][:20].tolist()
