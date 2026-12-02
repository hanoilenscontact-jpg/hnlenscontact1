import numpy as np


def select(D, t):
    """VI DU dinh dang (khong phai goi y): 20 ma co thanh khoan tuong doi cao nhat 20 phien gan nhat."""
    liq = np.nanmean(D["liq"][max(0, t - 19): t + 1], axis=0)
    ok = np.where(D["elig"][t] & np.isfinite(liq))[0]
    return ok[np.argsort(-liq[ok])[:20]].tolist()
