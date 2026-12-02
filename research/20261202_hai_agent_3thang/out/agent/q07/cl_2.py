import numpy as np


def select(D, t):
    """Suc ben: xep hang tong hop (a) gan dinh 250 phien nhat, (b) lai 21 phien cao,
    (c) bien dong 63 phien thap; lay 10 ma diem tot nhat."""
    C = D["close"]
    if t < 21:
        return []
    with np.errstate(all="ignore"):
        hi = np.nanmax(C[max(0, t - 250):t + 1], 0)
        dd = C[t] / hi - 1
        m21 = C[t] / C[t - 21] - 1
        lr = np.diff(np.log(C[max(0, t - 63):t + 1]), axis=0)
        vol = np.nanstd(lr, 0)
    ok = np.where(D["elig"][t] & np.isfinite(dd) & np.isfinite(m21) & np.isfinite(vol))[0]
    if len(ok) == 0:
        return []
    def rk(x):  # hang 0..1, cao = tot
        r = np.empty(len(x)); r[np.argsort(x)] = np.arange(len(x)); return r / max(1, len(x) - 1)
    s = rk(dd[ok]) + rk(m21[ok]) + rk(-vol[ok])
    return ok[np.argsort(-s)[:10]].tolist()
