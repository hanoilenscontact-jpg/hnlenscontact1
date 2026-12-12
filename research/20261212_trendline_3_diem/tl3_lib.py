import numpy as np, pandas as pd
import sys; sys.path.insert(0, "/home/claude/s0")
from vn_gate import line
def _valid3(Lg, Cg, P, tol):
    """P: danh sach chi so day (tang dan), day cuoi P[-1] la day vua xac nhan. Tra ve (a,b,c,m) neu c xac nhan mot duong a-b."""
    c = P[-1]; best = None
    for ia in range(len(P) - 2):
        a = P[ia]
        for ib in range(ia + 1, len(P) - 1):
            b = P[ib]
            if Lg[b] <= Lg[a]: continue
            m = (Lg[b] - Lg[a]) / (b - a)
            if abs(Lg[c] - (Lg[a] + m*(c - a))) > tol: continue
            xs = np.arange(a, c + 1)
            if (Cg[a:c+1] < Lg[a] + m*(xs - a) - tol).any(): continue
            if best is None or a > best[0]: best = (a, b, c, m)
    return best
def gate3(w, k=2, tol=0.03, npiv=8):
    """Cong trendline: MO khi dong cua > duong khang cu 2 dinh (nhu cu). DONG khi dong cua < duong ho tro 3 diem dang hieu luc.
    Khong co duong 3 diem -> khong dong theo trendline. Tra ve DataFrame: state (0/1), co_duong (1 neu dang co duong 3 diem hieu luc)."""
    H, Lg, Cg = np.log(w.high.values), np.log(w.low.values), np.log(w.close.values); n = len(Cg)
    highs, lows, st_, has, act, s = [], [], np.zeros(n), np.zeros(n), None, 0
    for i in range(n):
        t = i - k
        if t - k >= 0:
            if H[t] >= H[t-k:t+k+1].max(): highs.append((t, H[t]))
            if Lg[t] <= Lg[t-k:t+k+1].min():
                lows.append(t); P = lows[-npiv:]
                if len(P) >= 3:
                    v = _valid3(Lg, Cg, P, tol)
                    if v: act = v
        if act is not None and Cg[i] < Lg[act[0]] + act[3]*(i - act[0]):
            act = None
            if s == 1: s = 0
        if s == 0 and highs and Cg[i] > line(highs, i, "down"): s = 1
        st_[i] = s; has[i] = 1 if act is not None else 0
    return pd.DataFrame({"state": st_, "co_duong": has}, index=w.index)
def daily_break3(d, k=2, tol=0.03, npiv=6):
    """Duong ho tro 3 diem tren nen NGAY. Tra ve Series bool: dong cua ngay thung duong 3 diem dang hieu luc (chi dung du lieu den ngay do)."""
    Lg, Cg = np.log(d.low.values), np.log(d.close.values); n = len(Cg); lows, act, out = [], None, np.zeros(n, bool)
    for i in range(n):
        t = i - k
        if t - k >= 0 and Lg[t] <= Lg[t-k:t+k+1].min():
            lows.append(t); P = lows[-npiv:]
            if len(P) >= 3:
                v = _valid3(Lg, Cg, P, tol)
                if v: act = v
        if act is not None and Cg[i] < Lg[act[0]] + act[3]*(i - act[0]):
            out[i] = True; act = None
    return pd.Series(out, index=d.index)
