import numpy as np
import warnings
warnings.filterwarnings("ignore", category=RuntimeWarning)


def _rank(x):
    r = np.empty(len(x)); r[np.argsort(x, kind="stable")] = np.arange(len(x))
    return r / max(1, len(x) - 1)


def select(D, t):
    """CL2 - Xu huong em: diem = hang(gan dinh 60 phien) + hang(lai 120 phien bo 20 phien gan nhat)
    + hang(do em = -do lech chuan lai ngay 60 phien). Lay 20 ma diem cao nhat. Thieu lich su thi dung phan co."""
    C, H, E = D["close"], D["high"], D["elig"]
    ok = np.where(E[t] & np.isfinite(C[t]))[0]
    if len(ok) == 0:
        return []
    with np.errstate(invalid="ignore", divide="ignore"):
        a = max(0, t - 59)
        f1 = C[t] / np.nanmax(H[a:t + 1], axis=0) - 1
        t20, t120 = max(0, t - 20), max(0, t - 120)
        f2 = C[t20] / C[t120] - 1
        r = C[max(1, a):t + 1] / C[max(0, a - 1):t] - 1
        f3 = -np.nanstd(r, axis=0) if r.shape[0] >= 2 else np.zeros(C.shape[1])
    s = np.zeros(len(ok))
    for f in (f1, f2, f3):
        v = f[ok].astype(float)
        m = np.isfinite(v)
        if m.sum() < 2:
            continue
        v[~m] = np.nanmedian(v[m])
        s += _rank(v)
    return ok[np.argsort(-s, kind="stable")[:20]].tolist()
