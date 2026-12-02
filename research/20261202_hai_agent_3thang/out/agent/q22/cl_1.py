import numpy as np


def _hop_le(D, t):
    return np.asarray(D["elig"][t], dtype=bool) & np.isfinite(D["close"][t])


def select(D, t):
    """Sat dinh cao 1 nam + beta thap: xep hang trung binh 2 tin hieu, lay 20 ma dau."""
    C = D["close"]; idx = D["index"]
    ok = _hop_le(D, t)
    a = max(0, t - 250)
    with np.errstate(all="ignore"):
        gan_dinh = C[t] / np.nanmax(C[a:t + 1], axis=0)
        n = min(60, t)
        if n >= 20:
            R = C[t - n + 1:t + 1] / C[t - n:t] - 1
            ri = idx[t - n + 1:t + 1] / idx[t - n:t] - 1
            x = ri - ri.mean()
            beta = np.nanmean((R - np.nanmean(R, 0)) * x[:, None], 0) / max(x.var(), 1e-12)
        else:
            beta = np.zeros(C.shape[1])
    j = np.where(ok & np.isfinite(gan_dinh) & np.isfinite(beta))[0]
    if len(j) == 0:
        return []
    r1 = np.argsort(np.argsort(-gan_dinh[j]))
    r2 = np.argsort(np.argsort(beta[j]))
    diem = r1 + r2
    return j[np.argsort(diem, kind="stable")[:20]].tolist()
