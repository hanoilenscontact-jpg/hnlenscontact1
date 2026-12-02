import numpy as np


def select(D, t):
    """Moi du dieu kien: ma du dieu kien hom nay nhung chua du dieu kien ~3 thang truoc
    (thanh khoan vua tang vot vao ro). Uu tien ma co thanh khoan tang manh nhat."""
    E = D["elig"][: t + 1]; Q = D["liq"][: t + 1]
    k = max(0, t - 63)
    new = E[t] & ~E[k]
    with np.errstate(all="ignore"):
        import warnings; warnings.simplefilter("ignore")
        a = np.nanmean(Q[max(0, t - 19): t + 1], 0)
        b = np.nanmean(Q[max(0, t - 119): max(1, t - 19)], 0)
    with np.errstate(all="ignore"):
        g = np.log(a / b)
    g = np.where(np.isfinite(g), g, 10.0)          # chua co lich su thanh khoan -> coi nhu tang manh
    ok = np.where(new)[0]
    if len(ok) < 20:                                  # bu bang ma du dieu kien co thanh khoan tang manh nhat
        rest = np.where(E[t] & ~new)[0]
        ok = np.concatenate([ok[np.argsort(-g[ok])], rest[np.argsort(-g[rest])]])
        return ok[:20].tolist()
    return ok[np.argsort(-g[ok])[:20]].tolist()
