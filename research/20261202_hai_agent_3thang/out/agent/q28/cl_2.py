import numpy as np


def select(D, t):
    """Da ngan han: 20 ma tang manh nhat 5 phien gan nhat, bo ma co lai 5 phien > 25% (tranh tran lien tuc/dau co)."""
    C, E = D["close"], D["elig"][t]
    r5 = C[t] / C[max(0, t - 5)] - 1
    ok = np.where(E & np.isfinite(r5) & (r5 < 0.25))[0]
    return ok[np.argsort(-r5[ok])[:20]].tolist()
