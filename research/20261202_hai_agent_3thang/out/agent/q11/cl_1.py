import numpy as np

# Chien luoc 1: "Hoi phuc sau thi truong giam" - co che chuyen trang thai.
# Neu ro deu dang hoi phuc tu mot dot giam sau (sut >=15% so voi dinh 1 nam va da bat len >=8% tu day 3 thang),
# mua 20 ma beta cao nhat (nhay nhat theo thi truong) co thanh khoan; neu khong, mua 20 ma gan dinh 1 nam nhat (dong luc).

def _beta(C, idx, t, n=120):
    a = max(1, t - n + 1)
    rm = idx[a:t + 1] / idx[a - 1:t] - 1
    r = C[a:t + 1] / C[a - 1:t] - 1
    b = np.full(C.shape[1], np.nan)
    v = np.var(rm)
    if v <= 0:
        return b
    for j in range(C.shape[1]):
        m = np.isfinite(r[:, j])
        if m.sum() >= 40:
            x = rm[m]; y = r[m, j]
            b[j] = np.mean((x - x.mean()) * (y - y.mean())) / np.var(x)
    return b


def select(D, t):
    C = D["close"]; H = D["high"]; idx = D["index"]; E = D["elig"][t]
    lb = max(0, t - 250)
    dd = idx[t] / np.max(idx[lb:t + 1]) - 1
    up = idx[t] / np.min(idx[max(0, t - 63):t + 1]) - 1
    ok = np.where(E)[0]
    if dd <= -0.15 and up >= 0.08:
        s = _beta(C, idx, t)
    else:
        with np.errstate(all="ignore"):
            s = C[t] / np.nanmax(H[lb:t + 1], axis=0)
    s = np.where(np.isfinite(s), s, -np.inf)
    ok = ok[np.isfinite(s[ok])]
    return ok[np.argsort(-s[ok])[:20]].tolist()
