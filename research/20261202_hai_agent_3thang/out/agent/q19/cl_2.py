import numpy as np


def _rank(x):
    r = np.empty(len(x)); r[np.argsort(x, kind="stable")] = np.arange(len(x)); return r / max(len(x) - 1, 1)


def select(D, t):
    """Xu huong em: xep hang trung binh (gan dinh 250 phien) + (bien dong 60 phien thap). Lay 20 ma tot nhat."""
    C = D["close"][: t + 1]
    a = max(0, t - 249)
    hi = np.nanmax(np.where(np.isfinite(C[a:]), C[a:], -np.inf), axis=0)
    nh = C[t] / hi
    b = max(1, t - 59)
    r = C[b: t + 1] / C[b - 1: t] - 1
    vol = np.nanstd(r, axis=0)
    hist = np.isfinite(C).sum(axis=0)
    ok = np.where(D["elig"][t] & np.isfinite(nh) & np.isfinite(vol) & (vol > 0) & (hist >= 60))[0]
    if len(ok) == 0:
        return []
    s = _rank(nh[ok]) + _rank(-vol[ok])
    return ok[np.argsort(-s, kind="stable")[:20]].tolist()
