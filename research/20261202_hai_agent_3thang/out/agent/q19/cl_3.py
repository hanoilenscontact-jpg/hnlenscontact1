import numpy as np


def _rank(x):
    r = np.empty(len(x)); r[np.argsort(x, kind="stable")] = np.arange(len(x)); return r / max(len(x) - 1, 1)


def select(D, t):
    """Phong thu: 20 ma bien do ngay (high-low)/close 20 phien thap nhat, chi trong nhom gia tren trung binh 60 phien (con xu huong len)."""
    C = D["close"][: t + 1]; H = D["high"][: t + 1]; L = D["low"][: t + 1]
    a = max(0, t - 19)
    rg = np.nanmean((H[a:] - L[a:]) / C[a:], axis=0)
    b = max(0, t - 59)
    ma = np.nanmean(C[b:], axis=0)
    hist = np.isfinite(C).sum(axis=0)
    base = D["elig"][t] & np.isfinite(rg) & np.isfinite(ma) & np.isfinite(C[t]) & (hist >= 60)
    ok = np.where(base & (C[t] > ma))[0]
    if len(ok) < 20:  # thi truong giam manh, it ma tren MA: lay them ma bien do thap nhat
        ok = np.where(base)[0]
    return ok[np.argsort(rg[ok], kind="stable")[:20]].tolist()
