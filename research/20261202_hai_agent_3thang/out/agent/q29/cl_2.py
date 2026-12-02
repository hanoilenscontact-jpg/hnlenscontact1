import warnings
import numpy as np


def _rank(x, ok):
    r = np.full(x.shape, np.nan)
    o = ok[np.argsort(x[ok])]
    r[o] = np.arange(len(o)) / max(1, len(o) - 1)
    return r


def select(D, t):
    """Dong luc 6 thang (bo 1 thang gan nhat) + dong tien tang: diem = hang(mom 6-1) + hang(thanh khoan 20 phien / 120 phien)."""
    C = D["close"]; L = D["liq"]
    a6, a1 = max(0, t - 125), max(0, t - 21)
    with np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        mom = C[a1] / C[a6] - 1
        lq = np.nanmean(L[max(0, t - 19):t + 1], axis=0) / np.nanmean(L[max(0, t - 119):t + 1], axis=0)
    ok = np.where(D["elig"][t] & np.isfinite(mom) & np.isfinite(lq))[0]
    if len(ok) == 0:
        return []
    s = _rank(mom, ok) + _rank(lq, ok)
    return ok[np.argsort(-s[ok])[:20]].tolist()
