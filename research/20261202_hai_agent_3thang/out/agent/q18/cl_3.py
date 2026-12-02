import numpy as np


def _rank(x):
    r = np.empty(len(x)); r[np.argsort(x)] = np.arange(len(x)); return r / max(1, len(x) - 1)


def select(D, t):
    """Diem tong hop deu 3 yeu to dang thang: dong luong 6 thang, thanh khoan 20 phien, gan dinh 1 nam.
    Xep hang tung yeu to trong cac ma du dieu kien, cong deu, lay 20 ma diem cao nhat."""
    C = D["close"]; H = D["high"]; E = D["elig"][t]
    if t < 10:
        return []
    mom = C[t] / C[max(0, t - 126)] - 1
    Hw = H[max(0, t - 251): t + 1]
    hi = np.nanmax(np.where(np.isfinite(Hw), Hw, -np.inf), axis=0)
    near = C[t] / hi
    liq = np.nanmean(D["liq"][max(0, t - 19): t + 1], axis=0)
    ok = np.where(E & np.isfinite(mom) & np.isfinite(near) & np.isfinite(liq))[0]
    if len(ok) == 0:
        return []
    s = _rank(mom[ok]) + _rank(liq[ok]) + _rank(near[ok])
    return ok[np.argsort(-s)[:20]].tolist()
