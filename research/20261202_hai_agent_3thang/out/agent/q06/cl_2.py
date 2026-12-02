import numpy as np
import warnings
warnings.filterwarnings("ignore")


def select(D, t):
    """Gan dinh 1 nam + khong co dot bung thanh khoan (tranh ma bi day/xa). Chon 10 ma gan dinh 252 phien nhat."""
    C = D["close"][: t + 1]
    Q = D["liq"][: t + 1]
    E = D["elig"][t]
    if t < 63:
        return []
    with np.errstate(all="ignore"):
        hi = np.nanmax(C[max(0, t - 251): t + 1], 0)
        near = C[t] / hi
        surge = np.nanmean(Q[t - 9: t + 1], 0) / np.nanmean(Q[t - 59: t + 1], 0)
        r63 = C[t] / C[t - 63] - 1
    # bo 1/3 ma co do bung thanh khoan lon nhat trong cac ma du dieu kien
    ok = E & np.isfinite(near) & np.isfinite(surge) & np.isfinite(r63) & (r63 > -0.30)
    idx = np.where(ok)[0]
    if len(idx) == 0:
        return []
    cut = np.quantile(surge[idx], 2 / 3)
    idx = idx[surge[idx] <= cut]
    return idx[np.argsort(-near[idx])[:10]].tolist()
