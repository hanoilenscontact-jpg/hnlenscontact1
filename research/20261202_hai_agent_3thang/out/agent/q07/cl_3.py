import numpy as np


def select(D, t):
    """Loc xu huong + phong thu: neu ro deu duoi trung binh 50 phien VA lai 21 phien cua ro am
    -> dung ngoai (tien mat, tra danh sach rong); nguoc lai -> 10 ma it bien dong nhat 63 phien."""
    C = D["close"]; idx = D["index"][:t + 1]
    if t < 50:
        return []
    ma50 = idx[t - 49:t + 1].mean()
    if idx[t] < ma50 and idx[t] / idx[t - 21] - 1 < 0:
        return []
    lr = np.diff(np.log(C[max(0, t - 63):t + 1]), axis=0)
    n = np.isfinite(lr).sum(0)
    with np.errstate(all="ignore"):
        vol = np.nanstd(lr, 0)
    ok = np.where(D["elig"][t] & np.isfinite(vol) & (n >= 40))[0]
    return ok[np.argsort(vol[ok])[:10]].tolist()
