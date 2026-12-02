import numpy as np


def select(D, t):
    """Dao chieu: 20 ma du dieu kien giam manh nhat 3 thang (63 phien) gan nhat.
    Sau mot nhip giam sau, ma bi ban qua tay thuong hoi phuc manh nhat."""
    C = D["close"]; E = D["elig"][t]
    k = min(63, t)
    if k < 5:
        return np.where(E)[0][:20].tolist()
    with np.errstate(all="ignore"):
        m = C[t] / C[t - k] - 1
    ok = np.where(E & np.isfinite(m))[0]
    if len(ok) == 0:
        return np.where(E)[0][:20].tolist()
    return ok[np.argsort(m[ok])[:20]].tolist()
