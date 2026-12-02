"""Moc ngau nhien cung thanh khoan (luat 20261202_moc_thanh_khoan): chep tu code/run.py cua nghien cuu do."""
import numpy as np, pandas as pd


def make(M):
    T, S = M.C.shape
    def decile(t):
        e = np.where(M.elig[t] & np.isfinite(M.liq20[t]))[0]
        q = np.full(S, -1)
        rk = pd.Series(M.liq20[t, e]).rank(pct=True).values
        q[e] = np.minimum((rk * 10).astype(int), 9)
        return q


    DEC = {}
    def plan_random_liq(plan, rng):
        out = {}; proxy = {}                          # ma chien luoc -> ma the cho
        for e_ in sorted(plan):
            t = e_ - 1
            if t not in DEC: DEC[t] = decile(t)
            q = DEC[t]; tg = np.where(plan[e_])[0]
            new = {}
            used = set()
            for j in tg:                              # giu the cho cu neu con du dieu kien
                p = proxy.get(j)
                if p is not None and M.elig[t, p] and p not in used:
                    new[j] = p; used.add(p)
            for j in tg:
                if j in new: continue
                pool = np.where((q == q[j]) & (q >= 0))[0]
                pool = pool[~np.isin(pool, list(used))]
                if len(pool) == 0: continue
                p = int(rng.choice(pool)); new[j] = p; used.add(p)
            proxy = new
            R_ = np.zeros(S, bool); R_[list(used)] = True; out[e_] = R_
        return out



    return plan_random_liq
