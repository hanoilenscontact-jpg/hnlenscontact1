"""Chi bao thi truong tu Stochastic (LUAT muc 1). Chi dung du lieu den ngay t."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "20261129_ssrn_dot2", "code"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "20261129_stoch3", "code"))
import numpy as np, pandas as pd
import common2 as C, ind3

DATA = C.DATA


def vni_ohlc(end="2026-11-26"):
    v = pd.read_csv(f"{DATA}/VNINDEX.csv", parse_dates=["date"]).set_index("date")[:end]
    return v


def stoch_series(df):
    x = ind3.stoch_slow(df["high"].values[:, None], df["low"].values[:, None], df["close"].values[:, None], 14)[:, 0]
    return pd.Series(x, index=df.index)


def vni_stoch_week_asof(v):
    """Stoch tuan tai moi ngay, dung nen tuan chua tron (chi du lieu den ngay do) — dung cho do theo ngay."""
    out = {}
    wk = v.index.to_period("W-FRI")
    closes, highs, lows = [], [], []
    rows = []
    for p, g in v.groupby(wk):
        for i in range(len(g)):
            sub = g.iloc[: i + 1]
            rows.append((g.index[i], p, sub["high"].max(), sub["low"].min(), sub["close"].iloc[-1]))
    R = pd.DataFrame(rows, columns=["date", "wk", "h", "l", "c"]).set_index("date")
    # tuan da tron truoc do
    full = v.resample("W-FRI").agg({"high": "max", "low": "min", "close": "last"}).dropna()
    full.index = full.index.to_period("W-FRI")
    vals = {}
    for d, r in R.iterrows():
        prev = full[full.index < r.wk].iloc[-15:]
        H = np.r_[prev["high"].values, r.h]; L = np.r_[prev["low"].values, r.l]; Cc = np.r_[prev["close"].values, r.c]
        if len(Cc) < 16: vals[d] = np.nan; continue
        raw = [(Cc[k] - L[k - 13:k + 1].min()) / (H[k - 13:k + 1].max() - L[k - 13:k + 1].min()) * 100 for k in range(len(Cc) - 3, len(Cc))]
        vals[d] = np.mean(raw)
    return pd.Series(vals)


def breadth():
    M, c = C.market()
    Hf = pd.DataFrame(M.H).ffill().values; Lf = pd.DataFrame(M.L).ffill().values
    S14 = ind3.stoch_slow(Hf, Lf, M.Cf, 14)
    ok = M.elig & np.isfinite(S14)
    n = ok.sum(axis=1)
    with np.errstate(all="ignore"):
        b50 = np.where(n >= 30, ((S14 > 50) & ok).sum(axis=1) / n * 100, np.nan)
        w20 = np.where(n >= 30, ((S14 < 20) & ok).sum(axis=1) / n * 100, np.nan)
        o80 = np.where(n >= 30, ((S14 > 80) & ok).sum(axis=1) / n * 100, np.nan)
    return pd.DataFrame({"B50": b50, "W20": w20, "O80": o80, "n": n}, index=M.days)
