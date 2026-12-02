import numpy as np
import warnings
warnings.filterwarnings("ignore", category=RuntimeWarning)


def select(D, t):
    """CL1 - Gan dinh 60 phien: 20 ma (du dieu kien) co gia dong cua gan dinh cao nhat 60 phien nhat.
    Luat chot truoc, khong tham so tinh chinh (60 phien, 20 ma)."""
    C, H, E = D["close"], D["high"], D["elig"]
    n = 60
    a = max(0, t - n + 1)
    hi = np.nanmax(H[a:t + 1], axis=0)
    with np.errstate(invalid="ignore", divide="ignore"):
        dist = C[t] / hi - 1
    ok = np.where(E[t] & np.isfinite(dist))[0]
    return ok[np.argsort(-dist[ok], kind="stable")[:20]].tolist()
