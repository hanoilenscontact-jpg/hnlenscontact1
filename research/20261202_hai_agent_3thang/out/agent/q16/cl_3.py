import numpy as np


def select(D, t):
    """Theo trang thai: ro deu tren trung binh 50 phien -> 20 ma beta cao nhat (thi truong tang);
    nguoc lai -> 20 ma dao dong thap nhat (thi truong yeu)."""
    C = D["close"][: t + 1]; E = D["elig"][t]; idx = D["index"][: t + 1]
    n = min(60, t)
    if n < 20:
        return []
    r = C[t - n + 1: t + 1] / C[t - n: t] - 1
    m = idx[t - n + 1: t + 1] / idx[t - n: t] - 1
    good = np.isfinite(r).sum(0) >= int(0.8 * n)
    r = np.where(np.isfinite(r), r, 0.0); m = np.where(np.isfinite(m), m, 0.0)
    ok = np.where(E & good)[0]
    up = idx[t] > np.nanmean(idx[max(0, t - 49): t + 1])
    if up and m.var() > 0:
        beta = ((r - r.mean(0)) * (m - m.mean())[:, None]).mean(0) / m.var()
        return ok[np.argsort(-beta[ok])[:20]].tolist()
    vol = r.std(0)
    return ok[np.argsort(vol[ok])[:20]].tolist()
