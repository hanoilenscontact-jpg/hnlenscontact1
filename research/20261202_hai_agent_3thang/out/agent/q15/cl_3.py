import warnings
import numpy as np
warnings.filterwarnings("ignore", category=RuntimeWarning)


def _rank(x, ok):
    r = np.full(x.shape, np.nan)
    o = ok & np.isfinite(x)
    idx = np.where(o)[0]
    if len(idx):
        r[idx] = np.argsort(np.argsort(x[idx])) / max(1, len(idx) - 1)
    return r


def select(D, t):
    """Ket hop: diem hang trung binh cua (dong luong 3 thang) va (thanh khoan tang dot bien)."""
    C = D["close"][: t + 1]; L = D["liq"][: t + 1]
    el = D["elig"][t]
    a = max(0, t - 19); b = max(0, t - 119)
    with np.errstate(all="ignore"):
        mom = C[t] / C[max(0, t - 63)] - 1
        now = np.nanmean(L[a: t + 1], axis=0)
        base = np.nanmean(L[b: a], axis=0) if a > b else np.full(L.shape[1], np.nan)
        surge = now / base
    s = (_rank(mom, el) + _rank(surge, el)) / 2
    ok = np.where(el & np.isfinite(s))[0]
    return ok[np.argsort(-s[ok])[:20]].tolist()
