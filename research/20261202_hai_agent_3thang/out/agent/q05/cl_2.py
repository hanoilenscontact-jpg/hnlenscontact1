import numpy as np


def _rank(x, ok):
    r = np.full(x.shape, np.nan)
    idx = np.where(ok)[0]
    r[idx[np.argsort(np.argsort(x[idx]))]] = np.arange(len(idx)) / max(len(idx) - 1, 1)
    return r


def _cl1(D, t):
    """Phong thu: suc manh tuong doi 3 thang + bien dong thap + gan dinh 6 thang. 10 ma."""
    C = D["close"]
    if t < 63:
        return []
    lr = np.log(C[t - 59: t + 1] / C[t - 60: t])
    vol = np.nanstd(lr, axis=0)
    mom = C[t] / C[t - 63] - 1
    nh = C[t] / np.nanmax(C[max(0, t - 125): t + 1], axis=0)
    ok = D["elig"][t] & np.isfinite(mom) & np.isfinite(vol) & np.isfinite(nh) & (vol > 0)
    if ok.sum() == 0:
        return []
    s = _rank(mom, ok) + _rank(-vol, ok) + _rank(nh, ok)
    idx = np.where(ok)[0]
    return idx[np.argsort(-s[idx])[:10]].tolist()


def select(D, t):
    """cl_1 + loc xu huong: ro deu duoi trung binh 60 phien -> dung tien mat (tra ve rong)."""
    I = D["index"][: t + 1]
    if t >= 60 and I[t] < np.nanmean(I[t - 59: t + 1]):
        return []
    return _cl1(D, t)
