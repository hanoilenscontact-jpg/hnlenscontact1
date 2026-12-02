import numpy as np


def select(D, t):
    """Sức mạnh tương đối 6-1 tháng: lãi từ ~120 phiên trước đến 20 phiên trước, lấy 20 mã cao nhất."""
    C = D["close"]
    a, b = max(0, t - 120), max(0, t - 20)
    m = C[b] / C[a] - 1
    ok = np.where(D["elig"][t] & np.isfinite(m))[0]
    return ok[np.argsort(-m[ok])[:20]].tolist()
