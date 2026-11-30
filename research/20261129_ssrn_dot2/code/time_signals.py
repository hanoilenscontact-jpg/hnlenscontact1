import time, numpy as np, common2 as C, signals2 as G2
t0=time.time(); M, c = C.market(); print("ctx", round(time.time()-t0,1), "K", c.K)
out = {}
for k, f in G2.SIGNALS.items():
    t=time.time(); x=f(c); out[k]=x
    v = x[c.ME]; fin = np.isfinite(v) & M.elig[c.ME]
    yrs = M.days[c.ME][fin.sum(axis=1) >= 5]
    print(f"{k:22s} {time.time()-t:6.1f}s  so ma co tin hieu TB/thang (trong ro)={fin.sum(axis=1)[fin.sum(axis=1)>0].mean():6.0f}  tu {yrs.min().date() if len(yrs) else None}", flush=True)
np.savez_compressed("/home/claude/cache/signals2.npz", **out)
