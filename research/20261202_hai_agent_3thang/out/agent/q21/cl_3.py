import numpy as np


def _rank(x, ok):
    r = np.full(x.shape, np.nan)
    o = ok[np.argsort(x[ok], kind="stable")]
    r[o] = np.arange(len(o)) / max(1, len(o) - 1)
    return r


def select(D, t):
    """Xu huong em: trung binh thu hang (gan dinh 120 phien) va (bien dong 60 phien thap)."""
    C, H, E = D["close"], D["high"], D["elig"]
    a = max(0, t - 119); v = max(0, t - 60)
    with np.errstate(all="ignore"):
        hi = np.nanmax(H[a:t + 1], axis=0)
        near = C[t] / hi
        lr = np.log(C[v + 1:t + 1] / C[v:t])
        vol = np.nanstd(lr, axis=0)
    ok = np.where(E[t] & np.isfinite(near) & np.isfinite(vol))[0]
    if len(ok) == 0:
        return []
    s = _rank(near, ok) + _rank(-vol, ok)
    return ok[np.argsort(-s[ok], kind="stable")[:20]].tolist()
