import numpy as np


def select(D, t):
    """Beta cao: 20 ma du dieu kien co beta voi ro deu (index) cao nhat 60 phien gan nhat.
    Khi thi truong dang hoi phuc, ma nhay voi thi truong nhat se tang nhieu nhat."""
    C = D["close"]; idx = D["index"]; E = D["elig"][t]
    k = min(60, t)
    if k < 10:
        return np.where(E)[0][:20].tolist()
    with np.errstate(all="ignore"):
        r = C[t - k + 1:t + 1] / C[t - k:t] - 1
        ri = idx[t - k + 1:t + 1] / idx[t - k:t] - 1
    ri = np.where(np.isfinite(ri), ri, 0.0)
    ri = ri - ri.mean()
    beta = np.full(C.shape[1], np.nan)
    var = (ri ** 2).sum()
    if var <= 0:
        return np.where(E)[0][:20].tolist()
    for j in np.where(E)[0]:
        x = r[:, j]; m = np.isfinite(x)
        if m.sum() >= max(5, k // 2):
            beta[j] = (x[m] - x[m].mean()) @ ri[m] / (ri[m] ** 2).sum()
    ok = np.where(E & np.isfinite(beta))[0]
    if len(ok) == 0:
        return np.where(E)[0][:20].tolist()
    return ok[np.argsort(-beta[ok])[:20]].tolist()
