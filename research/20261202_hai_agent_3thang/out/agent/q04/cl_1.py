import numpy as np


def select(D, t):
    """Beta thap: 20 ma co he so beta (do nhay voi ro deu) thap nhat trong 63 phien gan nhat."""
    C = D["close"]; idx = D["index"]
    k = min(63, t)
    if k < 20:
        return []
    ri = np.diff(np.log(idx[t - k:t + 1]))
    rs = np.diff(np.log(C[t - k:t + 1]), axis=0)
    ok = D["elig"][t] & np.isfinite(rs).all(axis=0)
    cand = np.where(ok)[0]
    if len(cand) == 0:
        return []
    vi = ri.var()
    if not np.isfinite(vi) or vi <= 0:
        return []
    rc = ri - ri.mean()
    beta = ((rs[:, cand] - rs[:, cand].mean(0)) * rc[:, None]).mean(0) / vi
    return cand[np.argsort(beta)[:20]].tolist()
