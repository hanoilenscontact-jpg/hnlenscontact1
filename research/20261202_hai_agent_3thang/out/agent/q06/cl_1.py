import numpy as np
import warnings
warnings.filterwarnings("ignore")


def _rank(x):
    """Hang phan tram 0..1 (cao = tot), NaN giu NaN."""
    r = np.full(x.shape, np.nan)
    m = np.isfinite(x)
    if m.sum() == 0:
        return r
    o = np.argsort(np.argsort(x[m]))
    r[m] = (o + 0.5) / m.sum()
    return r


def select(D, t):
    """Phong thu: it bien dong 63 phien + manh tuong doi 6 thang bo thang gan nhat. Chon 10 ma."""
    C = D["close"][: t + 1]
    E = D["elig"][t]
    if t < 130:
        return []
    with np.errstate(all="ignore"):
        rr = C[t - 62: t + 1] / C[t - 63: t] - 1
        vol = np.nanstd(rr, 0)
        nobs = np.isfinite(rr).sum(0)
        vol[nobs < 40] = np.nan
        mom = C[t - 21] / C[t - 126] - 1
    score = _rank(-vol) + _rank(mom)
    ok = np.where(E & np.isfinite(score))[0]
    return ok[np.argsort(-score[ok])[:10]].tolist()
