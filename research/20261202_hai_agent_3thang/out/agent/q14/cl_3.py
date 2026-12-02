import numpy as np


def _rank(x):
    r = np.full(x.shape, np.nan)
    m = np.isfinite(x)
    if m.sum() > 1:
        r[m] = np.argsort(np.argsort(x[m])) / (m.sum() - 1)
    return r


def select(D, t):
    """Dong luong em: trung binh hang cua (gan dinh 1 nam) + (dong luong 60 phien bo 20) + (bien dong 20 phien thap). 20 ma cao nhat."""
    C = D["close"][: t + 1]
    Cf = np.where(np.isfinite(C), C, -np.inf)
    hi = np.nanmax(Cf[-250:], axis=0)
    near = np.where(hi > 0, C[-1] / hi, np.nan)
    if C.shape[0] < 81:
        mom = C[-1] / C[0] - 1
    else:
        mom = C[-21] / C[-81] - 1
    dr = np.diff(np.log(C[-21:]), axis=0)
    vol = np.nanstd(dr, axis=0) if dr.shape[0] > 1 else np.zeros(C.shape[1])
    el = D["elig"][t]
    x = [np.where(el, near, np.nan), np.where(el, mom, np.nan), np.where(el, -vol, np.nan)]
    R = np.vstack([_rank(v) for v in x])
    s = np.nanmean(R, axis=0)
    ok = np.where(el & np.isfinite(R).all(axis=0))[0]
    return ok[np.argsort(-s[ok])[:20]].tolist()
