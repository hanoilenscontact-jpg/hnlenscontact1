import numpy as np


def select(D, t):
    """Doi theo trang thai: ro deu duoi trung binh 100 phien -> bien dong thap; tren -> dong luc 3 thang."""
    C = D["close"][: t + 1]
    idx = D["index"][: t + 1]
    ma = np.nanmean(idx[max(0, t - 99): t + 1])
    ok0 = D["elig"][t]
    with np.errstate(all="ignore"):
        if idx[t] < ma:
            a = max(1, t - 59)
            r = C[a: t + 1] / C[a - 1: t] - 1
            n = np.sum(np.isfinite(r), 0)
            s = -np.nanstd(r, 0)
            ok0 = ok0 & (n >= 20)
        else:
            s = C[t] / C[max(0, t - 63)] - 1
    ok = np.where(ok0 & np.isfinite(s))[0]
    return ok[np.argsort(-s[ok])[:20]].tolist()
