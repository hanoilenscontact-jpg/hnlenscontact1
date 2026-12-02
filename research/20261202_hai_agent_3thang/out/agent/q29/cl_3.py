import numpy as np


def select(D, t):
    """Chuyen trang thai: ro deu tren MA100 -> 20 ma dong luc 3 thang manh nhat; duoi MA100 -> 20 ma dao dong thap nhat 60 phien."""
    C = D["close"]; idx = D["index"][:t + 1]
    ma = np.nanmean(idx[max(0, t - 99):t + 1])
    ok = np.where(D["elig"][t])[0]
    with np.errstate(all="ignore"):
        if idx[-1] >= ma:
            s = C[t] / C[max(0, t - 63)] - 1
        else:
            w = C[max(0, t - 60):t + 1]
            s = -np.nanstd(w[1:] / w[:-1] - 1, axis=0)
    ok = ok[np.isfinite(s[ok])]
    return ok[np.argsort(-s[ok])[:20]].tolist()
