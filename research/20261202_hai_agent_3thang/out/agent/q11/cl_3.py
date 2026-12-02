import numpy as np

# Chien luoc 3: "Bi danh sap nhung dang bat len" - trong cac ma du dieu kien, chon 20 ma con cach dinh 1 nam xa nhat
# (giam sau nhat) nhung da tang tren 10% tu day 20 phien va gia dang tren MA20 (da co luc mua quay lai).

def select(D, t):
    C = D["close"]; H = D["high"]; Lo = D["low"]; E = D["elig"][t]
    with np.errstate(all="ignore"):
        dh = C[t] / np.nanmax(H[max(0, t - 250):t + 1], axis=0)
        bounce = C[t] / np.nanmin(Lo[max(0, t - 19):t + 1], axis=0) - 1
        ma20 = np.nanmean(C[max(0, t - 19):t + 1], axis=0)
    ok = np.where(E & np.isfinite(dh) & (bounce > 0.10) & (C[t] > ma20))[0]
    if len(ok) < 10:
        ok = np.where(E & np.isfinite(dh) & (C[t] > ma20))[0]
    if len(ok) < 5:
        ok = np.where(E & np.isfinite(dh))[0]
    return ok[np.argsort(dh[ok])[:20]].tolist()
