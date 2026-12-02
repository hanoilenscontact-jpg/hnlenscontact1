import numpy as np


def select(D, t):
    """Dong luong 3 thang thuan (top 10), co loc xu huong: ro deu duoi TB 60 phien -> tien mat."""
    C = D["close"]; I = D["index"][: t + 1]
    if t < 63:
        return []
    if I[t] < np.nanmean(I[t - 59: t + 1]):
        return []
    mom = C[t] / C[t - 63] - 1
    ok = np.where(D["elig"][t] & np.isfinite(mom))[0]
    return ok[np.argsort(-mom[ok])[:10]].tolist()
