import numpy as np


def select(D, t):
    """Ma dan dau xu huong: gia gan dinh cao 1 nam (close / max high 252 phien),
    chi xet nua tren thanh khoan va dang tren trung binh 50 phien; lay 20 ma gan dinh nhat."""
    C = D["close"]; H = D["high"]; E = D["elig"][t]
    if t < 10:
        return []
    hi = np.nanmax(np.where(np.isfinite(H[max(0, t - 251): t + 1]), H[max(0, t - 251): t + 1], -np.inf), axis=0)
    near = C[t] / hi
    ma50 = np.nanmean(C[max(0, t - 49): t + 1], axis=0)
    liq = np.nanmean(D["liq"][max(0, t - 19): t + 1], axis=0)
    ok = np.where(E & np.isfinite(near) & np.isfinite(liq) & np.isfinite(ma50) & (C[t] > ma50))[0]
    if len(ok) == 0:
        return []
    ok = ok[liq[ok] >= np.median(liq[ok])]
    return ok[np.argsort(-near[ok])[:20]].tolist()
