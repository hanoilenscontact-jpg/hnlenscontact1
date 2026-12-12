import numpy as np, pandas as pd
def sell_flags(dates, syms, window_days, path="/home/claude/repo/data/giao_dich_noi_bo.csv"):
    """True tai (ngay t, ma s) neu co thong bao BAN cong bo trong (t - window, t) — truoc ngay t, khong tinh chinh ngay t."""
    G = pd.read_csv(path, low_memory=False, parse_dates=["ngay_cong_bo"]); G = G[G.loai == "ban"].dropna(subset=["ngay_cong_bo"])
    dv = pd.DatetimeIndex(dates).values.astype("datetime64[D]"); out = np.zeros((len(dv), len(syms)), dtype=bool)
    col = {s: k for k, s in enumerate(syms)}
    for s, g in G.groupby("ma"):
        if s not in col: continue
        a = np.sort(g.ngay_cong_bo.values.astype("datetime64[D]"))
        ix = np.searchsorted(a, dv, side="left") - 1; ok = ix >= 0
        gap = np.full(len(dv), 10**6); gap[ok] = (dv[ok] - a[ix[ok]]).astype(int)
        out[:, col[s]] = ok & (gap <= window_days) & (gap >= 1)
    return pd.DataFrame(out, index=pd.DatetimeIndex(dates), columns=syms)
