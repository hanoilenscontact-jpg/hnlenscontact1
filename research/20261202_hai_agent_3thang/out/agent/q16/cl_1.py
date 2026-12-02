import numpy as np


def select(D, t):
    """Beta cao: 20 ma du dieu kien co he so beta 60 phien voi ro deu cao nhat."""
    C = D["close"][: t + 1]; E = D["elig"][t]; idx = D["index"][: t + 1]
    n = min(60, t)
    if n < 20:
        return []
    r = C[t - n + 1: t + 1] / C[t - n: t] - 1
    m = idx[t - n + 1: t + 1] / idx[t - n: t] - 1
    good = np.isfinite(r).sum(0) >= int(0.8 * n)
    r = np.where(np.isfinite(r), r, 0.0); m = np.where(np.isfinite(m), m, 0.0)
    vm = m.var()
    if vm <= 0:
        return []
    beta = ((r - r.mean(0)) * (m - m.mean())[:, None]).mean(0) / vm
    ok = np.where(E & good)[0]
    return ok[np.argsort(-beta[ok])[:20]].tolist()
