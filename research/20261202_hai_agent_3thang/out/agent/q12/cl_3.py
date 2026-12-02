import numpy as np


def select(D, t):
    """Xu huong trung han co loc rui ro: lai 6 thang bo thang gan nhat (t-126 -> t-21) cao,
    chi xet nua it dao dong hon cua ro; neu chua du 126 phien thi dung toi da lich su co."""
    C = D["close"][: t + 1]
    elig = D["elig"][t]
    a = max(0, t - 126); m = max(0, t - 21)
    mom = C[m] / C[a] - 1
    b = max(1, t - 59)
    r = C[b:] / C[b - 1:-1] - 1
    vol = np.nanstd(r, axis=0)
    ok = np.where(elig & np.isfinite(mom) & np.isfinite(vol) & (np.sum(np.isfinite(r), 0) >= 20))[0]
    if len(ok) == 0:
        return []
    ok = ok[vol[ok] <= np.median(vol[ok])]
    return ok[np.argsort(-mom[ok])[:20]].tolist()
