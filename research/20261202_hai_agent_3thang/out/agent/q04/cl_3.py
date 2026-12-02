import numpy as np


def select(D, t):
    """Gan dinh trong nhom it bien dong: giu nua bien dong thap nhat (63p), trong do chon 20 ma gan dinh 250 phien nhat."""
    C = D["close"]; H = D["high"]
    k = min(63, t)
    if k < 20:
        return []
    rs = np.diff(np.log(C[t - k:t + 1]), axis=0)
    vol = np.std(rs, axis=0)
    near = C[t] / np.nanmax(H[max(0, t - 250):t + 1], axis=0)
    ok = D["elig"][t] & np.isfinite(vol) & np.isfinite(near)
    cand = np.where(ok)[0]
    if len(cand) == 0:
        return []
    half = cand[np.argsort(vol[cand])[:max(20, len(cand) // 2)]]
    return half[np.argsort(-near[half])[:20]].tolist()
