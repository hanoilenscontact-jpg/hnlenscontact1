import numpy as np


def select(D, t):
    """CL2 - Da da 6 thang bo thang gan nhat, loc bien dong thap: lay 40 ma co lai 126->21 phien truoc cao nhat,
    trong do chon 20 ma it bien dong nhat 60 phien."""
    C, E = D["close"][: t + 1], D["elig"][t]
    if t < 130:
        return []
    with np.errstate(all="ignore"):
        mom = C[t - 21] / C[t - 126] - 1
        lr = np.diff(np.log(C[t - 60: t + 1]), axis=0)
        vol = np.nanstd(lr, axis=0)
    ok = np.where(E & np.isfinite(mom) & np.isfinite(vol))[0]
    top = ok[np.argsort(-mom[ok])[:40]]
    return top[np.argsort(vol[top])[:20]].tolist()
