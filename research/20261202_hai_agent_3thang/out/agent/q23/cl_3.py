import numpy as np
import warnings
warnings.filterwarnings("ignore", category=RuntimeWarning)


def select(D, t):
    """CL3 - Gan dinh 60 phien trong nua thanh khoan thap: trong cac ma du dieu kien, giu nua co thanh khoan
    tuong doi trung binh 20 phien thap hon trung vi, roi lay 20 ma gan dinh 60 phien nhat."""
    C, H, E, Q = D["close"], D["high"], D["elig"], D["liq"]
    a = max(0, t - 59)
    with np.errstate(invalid="ignore", divide="ignore"):
        dist = C[t] / np.nanmax(H[a:t + 1], axis=0) - 1
        liq = np.nanmean(Q[max(0, t - 19):t + 1], axis=0)
    ok = np.where(E[t] & np.isfinite(dist) & np.isfinite(liq))[0]
    if len(ok) == 0:
        return []
    med = np.median(liq[ok])
    low = ok[liq[ok] <= med]
    return low[np.argsort(-dist[low], kind="stable")[:20]].tolist()
