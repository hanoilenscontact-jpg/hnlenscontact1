import numpy as np


def _rank(x):
    r = np.argsort(np.argsort(x)).astype(float)
    return r / max(len(x) - 1, 1)


def select(D, t):
    """Phong thu + suc manh: diem tong hop = hang(bien dong thap 63p) + hang(gan dinh 250p) + hang(lai 6 thang bo thang gan nhat)."""
    C = D["close"]; H = D["high"]
    k = min(63, t)
    if k < 20:
        return []
    rs = np.diff(np.log(C[t - k:t + 1]), axis=0)
    vol = np.std(rs, axis=0)
    hi = np.nanmax(H[max(0, t - 250):t + 1], axis=0)
    near = C[t] / hi
    lb = min(126, t)
    mom = C[max(0, t - 21)] / C[t - lb] - 1
    ok = D["elig"][t] & np.isfinite(vol) & np.isfinite(near) & np.isfinite(mom)
    cand = np.where(ok)[0]
    if len(cand) == 0:
        return []
    s = _rank(-vol[cand]) + _rank(near[cand]) + _rank(mom[cand])
    return cand[np.argsort(-s)[:20]].tolist()
