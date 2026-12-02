import numpy as np


def _rank(x, ok):
    r = np.full(x.shape, np.nan)
    r[ok] = np.argsort(np.argsort(x[ok])) / max(1, ok.size - 1)
    return r


def select(D, t):
    """CL3 - Diem tong hop: trung binh thu hang cua (gan dinh 250 phien) + (da 6 thang bo thang cuoi) + (bien dong 60 phien thap)."""
    C, H, E = D["close"][: t + 1], D["high"][: t + 1], D["elig"][t]
    if t < 130:
        return []
    with np.errstate(all="ignore"):
        hp = C[t] / np.nanmax(H[max(0, t - 249): t + 1], axis=0)
        mom = C[t - 21] / C[t - 126] - 1
        vol = -np.nanstd(np.diff(np.log(C[t - 60: t + 1]), axis=0), axis=0)
    ok = np.where(E & np.isfinite(hp) & np.isfinite(mom) & np.isfinite(vol))[0]
    s = (_rank(hp, ok) + _rank(mom, ok) + _rank(vol, ok))[ok]
    return ok[np.argsort(-s)[:20]].tolist()
