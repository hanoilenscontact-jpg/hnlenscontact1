import numpy as np

# Chien luoc 2: "Dong tien quay lai" - mua 20 ma co thanh khoan 10 phien gan nhat tang manh nhat
# so voi trung binh 60 phien, trong so cac ma dang tang gia trong 10 phien (gia tren MA20).

def select(D, t):
    C = D["close"]; L = D["liq"]; E = D["elig"][t]
    a = max(0, t - 59)
    with np.errstate(all="ignore"):
        l10 = np.nanmean(L[max(0, t - 9):t + 1], axis=0)
        l60 = np.nanmean(L[a:t + 1], axis=0)
        s = l10 / l60
        ma20 = np.nanmean(C[max(0, t - 19):t + 1], axis=0)
        r10 = C[t] / C[max(0, t - 10)] - 1
    ok = np.where(E & np.isfinite(s) & np.isfinite(r10) & (C[t] > ma20) & (r10 > 0))[0]
    if len(ok) < 10:
        ok = np.where(E & np.isfinite(s))[0]
    return ok[np.argsort(-s[ok])[:20]].tolist()
