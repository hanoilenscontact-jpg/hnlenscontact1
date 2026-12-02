import numpy as np


def _rank(x, ok):
    out = np.full(x.shape, np.nan)
    o = ok[np.argsort(x[ok])]
    out[o] = np.arange(len(o)) / max(1, len(o) - 1)
    return out


def select(D, t):
    """Ket hop: diem = (giam manh 3 thang) + (bien do dao dong ngay cao 20 phien) + (thanh khoan tuong doi thap).
    Nhom 'co phieu rac bi danh sap' thuong dan dau nhip hoi phuc sau thi truong gau."""
    C, H, L, LQ = D["close"], D["high"], D["low"], D["liq"]; E = D["elig"][t]
    k = min(63, t); w = min(20, t + 1)
    if k < 5:
        return np.where(E)[0][:20].tolist()
    with np.errstate(all="ignore"):
        m = C[t] / C[t - k] - 1
        rg = np.nanmean((H[t - w + 1:t + 1] - L[t - w + 1:t + 1]) / C[t - w + 1:t + 1], 0)
        lq = np.nanmean(LQ[t - w + 1:t + 1], 0)
    ok = np.where(E & np.isfinite(m) & np.isfinite(rg) & np.isfinite(lq))[0]
    if len(ok) == 0:
        return np.where(E)[0][:20].tolist()
    s = (1 - _rank(m, ok)) + _rank(rg, ok) + (1 - _rank(lq, ok))
    return ok[np.argsort(-s[ok])[:20]].tolist()
