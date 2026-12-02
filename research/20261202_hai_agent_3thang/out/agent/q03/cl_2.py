import numpy as np


def select(D, t):
    """Doi theo trang thai: ro deu duoi MA100 -> 20 ma bien dong thap (thanh khoan nua tren);
    ro deu tren MA100 -> 20 ma tang manh nhat 63 phien (thanh khoan nua tren)."""
    C = D["close"][: t + 1]; E = D["elig"][t]; idx = D["index"][: t + 1]
    if t < 63:
        return []
    with np.errstate(all="ignore"):
        liq = np.nanmean(D["liq"][max(0, t - 19): t + 1], axis=0)
        r = C[t - 59:] / C[t - 60: t] - 1
        vol = np.nanstd(r, axis=0)
        mom = C[t] / C[t - 63] - 1
    ma = np.nanmean(idx[max(0, t - 99): t + 1])
    bear = idx[t] < ma
    sc = -vol if bear else mom
    ok = np.where(E & np.isfinite(sc) & np.isfinite(liq) & (np.sum(np.isfinite(r), 0) >= 48))[0]
    if len(ok) == 0:
        return []
    ok = ok[liq[ok] >= np.median(liq[ok])]
    return ok[np.argsort(-sc[ok])[:20]].tolist()
