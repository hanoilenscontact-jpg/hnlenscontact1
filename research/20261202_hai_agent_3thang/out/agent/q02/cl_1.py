import numpy as np


def _rank(x, ok):
    """Hang phan tram trong nhom ok (0..1, cao = tot). NaN -> 0."""
    r = np.zeros(len(x))
    o = np.where(ok)[0]
    if len(o) == 0: return r
    r[o[np.argsort(x[o])]] = np.arange(len(o)) / max(1, len(o) - 1)
    return r


def select(D, t):
    """Phong thu + suc manh tuong doi: diem = hang(dao dong thap 60 phien) + hang(lai 63 phien). Lay 20 ma cao nhat."""
    C = D["close"]
    if t < 64: return []
    with np.errstate(all="ignore"):
        r = C[t - 59: t + 1] / C[t - 60: t] - 1
        vol = np.nanstd(r, 0)
        n_ok = np.sum(np.isfinite(r), 0)
        mom = C[t] / C[t - 63] - 1
    ok = D["elig"][t] & np.isfinite(vol) & np.isfinite(mom) & (n_ok >= 40)
    s = _rank(-vol, ok) + _rank(mom, ok)
    o = np.where(ok)[0]
    return o[np.argsort(-s[o])[:20]].tolist()
