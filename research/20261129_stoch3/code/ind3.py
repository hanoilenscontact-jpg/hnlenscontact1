"""Chi bao va tin hieu "3 duong tren 50, S8 nhung roi quay lai" (LUAT muc 1-2). Mang T x S, chi dung du lieu den t."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "20261129_stochrsi", "code"))
import numpy as np, pandas as pd
from stochrsi import rsi_wilder


def stoch_slow(H, L, C, n, slow=3):
    hh = pd.DataFrame(H).rolling(n, min_periods=n).max(); ll = pd.DataFrame(L).rolling(n, min_periods=n).min()
    raw = ((pd.DataFrame(C) - ll) / (hh - ll) * 100).where(hh > ll, 50.0).where(ll.notna())
    return raw.rolling(slow, min_periods=slow).mean().values


def setup_signal(S8, S14, R):
    T, S = S8.shape
    sig = np.zeros((T, S), bool)
    dip = np.zeros(S, bool)
    f = lambda x: np.nan_to_num(x, nan=-1.0)
    s8, s14, r = f(S8), f(S14), f(R)
    for t in range(1, T):
        ok = (s14[t] > 50) & (r[t] > 50)
        dip &= ok                                          # hai duong kia thung 50 -> huy
        sig[t] = dip & (s8[t] > 50) & (s8[t - 1] <= 50)
        dip &= ~sig[t]
        all3_prev = (s8[t - 1] > 50) & (s14[t - 1] > 50) & (r[t - 1] > 50)
        dip |= all3_prev & (s8[t] <= 50) & ok
    return sig


def all_ind(H, L, C):
    S8 = stoch_slow(H, L, C, 8); S14 = stoch_slow(H, L, C, 14)
    R = rsi_wilder(C, 14).values
    return S8, S14, R, setup_signal(S8, S14, R)
