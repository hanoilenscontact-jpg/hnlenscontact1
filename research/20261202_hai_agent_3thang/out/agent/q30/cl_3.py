import warnings
import numpy as np
warnings.filterwarnings("ignore", category=RuntimeWarning)


def _rank(x, ok):
    r = np.full(x.shape, np.nan)
    r[ok] = np.argsort(np.argsort(x[ok], kind="stable"), kind="stable") / max(1, ok.sum() - 1)
    return r


def select(D, t):
    """Diem tong hop = trung binh hang cua: gan dinh 250 phien, da 6 thang bo thang gan nhat, bien dong 60 phien thap."""
    C = D["close"][: t + 1]
    with np.errstate(all="ignore"):
        hi = C[t] / np.nanmax(C[max(0, t - 249): t + 1], axis=0)
        mom = C[max(0, t - 21)] / C[max(0, t - 126)] - 1
        r = C[max(1, t - 59): t + 1] / C[max(0, t - 60): t] - 1
        lv = -np.nanstd(r, axis=0)
    ok = D["elig"][t] & np.isfinite(hi) & np.isfinite(mom) & np.isfinite(lv)
    if ok.sum() == 0:
        return []
    s = (_rank(hi, ok) + _rank(mom, ok) + _rank(lv, ok)) / 3
    idx = np.where(ok)[0]
    return idx[np.argsort(-s[idx], kind="stable")[:20]].tolist()
