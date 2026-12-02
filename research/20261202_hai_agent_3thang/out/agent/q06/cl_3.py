import numpy as np
import warnings
warnings.filterwarnings("ignore")


def _rank(x):
    r = np.full(x.shape, np.nan)
    m = np.isfinite(x)
    if m.sum() == 0:
        return r
    o = np.argsort(np.argsort(x[m]))
    r[m] = (o + 0.5) / m.sum()
    return r


def select(D, t):
    """Chuyen trang thai: ro deu tren MA100 va MA20>MA50 (thi truong hoi phuc) -> ma beta cao, giam sau;
    nguoc lai -> ma beta thap. Chon 10 ma."""
    C = D["close"][: t + 1]
    I = D["index"][: t + 1]
    E = D["elig"][t]
    if t < 100:
        return []
    up = (I[t] > np.mean(I[t - 99: t + 1])) and (np.mean(I[t - 19: t + 1]) > np.mean(I[t - 49: t + 1]))
    with np.errstate(all="ignore"):
        rr = C[t - 62: t + 1] / C[t - 63: t] - 1
        ri = I[t - 62: t + 1] / I[t - 63: t] - 1
        rc = rr - np.nanmean(rr, 0)
        nobs = np.isfinite(rr).sum(0)
        rc = np.where(np.isfinite(rc), rc, 0.0)
        ric = ri - ri.mean()
        beta = (rc * ric[:, None]).sum(0) / (ric ** 2).sum()
        beta[nobs < 40] = np.nan
        hi = np.nanmax(C[max(0, t - 251): t + 1], 0)
        dd = C[t] / hi
    if up:
        score = _rank(beta) + _rank(-dd)
    else:
        score = _rank(-beta) + _rank(dd)
    ok = np.where(E & np.isfinite(score))[0]
    return ok[np.argsort(-score[ok])[:10]].tolist()
