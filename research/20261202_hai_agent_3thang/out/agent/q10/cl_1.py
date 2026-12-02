import numpy as np


def _rank(v, ok):
    r = np.full(v.shape, np.nan)
    o = np.where(ok)[0]
    r[o[np.argsort(np.argsort(v[o]))]] = np.arange(len(o)) / max(1, len(o) - 1)
    return r


def select(D, t):
    """Suc manh tuong doi phong thu: diem = hang(lai 3 thang) + hang(gan dinh 1 nam) + hang(bien dong thap 60 phien)."""
    C = D["close"][: t + 1]; H = D["high"][: t + 1]
    a3 = max(0, t - 63)
    m3 = C[t] / C[a3] - 1
    hi = np.nanmax(H[max(0, t - 251):], axis=0)
    nh = C[t] / hi
    R = C[max(0, t - 60) + 1:] / C[max(0, t - 60):-1] - 1 if t > 0 else np.zeros((1, C.shape[1]))
    with np.errstate(all="ignore"):
        vol = np.nanstd(R, axis=0)
    ok = D["elig"][t] & np.isfinite(m3) & np.isfinite(nh) & np.isfinite(vol)
    if ok.sum() == 0:
        return []
    s = _rank(m3, ok) + _rank(nh, ok) + _rank(-vol, ok)
    o = np.where(ok)[0]
    return o[np.argsort(-s[o])[:20]].tolist()
