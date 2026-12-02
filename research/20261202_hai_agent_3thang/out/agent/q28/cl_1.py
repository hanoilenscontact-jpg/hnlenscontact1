import numpy as np


def select(D, t):
    """Thanh khoan dan dat: trong 60 ma thanh khoan cao nhat (TB 20 phien), lay 20 ma co lai 1 thang cao nhat (>0 neu du)."""
    C, E = D["close"], D["elig"][t]
    liq = np.nanmean(D["liq"][max(0, t - 19): t + 1], axis=0)
    r1 = C[t] / C[max(0, t - 21)] - 1
    ok = np.where(E & np.isfinite(liq) & np.isfinite(r1))[0]
    if len(ok) == 0:
        return []
    top = ok[np.argsort(-liq[ok])[:60]]
    return top[np.argsort(-r1[top])[:20]].tolist()
