"""Dung chung dot 2: nap thi truong, ke hoach mua theo xep hang (cho phep thieu ma), doi chung ngau nhien cung vong quay."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "20261128_ssrn", "code"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "lib"))
import numpy as np, pandas as pd
import panel, engine as E
import signals2 as G2

N = 20
DATA = "/home/claude/repo/data"


def first_dates():
    u = pd.read_csv(f"{DATA}/universe_history.csv", parse_dates=["first_date"])
    return {r.symbol: r.first_date for r in u.itertuples()}


def market(P=None):
    P = P if P is not None else panel.get()
    M = E.Mkt(P)
    return M, G2.Ctx(M, first_dates())


def plan_rank2(M, score, sig_days, n=N, nmin=5):
    """Top n theo diem trong ro; neu co it hon n ma (>= nmin) thi mua het so co."""
    T, S = M.C.shape
    plan = {}
    for t in sig_days:
        if t + 1 >= T: continue
        idx = np.where(M.elig[t] & np.isfinite(score[t]))[0]
        tg = np.zeros(S, bool)
        if len(idx) >= nmin:
            tg[idx[np.argsort(-score[t, idx], kind="stable")[:n]]] = True
        plan[t + 1] = tg
    return plan


def plan_random_matched(M, plan, rng, n=N):
    """Ngau nhien cung vong quay: moi ky doi dung so ma ma chien luoc doi, cung so ma nam giu."""
    keys = sorted(plan)
    S = M.C.shape[1]
    out = {}; prevT = np.zeros(S, bool); R = np.zeros(S, bool)
    for e in keys:
        t = e - 1
        tg = plan[e]; nt = int(tg.sum()); k = int((tg & ~prevT).sum())
        elig = M.elig[t]
        R = R & elig
        keep = max(0, min(int(R.sum()), nt - k))
        if R.sum() > keep:
            ir = np.where(R)[0]; R[:] = False
            if keep > 0: R[rng.choice(ir, keep, replace=False)] = True
        need = nt - int(R.sum())
        cand = np.where(elig & ~R)[0]
        if need > 0 and len(cand) > 0:
            R[rng.choice(cand, min(need, len(cand)), replace=False)] = True
        out[e] = R.copy(); prevT = tg
    return out


def first_active_year(plan, M):
    for e in sorted(plan):
        if plan[e].sum() > 0:
            return M.days[e].year + (0 if M.days[e].month == 1 else 1)
    return None
