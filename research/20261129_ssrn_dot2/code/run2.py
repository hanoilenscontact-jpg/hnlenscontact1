"""Chay 39 chien luoc dot 2 + 100 lan ngau nhien cung vong quay moi chien luoc. Ket qua -> ../out/raw2.pkl"""
import os, sys, time, pickle
import numpy as np, pandas as pd
from multiprocessing import Pool
import common2 as C, signals2 as G2, engine as E

COSTS = [0.0, 0.0015, 0.0025]     # moi chieu: 0 / 0,3% ca vong (CHINH) / 0,5% ca vong
NRAND = 100
_M = _c = None


def _init():
    global _M, _c
    _M, _c = C.market()


def work(name):
    t0 = time.time()
    M, c = _M, _c
    sc = G2.SIGNALS[name](c)
    plan = C.plan_rank2(M, sc, c.ME)
    out = dict(name=name)
    for cost in COSTS:
        r, ex, ntr, used = E.simulate(M, plan, cost=cost, full=True)
        out[cost] = r
        if cost == 0.0015:
            out["used"] = used; out["ntr"] = ntr
    seed = abs(hash(name)) % (2 ** 31)
    rng = np.random.default_rng([20261129, sum(map(ord, name))])
    rr = []
    for k in range(NRAND):
        pr = C.plan_random_matched(M, plan, rng)
        rr.append(E.simulate(M, pr, cost=0.0015)[0].astype(np.float32))
    out["rand"] = np.vstack([x.values for x in rr])
    # vong quay: so ma doi TB moi thang
    keys = sorted(plan); prev = np.zeros(M.C.shape[1], bool); ch = []
    for e in keys:
        ch.append(int((plan[e] & ~prev).sum())); prev = plan[e]
    out["doi_TB_thang"] = float(np.mean(ch[12:])) if len(ch) > 12 else np.nan
    out["so_ma_TB"] = float(np.mean([plan[e].sum() for e in keys[12:]]))
    print(f"{name:22s} xong {time.time()-t0:5.0f}s", flush=True)
    return out


if __name__ == "__main__":
    names = list(G2.SIGNALS)
    t0 = time.time()
    with Pool(2, initializer=_init) as pool:
        res = pool.map(work, names, chunksize=1)
    M, c = C.market()
    pickle.dump(dict(res={r["name"]: r for r in res}, days=M.days), open("../out/raw2.pkl", "wb"))
    print("TONG", round(time.time() - t0), "s")
