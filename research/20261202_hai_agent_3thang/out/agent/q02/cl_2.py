import numpy as np


def _rank(x, ok):
    r = np.zeros(len(x))
    o = np.where(ok)[0]
    if len(o) == 0: return r
    r[o[np.argsort(x[o])]] = np.arange(len(o)) / max(1, len(o) - 1)
    return r


def select(D, t):
    """Nhu cl_1 (hang dao dong thap 60 phien + hang lai 63 phien, 20 ma) nhung co bo loc trang thai:
    neu ro deu < trung binh 50 phien VA < 30% ma du dieu kien nam tren trung binh 50 phien cua chinh no
    -> giu tien mat (tra ve rong)."""
    C, I, E = D["close"], D["index"], D["elig"]
    if t < 64: return []
    with np.errstate(all="ignore"):
        ma = np.nanmean(I[t - 49: t + 1])
        cm = np.nanmean(C[t - 49: t + 1], 0)
        above = (C[t] > cm)[E[t] & np.isfinite(cm) & np.isfinite(C[t])]
        br = above.mean() if above.size else 0.5
        if I[t] < ma and br < 0.30:
            return []
        r = C[t - 59: t + 1] / C[t - 60: t] - 1
        vol = np.nanstd(r, 0)
        n_ok = np.sum(np.isfinite(r), 0)
        mom = C[t] / C[t - 63] - 1
    ok = E[t] & np.isfinite(vol) & np.isfinite(mom) & (n_ok >= 40)
    s = _rank(-vol, ok) + _rank(mom, ok)
    o = np.where(ok)[0]
    return o[np.argsort(-s[o])[:20]].tolist()
