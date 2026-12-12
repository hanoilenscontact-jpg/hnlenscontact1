"""Duong ho tro theo DAC_TA_TRENDLINE_v2.md."""
import numpy as np, pandas as pd, sys
sys.path.insert(0, "/home/claude/s0")
from vn_gate import line
def support_v2(Lg, Cg, tol, nbreak, k=2, maxpiv=12, min_span=10, stale=52):
    n = len(Cg); lows, act, below, last_brk = [], None, 0, -1; last_touch = -1
    val = np.full(n, np.nan); has = np.zeros(n, bool); brk = np.zeros(n, bool); segs = []
    for i in range(n):
        t = i - k
        if t - k >= 0 and t > last_brk and Lg[t] <= Lg[t-k:t+k+1].min():
            lows.append(t); P = lows[-maxpiv:]
            if act is None and len(P) >= 3:
                c = P[-1]; best = None
                for ia in range(len(P) - 2):
                    a = P[ia]
                    for ib in range(ia + 1, len(P) - 1):
                        b = P[ib]
                        if Lg[b] <= Lg[a] or c - a < min_span: continue
                        m = (Lg[b] - Lg[a]) / (b - a)
                        if abs(Lg[c] - (Lg[a] + m*(c - a))) > tol: continue
                        xs = np.arange(a, i + 1)
                        if (Cg[a:i+1] < Lg[a] + m*(xs - a) - tol).any(): continue
                        if Cg[i] < Lg[a] + m*(i - a): continue
                        touch = sum(1 for p in P if a <= p <= c and abs(Lg[p] - (Lg[a] + m*(p - a))) <= tol)
                        if best is None or a < best[0] or (a == best[0] and touch > best[4]): best = (a, b, c, m, touch)
                if best:
                    act = list(best) + [[best[0], best[1], best[2]]]; segs.append({"a": best[0], "b": best[1], "c": best[2], "m": best[3], "start": i, "end": None, "het_han": None, "touch_idx": [best[0], best[1], best[2]]}); last_touch = best[2]
            elif act is not None:
                if abs(Lg[t] - (Lg[act[0]] + act[3]*(t - act[0]))) <= tol: act[4] += 1; segs[-1]["touch_idx"].append(t); last_touch = t
        if act is not None and i - last_touch > stale:
            segs[-1]["het_han"] = i; segs[-1]["end"] = i; act = None; below = 0; lows = [p for p in lows if p > last_touch]; last_brk = max(last_brk, last_touch)
        if act is not None:
            v = Lg[act[0]] + act[3]*(i - act[0]); val[i] = np.exp(v)
            below = below + 1 if Cg[i] < v else 0
            if below >= nbreak:
                brk[i] = True; segs[-1]["end"] = i; act = None; below = 0; lows = []; last_brk = i
        has[i] = act is not None
    return val, has, brk, segs
def gate_v2(w, tol=0.03, k=2):
    H, Lg, Cg = np.log(w.high.values), np.log(w.low.values), np.log(w.close.values); n = len(Cg)
    val, has, brk, segs = support_v2(Lg, Cg, tol, 1, k, min_span=10, stale=52)
    highs, st_, s = [], np.zeros(n), 0
    for i in range(n):
        t = i - k
        if t - k >= 0 and H[t] >= H[t-k:t+k+1].max(): highs.append((t, H[t]))
        if s == 1 and brk[i]: s = 0
        elif s == 0 and highs and Cg[i] > line(highs, i, "down"): s = 1
        st_[i] = s
    return pd.DataFrame({"state": st_, "co_duong": has.astype(int)}, index=w.index), val, segs
def daily_break_v2(d, tol=0.02, k=2):
    val, has, brk, segs = support_v2(np.log(d.low.values), np.log(d.close.values), tol, 2, k, min_span=20, stale=120)
    return pd.Series(brk, index=d.index), val, segs
