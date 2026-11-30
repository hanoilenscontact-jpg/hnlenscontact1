"""Chi bao Stochastic RSI (14,14,3,3) va MA, tren mang ngay T x S (gia da ffill). Chi dung du lieu den ngay t."""
import numpy as np, pandas as pd


def rsi_wilder(close, n=14):
    c = pd.DataFrame(close)
    d = c.diff()
    up = d.clip(lower=0); dn = (-d).clip(lower=0)
    au = up.ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    ad = dn.ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    rs = au / ad
    r = 100 - 100 / (1 + rs)
    r = r.where(ad > 0, 100.0).where(au.notna())
    return r


def stoch_k(close, n_rsi=14, n_st=14, k=3):
    r = rsi_wilder(close, n_rsi)
    lo = r.rolling(n_st, min_periods=n_st).min(); hi = r.rolling(n_st, min_periods=n_st).max()
    st = ((r - lo) / (hi - lo) * 100).where(hi > lo, 50.0).where(lo.notna())
    return st.rolling(k, min_periods=k).mean().values


def sma(close, n):
    return pd.DataFrame(close).rolling(n, min_periods=n).mean().values
